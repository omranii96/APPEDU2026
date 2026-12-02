"""Bande-son synthétisée (musique + bruitages), calée sur la timeline de index.html.
Sortie : audio/soundtrack.wav (44.1 kHz, stéréo)."""
import numpy as np, wave, os

SR = 44100
DUR = 52.0
N = int(SR * DUR)
rng = np.random.default_rng(42)
BEAT = 0.6  # 100 BPM

music = np.zeros((N, 2))
sfx = np.zeros((N, 2))


def tt(d):
    return np.arange(int(d * SR)) / SR


def add(buf, start, sig, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N:
        return
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l * 1.414, sig * r * 1.414], 1)
    if i < 0:
        sig = sig[-i:]
        i = 0
    n = min(len(sig), N - i)
    buf[i:i + n] += sig[:n] * gain


def fft_filter(x, lo=None, hi=None):
    n = len(x)
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)
    m = np.ones_like(f)
    if hi:
        m *= 1 / np.sqrt(1 + (f / hi) ** 4)
    if lo:
        m *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 4)
    if x.ndim == 2:
        m = m[:, None]
    return np.fft.irfft(X * m, n, axis=0)


def noise(d):
    return rng.standard_normal(int(d * SR))


def env_exp(d, decay, attack=0.002):
    t = tt(d)
    return np.minimum(1, t / attack) * np.exp(-t / decay)


def sweep_noise(d, f0, f1, steps=8):
    """bruit filtré passe-bas dont la coupure glisse de f0 à f1"""
    n = noise(d)
    t = np.linspace(0, 1, len(n))
    out = np.zeros_like(n)
    cut = np.geomspace(f0, f1, steps)
    w_total = np.zeros_like(n)
    for k, c in enumerate(cut):
        w = np.maximum(0, 1 - np.abs(t * (steps - 1) - k))
        out += fft_filter(n, hi=c) * w
        w_total += w
    return out / np.maximum(w_total, 1e-6)


def osc(freq, d, kind='sine'):
    t = tt(d)
    f = np.broadcast_to(np.asarray(freq, float), t.shape) if np.ndim(freq) else np.full(t.shape, float(freq))
    ph = 2 * np.pi * np.cumsum(f) / SR
    if kind == 'sine':
        return np.sin(ph)
    if kind == 'saw':
        return 2 * ((ph / (2 * np.pi)) % 1) - 1
    if kind == 'square':
        return np.sign(np.sin(ph))
    if kind == 'tri':
        return 2 * np.abs(2 * ((ph / (2 * np.pi)) % 1) - 1) - 1


def note(n):  # midi -> Hz
    return 440 * 2 ** ((n - 69) / 12)


# ---------------- instruments ----------------
def kick(gain=1.0):
    d = 0.45
    t = tt(d)
    f = 45 + 110 * np.exp(-t / 0.03)
    s = osc(f, d) * env_exp(d, 0.16)
    s += fft_filter(noise(d), lo=1500) * env_exp(d, 0.004) * 0.3
    return np.tanh(s * 1.6) * gain


def hat(open_=False):
    d = 0.25 if open_ else 0.06
    return fft_filter(noise(d), lo=7000) * env_exp(d, 0.08 if open_ else 0.018) * 0.35


def clap():
    d = 0.3
    n = fft_filter(noise(d), lo=900, hi=4000)
    e = np.zeros(len(n))
    for o in (0, 0.012, 0.024):
        e += np.roll(env_exp(d, 0.008), int(o * SR)) * (1 if o < 0.024 else 0)
    e += np.roll(env_exp(d, 0.09), int(0.03 * SR)) * 0.7
    return n * e * 0.5


def boom(d=2.2, gain=1.0):
    t = tt(d)
    f = 28 + 70 * np.exp(-t / 0.15)
    s = osc(f, d) * env_exp(d, 0.7, 0.003)
    s += fft_filter(noise(d), hi=2500) * env_exp(d, 0.5, 0.002) * 0.55
    s += fft_filter(noise(d), lo=3000) * env_exp(d, 0.08) * 0.2
    return np.tanh(s * 1.4) * gain


def riser(d, f0=150, f1=1600, gain=0.5):
    t = tt(d)
    k = t / d
    s = sweep_noise(d, 300, 9000) * 0.6
    s += osc(f0 * (f1 / f0) ** k, d, 'saw') * 0.12
    s += osc(f0 * 1.5 * (f1 / f0) ** k, d, 'sine') * 0.15
    return s * (k ** 2.2) * gain


def whoosh(d=0.8, gain=0.6, up=True):
    t = tt(d)
    s = sweep_noise(d, 400, 6000) if up else sweep_noise(d, 6000, 400)
    e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return s * e * gain


