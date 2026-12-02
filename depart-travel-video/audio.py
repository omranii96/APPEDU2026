"""Bande-son synthétisée (musique + bruitages), calée sur la timeline de index.html (reel GPS, prise en charge à l hôtel).
Sortie : audio/soundtrack.wav (44.1 kHz, stéréo)."""
import numpy as np, wave, os

SR = 44100
DUR = 50.0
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


# ================= TIMELINE (reel GPS) =================
PROG = [[48, 52, 55, 60], [55, 59, 62], [57, 60, 64], [53, 57, 60, 65]]  # C G Am F, plus lumineux
BASS = [48, 43, 45, 41]


def P(t, a, b):
    return min(1.0, max(0.0, (t - a) / (b - a)))


def ioc(x):
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def time_at(q, a, b):
    """instant où inOutCubic(P(t,a,b)) atteint q"""
    lo, hi = a, b
    for _ in range(40):
        m = (lo + hi) / 2
        if ioc(P(m, a, b)) < q:
            lo = m
        else:
            hi = m
    return lo


def buzz(d, gain=0.5):
    tb = tt(d)
    v = np.sign(np.sin(2 * np.pi * 170 * tb)) * 0.5 + np.sin(2 * np.pi * 85 * tb)
    return fft_filter(v, hi=900) * np.minimum(1, tb / 0.01) * np.minimum(1, (d - tb) / 0.02) * gain


def beep(f, d=0.09, gain=0.25):
    tb = tt(d)
    return (np.sin(2 * np.pi * f * tb) + 0.2 * np.sin(4 * np.pi * f * tb)) * np.minimum(1, tb / 0.004) * np.minimum(1, (d - tb) / 0.015) * gain


def engine(d, f0, f1, gain=0.4):
    tb = tt(d)
    f = np.linspace(f0, f1, len(tb))
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = np.sign(np.sin(ph)) * 0.4 + np.sin(ph * 0.5) + 0.3 * noise(d)
    return fft_filter(v, hi=700) * gain * np.minimum(1, tb / 0.15) * np.minimum(1, (d - tb) / 0.3)


def step(gain=0.25):
    d = 0.08
    return fft_filter(noise(d), 200, 2500) * env_exp(d, 0.02) * gain


def chime(notes, gain=0.12, gap=0.09):
    out = np.zeros(int((len(notes) * gap + 1.6) * SR))
    for k, n in enumerate(notes):
        b = bell(note(n), 1.4, gain)
        i = int(k * gap * SR)
        out[i:i + len(b)] += b[:len(out) - i]
    return out


# --- 0 → 3.2 : réveil, vibration, notification
add(music, 0.0, pad_chord([48, 55, 64], 3.4, 0.07, 1200, 1.0, 0.5))
for b in (0.45, 0.95):
    add(sfx, b, buzz(0.32, 0.55))
add(sfx, 0.5, chime([84, 88], 0.16, 0.12))
for b in (0.0, 0.6, 1.2, 1.8):
    add(sfx, b + 0.3, tick(3200, 0.05), pan=0.4)
add(sfx, 2.28, click(0.4))
add(sfx, 2.45, whoosh(0.5, 0.35))
add(sfx, 2.55, riser(0.65, 200, 3000, 0.6))
add(sfx, 3.2, boom(1.8, 0.9))

# --- 3.2 → 12.5 : suivi GPS
groove(3.2, 11.6, kick_g=0.85, pad_g=0.09)
prev = 5
for f in range(int(3.4 * 30), int(11.6 * 30)):
    t = f / 30
    eta = max(1, int(np.ceil(5 * (1 - ioc(P(t, 3.4, 11.6))))))
    if eta != prev:
        add(sfx, t, beep(1320, 0.07, 0.18), pan=0.3)
        add(sfx, t + 0.08, beep(1760, 0.08, 0.15), pan=0.3)
        prev = eta
