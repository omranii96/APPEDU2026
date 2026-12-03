#!/usr/bin/env python3
"""Musique originale du film (composée en code, aucun échantillon musical tiers sauf deux frappes de conga
réelles, sous licence Epidemic Sound, réaccordées en doum/tek). 120 BPM, mode Hijaz sur ré.

python3 scripts/music.py audio/music.wav [--dur 59]

Structure calée sur les chapitres (en secondes) :
  0–2.9  intro : nappe + motif de luth pincé      2.9–7   montée (pulsation basse)
  7–17   réservation / paiement : maqsoum léger    17–28   prise en charge : groove plein
  28–36  voyage : mélodie Hijaz                    36–44   flotte / itinéraire : groove
  44–49  souvenirs : pause émotionnelle            49–53   carnet : retour léger
  53–58  final : accord résolu                     58–59   queue douce = début (boucle)
"""
import sys, wave, numpy as np

SR = 48000
OUT = sys.argv[1] if len(sys.argv) > 1 else 'audio/music.wav'
DUR = float(sys.argv[sys.argv.index('--dur') + 1]) if '--dur' in sys.argv else 59.0
N = int(DUR * SR)
BPM = 120; BEAT = 60 / BPM; E8 = BEAT / 2
rng = np.random.default_rng(7)
mix = np.zeros((N, 2))

def midi(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i < 0: sig = sig[-i:]; i = 0
    j = min(N, i + len(sig))
    if i >= N or j <= i: return
    s = sig[: j - i] * g; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    mix[i:j, 0] += s * l; mix[i:j, 1] += s * r

def onepole(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); z = 0.0
    for i in range(len(x)): z = (1 - a) * x[i] + a * z; y[i] = z
    return y

# ---------- instruments ----------
def pluck(f, dur=1.6, bright=0.5):
    """Karplus-Strong (corde pincée, timbre de luth) + légère résonance de caisse."""
    n = int(dur * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p)
    buf = onepole(buf, 2000 + 6000 * bright); out = np.empty(n); k = 0
    for i in range(n):
        out[i] = buf[k]; nk = (k + 1) % p; buf[k] = 0.996 * 0.5 * (buf[k] + buf[nk]); k = nk
    t = np.arange(n) / SR; body = np.sin(2 * np.pi * 180 * t) * np.exp(-t * 30) * 0.15
    env = np.minimum(1, t / 0.002)
    return (out + body) * env

def pad(freqs, dur, att=1.2, rel=1.5, cutoff=1400):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for f in freqs:
        for d in (-0.07, 0.0, 0.06):                      # désaccord léger (chorus)
            ff = f * 2 ** (d / 12); ph = rng.uniform(0, 6.28)
            for h in range(1, 7): x += np.sin(2 * np.pi * ff * h * t + ph * h) / h ** 1.6
    x = onepole(x / (len(freqs) * 3), cutoff)
    env = np.minimum(1, t / att) * np.minimum(1, (dur - t) / rel).clip(0)
    return x * env

def bass(f, dur=0.45):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return x * np.minimum(1, t / 0.006) * np.exp(-t * 4.5)

def wavread(p):
    with wave.open(p) as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels()) / 32768
    return x.mean(1)
def repitch(x, ratio):
    idx = np.arange(0, len(x) - 1, ratio); return np.interp(idx, np.arange(len(x)), x)
KITDIR = sys.argv[sys.argv.index('--kit') + 1] if '--kit' in sys.argv else 'audio/kit'
DOUM = repitch(wavread(KITDIR + '/doum.wav'), 0.62)      # plus grave : corps de derbouka
TEK = repitch(wavread(KITDIR + '/tek.wav'), 1.45)        # plus sec : bord de la peau
GHOST = TEK * 0.35

def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = rng.normal(0, 1, n)
    x = onepole(x, 900) * 0.5 + onepole(x, 4000) * 0.5
    return x * (t / dur) ** 2.2

