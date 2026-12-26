"""Decors des visuels festifs : recadre trois photos du depot prive et detoure ce qui doit passer devant les chiffres.
python3 preparer.py MEDIAS TRAVAIL"""
import sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps
P = Path(sys.argv[1]) / "packs/photos/djerba"; O = Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True); W, H = 1080, 1920
def pose(f, z, dx, dy, miroir=False, fond=(5, 12, 28)):
    im = Image.open(P / f).convert("RGB"); im = ImageOps.mirror(im) if miroir else im
    im = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS); c = Image.new("RGB", (W, H), fond); c.paste(im, (dx, dy)); return c
# 1. le fort : tout ce qui est sous la ligne des murs passe devant
f = pose("borj-el-kebir/borj-el-kebir-09.jpg", 1.0, -420, 330); g = np.asarray(f.convert("L").filter(ImageFilter.GaussianBlur(2))).astype(int)
ligne = np.array([next((y for y in range(700, 1500) if (g[y:y + 14, x] > 58).all()), 1500) for x in range(W)])
ligne = np.array([int(np.median(ligne[max(0, x - 4):x + 5])) for x in range(W)])
m = (np.arange(H)[:, None] >= ligne[None, :]).astype(np.uint8) * 255; m = Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.1)); f.putalpha(m); f.save(O / "fort.png"); print("ligne des murs", ligne.min(), ligne.max())
# 2. la mer : le rameur, sombre, passe devant le soleil
i = Image.open(P / "paddle/paddle-03.jpg"); z = max(W / i.width, H / i.height); m = pose("paddle/paddle-03.jpg", z, -round((i.width * z - W) / 2), -round((i.height * z - H) / 2), True); orig = m.copy()
b = (590, 1275, 720, 1415); d = Image.new("L", (130, 140), 0); d.paste(255, (18, 18, 112, 122)); m.paste(orig.crop((750, 1275, 880, 1415)), b[:2], d.filter(ImageFilter.GaussianBlur(8)))  # le vrai soleil laisse la place au grand
b = (280, 600, 380, 680); d = Image.new('L', (100, 80), 0); d.paste(255, (12, 12, 88, 68)); m.paste(orig.crop((400, 600, 500, 680)), b[:2], d.filter(ImageFilter.GaussianBlur(5)))  # l'oiseau touchait le chiffre
m.save(O / "mer.jpg", quality=95)
# silhouette : le vert vaut 0 a 13 sur le rameur, 45 et plus dans le ciel ; on garde la plus grande forme
from scipy import ndimage as nd
r = np.asarray(orig.filter(ImageFilter.GaussianBlur(1)))[..., 1].astype(float); g = np.asarray(orig.convert("L").filter(ImageFilter.GaussianBlur(1))).astype(float)
a = np.clip((74 - g) / 26, 0, 1); a[:900] = 0; h = slice(900, 1478); a[h] = np.clip((38 - r[h]) / 22, 0, 1); a[h, :90] = 0; a[h, 700:] = 0
l, n = nd.label(a[h] > .3); k = 1 + int(np.argmax(nd.sum(np.ones_like(l), l, range(1, n + 1)))); a[h] *= nd.binary_dilation(l == k, iterations=2)
orig.putalpha(Image.fromarray((a * 255).astype(np.uint8))); orig.save(O / "rameur.png")
# 3. la rue, la nuit
i = Image.open(P / "houmt-souk/houmt-souk-05.jpg"); z = H / i.height; r = pose("houmt-souk/houmt-souk-05.jpg", z, -round((i.width * z - W) * .5), 0)
# l'enseigne d'un commerce est recouverte par le mur voisin : aucune autre marque sur l'image
b = (258, 812, 474, 938); mur = r.crop((390, 640, 606, 720)).resize((216, 126)); d = Image.new("L", (216, 126), 0); d.paste(255, (12, 12, 204, 114)); r.paste(mur, b[:2], d.filter(ImageFilter.GaussianBlur(6))); r.save(O / "rue.jpg", quality=95)
# 4. la cabane de la lagune et la barque : memes cadrages que les stories sobres
def couvre(f, px, py, h):
    i = Image.open(P / f); z = max(W / i.width, h / i.height); return pose(f, z, -round((i.width * z - W) * px), -round((i.height * z - h) * py)).crop((0, 0, W, h))
couvre("lagune-et-ras-rmel/lagune-et-ras-rmel-02.jpg", .60, .25, 1110).save(O / "cabane.jpg", quality=95); couvre("barques-et-peche/barques-et-peche-05.jpg", .30, .50, 1920).save(O / "barque.jpg", quality=95)
