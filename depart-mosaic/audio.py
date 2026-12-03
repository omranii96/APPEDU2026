"""Bande-son synthétisée (musique + bruitages), de « Tunisia, piece by piece » : pierre, darbouka, oud en mode hijaz.
Sortie : audio/soundtrack.wav (44.1 kHz, stéréo)."""
import numpy as np, wave, os

SR = 44100
DUR = 46.0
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



# ================= INSTRUMENTS =================
def clack(gain=0.3, bright=1.0):
    """tesselle de pierre qui touche le mortier"""
    d = 0.09
    tb = tt(d)
    f1, f2 = 2300 * bright + rng.uniform(-200, 200), 3900 * bright + rng.uniform(-300, 300)
    body = np.sin(2 * np.pi * f1 * tb) * np.exp(-tb / 0.012) + 0.6 * np.sin(2 * np.pi * f2 * tb) * np.exp(-tb / 0.008)
    tap = fft_filter(noise(d), 1500, 9000) * np.exp(-tb / 0.004)
    low = np.sin(2 * np.pi * 420 * tb) * np.exp(-tb / 0.02) * 0.5
    return (body * 0.5 + tap + low) * gain


def doum(gain=0.8):
    d = 0.45
    tb = tt(d)
    f = 95 * np.exp(-tb / 0.08) + 62
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / 0.16) * gain


def tek(gain=0.4):
    d = 0.12
    tb = tt(d)
    return (fft_filter(noise(d), 1800, 7000) * np.exp(-tb / 0.018) + np.sin(2 * np.pi * 820 * tb) * np.exp(-tb / 0.03) * 0.5) * gain


def oud(freq, d=1.4, gain=0.25):
    """Karplus-Strong vectorisé par blocs + attaque de plectre"""
    n = int(d * SR)
    N = max(2, int(round(SR / freq)))
    y = np.zeros(n + N + 2)
    y[1:N + 1] = fft_filter(rng.uniform(-1, 1, N), 80, 4000) if N > 64 else rng.uniform(-1, 1, N)
    k = N + 1
    while k < n + N + 1:
        e = min(k + N, n + N + 1)
        y[k:e] = 0.4985 * (y[k - N:e - N] + y[k - N - 1:e - N - 1])
        k = e
    out = y[N + 1:N + 1 + n]
    tb = tt(d)[:len(out)]
    out = out * np.minimum(1, (d - tb) / 0.08)
    return fft_filter(out, 70, 5000) * gain


HIJAZ = [62, 63, 66, 67, 69, 70, 72, 74, 75, 78, 79]  # ré hijaz


def hz(i, octave=0):
    return note(HIJAZ[i] + 12 * octave)


def phrase(t0, seq, gain=0.24, pan=-0.15):
    """seq : liste de (degré, durée en temps)"""
    tcur = t0
    for deg, dur in seq:
        if deg is not None:
            add(music, tcur, oud(hz(deg), max(0.5, dur * BEAT + 0.6), gain), pan=pan)
            if dur >= 1:  # tremolo d'oud sur les notes longues
                for r in range(1, int(dur * 3)):
                    add(music, tcur + r * BEAT / 3, oud(hz(deg), 0.4, gain * 0.35), pan=pan)
        tcur += dur * BEAT