def thud(gain=1.0):
    d = 0.4
    t = tt(d)
    s = osc(50 + 70 * np.exp(-t / 0.04), d) * env_exp(d, 0.12)
    s += fft_filter(noise(d), hi=2500) * env_exp(d, 0.02) * 0.6
    return np.tanh(s * 1.5) * gain


def heartbeat(gain=1.0):
    d = 0.35
    t = tt(d)
    s = osc(42 + 30 * np.exp(-t / 0.05), d) * env_exp(d, 0.09, 0.01)
    return fft_filter(s, hi=300) * gain


def click(gain=0.25):
    d = 0.02
    return fft_filter(noise(d), lo=2000, hi=7000) * env_exp(d, 0.004) * gain


def tick(f=2200, gain=0.2):
    d = 0.05
    return osc(f, d) * env_exp(d, 0.012) * gain


def bell(f, d=1.6, gain=0.2):
    s = osc(f, d) + 0.4 * osc(f * 2.76, d) + 0.2 * osc(f * 5.4, d)
    return s * env_exp(d, 0.45) * gain


def glitch(d=0.35, gain=0.25):
    out = np.zeros(int(d * SR))
    seg = int(0.03 * SR)
    for i in range(0, len(out), seg):
        f = rng.uniform(80, 1800)
        s = osc(f, seg / SR, 'square')
        s = np.round(s * 3) / 3
        out[i:i + seg] = s[:len(out[i:i + seg])] * rng.uniform(0.2, 1)
    return out * gain


def pad_chord(notes, d, gain=0.12, bright=1800, attack=0.6, release=0.8):
    t = tt(d)
    s = np.zeros((len(t), 2))
    for n in notes:
        for det, pan in ((-0.08, -0.6), (0.0, 0.0), (0.08, 0.6)):
            v = osc(note(n + det), d, 'saw')
            l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
            s[:, 0] += v * l
            s[:, 1] += v * r
    s = fft_filter(s, hi=bright)
    e = np.minimum(1, t / attack) * np.minimum(1, np.maximum(0, (d - t) / release))
    return s * e[:, None] * gain


PROG = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
BASS = [45, 41, 48, 43]


