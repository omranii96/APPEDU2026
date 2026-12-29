"""Decoupe une planche 2x2 de la mascotte (fond transparent) en quatre poses. python3 decouper.py PLANCHE haut-gauche haut-droite bas-gauche bas-droite"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
i = Image.open(sys.argv[1]).convert("RGBA"); w, h = i.size; A = np.asarray(i.getchannel("A")); l, k = nd.label(A > 90); O = nd.find_objects(l); s = nd.sum(A > 90, l, range(1, k + 1))
C = sorted((O[j][0].start > h * .45, O[j][1].start > w * .45, j) for j in range(k) if s[j] > 40000); assert len(C) == 4, C
for n, (a, b, j) in zip(sys.argv[2:6], C):
    m = l == j + 1
    for q in range(k):   # petits signes proches du corps : flocon, gouttes, traits de vent
        y, x = (O[q][0].start + O[q][0].stop) / 2, (O[q][1].start + O[q][1].stop) / 2
        if q != j and 60 < s[q] < 40000 and (y > h * .51) == a and (x > w * .5) == b and A[l == q + 1].mean() > 150: m |= l == q + 1
    p = i.copy(); p.putalpha(Image.fromarray(np.where(nd.binary_dilation(m, iterations=3), A, 0).astype("uint8"))); p = p.crop(p.getchannel("A").point(lambda v: 255 if v > 90 else 0).getbbox()); p.save(Path(__file__).parent / f"{n}.png", optimize=True); print(n, p.size)
