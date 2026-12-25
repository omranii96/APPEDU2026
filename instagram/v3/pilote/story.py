"""Story Q02 : une question, deux photos, la place du sondage au milieu. python3 story.py --photos DOSSIER --dest DOSSIER"""
import argparse, subprocess, sys, tempfile
from pathlib import Path
V3 = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(V3 / "gabarits")); import familles as F
from signature import ponctuer
A = argparse.ArgumentParser(); A.add_argument("--photos", required=True); A.add_argument("--dest", required=True); a = A.parse_args(); F.PH = Path(a.photos).resolve(); D = Path(a.dest).resolve()
h = F.p(F.ph("098", "50% 50%", "left:0;right:0;top:0;height:960px") + F.ph("c009", "50% 45%", "left:0;right:0;bottom:0;height:960px") + '<div class=a style="left:0;right:0;top:560px;height:800px;background:linear-gradient(#051F2F00,#051F2Fb0 35%,#051F2Fb0 65%,#051F2F00)"></div>' + F.b("left:0;right:0;top:790px;text-align:center;font-size:88px;font-weight:700;letter-spacing:-.025em", ponctuer("On filme quoi ?"), "b o"), F.N).replace("1350px", "1920px")
with tempfile.TemporaryDirectory() as t:
    Path(t, "Q02-1.html").write_text(h, "utf-8"); subprocess.run(["node", str(V3.parent / "quotidien/rendu.js"), t, str(D), "1920"], check=True)
