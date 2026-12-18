"""Pista original para la historia de la final (14,3 s). Electrónica con bombo en negras,
pad con efecto de bombeo y un golpe en el outro del logo. Todo sintetizado: sin derechos de terceros.
Uso: python3 compose.py salida.wav
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
DUR = 14.3
BEAT = 3.8 / 8          # 8 negras por bloque de texto (3,8 s), ~126 BPM
IMPACT = 10.92          # entra el logo
N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)

def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def add(sig, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.414
def nf(m): return 440 * 2 ** ((m - 69) / 12)
def saw(f, d, det=0.0):
    t = t_(d); ph = (t * f * (1 + det)) % 1.0
    return 2 * ph - 1

# --- instrumentos
def kick():
    t = t_(0.42); f = 45 + 110 * np.exp(-t * 32)
    ph = 2 * np.pi * np.cumsum(f) / SR
    k = np.sin(ph) * np.exp(-t * 7.5)
    k[:120] += rng.standard_normal(120) * np.linspace(.5, 0, 120)
    return np.tanh(k * 1.6)
def clap():
    out = np.zeros(int(SR * .3))
    for j, o in enumerate([0, .011, .022]):
        n = bp(rng.standard_normal(int(SR * .25)), 900, 3200) * np.exp(-t_(.25) * (60 if j < 2 else 18))
        i = int(o * SR); out[i:i + len(n)] += n[: len(out) - i]
    return out * .8
def hat(open_=False):
    d = .22 if open_ else .05
    return hp(rng.standard_normal(int(SR * d)), 7500, 4) * np.exp(-t_(d) * (14 if open_ else 80)) * .5
def crash():
    d = 1.6
    return hp(rng.standard_normal(int(SR * d)), 5000, 2) * np.exp(-t_(d) * 5.0) * .16

# --- armonía: Am F C G
PROG = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
BASS = [45, 41, 48, 43]
BAR = BEAT * 4

pad = np.zeros(N); padR = np.zeros(N); bass = np.zeros(N); lead = np.zeros(N)
nbars = int(np.ceil(IMPACT / BAR))
for b in range(nbars):
    ch = PROG[b % 4]; s = b * BAR; d = min(BAR, IMPACT - s)
    if d <= 0: break
    i = int(s * SR)
    env = np.minimum(1, t_(d) / .02) * np.minimum(1, (d - t_(d)) / .05)
    for m in ch:
        for det, side in [(-.006, 0), (0, 1), (.006, 2)]:
            w = saw(nf(m + 12), d, det) * env * .09
            if side in (0, 1): pad[i:i + len(w)] += w
            if side in (1, 2): padR[i:i + len(w)] += w
    # bajo en corcheas a contratiempo
    for k in range(8):
        if k % 2 == 0: continue
        ts = s + k * BEAT / 2
        if ts >= IMPACT: break
        w = saw(nf(BASS[b % 4]), BEAT / 2 * .9) * np.exp(-t_(BEAT / 2 * .9) * 4)
        add_i = int(ts * SR); bass[add_i:add_i + len(w)] += w[: N - add_i] * .5
    # arpegio en el tercer bloque
    if s >= 7.6 - 1e-6:
        seq = [ch[0] + 24, ch[1] + 24, ch[2] + 24, ch[1] + 24]
        for k in range(16):
            ts = s + k * BEAT / 4
            if ts >= IMPACT - .05: break
            f = nf(seq[k % 4]); dd = BEAT / 4 * .8
            w = np.sign(np.sin(2 * np.pi * f * t_(dd))) * np.exp(-t_(dd) * 18) * .07
            j = int(ts * SR); lead[j:j + len(w)] += w[: N - j]

pad = lp(pad, 2600); padR = lp(padR, 2600); bass = lp(bass, 420, 4); lead = lp(lead, 5000)

# bombeo (sidechain) siguiendo el bombo
side = np.ones(N)
beats = np.arange(0, IMPACT - 1e-6, BEAT)
for bt in beats:
    i = int(bt * SR); d = int(BEAT * SR)
    seg = 1 - .75 * np.exp(-np.arange(d) / SR * 11)
    side[i:i + d] = np.minimum(side[i:i + d], seg[: N - i])

# filtro que se abre en el primer bloque
openf = np.ones(N)
L += pad * side * openf; R += padR * side * openf
add(bass * side, 0, 1.0)
add(lead, 0, 1.0, -.25); add(lead, BEAT * .75, .35, .4)  # eco simple

# percusión
K = kick(); C = clap()
for n_, bt in enumerate(beats):
    add(K, bt, .95)
    blk = 0 if bt < 3.8 else (1 if bt < 7.6 else 2)
    if blk >= 1 and n_ % 2 == 1: add(C, bt, .55)
    add(hat(blk == 2 and n_ % 2 == 0), bt + BEAT / 2, .5 if blk else .35, .3)
    if blk == 2:
        add(hat(), bt + BEAT / 4, .22, -.3); add(hat(), bt + 3 * BEAT / 4, .22, -.3)
for at in (0.0, 3.8, 7.6): add(crash(), at, 1.0, .1)

# subida antes del logo: ruido que sube + redoble que acelera
rs, re_ = 9.0, IMPACT
d = re_ - rs; t = t_(d)
noise = rng.standard_normal(len(t))
riser = np.zeros(len(t))
for c in range(8):
    a, b_ = int(c * len(t) / 8), int((c + 1) * len(t) / 8)
    fc = 800 + 7000 * (c / 8) ** 1.5
    riser[a:b_] = bp(noise, fc * .7, min(fc * 1.4, 20000))[a:b_]
add(riser * (t / d) ** 2 * .45, rs, 1.0)
tt = rs
while tt < re_ - .02:
    frac = (tt - rs) / d
    add(C * .6, tt, .25 + .35 * frac)
    tt += BEAT / 2 if frac < .4 else (BEAT / 4 if frac < .75 else BEAT / 8)

# golpe del logo: sub + ruido con cola + acorde sostenido
t = t_(3.4)
sub = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t * 6)) / SR) * np.exp(-t * 1.2)
add(np.tanh(sub * 1.8), IMPACT, .9)
add(crash() * 1.4, IMPACT, 1.0)
padF = np.zeros(len(t))
for m in [57, 64, 69, 72]:
    for det in (-.004, 0, .004):
        padF += saw(nf(m), len(t) / SR, det) * .045
padF = lp(padF, 1800) * np.minimum(1, t / .08) * np.exp(-t * .55)
add(padF, IMPACT, 1.0, -.2); add(padF, IMPACT + .013, .9, .2)
# zumbido de neón muy bajo durante el encendido
hum = (np.sin(2 * np.pi * 100 * t_(.6)) + .4 * np.sin(2 * np.pi * 200 * t_(.6))) * .04
add(hum * np.exp(-t_(.6) * 3), IMPACT, 1.0)

# reverb corta sobre todo
ir = rng.standard_normal(int(SR * 1.1)) * np.exp(-np.arange(int(SR * 1.1)) / SR * 4.5)
ir = lp(ir, 6000) * .02
L = L + fftconvolve(L, ir)[:N] * .9; R = R + fftconvolve(R, ir)[:N] * .9

# fundido final y master
fade = np.ones(N); fl = int(SR * .9); fade[-fl:] = np.linspace(1, 0, fl) ** 1.5
L *= fade; R *= fade
st = np.stack([L, R], 1)
st = np.tanh(st / np.max(np.abs(st)) * 1.4)
st = st / np.max(np.abs(st)) * .89
from scipy.io import wavfile
wavfile.write(sys.argv[1], SR, (st * 32767).astype(np.int16))
print('ok', DUR)
