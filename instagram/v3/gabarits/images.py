"""Carrousels d'images : la photo prend toute la place, cinq mots au plus par image (regle verifiee ici).
python3 images.py FICHIER.json [ID ...] --photos DOSSIER --dest DOSSIER    slide = [photo, cadrage, mots, style?]"""
import argparse, json, re, subprocess, tempfile
from pathlib import Path
import familles as F
from signature import ponctuer
V3 = Path(__file__).resolve().parents[1]; MAX = 6
SOLEIL = '<div class=a style="left:0;right:0;top:0;bottom:0;background:radial-gradient(circle at 540px 480px,#000 0 205px,#fff 208px,#fff8e6cc 214px,#dfe9f266 250px,#9fb6c42e 340px,#9fb6c400 560px),linear-gradient(#030d14,#0b2331 70%,#c9824a 100%)"></div><div class=a style="left:330px;top:270px;width:420px;height:420px;border-radius:50%;background:#02080c"></div><div class=a style="left:684px;top:300px;width:34px;height:34px;border-radius:50%;background:#fff;box-shadow:0 0 60px 26px #fffc"></div>'
def slide(s):
    ph, pos, mots, *st = s; n = len(re.sub(r"<[^>]+>", " ", mots).replace(" ?", "?").split()); assert n <= MAX, f"{mots} : {n} mots"
    fond = SOLEIL if ph == "ECLIPSE" else F.ph(str(V3 / f"mediatheque/{ph}.jpg") if ph.startswith("VDM") else ph, pos, st[0] if st else "left:0;right:0;top:0;bottom:0")
    voile = '<div class=a style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(#051F2F00,#051F2Fa8)"></div>' if mots else ""
    return F.p(fond + voile + (F.b("left:72px;right:110px;bottom:96px;font-size:84px;line-height:1.05;font-weight:700;letter-spacing:-.025em", ponctuer(mots), "b o") if mots else ""), F.N)
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("json"); A.add_argument("ids", nargs="*"); A.add_argument("--photos", required=True); A.add_argument("--dest", required=True); a = A.parse_args()
    F.PH = Path(a.photos).resolve(); D = Path(a.dest).resolve(); D.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for c in json.loads(Path(a.json).read_text("utf-8")):
            if a.ids and c["id"] not in a.ids: continue
            for i, s in enumerate(c["slides"]): Path(t, f"{c['id']}-{i+1}.html").write_text(slide(s), "utf-8")
        subprocess.run(["node", str(V3.parent / "quotidien/rendu.js"), t, str(D), "1350"], check=True)