add(sfx, 3.35, whoosh(0.5, 0.35, up=False))
add(sfx, 11.6, chime([79, 84, 88, 91], 0.14, 0.07))
add(sfx, 11.6, thud(0.7))
add(music, 11.6, pad_chord([53, 57, 60, 65], 1.2, 0.08, 2500, 0.05, 0.4))
add(sfx, 11.95, riser(0.55, 300, 4000, 0.7))
add(sfx, 12.5, whoosh(0.7, 0.5))

# --- 12.5 → 18 : prise en charge à l'hôtel
add(sfx, 12.5, engine(1.6, 60, 38, 0.45), pan=-0.3)
add(sfx, 13.85, fft_filter(sweep_noise(0.25, 2500, 1800), 1500, 4000) * 0.1)
add(sfx, 14.0, thud(0.8))
add(sfx, 14.0, engine(2.4, 32, 32, 0.18))
add(sfx, 14.3, click(0.5), pan=0.2)
for k in range(6):
    add(sfx, 14.35 + k * 0.22, step(0.22), pan=0.25 - k * 0.05)
add(sfx, 15.5, click(0.35))
add(sfx, 16.15, thud(0.75))
add(sfx, 16.4, engine(1.6, 40, 95, 0.5), pan=0.3)
add(sfx, 16.6, whoosh(1.0, 0.4))
groove(12.6, 17.4, kick_g=0.7, bass_g=0.3, claps=False, pad_g=0.08)
add(sfx, 17.5, whoosh(0.6, 0.5, up=False))

# --- 18 → 31 : itinéraire
add(sfx, 18.05, boom(1.6, 0.7))
groove(18.0, 27.4, kick_g=0.85, pad_g=0.1)
def stops_times(coords, names, a, b):
    import math
    pts = [(lo * 124.3, -la * 150) for la, lo in coords]
    L = [0]
    for i in range(1, len(pts)):
        L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    return [time_at(L[i] / L[-1], a, b) for i in range(1, len(pts)) if names[i]]
N_C = [(36.40, 10.61), (35.83, 10.60), (35.30, 10.71), (34.74, 10.70), (33.88, 10.10), (33.54, 9.97), (33.46, 9.02)]
N_N = [1, 0, 1, 0, 0, 1, 1]
S_C = [(33.82, 10.86), (33.66, 10.98), (33.50, 11.00), (33.35, 10.50), (32.93, 10.45), (32.99, 9.64)]
S_N = [1, 0, 0, 0, 1, 1]
add(sfx, 19.1, beep(988, 0.1, 0.2))
add(sfx, 19.4, whoosh(0.8, 0.25))
for k, ts in enumerate(stops_times(N_C, N_N, 19.4, 23.6)):
    add(sfx, ts, bell(note([76, 79, 83, 86][k]), 1.2, 0.12), pan=0.3)
    add(sfx, ts, click(0.3))
add(sfx, 23.6, bell(note(88), 1.5, 0.1))
add(sfx, 23.6, beep(988, 0.1, 0.2), pan=-0.3)
for k, ts in enumerate(stops_times(S_C, S_N, 23.9, 27.3)):
    add(sfx, ts, bell(note([74, 77, 81][k]), 1.2, 0.12), pan=-0.3)
    add(sfx, ts, click(0.3))
# nuit au Sahara
add(sfx, 27.55, whoosh(0.9, 0.35, up=False))
add(sfx, 27.6, boom(2.6, 0.8))
add(music, 27.6, pad_chord([45, 52, 57, 60, 64, 71], 3.3, 0.12, 2200, 0.3, 0.8))
for k in range(14):
    add(sfx, 27.8 + k * 0.2, bell(note([88, 91, 93, 95, 100][k % 5]), 1.0, 0.035), pan=float(np.sin(k)) * 0.6)
add(sfx, 28.0, chime([72, 76], 0.1))
add(sfx, 28.3, chime([74, 79], 0.1))
add(sfx, 28.6, thud(0.5))
add(sfx, 30.15, riser(0.85, 200, 4000, 0.8))
add(sfx, 30.95, boom(1.4, 0.7))

