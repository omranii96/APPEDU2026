#!/usr/bin/env python3
"""Reels cinematographiques, composes image par image : studio.json -> MP4 1080x1920 + piste des sources.
python3 studio.py --sources index.json --sons DOSSIER --dest DOSSIER [--brouillon] [ID ...]     python3 studio.py --verifier

Reel : {id, titre, son, bpm, phase, debut (temps musical de depart), fin (fondu de fin, 0 = la musique boucle), ambiances, scenes}
Scene : {forme, n (duree en temps de musique), plans, vers (plan qui prend tout l'ecran), vite, vers_quand, transition}
Plan : [video, debut, {cam, x, y, v, haut, bas, gauche, droite}]
  forme : plein, trois, colonnes, deux, mosaique    transition : coupe, fondu, balai-g/-d/-h/-b, zoom, volet-g/-d/-h/-b
  tourne : redresse un plan filme de travers
  cam : pousse, tire, gauche, droite, monte, descend, fixe    v : vitesse constante, ou [v0, v1] pour accelerer ou ralentir
La derniere scene {"boucle": true} reprend le premier plan juste avant son debut : la video repart sans raccord visible."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
import cv2, numpy as np
ICI = Path(__file__).resolve().parent; ECH = 2 if "--brouillon" in sys.argv else 1; W, H, FPS = 1080 // ECH, 1920 // ECH, 30      # brouillon : demi-definition, rendu quatre fois plus vite
cv2.setNumThreads(2)

def doux(t): t = min(max(t, 0.0), 1.0); return t * t * t * (t * (6 * t - 15) + 10)      # courbe d'acceleration douce
def sortie(t): t = min(max(t, 0.0), 1.0); return 1 - (1 - t) ** 4
def temps(M, n): return round(n * 60 / M["bpm"] * FPS)

FORMES = {
    "plein": [(0, 0, W, H)],
    "trois": [(0, i * H // 3, W, H // 3) for i in range(3)],
    "deux": [(0, i * H // 2, W, H // 2) for i in range(2)],
    "colonnes": [(i * W // 3, 0, W // 3, H) for i in range(3)],
    "mosaique": [tuple(k // ECH for k in r) for r in ((0, 0, 540, 800), (540, 0, 540, 560), (0, 800, 540, 560), (540, 560, 540, 800), (0, 1360, 1080, 560))],
}

def etapes(M):
    """Duree de chaque scene en images, calee sur les temps sans derive."""
    b, t = [0], 0
    for s in M["scenes"]: t += s["n"]; b.append(temps(M, t))
    return [y - x for x, y in zip(b, b[1:])]

def avance(o, n):
    """Position dans la source (secondes) pour chaque image de sortie, selon la vitesse demandee."""
    v = o.get("v", 1); v0, v1 = v if isinstance(v, list) else (v, v)
    return np.concatenate([[0], np.cumsum([(v0 + (v1 - v0) * doux((i + .5) / max(n - 1, 1))) / FPS for i in range(n - 1)])])

def sources(M):
    """Tous les extraits employes : (video, debut, fin)."""
    D, L = etapes(M), []
    for i, s in enumerate(M["scenes"]):
        for v, a, *o in plans(M, i, D): L.append((v, round(a, 2), round(a + float(avance(o[0] if o else {}, D[i])[-1]), 2)))
    return L

def plans(M, i, D):
    s = M["scenes"][i]
    if not s.get("boucle"): return s["plans"]
    v, a, *o = M["scenes"][0]["plans"][0]; o = {k: x for k, x in (o[0] if o else {}).items() if k not in ("cam", "v")}
    return [[v, a - D[i] / FPS, {**o, "cam": "rejoint"}]]

def verifier(R, index=None):
    """Rend les defauts : variete, duree, part de plein ecran, extraits jamais repris d'un Reel a l'autre."""
    E, pris, formes = [], [], {}
    for M in R:
        D = etapes(M); ou = M["id"] + " : "; d = sum(D) / FPS; S = sources(M); V = {v for v, *_ in S}
        if not 15 <= d <= 35: E.append(ou + f"dure {d:.1f} s")
        if not 8 <= len(V) <= 15: E.append(ou + f"{len(V)} videos au lieu de 8 a 15")
        if not M.get("son"): E.append(ou + "pas de musique")
        p = sum(n for n, s in zip(D, M["scenes"]) if s["forme"] == "plein") / sum(D)
        if p < .6: E.append(ou + f"seulement {p:.0%} de plein ecran")
        f = tuple((s["forme"], s["n"], s.get("transition", "coupe")) for s in M["scenes"])
        for j, g in formes.items():
            if f == g: E.append(ou + f"meme montage que {j}")
        formes[M["id"]] = f
        for n, (v, a, b) in enumerate(S):
            if a < 0: E.append(ou + f"{v} commence avant zero")
            if index and v not in index: E.append(ou + f"source inconnue {v}"); continue
            if index and b > index[v]["d"] - .03: E.append(ou + f"{v} trop court pour {a} a {b} s")
            if index and any(a + .06 < k < b - .06 for k in index[v]["c"]): E.append(ou + f"{v} : une coupe d'origine tombe entre {a} et {b} s")
            for j, m, w, c, e in pris:
                if v == w and a < e - .02 and c < b - .02: E.append(ou + f"passage deja pris par {j} : {v} a {a} s")
            pris.append((M["id"], n, v, a, b))
    return E

class Plan:
    """Un extrait charge en memoire, rendu dans un rectangle avec mouvement de camera et ralenti par flux optique."""
    def __init__(s, chemin, debut, o, n):
        s.o, s.n = o, n; s.pos = avance(o, n)
        q = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,avg_frame_rate", "-of", "json", chemin], capture_output=True, text=True).stdout)["streams"][0]
        s.w, s.h = q["width"], q["height"]; tour = "transpose=2," if o.get("tourne") else ""; s.w, s.h = (s.h, s.w) if tour else (s.w, s.h); a, b = map(int, q["avg_frame_rate"].split("/")); s.fps = min(a / max(b, 1), 60) or 30
        k = min(1, W / min(s.w, s.h)); s.w, s.h = int(s.w * k) // 2 * 2, int(s.h * k) // 2 * 2
        r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{max(debut, 0):.3f}", "-i", chemin, "-t", f"{s.pos[-1] + .12:.3f}", "-an", "-vf", f"{tour}scale={s.w}:{s.h}:flags=area,fps={s.fps:.4f}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True).stdout
        s.f = np.frombuffer(r, np.uint8).reshape(-1, s.h, s.w, 3); assert len(s.f), f"{chemin} : rien a {debut} s"
        s.flux = {}; e = s.f[:: max(1, len(s.f) // 5)][:, ::8, ::8]
        lab = cv2.cvtColor(e.reshape(-1, e.shape[2], 3), cv2.COLOR_BGR2LAB).astype(np.float32); s.m, s.e = lab.mean((0, 1)), lab.std((0, 1))
        s.table = None
    def accorder(s, m, e, force):
        """Rapproche lumiere et teinte de la moyenne du Reel, sans ecraser le caractere du plan."""
        s.dl = float(np.clip((m[0] - s.m[0]) * force, -16, 16)); s.ga = float(np.clip(1 + (e[0] / max(s.e[0], 1) - 1) * force, .9, 1.14))
        s.da, s.db = (float(np.clip((m[c] - s.m[c]) * force * .7, -6, 6)) for c in (1, 2))
    def image(s, i):
        p = s.pos[i] * s.fps; j = min(int(p), len(s.f) - 1); r = float(p - int(p)); v = s.o.get("v", 1); lent = (min(v) if isinstance(v, list) else v) < .95
        if not lent or r < .06 or j + 1 >= len(s.f): return s.f[min(int(round(p)), len(s.f) - 1)]
        A, B = s.f[j], s.f[j + 1]
        if j not in s.flux:
            g = [cv2.cvtColor(cv2.resize(x, (s.w // 3, s.h // 3), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for x in (A, B)]
            d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST).calc(g[0], g[1], None); s.flux = {j: cv2.resize(d, (s.w, s.h)) * 3}
        d = s.flux[j]; y, x = np.mgrid[0:s.h, 0:s.w].astype(np.float32)
        a = cv2.remap(A, x - d[..., 0] * r, y - d[..., 1] * r, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = cv2.remap(B, x + d[..., 0] * (1 - r), y + d[..., 1] * (1 - r), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return cv2.addWeighted(a, 1 - r, b, r, 0)
    def dessine(s, i, w, h, zoom=1.0):
        """Recadre pour remplir w x h en gardant le sujet (x, y) dans le champ."""
        o = s.o; t = i / max(s.n - 1, 1); y0, y1, x0, x1 = o.get("haut", 0) * s.h, o.get("bas", 1) * s.h, o.get("gauche", 0) * s.w, o.get("droite", 1) * s.w
        cam = o.get("cam", "pousse"); z, dx, dy = 1.0, 0, 0; k = doux(t) * .5 + t * .5
        if cam == "pousse": z = 1 + .09 * k
        elif cam == "tire": z = 1.09 - .09 * k
        elif cam == "rejoint": z = 1.0
        elif cam in ("gauche", "droite"): z, dx = 1.08, (k - .5) * (-1 if cam == "gauche" else 1)
        elif cam in ("monte", "descend"): z, dy = 1.08, (k - .5) * (-1 if cam == "monte" else 1)
        z *= zoom; e = max(w / (x1 - x0), h / (y1 - y0)) * z; cw, ch = w / e, h / e; lx, ly = (x1 - x0) - cw, (y1 - y0) - ch
        cx = x0 + lx * min(max(o.get("x", .5) + (dx if lx > 0 else 0) * min(1, (x1 - x0) * .07 / max(lx, 1)), 0), 1); cy = y0 + ly * min(max(o.get("y", .5) + (dy if ly > 0 else 0) * min(1, (y1 - y0) * .07 / max(ly, 1)), 0), 1)
        return cv2.warpAffine(s.image(i), np.float32([[e, 0, -cx * e], [0, e, -cy * e]]), (w, h), flags=cv2.INTER_CUBIC if e > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    def couleur(s, im):
        if s.table is None:
            x = np.arange(256, dtype=np.float32); s.table = [np.clip((x - 128) * s.ga + 128 + s.dl * (1 - np.abs(x - 128) / 150), 0, 255).astype(np.uint8), np.clip(x + s.da, 0, 255).astype(np.uint8), np.clip(x + s.db, 0, 255).astype(np.uint8)]
        l = cv2.cvtColor(im, cv2.COLOR_BGR2LAB); return cv2.cvtColor(cv2.merge([cv2.LUT(c, t) for c, t in zip(cv2.split(l), s.table)]), cv2.COLOR_LAB2BGR)

def look():
    """Etalonnage commun : contraste en S leger, ombres un peu froides, hautes lumieres un peu chaudes."""
    x = np.linspace(0, 1, 256); c = x - .045 * np.sin(2 * np.pi * x)
    o, h = (1 - x) ** 2, x ** 2
    return [np.clip((c + d) * 255, 0, 255).astype(np.uint8) for d in (.016 * o - .022 * h, .005 * o + .002 * h, -.012 * o + .016 * h)]
LOOK = look()
Y, X = np.mgrid[-1:1:H * 1j, -1:1:W * 1j]; VIGNETTE = cv2.merge([(1 - .16 * np.clip((X ** 2 * .7 + Y ** 2 * .8) - .45, 0, 1)).astype(np.float32)] * 3); del X, Y

class Scene:
    def __init__(s, sc, P, n): s.s, s.P, s.n, s.fond = sc, P, n, None
    def image(s, i, zoom=1.0):
        R = FORMES[s.s["forme"]]; i = min(max(i, 0), s.n - 1)
        if s.s["forme"] == "plein": return s.P[0].couleur(s.P[0].dessine(i, W, H, zoom))
        T = s.s.get("fond", (12, 14, 18)); im = s.fond.copy() if s.fond is not None else np.full((H, W, 3), T, np.uint8); vers = s.s.get("vers"); q = s.s.get("vers_quand", .6); e = doux((i / s.n - q) / (.86 - q)) if vers is not None else 0
        ordre = [j for j in range(len(R)) if j != vers] + ([vers] if vers is not None else [])
        for j in ordre:
            x, y, w, h = R[j]; retard = s.s.get("ordre", list(range(len(R))))[j] * s.s.get("decale", 4); k = 1.0 if s.s.get("pose") else sortie((i - retard) / 13)
            if j == vers and e > 0: x, y, w, h = (round(a + (b - a) * e) for a, b in zip((x, y, w, h), (0, 0, W, H)))
            if k <= .004: continue
            c = s.P[j].couleur(s.P[j].dessine(i, w, h, 1.12 - .12 * k))
            # revelation : la zone s'ouvre dans le sens de lecture de la forme
            g = max(1, round((w if h <= w else h) * k)); sens = -1 if j % 2 else 1
            if h <= w: im[y:y + h, x:x + g] = c[:, :g] if sens > 0 else im[y:y + h, x:x + g];
            if h <= w and sens < 0: im[y:y + h, x + w - g:x + w] = c[:, w - g:]
            if h > w:
                if sens > 0: im[y:y + g, x:x + w] = c[:g]
                else: im[y + h - g:y + h, x:x + w] = c[h - g:]
        if vers is None or e == 0:      # filet tres fin entre les zones, il se trace avec elles et disparait quand un plan s'agrandit
            for j in ordre:
                x, y, w, h = R[j]; k = 1.0 if s.s.get("pose") else sortie((i - s.s.get("ordre", list(range(len(R))))[j] * s.s.get("decale", 4)) / 13); f = 2 // ECH
                if k > .004 and y: im[y - f:y + f, x:x + round(w * k)] = (236, 240, 244)
                if k > .004 and x: im[y:y + round(h * k), x - f:x + f] = (236, 240, 244)
        return im

def flou(im, dx, dy):
    n = int(max(abs(dx), abs(dy)))
    if n < 3: return im
    return cv2.blur(im, (n | 1, 1) if abs(dx) > abs(dy) else (1, n | 1))

LONGUEUR = dict(coupe=0, fondu=14, zoom=12, balai=10, volet=16)
def raccord(nom, A, B, t):
    """Image de transition, t de 0 a 1. A et B rendent une image avec un zoom donne."""
    g, _, sens = nom.partition("-"); k = doux(t)
    if g == "fondu": return cv2.addWeighted(A(1), 1 - k, B(1), k, 0)
    if g == "zoom":
        a, b = A(1 + .55 * k), B(1 + .30 * (1 - k)); v = np.sin(np.pi * t); im = cv2.addWeighted(a, 1 - k, b, k, 0)
        if v < .15: return im
        som = im.astype(np.float32)
        for z in (1.02, 1.04, 1.06): som += cv2.warpAffine(im, np.float32([[1 + (z - 1) * v, 0, -W / 2 * (z - 1) * v], [0, 1 + (z - 1) * v, -H / 2 * (z - 1) * v]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        return (som / 4).astype(np.uint8)
    s = -1 if sens in ("g", "h") else 1; horizontal = sens in ("g", "d"); L = W if horizontal else H
    if g == "balai":
        d = int(round(L * k)); vit = L * (doux(min(t + .05, 1)) - doux(max(t - .05, 0))) * .8; a, b = A(1), B(1); im = np.empty_like(a)
        if horizontal:
            if s < 0: im[:, :W - d], im[:, W - d:] = a[:, d:], b[:, :d]
            else: im[:, d:], im[:, :d] = a[:, :W - d], b[:, W - d:]
        elif s < 0: im[:H - d], im[H - d:] = a[d:], b[:d]
        else: im[d:], im[:d] = a[:H - d], b[H - d:]
        return flou(im, vit if horizontal else 0, 0 if horizontal else vit)
    # volet : le nouveau plan se decouvre derriere un bord tres doux, comme derriere un mur ou un palmier
    d = np.linspace(0, 1, L, dtype=np.float32); d = d if s > 0 else d[::-1]; m = np.clip((k * 1.35 - d) / .35, 0, 1); m = (m[None, :, None] if horizontal else m[:, None, None])
    return (A(1) * (1 - m) + B(1) * m).astype(np.uint8)

def monter(M, index, sons, dest, brouillon=False):
    D = etapes(M); N = sum(D); n0 = len(M["scenes"]); T = [s.get("transition", "coupe") for s in M["scenes"]]   # transition vers la scene suivante
    marge = [LONGUEUR[t.split("-")[0]] // 2 for t in T]; marge[-1] = 0; stats = []
    dest.mkdir(parents=True, exist_ok=True); muet = dest / f"{M['id']}-muet.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast" if brouillon else "medium", "-crf", "24" if brouillon else "20", "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-threads", "3", str(muet)], stdin=subprocess.PIPE)
    ech = [Plan(index[v]["p"], a, {**(o[0] if o else {}), "v": 1}, 2) for i in range(n0) for v, a, *o in plans(M, i, D)]
    m, e = np.mean([x.m for x in ech], 0), np.mean([x.e for x in ech], 0); m[0] = np.clip(m[0], 118, 142); del ech
    logo = calque(M, dest); grain = np.random.default_rng(7).normal(0, 2.1, (H + 64, W + 64)).astype(np.float32)
    def charge(i):
        # chaque scene deborde un peu de chaque cote pour nourrir les transitions
        av, ap = marge[i - 1] if i else 0, marge[i]; P = []
        for v, a, *o in plans(M, i, D):
            o = o[0] if o else {}; vit = o.get("v", 1); v0 = vit[0] if isinstance(vit, list) else vit
            C = [0] + [c for c in index[v]["c"]] + [index[v]["d"]]; tot_ = float(avance(o, D[i])[-1]); g0, g1 = max(c for c in C if c <= a + .06) + .07, min([c for c in C if c >= a + tot_ - .06] or [index[v]["d"]]) - .07; av2 = max(0, min(av, int((a - g0) / max(v0, .1) * FPS))); x = Plan(index[v]["p"], a, o, D[i]); q = av2 > 0
            v1 = vit[1] if isinstance(vit, list) else vit; fin = a + float(x.pos[-1]); ap2 = max(0, min(ap, int((g1 - fin) / max(v1, .1) * FPS))); r = ap2 > 0
            # une seule suite d'images : avant + scene + apres
            if q or r:
                f0 = a - (av2 * v0 / FPS if q else 0); pos = np.concatenate([[k * v0 / FPS for k in range(av2)] if q else [], x.pos + (a - f0), [x.pos[-1] + (a - f0) + (k + 1) * v1 / FPS for k in range(ap2)] if r else []])
                big = Plan.__new__(Plan); big.__dict__.update(x.__dict__); tot = Plan(index[v]["p"], f0, {**o, "v": 1}, max(2, int(pos[-1] * FPS) + 3)); big.f, big.pos, big.flux = tot.f, pos, {}; big.n = len(pos); big.dec = av2 if q else 0; x = big
            else: x.dec = 0
            x.accorder(m, e, M.get("accord", .45)); P.append(x)
        S = Scene(M["scenes"][i], P, D[i] + marge[i]); S.dec = [x.dec for x in P]; return S
    def rend(S, k, zoom=1.0):
        """Image k de la scene (peut etre negative pendant la transition d'entree)."""
        if S.s["forme"] == "plein": x = S.P[0]; return x.couleur(x.dessine(min(max(k + x.dec, 0), x.n - 1), W, H, zoom))
        for x in S.P:
            if x.dec: x.pos, x.n, x.dec = x.pos[x.dec:], x.n - x.dec, 0
        return S.image(k, zoom)
    A = charge(0); B = None; t = 0; deb = 0
    for i in range(n0):
        d = D[i]; ap = marge[i]
        for k in range(d):
            rest = d - k
            if ap and rest <= ap:                                   # premiere moitie de la transition
                B = B or charge(i + 1); u = (ap - rest + .5) / (2 * ap); im = raccord(T[i], lambda z: rend(A, k, z), lambda z: rend(B, -rest, z), u)
            elif i and marge[i - 1] and k < marge[i - 1]:            # seconde moitie
                b = marge[i - 1]; u = (b + k + .5) / (2 * b); im = raccord(T[i - 1], lambda z: rend(Z, D[i - 1] + k, z), lambda z: rend(A, k, z), u)
            else: im = rend(A, k)
            im = cv2.merge([cv2.LUT(c, l) for c, l in zip(cv2.split(im), LOOK)]); f = im.astype(np.float32)
            g = f.mean(2, keepdims=True); f = g + (f - g) * M.get("sat", 1.06)
            f *= VIGNETTE; y, x = (t * 37) % 64, (t * 53) % 64; f += grain[y:y + H, x:x + W, None]
            a, b = logo[1]
            if a <= t < b: q = logo[0]; al = q[..., 3:] * min(1, (t - a) / 10, (b - t) / 10); f = f * (1 - logo[2] * min(1, (t - a) / 10, (b - t) / 10)) * (1 - al) + q[..., :3] * al
            p.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes()); t += 1
        if i + 1 < n0 and M["scenes"][i + 1]["forme"] != "plein": fond_ = rend(A, d - 1)
        else: fond_ = None
        Z = A; A = B or (charge(i + 1) if i + 1 < n0 else None); B = None
        if A is not None and T[i] == "coupe": A.fond = fond_
    p.stdin.close(); assert p.wait() == 0
    sonoriser(M, muet, sons, dest / f"{M['id']}.mp4", N, D); muet.unlink()
    (dest / f"{M['id']}.json").write_text(json.dumps(dict(id=M["id"], titre=M["titre"], duree=round(N / FPS, 2), musique=M["credit_son"], extraits=[dict(video=v, fichier=Path(index[v]["p"]).name, de=a, a=b) for v, a, b in sources(M)]), ensure_ascii=False, indent=1), "utf-8")
    return f"{M['id']} {N / FPS:.1f} s, {len(D)} scenes, {len({v for v, *_ in sources(M)})} videos"

