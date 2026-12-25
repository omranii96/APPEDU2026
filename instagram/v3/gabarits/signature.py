"""Signature Visit Djerba, la seule : logo d'origine en petit, en haut a droite, et ponctuation finale doree. Ni cadre ni bandeau.
python3 signature.py DOSSIER_SANS_LOGO DOSSIER_SIGNE      (images 1080 de large ; story : logo plus bas, sous l'interface)"""
import re, subprocess, sys, tempfile
from pathlib import Path
import cv2, numpy as np
V3 = Path(__file__).resolve().parents[1]; LOGO = V3.parent / "charte/logo"; OR = "#F0A62E"; LARGE, MARGE = 150, 52
def ponctuer(t): return re.sub(r"([.?!])(\s*)$", rf'<span style="color:{OR}">\1</span>\2', t)   # or eclairci pour rester lisible sur photo
def html(couleur, haut, w=1080, h=1350):
    ombre = "filter:drop-shadow(0 0 3px #051F2F99) drop-shadow(0 1px 14px #051F2F88)" if couleur == "blanc" else ""
    return f'<style>*{{margin:0}}body{{width:{w}px;height:{h}px;background:transparent}}div{{position:absolute;right:{MARGE}px;top:{haut}px;width:{LARGE}px;{ombre}}}svg{{width:100%;height:auto;display:block}}</style><div>{(LOGO / f"logo-visitdjerba-{couleur}.svg").read_text("utf-8")}</div>'
def calques(d):
    """Un PNG transparent par couleur et par hauteur."""
    import json; J = [[str(d / f"{c}-{h}.png"), html(c, MARGE if h == 1350 else 250, h=h), h] for c in ("blanc", "encre") for h in (1350, 1920)]
    (d / "l.json").write_text(json.dumps(J)); (d / "l.js").write_text("const{chromium}=require('playwright'),J=require('./l.json');(async()=>{const b=await chromium.launch(),p=await b.newPage();for(const[f,h,H]of J){await p.setViewportSize({width:1080,height:H});await p.setContent(h);await p.screenshot({path:f,omitBackground:true})}await b.close()})()")
    subprocess.run(["node", str(d / "l.js")], check=True)
def signer(src, dst):
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); calques(t); dst.mkdir(parents=True, exist_ok=True)
        for f in sorted(src.glob("*.jpg")):
            im = cv2.imread(str(f)); h = im.shape[0]
            assert im.shape[1] == 1080 and h in (1350, 1920), f"{f.name} {im.shape}"
            y = MARGE if h == 1350 else 250; coin = cv2.cvtColor(im[y:y + 170, -MARGE - LARGE:-MARGE], cv2.COLOR_BGR2GRAY)
            charge = coin.std() > 26; c = "encre" if not charge and np.median(coin) > 150 else "blanc"
            if c == "blanc":   # ombre douce dans le coin, plus forte si le fond est charge ou clair
                Y, X = np.mgrid[:h, :1080]; d = np.hypot((X - (1080 - MARGE - LARGE / 2)) / 1.0, (Y - (y + 80)) / 1.0) / 330
                k = (.62 if charge else .16) * np.clip(1 - d, 0, 1) ** 1.3; im = im * (1 - k[..., None]) + np.array([47, 31, 5]) * k[..., None]
            l = cv2.imread(str(t / f"{c}-{h}.png"), cv2.IMREAD_UNCHANGED); a = l[:, :, 3:] / 255.
            cv2.imwrite(str(dst / f.name), (im * (1 - a) + l[:, :, :3] * a).round().astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 93]); print(f.name, c)
if __name__ == "__main__": signer(Path(sys.argv[1]), Path(sys.argv[2]))