def groove(t0, t1, kick_g=0.9, bass_g=0.35, hats=True, claps=True, pad_g=0.10):
    b = t0
    i = 0
    while b < t1 - 0.01:
        add(music, b, kick(kick_g))
        if hats:
            add(music, b + BEAT / 2, hat(), 0.9, pan=0.3)
            add(music, b + BEAT / 4, hat(), 0.4, pan=-0.3)
        if claps and i % 2 == 1:
            add(music, b, clap(), 0.8)
        # basse en croches, sidechain
        chord_i = int(((b - t0) // (BEAT * 4)) % 4)
        for k in range(2):
            d = BEAT / 2
            tb = tt(d)
            v = osc(note(BASS[chord_i] - 12), d) + 0.35 * osc(note(BASS[chord_i]), d, 'saw')
            e = np.minimum(1, tb / 0.06) * np.exp(-tb / 0.25)
            add(music, b + k * d, fft_filter(v * e, hi=600), bass_g)
        if i % 4 == 0:
            add(music, b, pad_chord(PROG[chord_i], min(BEAT * 4, t1 - b) + 0.4, pad_g, 2200, 0.05, 0.4))
        b += BEAT
        i += 1


# ================= TIMELINE =================
# HOOK
for b in (0.12, 0.40, 1.12, 1.40, 2.12, 2.40):
    add(sfx, b, heartbeat(1.0 if b % 1 < 0.3 else 0.7))
add(music, 0.0, pad_chord([45, 52], 3.2, 0.07, 500, 1.2, 0.4))
add(sfx, 0.22, glitch(0.5, 0.28), pan=0.2)
for g in (1.25, 1.83):
    add(sfx, g, glitch(0.12, 0.18), pan=-0.3)
prev = -1
for f in range(int(0.55 * 30), int(2.05 * 30) + 1):
    t = f / 30
    pp = min(1, max(0, (t - 0.55) / 1.5))
    st = int((1 - (1 - pp) ** 3) * 26)
    if st != prev:
        add(sfx, t, click(0.35), pan=rng.uniform(-0.3, 0.3))
        prev = st
add(sfx, 2.2, riser(0.8, 200, 2400, 0.55))

# PISTE + DÉCOLLAGE + HYPERESPACE
d = 5.5
t = tt(d)
brown = np.cumsum(noise(d))
brown = fft_filter(brown - np.convolve(brown, np.ones(4410) / 4410, 'same'), hi=400)
brown /= np.abs(brown).max()
eng = brown * 0.8 + osc(60 + 90 * (t / d) ** 1.5, d, 'saw') * 0.12 + osc(120 + 180 * (t / d) ** 1.5, d, 'saw') * 0.05
eng = fft_filter(eng, hi=900) * np.minimum(1, t / 0.4) * (0.4 + 0.6 * (t / d)) * np.minimum(1, (d - t) / 0.3)
add(sfx, 3.0, eng, 0.55)
add(sfx, 3.0, whoosh(0.6, 0.5, up=False))
add(music, 3.0, pad_chord([45, 52, 57], 3.6, 0.06, 900, 1.0, 0.5))
add(sfx, 5.9, whoosh(1.2, 0.6))
add(sfx, 6.1, thud(0.6))
add(sfx, 6.5, riser(1.95, 120, 3000, 0.9))
add(music, 6.6, pad_chord([57, 64, 69], 1.9, 0.08, 3000, 1.6, 0.1))

# MONDE (groove)
add(sfx, 8.45, boom(2.4, 1.0))
groove(8.4, 16.2)
for i, ts in enumerate([10.2, 11.4, 12.6, 13.8, 15.0, 16.2]):
    add(sfx, ts, thud(1.0), pan=[-0.4, 0.4, -0.4, 0.4, 0.0, 0.0][i])
    add(sfx, ts, bell(note(81 + [0, 3, 7, 10, 12, 15][i]), 1.2, 0.08), pan=[-0.4, 0.4, -0.4, 0.4, 0.0, 0.0][i])
add(sfx, 16.75, glitch(0.3, 0.2))
add(sfx, 16.8, whoosh(1.0, 0.4, up=False))

# ŒIL
add(music, 16.2, pad_chord([45, 48, 52, 59], 4.4, 0.09, 700, 1.0, 0.6))
d = 2.0
rev = fft_filter(noise(d), hi=1500) * (tt(d) / d) ** 3 * 0.35
add(sfx, 16.9, rev)
add(sfx, 18.7, boom(1.6, 0.45))
add(sfx, 20.12, thud(0.5))

# COUCHER DE SOLEIL / HUBLOT
add(music, 20.45, pad_chord([53, 57, 60, 64], 1.6, 0.10, 2000, 0.4, 0.4))
add(music, 21.9, pad_chord([48, 52, 55, 59], 1.8, 0.10, 2000, 0.3, 0.6))
d = 3.2
oc = fft_filter(noise(d), hi=700) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.5 * tt(d))) * np.minimum(1, tt(d) / 0.4) * np.minimum(1, (d - tt(d)) / 0.4)
add(sfx, 20.45, oc, 0.35, pan=-0.2)
add(sfx, 20.45, whoosh(0.6, 0.35, up=False))
for k, n in enumerate([76, 79, 83, 86, 88]):
    add(sfx, 20.9 + k * 0.3, bell(note(n), 1.4, 0.05), pan=-0.6 + k * 0.3)
add(sfx, 22.85, riser(0.75, 300, 2500, 0.5))