def maqsum(t0, t1, g=1.0, kick_g=0.0, bass_g=0.3, root=50):
    """doum tek . tek doum . tek . en croches"""
    pat = ['D', 'T', None, 'T', 'D', None, 'T', None]
    b = t0
    i = 0
    while b < t1 - 0.01:
        for k, s in enumerate(pat):
            ts = b + k * BEAT / 2
            if ts >= t1:
                break
            if s == 'D':
                add(music, ts, doum(0.75 * g))
            elif s == 'T':
                add(music, ts, tek(0.32 * g), pan=0.25)
            if k % 2 == 1:
                add(music, ts + BEAT / 4, tek(0.1 * g), pan=-0.35)
        if kick_g:
            for k in range(4):
                add(music, b + k * BEAT, kick(kick_g))
            add(music, b + BEAT, clap(), 0.55 * kick_g)
            add(music, b + 3 * BEAT, clap(), 0.55 * kick_g)
            for k in range(8):
                add(music, b + k * BEAT / 2, hat(), 0.5, pan=0.3)
        if bass_g:
            for k, (st, dn) in enumerate([(0, 1.5), (1.5, 0.5), (2, 1), (3.5, 0.5)]):
                d = dn * BEAT
                tb = tt(d)
                nn = [root, root, root + 1, root - 2][k]
                v = osc(note(nn - 12), d) + 0.3 * osc(note(nn), d, 'saw')
                add(music, b + st * BEAT, fft_filter(v * np.minimum(1, tb / 0.01) * np.exp(-tb / 0.35), hi=500), bass_g)
        b += BEAT * 4
        i += 1


def drone(t0, d, notes=(50, 57, 62), gain=0.08, bright=900):
    add(music, t0, pad_chord(list(notes), d, gain, bright, 0.8, 0.8))


def shower(times, gain=0.18, bright=1.0, pan_w=0.7):
    for ts in times:
        add(sfx, ts, clack(gain * rng.uniform(0.6, 1.0), bright * rng.uniform(0.85, 1.15)), pan=rng.uniform(-pan_w, pan_w))


def tink(f, gain=0.06):
    return bell(f, 0.9, gain)


# ================= TIMELINE =================
# grille des tesselles (comme dans index.html)
GX, GY = np.meshgrid(np.arange(64) - 5 + 0.5, np.arange(108) - 6 + 0.5)
GX, GY = GX.ravel(), GY.ravel()

# 0 → 3.7 : une tesselle, puis la pluie
add(sfx, 0.0, sweep_noise(0.42, 300, 900) * np.linspace(0, 1, int(0.42 * SR)) ** 2 * 0.05)
add(sfx, 0.42, clack(0.9, 0.8))
add(sfx, 0.42, thud(0.9))
add(sfx, 0.42, boom(1.2, 0.35))
d = np.hypot(GX - 27.5, GY - 48.5)
Ti = 0.6 + 2.2 * (d / 62) ** 0.8 + rng.uniform(0, 0.28, d.size)
sel = rng.random(d.size) < 0.16
for ts, dd in zip(Ti[sel], d[sel]):
    add(sfx, ts, clack(0.16 * (1 - 0.55 * dd / 62), 1.0 + dd / 200), pan=float(np.clip((rng.random() - 0.5) * 1.6, -0.8, 0.8)))
add(sfx, 0.6, riser(3.0, 120, 2400, 0.35))
drone(0.6, 3.4, (50, 57), 0.06, 600)
add(sfx, 3.62, whoosh(0.5, 0.35, up=False))

# 3.7 → 7.9 : la mosaïque vit, l'oud entre
add(sfx, 3.7, boom(2.4, 0.7))
drone(3.7, 4.4, (50, 57, 62, 66), 0.09, 1600)
phrase(3.7, [(0, 0.5), (1, 0.5), (2, 1), (3, 0.5), (4, 0.5), (5, 1.5), (4, 0.5), (3, 1), (2, 1)])
add(music, 3.7, doum(0.7))
add(music, 5.5, doum(0.6))
# vague de retournements (« pièce par pièce »)
dr = np.hypot(GX - 27.5, GY - 48)
tw = 4.9 + dr / 62 * 1.1 + rng.uniform(0, 0.08, dr.size)
shower(tw[rng.random(dr.size) < 0.07], 0.07, 1.4)
add(sfx, 4.9, whoosh(1.4, 0.18))
td = 6.95 + (GX * 0.6 + GY * 0.4) / 71 * 0.9
shower(td[rng.random(td.size) < 0.07] + 0.25, 0.08, 1.25)
add(sfx, 6.95, whoosh(1.0, 0.3))

