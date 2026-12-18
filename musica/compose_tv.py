"""Pista original estilo transmisión deportiva de TV para la historia de la final, 14,3 s.
Bronces épicos, cuerdas en semicorcheas, tambores graves y golpes en cada corte. Melodía propia
(no copia ningún tema existente). Todo sintetizado, sin derechos de terceros.
Uso: python3 compose_tv.py salida.wav
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000; DUR = 14.3; N = int(SR * DUR)
BEAT = 3.8 / 8            # ~126 BPM, cada bloque de texto = 2 compases
LOGO = 10.92
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(5)

def t_(d): return np.arange(max(1, int(SR * d))) / SR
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
def saw(f, t, det=0.0): return 2 * ((t * f * (1 + det)) % 1.0) - 1

def brass(m, d, vel=1.0, swell=False):
    """Bronce: sierras desafinadas con filtro que se abre al atacar ("bwah")."""
    t = t_(d); f = nf(m)
    vib = 1 + .004 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / .3)
    x = sum(saw(f * vib, t, dt) for dt in (-.005, 0, .005)) / 3
    att = .25 if swell else .035
    env = np.minimum(1, t / att) * np.minimum(1, (d - t) / .06)
    # filtro dinámico por bloques
    out = np.zeros_like(x); blk = 480
    for i in range(0, len(x), blk):
        tt = t[i]; cut = 600 + 3800 * vel * (np.minimum(1, tt / att) * np.exp(-max(0, tt - att) * 2.5) * .7 + .3)
        out[i:i + blk] = lp(x[max(0, i - 2000):i + blk], min(cut, 9000))[-len(x[i:i + blk]):]
    return np.tanh(out * env * 1.5) * .30 * vel
def chord(ms, at, d, vel=1.0, swell=False):
    for k, m in enumerate(ms): add(brass(m, d, vel, swell), at + k * .004, 1.0, -.5 + k / max(1, len(ms) - 1))
def string16(m, at, d):
    t = t_(d); x = sum(saw(nf(m), t, dt) for dt in (-.003, .003)) / 2
    env = np.minimum(1, t / .005) * np.exp(-t * 14)
    return lp(x * env, 3500) * .22
def boom(g=1.0, f0=42):
    t = t_(1.6); f = f0 + 80 * np.exp(-t * 18)
    b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    n = lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 14) * .5
    return np.tanh((b + n) * 1.6) * g * .4
def tom(pitch=95, g=.6):
    t = t_(.5); f = pitch * (1 + .6 * np.exp(-t * 20))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    x += lp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 35) * .3
    return x * g * .6
def snare(g=.5):
    t = t_(.25)
    return (bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 18) + np.sin(2 * np.pi * 200 * t) * np.exp(-t * 30) * .5) * g
def cymbal(d=2.0, g=.22, swell=False):
    t = t_(d); n = hp(rng.standard_normal(len(t)), 4500, 2)
    env = (t / d) ** 2.5 if swell else np.exp(-t * 2.2)
    return n * env * g

# Armonía heroica en Re: D - Bb - C - D / D - F - G - A
CH = {'D': [50, 57, 62, 66], 'Bb': [46, 58, 62, 65], 'C': [48, 55, 60, 64], 'F': [53, 57, 60, 65],
      'G': [55, 59, 62, 67], 'A': [57, 61, 64, 69], 'Dm': [50, 57, 62, 65]}
BARS = ['D', 'Bb', 'C', 'D', 'F', 'G', 'A', 'A']       # 2 compases por bloque
BAR = BEAT * 4

# Cuerdas en semicorcheas sobre la fundamental (motor rítmico)
nb = int(LOGO / BAR) + 1
for b in range(nb):
    ch = CH[BARS[b % len(BARS)]]
    pat = [0, 0, 12, 0, 7, 0, 12, 7]
    for k in range(16):
        ts = b * BAR + k * BEAT / 4
        if ts >= LOGO - .02: break
        acc = 1.0 if k % 4 == 0 else .7
        add(string16(ch[0] + 12 + pat[k % 8], ts, BEAT / 4) * acc, ts, 1.0, .35 if k % 2 else -.35)

# Golpes de bronce sincopados + bajo de bronce
for b in range(nb):
    s = b * BAR; ch = CH[BARS[b % len(BARS)]]
    if s >= LOGO - .1: break
    for off, ln, v in [(0, 1.2, 1.0), (1.5, .5, .8), (2.5, 1.3, .9)]:
        ts = s + off * BEAT
        if ts < LOGO - .1: chord([m + 12 for m in ch[1:]], ts, min(ln * BEAT, LOGO - ts), v)
    add(brass(ch[0] - 12, min(BAR, LOGO - s), .9), s, 1.1)

# Fanfarria propia en el segundo bloque (trompetas, octava alta)
MEL = [(0, 1.5, 74), (1.5, .5, 74), (2, 1, 81), (3, 1, 79), (4, 1.5, 77), (5.5, .5, 79), (6, 2, 81)]
for off, ln, m in MEL:
    ts = 3.8 + off * BEAT
    add(brass(m, ln * BEAT * .95, 1.0), ts, 1.25, .1); add(brass(m - 12, ln * BEAT * .95, .8), ts, .6, -.1)
# Respuesta en el tercer bloque, una tercera arriba
MEL2 = [(0, 1, 81), (1, .5, 79), (1.5, .5, 81), (2, 2, 84), (4, 1, 83), (5, 1, 81), (6, 2, 85)]
for off, ln, m in MEL2:
    ts = 7.6 + off * BEAT
    if ts < LOGO - .1: add(brass(m, min(ln * BEAT * .95, LOGO - ts), 1.0), ts, 1.15, .15)

# Percusión: bombo grande en 1 y 3, toms, redoblante en 2 y 4
for i in range(int(LOGO / BEAT)):
    bt = i * BEAT; blk = 0 if bt < 3.8 else (1 if bt < 7.6 else 2)
    if i % 2 == 0: add(boom(.55), bt)
    if i % 2 == 1 and blk >= 1: add(snare(.45 if blk == 1 else .55), bt, 1.0, .05)
    add(tom(110, .35), bt + BEAT * .75, 1.0, -.3)
    if blk == 2: add(tom(85, .3), bt + BEAT * .5, 1.0, .3)
for at in (0.0, 3.8, 7.6):
    add(boom(1.0, 36), at); add(cymbal(2.0, .25), at, 1.0, .1)
    chord([m + 12 for m in CH[BARS[int(at / BAR) % len(BARS)]]], at, .5, 1.0)

# Subida al logo: redoble de timbal/toms + platillo invertido + bronces en crescendo
tt = 9.0
while tt < LOGO - .03:
    frac = (tt - 9.0) / (LOGO - 9.0)
    add(tom(70 + 40 * frac, .2 + .35 * frac), tt, 1.0, rng.uniform(-.3, .3))
    tt += BEAT / 4 if frac < .6 else BEAT / 8
add(cymbal(LOGO - 9.0, .3, swell=True), 9.0)
chord([62, 66, 69, 74], 9.5, LOGO - 9.5, .9, swell=True)

# Golpe final con el logo: acorde enorme de Re mayor, gran bombo, platillo, cola larga
add(boom(1.2, 32), LOGO); add(cymbal(3.2, .3), LOGO)
chord([38, 50, 57, 62, 66, 69, 74, 78], LOGO, DUR - LOGO, 1.0)
add(snare(.6), LOGO); add(tom(80, .6), LOGO)

# Sala grande
ir = lp(rng.standard_normal(int(SR * 2.0)), 6000) * np.exp(-np.arange(int(SR * 2.0)) / SR * 2.6) * .016
L = L + fftconvolve(L, ir)[:N]; R = R + fftconvolve(R, ir)[:N]
L = hp(L, 35); R = hp(R, 35)
fade = np.ones(N); fo = int(SR * 1.6); fade[-fo:] = np.linspace(1, 0, fo) ** 1.4
st = np.stack([L * fade, R * fade], 1)
st = np.tanh(st / np.max(np.abs(st)) * 1.5); st = st / np.max(np.abs(st)) * .89
wavfile.write(sys.argv[1], SR, (st * 32767).astype(np.int16))
print('ok')