# ---------- harmonie (Hijaz sur ré : ré mi♭ fa♯ sol la si♭ do) ----------
D, G, C = 50, 55, 48                                     # ré2, sol2, do2
CHORDS = {'D': [62, 66, 69], 'Gm': [62, 67, 70], 'Cm': [60, 63, 67], 'Eb': [63, 67, 70]}
PROG = ['D', 'D', 'Gm', 'Cm', 'D', 'D', 'Eb', 'D']      # une case = 2 s (une mesure)
ROOT = {'D': D, 'Gm': G, 'Cm': C, 'Eb': 51}
def chord_at(t): return PROG[int(t // 2) % len(PROG)]

CUT15 = '--cut15' in sys.argv          # montage 15 s : même langage, structure resserrée, sans coupe de mesure
SECTIONS = [(0, 2.9, 'intro'), (2.9, 7, 'build'), (7, 17, 'light'), (17, 28, 'full'), (28, 36, 'melody'),
            (36, 44, 'groove'), (44, 49, 'break'), (49, 53, 'return'), (53, 58, 'final'), (58, 99, 'tail')]
RISERS = [(17.0, 1.2), (28.0, 1.5), (36.2, 0.8), (53.0, 1.4)]
ARP = 54.4
STOPS = [(14.8, 15.0), (17.05, 17.3), (27.12, 27.42), (44.78, 45.05), (55.42, 55.67)]
if CUT15:   # temps du montage : 0–3.4 accroche | 3.4–5.9 route | 5.9–7.9 portière (7.52) | 7.9–10.3 voyage | 10.3–15 final
    SECTIONS = [(0, 1.0, 'intro'), (1.0, 3.4, 'build'), (3.4, 7.9, 'full'), (7.9, 10.3, 'melody'), (10.3, 14.0, 'final'), (14.0, 99, 'tail')]
    RISERS = [(3.4, 1.0), (7.9, 0.4), (10.3, 0.8)]
    ARP = 10.4
    STOPS = [(7.02, 7.32), (11.42, 11.67)]
def section(t):
    for a, b, name in SECTIONS:
        if a <= t < b: return name

# nappe continue (accords tenus mesure par mesure, en fondu enchaîné)
for bar in range(int(DUR // 2) + 1):
    t0 = bar * 2.0; c = chord_at(t0); sec = section(t0)
    lvl = {'intro': 0.5, 'build': 0.55, 'light': 0.4, 'full': 0.45, 'melody': 0.5, 'groove': 0.4, 'break': 0.75,
           'return': 0.5, 'final': 0.8, 'tail': 0.45}[sec]
    add(pad([midi(m) for m in CHORDS[c]], 2.9, att=0.6, rel=0.9, cutoff=1100 if sec != 'final' else 1800), t0 - 0.3, 0, 0.22 * lvl)
    add(pad([midi(ROOT[c] - 12)], 2.6, att=0.4, rel=0.8, cutoff=400), t0 - 0.2, 0, 0.18 * lvl)

# motif de luth (Hijaz) : ré mi♭ fa♯ sol la | sol fa♯ mi♭ ré
MOTIF = [62, 63, 66, 67, 69, 67, 66, 63]
MEL = [74, 75, 78, 79, 81, 79, 78, 75, 74, 72, 70, 69, 70, 72, 75, 74]

steps = int(DUR / E8)
for s in range(steps):
    t = s * E8; sec = section(t); pos = s % 8; c = chord_at(t)
    # percussions : maqsoum (D T . T D . T .)
    if sec in ('light', 'full', 'melody', 'groove', 'return', 'final'):
        dens = {'light': 0.55, 'full': 1, 'melody': 1, 'groove': 0.9, 'return': 0.5, 'final': 0.9}[sec]
        if pos in (0, 4): add(DOUM, t, -0.05, 0.75 * dens)
        if pos in (1, 3, 6): add(TEK, t, 0.25, 0.42 * dens)
        if sec in ('full', 'melody', 'groove') and pos in (2, 5, 7): add(GHOST, t + 0.01, 0.4, 0.9)
    # basse : pulsation sur les temps
    if sec in ('build', 'full', 'melody', 'groove', 'final') and pos in (0, 3, 4, 6):
        add(bass(midi(ROOT[c] - 12 + (12 if pos == 6 else 0))), t, 0, 0.32 if sec != 'build' else 0.2 + 0.1 * (t - 2.9) / 4)
    # luth pincé
    if sec in ('intro', 'build', 'light', 'break', 'return', 'tail') and pos in (0, 3, 5):
        m = MOTIF[(s // 2) % len(MOTIF)] + (0 if sec != 'break' else 12)
        add(pluck(midi(m), 1.4, 0.4), t, 0.35 if pos == 3 else -0.3, 0.32 if sec != 'tail' else 0.18)
    if sec in ('full', 'groove') and pos in (0, 2, 3, 6):
        add(pluck(midi(MOTIF[(s + pos) % 8]), 0.9, 0.6), t, -0.35, 0.2)
    if sec in ('melody', 'final') and pos in (0, 2, 3, 5, 6):
        m = MEL[(s // 1) % len(MEL)] - (12 if sec == 'final' else 0)
        add(pluck(midi(m), 1.6, 0.55), t, 0.25, 0.3)

# montées avant les grandes coupes
for tc, d in RISERS: add(riser(d), tc - d, 0, 0.12)
# accent final : accord de ré plein, luth en arpège
for i, m in enumerate([50, 57, 62, 66, 69, 74]): add(pluck(midi(m), 2.5, 0.5), ARP + i * 0.06, -0.4 + i * 0.16, 0.33)

# respirations : la musique s'efface juste avant les moments forts, puis repart sur l'impact
gain = np.ones(N); tt = np.arange(N) / SR
for a, b in STOPS:
    dip = np.clip((tt - a) / 0.06, 0, 1) * np.clip((b + 0.015 - tt) / 0.015, 0, 1)
    gain *= 1 - 0.82 * dip
mix *= gain[:, None]
# léger écho (salle) puis normalisation douce
d = int(0.375 * SR); wet = np.zeros_like(mix); wet[d:] = mix[:-d] * 0.22; wet[2 * d:] += mix[:-2 * d] * 0.08
mix = mix + wet[:, ::-1]
# boucle : fondu sur les 0,25 dernières secondes et les 0,05 premières (le début reprend la queue)
f = int(0.05 * SR); mix[:f] *= np.linspace(0, 1, f)[:, None]
mix /= np.abs(mix).max()
mix = np.tanh(mix * 2.2) / np.tanh(2.2)          # saturation douce : moins de crête, plus de corps
mix *= 0.7
y = (mix * 32767).astype('<i2')
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
print('OK', OUT, f'{DUR} s')
