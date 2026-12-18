"""Pista original tranquila (lo-fi de cafetería) para la historia de la final, 14,3 s.
Piano eléctrico con acordes de séptima, bajo suave, batería apagada y crujido de vinilo.
En el outro del logo: acorde final arpegiado y una campanita. Todo sintetizado, sin derechos de terceros.
Uso: python3 compose_chill.py salida.wav
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000; DUR = 14.3; N = int(SR * DUR)
BEAT = 0.76               # ~79 BPM
BAR = BEAT * 4
LOGO = 10.92
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(11)

def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def nf(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N or i < 0: return
    s = sig[: N - i] * g
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.414

def rhodes(m, d, vel=1.0):
    t = t_(d); f = nf(m)
    idx = 1.6 * np.exp(-t * 6) * vel
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    x += .25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3)
    env = np.minimum(1, t / .006) * (0.35 + 0.65 * np.exp(-t * 1.4)) * np.minimum(1, (d - t) / .08)
    trem = 1 + .12 * np.sin(2 * np.pi * 4.5 * t)
    return x * env * trem * .07 * vel

def kick():
    t = t_(.35); f = 48 + 60 * np.exp(-t * 25)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * .45
def snare():
    t = t_(.22)
    n = bp(rng.standard_normal(len(t)), 1200, 4500) * np.exp(-t * 22)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .4
    return lp(n * .5 + body, 4000)
def hat():
    d = .06
    return lp(hp(rng.standard_normal(int(SR * d)), 6000, 3), 10000) * np.exp(-t_(d) * 60) * .18

# Fmaj7 - Em7 - Dm7 - Cmaj7 (voces medias)
PROG = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
ROOT = [41, 40, 38, 36]

# Acordes y bajo hasta el logo
b = 0
while b * BAR < LOGO - .05:
    s = b * BAR; ch = PROG[b % 4]
    d = min(BAR + .4, LOGO - s + .6)
    for k, m in enumerate(ch):                       # rasgueo suave, nota por nota
        add(rhodes(m, d, .9 - k * .05), s + k * .018, 1.0, -.35 + k * .23)
    # segunda pulsación más suave a mitad de compás
    if s + 2.5 * BEAT < LOGO - .1:
        for k, m in enumerate(ch[1:]):
            add(rhodes(m + 12, BEAT * 1.4, .45), s + 2.5 * BEAT + k * .02, .7, .3 - k * .2)
    # bajo
    t = t_(min(BAR, LOGO - s))
    bass = np.sin(2 * np.pi * nf(ROOT[b % 4]) * t) * np.minimum(1, t / .02) * np.exp(-t * .5) * .12
    add(bass, s)
    # colchón suave para que no haya huecos entre acordes
    tp = t_(d)
    pad = sum(np.sin(2 * np.pi * nf(m + 12) * tp + .3 * np.sin(2 * np.pi * .7 * tp)) for m in ch)
    pad *= np.minimum(1, tp / .5) * np.minimum(1, (d - tp) / .4) * .018
    add(lp(pad, 2500), s, 1.0)
    b += 1

# Batería con swing, entra suave
SW = .06
nb = int(LOGO / BEAT)
for i in range(nb):
    bt = i * BEAT
    g = min(1, .35 + bt / 3)
    if i % 4 in (0,) or (i % 4 == 2 and i % 8 == 6): add(kick(), bt, .8 * g)
    if i % 4 in (1, 3): add(snare(), bt, .45 * g, .05)
    add(hat(), bt, .5 * g, .25); add(hat(), bt + BEAT / 2 + SW, .35 * g, .25)
# pequeño respiro antes del logo: platillo invertido suave
t = t_(1.0)
swell = hp(rng.standard_normal(len(t)), 5000) * (t / 1.0) ** 3 * .12
add(lp(swell, 9000), LOGO - 1.0, 1.0)

# Outro: acorde final arpegiado + campanita
FIN = [48, 55, 59, 62, 64, 71]   # Cmaj9
for k, m in enumerate(FIN):
    add(rhodes(m, DUR - LOGO, .8), LOGO + k * .09, 1.0, -.4 + k * .16)
add(np.sin(2 * np.pi * nf(36) * t_(3.2)) * np.exp(-t_(3.2) * .9) * .3, LOGO)
for k, m in enumerate([88, 95]):
    t = t_(2.0)
    bell = (np.sin(2 * np.pi * nf(m) * t) + .3 * np.sin(2 * np.pi * nf(m) * 2.76 * t)) * np.exp(-t * 2.5) * .05
    add(bell, LOGO + .35 + k * .22, 1.0, .3)

# Crujido de vinilo y siseo
cr = np.zeros(N)
idx = rng.integers(0, N, int(DUR * 22))
cr[idx] = rng.standard_normal(len(idx)) * .25
cr = bp(cr, 800, 6000) + lp(rng.standard_normal(N), 3000) * .006
L += cr; R += np.roll(cr, 37)

# Toque lo-fi general: corte de agudos y reverb de sala
L = hp(lp(L, 7500), 45); R = hp(lp(R, 7500), 45)
ir = lp(rng.standard_normal(int(SR * 1.6)), 5000) * np.exp(-np.arange(int(SR * 1.6)) / SR * 3) * .018
L = L + fftconvolve(L, ir)[:N]; R = R + fftconvolve(R, ir)[:N]

fade = np.ones(N); fi = int(SR * .25); fade[:fi] = np.linspace(0, 1, fi)
fo = int(SR * 1.4); fade[-fo:] = np.linspace(1, 0, fo) ** 1.6
st = np.stack([L * fade, R * fade], 1)
st = np.tanh(st / np.max(np.abs(st)) * 1.1); st = st / np.max(np.abs(st)) * .89
wavfile.write(sys.argv[1], SR, (st * 32767).astype(np.int16))
print('ok')
