"""Page privee de relecture de l'annee.   python3 page.py --images DOSSIER --reels DOSSIER --dest DOSSIER"""
import argparse, base64, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from lire import fiches
from controler import credits, HEURE
A = argparse.ArgumentParser(); A.add_argument("--images", required=True); A.add_argument("--reels", required=True); A.add_argument("--dest", required=True); a = A.parse_args(); D = Path(a.dest); (D / "m").mkdir(parents=True, exist_ok=True)
F = fiches(); R = lambda *c: subprocess.run([str(x) for x in c], check=True, stdin=subprocess.DEVNULL)
def vieux(o, s): return not o.exists() or o.stat().st_mtime < s.stat().st_mtime
def un(s):
    o = D / "m" / s.name
    if s.suffix == ".jpg": vieux(o, s) and R("convert", s, "-resize", "760x", "-quality", "76", o); return
    if vieux(o, s): R("ffmpeg", "-y", "-v", "error", "-i", s, "-vf", "scale=540:-2,fps=30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-threads", "2", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", o); R("ffmpeg", "-y", "-v", "error", "-ss", "1.2", "-i", s, "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "5", o.with_suffix(".jpg"))
L = [Path(a.images) / f"{f['id']}-{i+1}.jpg" for f in F for i in range(len(f.get("slides", [])))] + [p for f in F if "plans" in f and (p := Path(a.reels) / f"{f['id']}.mp4").exists()]
with ThreadPoolExecutor(3) as X: list(X.map(un, L))
data = [dict(id=f["id"], d=f["date"], h=int(HEURE.get(f["id"], "19")[:2]), f=f["format"], n=len(f.get("slides", [])), l=f["legende"] + credits(f)) for f in F]
(D / "index.html").write_text((Path(__file__).parent / "page.html").read_text("utf-8").replace("/*DATA*/[]", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")), "utf-8"); print(len(L), "medias")
for m in range(1, 13):   # un paquet d'images et un paquet de videos par mois : peu de fichiers, chargement par mois
    for lettre, ext in (("i", "jpg"), ("v", "mp4")):
        G = [f for f in sorted((D / "m").glob(f"{m:02d}*.{ext}")) if any(f.stem.startswith(x["id"]) and f.stem[len(x["id"]):][:1] in ("", "-") for x in data)]
        (D / f"{lettre}{m:02d}.json").write_text("{" + ",\n".join(json.dumps(f.name) + ":" + json.dumps(base64.b64encode(f.read_bytes()).decode()) for f in G) + "}")
