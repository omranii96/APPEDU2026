"""Musique des Reels : sons de vrais Reels et chansons, proposes par Instagram (Audio API). Lecture seule, rien n'est publie.
  python3 musique.py                          les sons tendance du moment
  python3 musique.py "desert rose"            une recherche par titre, un seul mot ou titre court
  python3 musique.py ecouter REEL ID SORTIE   le Reel monte avec ce son, pour l'ecouter avant de choisir (REEL : chemin du .mp4)
Le choix s'ecrit dans v3/annee/musiques.csv : reel;audio_id;titre;son_video (volume du son d'origine, 1 a 100)."""
import json, subprocess, sys, tempfile
from pathlib import Path
from publier import ACCOUNT, call
def chercher(mot=""):
    for t, quoi in (("original_sound", "SONS DE REELS"), ("music", "CHANSONS")):
        L = call("ig_audio", audio_type=t, user_id=ACCOUNT, **({"search_query": mot} if mot else {})).get("audio", [])
        print(quoi); [print("  ", x["audio_id"], "|", x.get("title"), "|", x.get("display_artist") or x.get("ig_username"), "|", round((x.get("duration_in_ms") or 0) / 1000), "s", "" if x.get("download_url") else "| pas d'ecoute possible") for x in L]
def ecouter(reel, i, sortie, volume=15):
    u = call(i, user_id=ACCOUNT).get("download_url")
    if not u: sys.exit("pas d'ecoute possible pour ce son")
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "son"; subprocess.run(["curl", "-fsSL", "-m", "60", "-o", str(f), u], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", reel, "-i", str(f), "-filter_complex", f"[0:a]volume={volume / 100}[a];[a][1:a]amix=inputs=2:duration=first:normalize=0[s]", "-map", "0:v", "-map", "[s]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", sortie], check=True)
    print(sortie)
if __name__ == "__main__":
    a = sys.argv[1:]; ecouter(*a[1:4]) if a[:1] == ["ecouter"] else chercher(" ".join(a))
