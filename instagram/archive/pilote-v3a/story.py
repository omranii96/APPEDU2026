"""Story Q02 en deux ecrans, 1080x1920. python3 story.py --photos DOSSIER --dest DOSSIER"""
import argparse, subprocess, sys, tempfile
from pathlib import Path
V3 = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(V3 / "gabarits")); import familles as F
A = argparse.ArgumentParser(); A.add_argument("--photos", required=True); A.add_argument("--dest", required=True); a = A.parse_args(); F.PH = Path(a.photos).resolve(); D = Path(a.dest).resolve()
p = lambda o, f: F.p(o, f).replace("1350px", "1920px")
haut = p(F.ph("111", "50% 60%", "left:0;right:0;top:0;height:956px") + F.ph("c069", "40% 50%", "left:0;right:0;bottom:0;height:956px") + '<div class=a style="left:0;right:0;top:0;height:956px;background:linear-gradient(180deg,#051F2FB3 0,#051F2F80 55%,#051F2F33 75%,#051F2FB3 100%)"></div>' + F.b("left:64px;top:270px;width:800px", "On filme quoi la semaine prochaine ?", "b o", "h2") + F.b("left:64px;top:840px", "Le marché", "b o", "h3") + F.b("left:64px;bottom:330px", "Le potier", "b o", "h3") + F.b("left:64px;bottom:270px", "Photo : Henzo80, CC BY 4.0", "b s"), F.N)
suite = p(F.b("left:64px;top:300px;width:900px", "Et après ?", "b", "h1") + F.b("left:64px;top:560px;width:900px;font-size:48px;line-height:1.35", "Demain, on met le résultat ici, avec le vrai chiffre.<br><br>Et la date du tournage. Promis, on y va.", "b"), F.N)
with tempfile.TemporaryDirectory() as t:
    for n, h in (("Q02-1", haut), ("Q02-2", suite)): Path(t, n + ".html").write_text(h, "utf-8")
    subprocess.run(["node", str(V3.parent / "quotidien/rendu.js"), t, str(D), "1920"], check=True)