# 7.9 → 15.4 : prise en charge
maqsum(7.9, 15.4, 0.9, kick_g=0.7, bass_g=0.3)
phrase(10.3, [(4, 1), (5, 0.5), (4, 0.5), (3, 1), (2, 1), (1, 1), (0, 2)], 0.2, 0.2)
eng_d = 6.4
tb = tt(eng_d)
ef = 55 + 25 * np.clip((tb - 0.3) / 2, 0, 1) * (tb < 2.6) + 45 * np.clip((tb - 3.7) / 2.5, 0, 1)
eng = np.sign(np.sin(2 * np.pi * np.cumsum(ef) / SR)) * 0.3 + np.sin(np.pi * np.cumsum(ef) / SR)
add(sfx, 8.2, fft_filter(eng, hi=600) * np.minimum(1, tb / 0.3) * np.minimum(1, (eng_d - tb) / 0.6) * 0.1, pan=-0.2)
for k in range(14):  # traînée dorée : petites notes qui montent
    add(sfx, 8.35 + k * 0.155, tink(hz(k % 7, 1), 0.05), pan=-0.3 + k * 0.04)
add(sfx, 10.5, thud(0.6))
add(sfx, 10.5, bell(hz(7, 0), 1.8, 0.12))
add(sfx, 10.55, bell(hz(4, 1), 1.6, 0.08))
add(sfx, 10.7, click(0.3))
add(sfx, 11.35, thud(0.5))
for k in range(16):
    add(sfx, 11.7 + k * 0.15, tink(hz((k * 3) % 8, 1), 0.04), pan=0.3 - k * 0.04)
shower(11.9 + rng.uniform(0, 3.2, 220), 0.06, 1.3)
add(sfx, 11.8, sweep_noise(3.0, 400, 1400) * np.sin(np.linspace(0, np.pi, int(3.0 * SR))) * 0.06)

# 15.4 → 20.4 : à deux ou à vingt-neuf
for k, t0 in enumerate([15.45, 16.75, 18.0, 19.25]):
    add(sfx, t0, whoosh(0.5, 0.25))
    shower(t0 + rng.uniform(0, 0.75, 70), 0.07, 1.2)
    add(sfx, t0 + 0.35, bell(hz([0, 2, 4, 7][k], 1), 1.0, 0.1))
    add(sfx, t0 + 0.35, thud(0.35))
maqsum(15.4, 20.4, 1.0, kick_g=0.8, bass_g=0.32)
phrase(16.0, [(7, 0.5), (6, 0.5), (5, 1), (4, 0.5), (5, 0.5), (4, 1), (2, 1), (3, 0.5), (2, 0.5), (1, 1), (0, 1)], 0.18, 0.1)

# 20.4 → 31.6 : zoom infini, cinq mondes
for L in range(5):
    tz = 20.4 + L * 2.24
    add(sfx, tz, riser(0.85, 300, 3200, 0.45))
    add(sfx, tz + 0.15, whoosh(0.8, 0.35))
    add(sfx, tz + 0.88, boom(1.3, 0.55))
    add(sfx, tz + 0.88, clack(0.35, 0.7))
    add(sfx, tz + 1.0, bell(hz([0, 2, 4, 5, 7][L], 1), 1.3, 0.09))
maqsum(20.4, 31.6, 1.0, kick_g=0.85, bass_g=0.34)
drone(20.4, 11.2, (50, 57, 62), 0.05, 1200)
phrase(21.3, [(0, 1), (2, 0.5), (3, 0.5), (4, 2), (5, 1), (4, 0.5), (3, 0.5), (2, 2)], 0.17, -0.25)
phrase(26.1, [(4, 0.5), (5, 0.5), (7, 1), (6, 0.5), (5, 0.5), (4, 1), (3, 1), (2, 1), (1, 0.5), (0, 1.5)], 0.17, 0.25)

