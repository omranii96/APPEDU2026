"""Page privee de validation : pilote.json + rendus/ -> DOSSIER (index.html, medias allegees). Rien n'est envoye ni publie.
python3 page.py --dest DOSSIER [--avant image,image]"""
import argparse, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent
A = argparse.ArgumentParser(); A.add_argument("--dest", required=True); A.add_argument("--avant", default=""); a = A.parse_args(); D = Path(a.dest); (D / "m").mkdir(parents=True, exist_ok=True)
P = json.loads((ICI / "pilote.json").read_text("utf-8")); R = lambda *c: subprocess.run([str(x) for x in c], check=True)
def alleger(f):
    f = Path(f); o = D / "m" / f.name
    if o.exists() and o.stat().st_mtime > f.stat().st_mtime: return
    if f.suffix == ".mp4":
        R("ffmpeg", "-y", "-v", "error", "-i", f, "-vf", "scale=720:-2", "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", o); R("ffmpeg", "-y", "-v", "error", "-ss", "1.2", "-i", f, "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "4", o.with_suffix(".jpg"))
    else: R("convert", f, "-resize", "1080x>", "-quality", "80", o)
AV = [Path(x) for x in a.avant.split(",") if x]
with ThreadPoolExecutor(4) as X: list(X.map(alleger, [ICI / f for p in P for f in p["fichiers"]]))
for i, f in enumerate(AV): R("convert", f, "-resize", "620x>", "-quality", "78", D / "m" / f"avant-{i+1}.jpg")
garde = ("id", "titre", "format", "famille", "public", "legende", "promesse", "script", "son", "a_savoir", "sources", "alt")
data = [{**{k: p.get(k) for k in garde if p.get(k)}, "f": [Path(f).name for f in p["fichiers"]], "b": [b["motif"] for b in p["blocages"]]} for p in P]
html = (ICI / "page.html").read_text("utf-8").replace("/*DATA*/[]", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("/*AVANT*/0", str(len(AV)))
(D / "index.html").write_text(html, "utf-8"); t = sum(f.stat().st_size for f in D.rglob("*") if f.is_file()); print(round(t / 1e6, 1), "Mo,", sum(1 for _ in D.rglob("*.*")), "fichiers")