def calque(M, dest):
    """Le logo seul, petit, pose sur le dernier tiers et disparu avant la boucle."""
    sys.path.insert(0, str(ICI.parent / "gabarits")); import charte as K, style as S
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / "l.html").write_text(K.html_reel(S.logo("left:452px;top:300px", 176, M.get("logo_sombre", True))), "utf-8")
        (d / "l.js").write_text("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://%s/l.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/l.png',omitBackground:true});await b.close()})()" % (d, d))
        subprocess.run(["node", str(d / "l.js")], check=True, capture_output=True); q = cv2.imread(str(d / "l.png"), cv2.IMREAD_UNCHANGED).astype(np.float32); q[..., 3] /= 255; q = cv2.resize(q, (W, H), interpolation=cv2.INTER_AREA)
    ombre = cv2.GaussianBlur(cv2.dilate(q[..., 3], np.ones((25 // ECH, 25 // ECH))), (0, 0), 60 / ECH); ombre = ombre[..., None] / max(ombre.max(), 1e-6) * .3   # voile doux : le logo reste lisible sur un ciel clair
    N = sum(etapes(M)); return q, (N - 78, N - 16), ombre

def sonoriser(M, muet, sons, sortie_, N, D):
    """Musique calee sur le premier temps, nappes d'ambiance (entree avant l'image), niveau -14 LUFS."""
    d = N / FPS; t0 = M.get("phase", 0) + M.get("debut", 0) * 60 / M["bpm"]; fin = M.get("fin", .8); E = ["-i", str(muet), "-ss", f"{t0:.3f}", "-t", f"{d:.3f}", "-i", str(sons / M["son"])]
    F = [f"[1:a]aresample=48000,aformat=channel_layouts=stereo,afade=in:d=0.02" + (f",afade=out:st={d - fin:.2f}:d={fin}" if fin else "") + "[m]"]; L = ["[m]"]; b = np.cumsum([0] + D) / FPS
    for k, (f, i, j, db) in enumerate(M.get("ambiances", [])):
        a, z = max(0, b[i] - .35), min(d, b[j] + .45); E += ["-stream_loop", "-1", "-t", f"{z - a:.2f}", "-i", str(sons / f)]
        F.append(f"[{k + 2}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,afade=in:d=0.4,afade=out:st={z - a - .5:.2f}:d=0.5,adelay={int(a * 1000)}:all=1[a{k}]"); L.append(f"[a{k}]")
    F.append("".join(L) + f"amix=inputs={len(L)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[s]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *E, "-filter_complex", ";".join(F), "-map", "0:v", "-map", "[s]", "-t", f"{d:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(sortie_)], check=True)

if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("ids", nargs="*"); A.add_argument("--sources"); A.add_argument("--sons"); A.add_argument("--dest"); A.add_argument("--brouillon", action="store_true"); A.add_argument("--verifier", action="store_true"); a = A.parse_args()
    R = json.loads((ICI / "studio.json").read_text("utf-8")); index = json.loads(Path(a.sources).read_text("utf-8")) if a.sources else None; E = verifier(R, index)
    if E: sys.exit("\n".join(E))
    if a.verifier: sys.exit(print(len(R), "Reels, tous differents") or 0)
    for M in R:
        if not a.ids or M["id"] in a.ids: print(monter(M, index, Path(a.sons), Path(a.dest), a.brouillon), flush=True)