# 31.6 → 38.6 : la nuit, les étoiles = les avis
add(sfx, 31.6, whoosh(1.2, 0.3, up=False))
drone(31.6, 7.2, (50, 57, 62, 69), 0.1, 900)
st = 32.7 + 3.0 * rng.random(260) ** 0.62
for ts in st:
    add(sfx, ts, tink(hz(rng.integers(0, 11), 1), 0.022 + 0.02 * rng.random()), pan=float(rng.uniform(-0.8, 0.8)))
for k in range(int(3.0 / 0.09)):
    add(sfx, 32.7 + k * 0.09, tick(2400 + k * 25, 0.07))
add(sfx, 35.0, riser(1.0, 200, 3500, 0.55))
add(sfx, 36.0, sweep_noise(0.5, 3000, 9000) * 0.05)
add(sfx, 36.45, boom(2.6, 1.0))
add(music, 36.45, pad_chord([50, 57, 62, 66, 69, 74], 2.3, 0.13, 3000, 0.02, 0.8))
for k in range(5):
    add(sfx, 36.45 + k * 0.07, bell(hz([0, 2, 4, 7, 9][k], 1), 1.6, 0.08))
add(music, 37.65, doum(0.6))
add(music, 38.25, doum(0.6))

# 38.6 → 46 : tornade, logo, appel à l'action
td_ = 2.2
tb = tt(td_)
sw = sweep_noise(td_, 300, 2600) * np.sin(np.pi * tb / td_) ** 1.5
add(sfx, 38.6, sw * (0.6 + 0.4 * np.sin(2 * np.pi * 6 * tb)) * 0.75, pan=0.0)
add(sfx, 38.6, riser(1.5, 100, 1800, 0.5))
shower(38.6 + rng.uniform(0, 0.7, 90), 0.06, 1.4)
add(sfx, 38.6, whoosh(1.2, 0.45))
land = 38.6 + rng.uniform(0.75, 2.2, 600)
shower(np.sort(land)[::2], 0.1, 1.05)
add(sfx, 40.15, boom(2.4, 1.0))
add(sfx, 40.15, thud(0.8))
maqsum(40.6, 44.3, 1.0, kick_g=0.85, bass_g=0.34)
phrase(40.6, [(0, 0.5), (2, 0.5), (4, 0.5), (5, 0.5), (7, 2), (6, 0.5), (5, 0.5), (4, 1), (7, 2)], 0.2, 0.0)
add(sfx, 41.1, whoosh(0.6, 0.25))
add(sfx, 41.9, thud(0.5))
add(sfx, 41.9, bell(hz(7, 1), 1.4, 0.1))
add(sfx, 44.2, riser(1.4, 150, 4000, 0.6))
add(music, 44.3, pad_chord([50, 57, 62, 66, 69], 1.6, 0.09, 2500, 0.3, 0.5))
add(sfx, 45.62, clack(0.85, 0.8))
add(sfx, 45.62, thud(0.7))
add(music, 45.62, oud(hz(0), 0.4, 0.18))

# ================= MIXAGE =================
music = fft_filter(music, lo=30)
mix = music * 0.85 + sfx * 0.9
ir_d = 1.9
ir = noise(ir_d) * np.exp(-tt(ir_d) / 0.5)
ir = fft_filter(ir, hi=6000)
ir /= np.sqrt((ir ** 2).sum())
L = 1 << int(np.ceil(np.log2(N + len(ir))))
wet = np.zeros_like(mix)
for ch in range(2):
    irc = np.roll(ir, 41 * ch)
    wet[:, ch] = np.fft.irfft(np.fft.rfft(mix[:, ch], L) * np.fft.rfft(irc, L), L)[:N]
mix = mix + wet * 0.24
t = np.arange(N) / SR
mix *= np.clip((DUR - 0.02 - t) / 0.3, 0, 1)[:, None]
mix = np.tanh(mix * 1.15)
mix /= np.abs(mix).max() / 0.95
os.makedirs('audio', exist_ok=True)
pcm = (mix * 32767).astype('<i2')
with wave.open('audio/soundtrack.wav', 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print('ok', mix.shape, 'rms', float(np.sqrt((mix ** 2).mean())))
