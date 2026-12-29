"""Redessine les images de publication des guides, sans toucher aux PDF : python3 couvertures.py fetes PHOTOS MOT ...   ou   python3 couvertures.py auto MEDIATHEQUE MOT ...
Ne publie rien. Les guides a six images (MOT-envie-N) ont leur propre fabrication."""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
ICI = Path(__file__).resolve().parent; sys.path[:0] = [str(ICI), str(ICI.parent / "quotidien")]
quoi, racine, mots = sys.argv[1], sys.argv[2], sys.argv[3:]
if quoi == "fetes":
    f = ICI.parent / "fetes/guides/fabriquer.py"; X = {"__file__": str(f), "__name__": "lot"}; exec(compile(f.read_text("utf-8").rsplit("main(sys.argv", 1)[0], str(f), "exec"), X)
    B, M, L, Z = X["B"], X["Photos"](racine), X["T"].L, X["Z"]; B.FICHES.update(X["F"]); p_ = X["_page"]; import re; B.page = lambda c, f: p_(X["lie"](re.sub(r" ?\[\[[^\]]*\]\]", "", c)), f)
    for g in L: B.F[g["mot"]] = " ".join(g["fiches"]); B.K[g["mot"]] = [x[4] if len(x) > 4 else "" for x in g["pages"]]
else: import fabrique as B; from contenu import L; M = B.Medias(racine); Z = None
with tempfile.TemporaryDirectory() as t:
    for g in L:
        m = g["mot"]
        if m not in mots: continue
        c = B.K[m][0]; deux = Z.envies(g, False) if Z and g.get("magazine") else B.etape(M, g, g["pages"][0], 2, 3, c if "|" in c else "") if not Z else B.etape(M, g, g["pages"][0], 2, 3)
        for i, h in enumerate((B.couverture(M, g, True), deux, B.appel(M, g)), 1): Path(t, f"{m}-post-{i}.html").write_text(h, "utf-8")
    subprocess.run(["node", str(ICI.parent / "quotidien/rendu.js"), t, t, "1350"], check=True)
    for f in sorted(Path(t).glob("*.jpg")):
        im = Image.open(f).convert("RGB"); assert im.size == (1080, 1350) and not any(im.getpixel(p)[0] > 200 and im.getpixel(p)[1] < 60 and im.getpixel(p)[2] > 200 for p in ((8, 1342), (540, 1345), (1072, 1000))), f"texte qui dépasse : {f.name}"
        b = ICI / "images" / f.name; q = 90
        while q == 90 or b.stat().st_size >= 350_000: im.save(b, quality=q, optimize=True); q -= 4
        print(f.name)