# NUAGES → DÉCHIRURE → VILLE
d = 2.5
wind = sweep_noise(d, 800, 2500) * np.minimum(1, tt(d) / 0.2) * np.minimum(1, (d - tt(d)) / 0.6)
add(sfx, 23.5, wind, 0.4, pan=0.2)
add(music, 23.5, pad_chord([55, 59, 62, 67], 2.5, 0.08, 1600, 0.2, 0.6))
d = 0.9
rip = fft_filter(noise(d), lo=700, hi=6000)
am = (rng.random(int(d * SR) // 200 + 1) > 0.4).repeat(200)[:int(d * SR)] * (0.5 + 0.5 * rng.random(int(d * SR) // 200 + 1).repeat(200)[:int(d * SR)])
add(sfx, 24.6, rip * am * np.sin(np.pi * tt(d) / d) * 0.9)
add(sfx, 24.6, thud(0.4))
# 26.0 → 26.6 : SILENCE ABSOLU
add(sfx, 26.2, osc(np.geomspace(900, 3000, int(0.4 * SR)), 0.4) * (tt(0.4) / 0.4) ** 2 * 0.06)

# INFINI
add(sfx, 26.6, boom(3.0, 1.15))
add(music, 26.6, pad_chord([45, 52, 57, 60, 64, 71], 3.9, 0.13, 3500, 0.05, 1.0))
for k in range(24):
    n = [69, 72, 76, 79, 81, 84][k % 6] + (12 if k >= 12 else 0)
    add(sfx, 26.7 + k * 0.125, bell(note(n), 0.9, 0.04), pan=np.sin(k * 0.9) * 0.7)
add(sfx, 29.7, riser(0.78, 200, 4000, 0.8))

# SERVICES (groove)
add(sfx, 30.45, boom(1.4, 0.6))
groove(30.6, 38.4, kick_g=0.85, pad_g=0.09)
for i, nt in enumerate([32.378, 33.931, 34.894, 36.365]):
    add(sfx, nt, bell(note(84 + [0, 4, 7, 12][i]), 1.0, 0.10), pan=[-0.5, 0.5, -0.5, 0.5][i])
    add(sfx, nt, thud(0.45))
add(sfx, 31.0, whoosh(0.9, 0.3))
add(sfx, 38.6, whoosh(0.95, 0.6, up=False))

# COMPTE À REBOURS
add(sfx, 39.5, sweep_noise(3.85, 500, 1200) * 0.12 * np.minimum(1, tt(3.85) / 0.3))
for ts, n in ((39.6, 0), (40.5, 2), (41.4, 5)):
    add(sfx, ts, boom(0.9, 0.75))
    add(sfx, ts, bell(note(69 + n), 0.8, 0.12))
for k in range(int((43.3 - 39.6) / 0.15)):
    add(sfx, 39.6 + k * 0.15, tick(2600 if k % 2 else 2200, 0.08 + 0.1 * k / 25))
add(sfx, 41.6, riser(1.75, 150, 5000, 1.0))
add(music, 41.4, pad_chord([55, 59, 62, 67], 1.95, 0.09, 3000, 1.5, 0.05))

# LOGO
add(sfx, 43.35, boom(3.2, 1.25))
add(music, 43.35, pad_chord([45, 52, 57, 60, 64], 2.8, 0.14, 4000, 0.02, 1.2))
for i in range(6):
    add(sfx, 43.45 + i * 0.08, thud(0.45), pan=-0.5 + i * 0.2)
add(sfx, 43.95, whoosh(0.8, 0.5), pan=0.3)
for k, n in enumerate([88, 91, 95, 100]):
    add(sfx, 45.0 + k * 0.12, bell(note(n), 1.2, 0.06), pan=-0.4 + k * 0.27)

# FINALE
groove(46.2, 51.0, kick_g=0.55, bass_g=0.25, claps=False, pad_g=0.08)
add(sfx, 46.4, whoosh(0.6, 0.35))
prev = -1
for f in range(int(47.0 * 30), int(48.5 * 30)):
    t = f / 30
    scr = (t - 47.0) / 1.5
    c = int(22 * (1 - (1 - scr) ** 3))
    if c != prev:
        add(sfx, t, tick(1800, 0.14), pan=rng.uniform(-0.3, 0.3))
        prev = c
add(sfx, 48.5, thud(0.9))
add(sfx, 48.5, bell(note(76), 1.0, 0.08))
add(sfx, 48.7, whoosh(0.45, 0.3))
add(music, 51.0, pad_chord([45, 52, 57], 1.0, 0.07, 800, 0.1, 0.8))
for b in (51.55, 51.83):
    add(sfx, b, heartbeat(0.8))

# ================= MIXAGE =================
music = fft_filter(music, lo=30)
mix = music * 0.9 + sfx * 0.8
# réverbe légère
ir_d = 1.8
ir = noise(ir_d) * np.exp(-tt(ir_d) / 0.45)
ir = fft_filter(ir, hi=5000)
ir /= np.sqrt((ir ** 2).sum())
L = 1 << int(np.ceil(np.log2(N + len(ir))))
wet = np.zeros_like(mix)
for ch in range(2):
    irc = np.roll(ir, 37 * ch)
    wet[:, ch] = np.fft.irfft(np.fft.rfft(mix[:, ch], L) * np.fft.rfft(irc, L), L)[:N]
mix = mix + wet * 0.22
# silence absolu 26.0 → 26.6 (avec fondus courts)
t = np.arange(N) / SR
gate = 1 - np.clip((t - 25.75) / 0.25, 0, 1) * (t < 26.2) - (t >= 26.2) * np.clip((26.65 - t) / 0.45, 0, 1)
gate = np.where((t > 26.0) & (t < 26.2), 0, gate)
mix[:, 0] *= np.clip(gate, 0, 1)
mix[:, 1] *= np.clip(gate, 0, 1)
# la petite étoile reste audible pendant le silence
star_i = int(26.2 * SR)
# fondu de fin
mix *= np.clip((DUR - 0.05 - t) / 0.6, 0, 1)[:, None]
mix = np.tanh(mix * 1.1)
mix /= np.abs(mix).max() / 0.95

os.makedirs('audio', exist_ok=True)
pcm = (mix * 32767).astype('<i2')
with wave.open('audio/soundtrack.wav', 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print('ok', mix.shape, 'rms', float(np.sqrt((mix ** 2).mean())))
