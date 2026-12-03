#!/usr/bin/env python3
"""Mixe des bruitages (fichiers réels) placés au temps exact + une musique optionnelle, puis normalise.

python3 mix_cues.py audio/cues.json audio/mix.wav [--music audio/track.wav] [--music-db -16]
         [--duration 15] [--lufs -14]

cues.json : [{"t": 0.48, "file": "audio/kit/tap.wav", "db": -4, "tag": "appear", "note": "logo"}, ...]
  t    : instant mesuré dans l'animation (pic de vitesse, arrêt, apparition, coupe), en secondes
  db   : gain du bruitage (0 par défaut) ; tag/note : pour le rapport, ignorés par le mixage
Sortie : WAV 48 kHz stéréo, intégré à --lufs (défaut -14) avec crête vraie < -1.5 dBTP.
"""
import argparse, json, os, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("cues"); ap.add_argument("out")
ap.add_argument("--music"); ap.add_argument("--music-db", type=float, default=-16.0)
ap.add_argument("--duration", type=float); ap.add_argument("--lufs", type=float, default=-14.0)
ap.add_argument("--limit", action="store_true",
                help="limiteur doux avant la normalisation, quand les crêtes empêchent d'atteindre la cible")
a = ap.parse_args()

cues = json.load(open(a.cues))
missing = [c["file"] for c in cues if not os.path.exists(c["file"])]
if missing:
    sys.exit("Fichiers introuvables : " + ", ".join(sorted(set(missing))))

inputs, chains, labels = [], [], []
for i, c in enumerate(cues):
    inputs += ["-i", c["file"]]
    ms = max(0, int(round(float(c["t"]) * 1000)))
    chains.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                  f"volume={float(c.get('db', 0))}dB,adelay={ms}|{ms}[c{i}]")
    labels.append(f"[c{i}]")
n = len(cues)
if a.music:
    inputs += ["-i", a.music]
    chains.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={a.music_db}dB[m]")
    labels.append("[m]")
dur = f",atrim=0:{a.duration}" if a.duration else ""
lim = ",alimiter=limit=0.25:attack=3:release=80:level=false" if a.limit else ""
chains.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest{dur}{lim}[out]")
raw = a.out + ".raw.wav"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(chains),
                "-map", "[out]", "-c:a", "pcm_f32le", raw], check=True)

# Normalisation en deux passages : mesurer, puis appliquer un gain linéaire exact.
target = f"I={a.lufs}:TP=-1.5:LRA=11"
meas = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", raw, "-af",
                       f"loudnorm={target}:print_format=json", "-f", "null", "-"],
                      capture_output=True, text=True).stderr
m = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
second = (f"loudnorm={target}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
          f"offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", second,
                "-ar", "48000", "-c:a", "pcm_s16le", a.out], check=True)
os.remove(raw)

# Vérification : la sonie réellement obtenue.
chk = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.out, "-af",
                      "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
got = float(json.loads(chk[chk.rindex("{"):chk.rindex("}") + 1])["input_i"])
print(f"Sonie obtenue : {got:.1f} LUFS (cible {a.lufs})")
if abs(got - a.lufs) > 1.0:
    print("ATTENTION : cible non atteinte, les crêtes limitent le gain. Relancer avec --limit"
          + (" ou baisser les bruitages les plus forts." if a.limit else "."))
print(f"OK -> {a.out} ({n} bruitages{', + musique' if a.music else ''})")
