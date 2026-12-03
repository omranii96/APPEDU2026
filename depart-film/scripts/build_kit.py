#!/usr/bin/env python3
"""Découpe les enregistrements téléchargés (audio/raw*/*.mp3) en un kit : un seul événement par fichier,
crête normalisée, fondus courts. python3 scripts/build_kit.py audio/raw audio/kit"""
import subprocess, sys, os, wave, numpy as np
RAW, KIT = sys.argv[1], sys.argv[2]; SR = 48000; os.makedirs(KIT, exist_ok=True)
def load(n):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{RAW}/{n}.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
def save(n, x, peak=-3, fi=0.003, fo=0.03):
    a, b = int(fi * SR), int(fo * SR)
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    x *= 10 ** (peak / 20) / max(1e-9, np.abs(x).max())
    with wave.open(f'{KIT}/{n}.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
def cut(x, a, b): return x[int(a * SR):int(b * SR)].copy()
# nom : (début, fin | None = entier, crête dBFS, fondu entrée, fondu sortie)
SPEC = {'ping': (0, None, -3, 0, 0.05), 'tap': (0, None, -3, 0, 0.02), 'whoosh': (0, None, -3, 0.01, 0.08),
        'terminal': (0.05, 1.05, -3, 0.002, 0.1), 'chime': (0, None, -3, 0, 0.2), 'door': (0, None, -1, 0, 0.05),
        'shutter': (0.40, 0.92, -3, 0.002, 0.06), 'stamp': (0, None, -2, 0, 0.02), 'paper': (0, None, -3, 0.005, 0.08),
        'pop': (0, None, -3, 0, 0.03), 'engine': (1.2, 13.2, -4, 0.3, 1.5), 'engine2': (1.2, 9.2, -4, 0.3, 1.7),
        'waves': (10, 24, -4, 1.0, 2.0), 'wind': (20, 36, -4, 1.0, 2.0),
        'doum': (2.02, 2.24, -3, 0.001, 0.05), 'tek': (2.24, 2.68, -3, 0.001, 0.04)}   # frappes de conga (grave / sèche)
SRC = {'engine2': 'engine', 'doum': 'conga', 'tek': 'conga'}
for n, (a, b, pk, fi, fo) in SPEC.items():
    src = SRC.get(n, n)
    if not os.path.exists(f'{RAW}/{src}.mp3'): continue
    x = load(src); save(n, x if b is None and a == 0 else cut(x, a, b if b is not None else len(x) / SR), pk, fi, fo)
print('kit ->', KIT, sorted(os.listdir(KIT)))
