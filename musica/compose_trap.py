"""Pista original estilo promo deportiva actual (trap épico / híbrido) para la historia de la final, 14,3 s.
808 con saturación, hi-hats con redobles, clap en medio tiempo, acordes oscuros con bombeo, punteo propio,
subida con silencio antes del logo y un "braam" cinematográfico con el logo. Todo sintetizado.
Uso: python3 compose_trap.py salida.wav
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000; DUR = 14.3; N = int(SR * DUR)
BEAT = 3.8 / 8; BAR = BEAT * 4; S16 = BEAT / 4
LOGO = 10.92; GAP = LOGO - .2      # silencio corto antes del golpe del logo
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(21)

def t_(d): return np.arange(max(1, int(SR * d))) / SR
def lp(x, f, o=2): return sosfilt(butter(o, min(f, 20000), 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def nf(m): return 440 * 2 ** ((m - 69) / 12)
def put(buf, sig, at, g=1.0):
    i = int(at * SR)
    if i >= N or i < 0: return
    s = sig[: N - i] * g; buf[i:i + len(s)] += s
def add(sig, at, g=1.0, pan=0.0):
    put(L, sig, at, g * np.sqrt((1 - pan) / 2) * 1.414); put(R, sig, at, g * np.sqrt((1 + pan) / 2) * 1.414)
def saw(f, t, det=0.0): return 2 * ((t * f * (1 + det)) % 1.0) - 1

# ---------- sonidos
def kick():
    t = t_(.25); f = 52 + 140 * np.exp(-t * 45)
    k = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 16)
    k[:200] += hp(rng.standard_normal(200), 3000) * np.linspace(.6, 0, 200)
    return np.tanh(k * 2.2) * .6
def b808(m, d, m_from=None):
    t = t_(d); f1 = nf(m)
    f0 = nf(m_from) if m_from is not None else f1 * 2
    glide = .03 if m_from is None else .09
    f = f1 + (f0 - f1) * np.exp(-t / glide)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.minimum(1, t / .003) * np.exp(-t * 1.6) * np.minimum(1, (d - t) / .03)
    x = np.tanh(x * env * 3.0)                    # saturación: armónicos que se oyen en el celular
    return x * .26
def clap():
    out = np.zeros(int(SR * .45)); t = t_(.4)
    for j, o in enumerate([0, .009, .018, .027]):
        n = bp(rng.standard_normal(len(t)), 1100, 5200) * np.exp(-t * (70 if j < 3 else 14))
        i = int(o * SR); out[i:i + len(n)] += n[: len(out) - i]
    body = np.sin(2 * np.pi * 185 * t_(.45)) * np.exp(-t_(.45) * 28) * .5
    return np.tanh((out + body) * 1.4) * .55
def hat(d=.035, g=1.0):
    return hp(rng.standard_normal(int(SR * d)), 8500, 4) * np.exp(-t_(d) * (1 / d) * 3.5) * .32 * g
def ohat(): return hat(.22, .8)
def stab(ms, d, cut=3000):
    t = t_(d); x = np.zeros(len(t))
    for m in ms:
        for k, det in enumerate(np.linspace(-.012, .012, 7)):
            x += saw(nf(m), t, det) * (1 - abs(k - 3) * .08)
    env = np.minimum(1, t / .004) * np.exp(-t * 5)
    return lp(x * env / (7 * len(ms)), cut, 2) * .55
def pluck(m, d):
    t = t_(d); x = saw(nf(m), t, -.004) + saw(nf(m), t, .004)
    out = np.zeros_like(x); blk = 480
    for i in range(0, len(x), blk):
        cut = 900 + 6000 * np.exp(-t[i] * 18)
        out[i:i + blk] = lp(x[max(0, i - 1500):i + blk], cut)[-len(x[i:i + blk]):]
    return out * np.exp(-t * 6) * np.minimum(1, t / .002) * .32
def braam(m, d):
    t = t_(d); x = np.zeros(len(t))
    for mm in (m, m + 12, m + 19):
        for det in (-.008, 0, .008): x += saw(nf(mm), t, det)
    x = np.tanh(x / 3 * 2.5)
    out = np.zeros_like(x); blk = 960
    for i in range(0, len(x), blk):
        cut = 180 + 2600 * min(1, t[i] / .18) * np.exp(-max(0, t[i] - .18) * 1.3)
        out[i:i + blk] = lp(x[max(0, i - 3000):i + blk], cut, 3)[-len(x[i:i + blk]):]
    return out * np.minimum(1, t / .01) * np.exp(-t * .9) * .55
def boom(g=1.0):
    t = t_(2.2); f = 30 + 70 * np.exp(-t * 10)
    return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.5) * 2.5) * .4 * g
def crash(d=2.4, g=.18):
    t = t_(d); return hp(rng.standard_normal(len(t)), 5000) * np.exp(-t * 2.0) * g
def rev_cym(d):
    t = t_(d); return hp(rng.standard_normal(len(t)), 4500) * (t / d) ** 3 * .28

# ---------- armonía: Fm - Db - Eb - C
CH = [[53, 56, 60], [49, 53, 56], [51, 55, 58], [48, 52, 55]]
ROOT = [29, 25, 27, 24]                         # 808 en octava 1
nbars = int(np.ceil(GAP / BAR))

drums = []      # para el bombeo
# --- batería (medio tiempo): bombo en 1 y variaciones, clap en el 3 de cada compás
KP = [0, 3, 6, 10]                              # posiciones en semicorcheas
for b in range(nbars):
    s = b * BAR; blk = 0 if s < 3.8 - 1e-6 else (1 if s < 7.6 - 1e-6 else 2)
    kp = KP if blk else [0, 10]
    for p in kp:
        ts = s + p * S16
        if ts < GAP: add(kick(), ts, 1.0); drums.append(ts)
    if s + 8 * S16 < GAP: add(clap(), s + 8 * S16, 1.0 if blk else .7, .03)
    # hats: corcheas, semicorcheas y redobles (tresillos/fusas) al final del compás
    for p in range(16):
        ts = s + p * S16
        if ts >= GAP: break
        if blk == 0 and p % 2: continue
        vel = 1.0 if p % 4 == 0 else (.6 if p % 2 == 0 else .45)
        if p in (12, 13) and blk >= 1:
            sub = 3 if blk == 1 else 4
            for r in range(sub): add(hat(.025, .55 + .15 * r), ts + r * S16 / sub, 1.0, .25)
        else:
            add(hat(g=vel), ts, 1.0, .25)
    if blk >= 1 and s + 14 * S16 < GAP: add(ohat(), s + 14 * S16, 1.0, -.2)

# --- 808 siguiendo los acordes con deslizamientos
prev = None
for b in range(nbars):
    s = b * BAR; r = ROOT[b % 4]
    if s >= GAP: break
    hits = [(0, 6), (6, 4), (10, 6)] if s >= 3.8 - 1e-6 else [(0, 16)]
    for p, ln in hits:
        ts = s + p * S16; d = min(ln * S16, GAP - ts)
        if d <= .02: continue
        note = r + (12 if (p == 10 and b % 2) else 0)
        add(b808(note, d, prev if p == 0 and prev is not None and prev != note else None), ts, 1.0)
        prev = note

# --- acordes oscuros con bombeo (filtro cerrado en la intro)
stabs = np.zeros(N)
for b in range(nbars):
    s = b * BAR; ch = CH[b % 4]
    for p in (0, 3, 6, 10, 12):
        ts = s + p * S16
        if ts >= GAP: break
        cut = 700 + 2600 * min(1, ts / 3.8)
        put(stabs, stab([m + 12 for m in ch], S16 * 2.2, cut), ts, .9 if p == 0 else .6)
side = np.ones(N)
for ts in drums:
    i = int(ts * SR); d = int(BEAT * SR)
    seg = 1 - .7 * np.exp(-np.arange(d) / SR * 14)
    side[i:i + d] = np.minimum(side[i:i + d], seg[: max(0, min(d, N - i))])
stabs *= side
L += stabs * 1.8; R += np.roll(stabs, 90) * 1.8

# --- punteo propio desde el segundo bloque, con eco ping-pong
MOT = [(0, 77), (2, 80), (4, 84), (6, 82), (8, 80), (10, 79), (12, 80), (14, 77)]
for b in range(2, nbars):
    s = b * BAR; up = 12 if s >= 7.6 - 1e-6 else 0
    for p, m in MOT:
        ts = s + p * S16
        if ts >= GAP - .05: break
        tr = (m + up - 77) if False else 0
        nm = m + up - (0 if b % 4 != 1 else 1)        # leve variación sobre Db
        add(pluck(nm - 12, S16 * 1.8), ts, 1.0, -.15)
        add(pluck(nm - 12, S16 * 1.8), ts + 3 * S16, .35, .6)

# --- golpes en los cortes
for at in (0.0, 3.8, 7.6):
    add(crash(), at, 1.0, .15); add(boom(.55), at)
add(braam(29, 1.6), 0.0, .7)

# --- subida: redoble de clap acelerando + ruido + platillo invertido, y silencio
rs = 9.0; tt = rs
while tt < GAP - .01:
    fr = (tt - rs) / (GAP - rs)
    add(clap() * (.25 + .5 * fr), tt, 1.0, rng.uniform(-.2, .2))
    tt += S16 * 2 if fr < .35 else (S16 if fr < .7 else S16 / 2)
d = GAP - rs; t = t_(d); nz = rng.standard_normal(len(t)); ris = np.zeros(len(t))
for c in range(10):
    a, b_ = int(c * len(t) / 10), int((c + 1) * len(t) / 10)
    fc = 600 + 9000 * (c / 10) ** 1.6
    ris[a:b_] = bp(nz, fc * .7, min(fc * 1.5, 19000))[a:b_]
add(ris * (t / d) ** 2 * .35, rs)
add(rev_cym(1.2), GAP - 1.2 + .05)
for b_ in (L, R): b_[int(GAP * SR):int(LOGO * SR)] *= np.linspace(1, 0, int(LOGO * SR) - int(GAP * SR)) ** 4

# --- golpe del logo: braam + boom + crash + 808 largo que cae
add(braam(29, 3.4), LOGO, 1.0); add(boom(1.0), LOGO); add(crash(3.0, .22), LOGO, 1.0, .1)
add(clap(), LOGO, .9)
t = t_(2.6); f = nf(29) * (1 - .25 * np.minimum(1, t / 2.6))
add(np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.2) * 2.5) * .18, LOGO + .05)

# ---------- reverb corta, limpieza y master
ir = lp(rng.standard_normal(int(SR * 1.2)), 7000) * np.exp(-np.arange(int(SR * 1.2)) / SR * 4) * .012
L = L + fftconvolve(L, ir)[:N]; R = R + fftconvolve(R, ir)[:N]
L = hp(L, 28); R = hp(R, 28)
fade = np.ones(N); fo = int(SR * 1.5); fade[-fo:] = np.linspace(1, 0, fo) ** 1.4
st = np.stack([L * fade, R * fade], 1)
st = np.tanh(st / np.max(np.abs(st)) * 1.6); st = st / np.max(np.abs(st)) * .89
wavfile.write(sys.argv[1], SR, (st * 32767).astype(np.int16))
print('ok')