# --- 31 → 37.6 : paiement sans contact, confirmation
groove(31.0, 34.2, kick_g=0.6, bass_g=0.3, claps=False, pad_g=0.07)
add(sfx, 31.05, whoosh(0.6, 0.35))
add(sfx, 31.9, whoosh(0.7, 0.4, up=False))
add(sfx, 32.6, beep(1000, 0.18, 0.3))
add(sfx, 32.6, thud(0.5))
add(sfx, 33.3, beep(1400, 0.09, 0.28))
add(sfx, 33.41, beep(1870, 0.16, 0.28))
add(sfx, 33.35, whoosh(0.5, 0.35))
add(sfx, 34.0, whoosh(0.5, 0.4))
add(sfx, 34.25, boom(1.4, 0.8))
add(sfx, 34.3, chime([72, 76, 79, 84, 88], 0.14, 0.06))
for k in range(30):
    add(sfx, 34.35 + rng.uniform(0, 1.6), tick(rng.uniform(2500, 5000), 0.05), pan=rng.uniform(-0.8, 0.8))
for i in range(4):
    add(sfx, 35.0 + i * 0.22, click(0.3), pan=0.2)
groove(34.25, 37.2, kick_g=0.9, pad_g=0.1)
add(sfx, 37.1, whoosh(0.7, 0.5, up=False))

# --- 37.6 → 43.5 : avis
prev = -1
for f in range(int(37.9 * 30), int(39.6 * 30)):
    t = f / 30
    v = int(50 * (1 - (1 - P(t, 37.9, 39.6)) ** 3))
    if v != prev:
        add(sfx, t, tick(2000 + v * 30, 0.12), pan=rng.uniform(-0.3, 0.3))
        prev = v
add(sfx, 37.9, riser(1.7, 200, 2500, 0.5))
add(sfx, 39.6, boom(1.6, 0.9))
for i in range(5):
    add(sfx, 38.6 + i * 0.22, bell(note([72, 76, 79, 84, 88][i]), 1.0, 0.12), pan=(i - 2) * 0.2)
add(sfx, 40.0, thud(0.6))
groove(39.6, 43.1, kick_g=0.85, pad_g=0.1)
add(sfx, 42.6, riser(1.05, 150, 5000, 0.9))

# --- 43.5 → 50 : logo, promesse, appel à l'action
add(sfx, 43.65, boom(3.0, 1.2))
add(music, 43.65, pad_chord([48, 55, 60, 64, 67], 2.0, 0.13, 4000, 0.02, 1.0))
for i in range(6):
    add(sfx, 43.6 + i * 0.07, tick(2400 + i * 300, 0.12), pan=(i - 2.5) * 0.15)
add(sfx, 44.2, whoosh(0.6, 0.35))
add(sfx, 44.6, bell(note(84), 1.2, 0.08))
add(sfx, 45.4, thud(0.6))
add(sfx, 45.4, chime([79, 84], 0.12))
groove(45.4, 49.6, kick_g=0.6, bass_g=0.25, claps=False, pad_g=0.08)

# ================= MIXAGE =================
music = fft_filter(music, lo=30)
mix = music * 0.85 + sfx * 0.85
ir_d = 1.6
ir = noise(ir_d) * np.exp(-tt(ir_d) / 0.4)
ir = fft_filter(ir, hi=5000)
ir /= np.sqrt((ir ** 2).sum())
L = 1 << int(np.ceil(np.log2(N + len(ir))))
wet = np.zeros_like(mix)
for ch in range(2):
    irc = np.roll(ir, 37 * ch)
    wet[:, ch] = np.fft.irfft(np.fft.rfft(mix[:, ch], L) * np.fft.rfft(irc, L), L)[:N]
mix = mix + wet * 0.2
t = np.arange(N) / SR
mix *= np.clip((DUR - 0.05 - t) / 0.8, 0, 1)[:, None]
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
