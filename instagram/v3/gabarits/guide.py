"""Carrousels a partir de donnees : un fichier JSON de slides (faits sources) -> images 1080x1350.
python3 guide.py --photos DOSSIER --videos DOSSIER --dest DOSSIER FICHIER.json [ID ...]
Slide : {type, titre, texte?, lignes?, points?, photo?, pied?, fond?} ; photo = nom (c012 libre, 033 compte, /V/077.jpg video), 'WM-..' (registre)."""
import argparse, html, json, re, subprocess, tempfile
from pathlib import Path
import familles as F
from familles import C, N, G, W, b, p, ph, xy
ICI = Path(__file__).resolve().parent
def t(s):   # espaces insecables : heures, prix, distances, ponctuation double
    s = re.sub(r"(?<=\d) (?=h\b|DT|km|min|€|%|g\b|cl)|(?<=\d h) (?=\d)|(?<=\w) (?=[?!:;»])|(?<=«) ", "\u00a0", str(s)); return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(str(s), quote=False)).replace("\n", "<br>").replace("'", "’")
def taille(n, *seuils):   # (longueur max, taille) dans l'ordre
    return next((s for m, s in seuils if n <= m), seuils[-1][1])
def carte(S):
    P = S["points"]; X = [xy(q["lon"], q["lat"]) for q in P]; texte = S.get("texte") or S.get("lignes"); bas = 930 if texte else 1240
    x0, x1, y0, y1 = min(x for x, _ in X), max(x for x, _ in X), min(y for _, y in X), max(y for _, y in X)
    z = max(.60, min(1.6, 700 / max(x1 - x0, 1), (bas - 420) / max(y1 - y0, 1))); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + (675 - (260 + bas) / 2 - 20) / z
    cx = min(max(cx, 540 / z), 1900 - 540 / z); F.L.clear(); Q = []
    ox, oy = 540 - cx * z, 675 - cy * z; M = [(x * z + ox, y * z + oy) for x, y in X]; pris = []
    for i, (q, (x, y)) in enumerate(zip(P, M)):   # etiquette du cote libre
        e = t(q.get("etiquette") or q["nom"]); l = max(len(k) for k in e.split("<br>")) * 18.5; h = 40 * (e.count("<br>") + 1); boites = {"d": (x+20, y-h/2, x+26+l, y+h/2), "g": (x-26-l, y-h/2, x-20, y+h/2), "h": (x-l/2, y-26-h, x+l/2, y-18), "b": (x-l/2, y+18, x+l/2, y+26+h)}
        def cout(k):
            a = boites[k]; r = sum(max(0, min(a[2], o[2]) - max(a[0], o[0])) * max(0, min(a[3], o[3]) - max(a[1], o[1])) for o in pris + [(u-14, v-14, u+14, v+14) for j, (u, v) in enumerate(M) if j != i])
            return r + 90 * (max(0, 50 - a[0]) + max(0, a[2] - 1030) + max(0, 210 - a[1]) + max(0, a[3] - bas)) + "dghb".index(k)
        k = min(boites, key=cout); pris.append(boites[k]); F.L[str(i)] = (q["lon"], q["lat"]); Q.append((str(i), e, k))
    o = F.carte(cx, cy, z, Q, .2, [str(i) for i in range(len(P))] if S.get("trajet") else None, 34)
    if texte: o += f'<div class=a style="left:0;right:0;bottom:0;height:{1350-bas}px;background:{C}"></div>' + b(f"left:64px;top:{bas+44}px;width:380px", t(S["titre"]), "", "h3") + b(f"left:480px;right:64px;top:{bas+46}px;font-size:34px;line-height:1.36", corps(S)) + b(f"left:64px;top:{bas-52}px", F.NASA, "b s o")
    else: o += b("left:64px;right:180px;top:64px", t(S["titre"]), "b o", "h2") + b("left:64px;bottom:52px", F.NASA, "b s o")
    return p(o, N)
def corps(S):
    L = S.get("lignes") or []; return t(S.get("texte") or "") + ("<br>" if S.get("texte") and L else "") + "<br>".join(t(" : ".join(l) if isinstance(l, list) else l) for l in L)
def paire(l):
    if isinstance(l, dict): l = list(l.values())
    if isinstance(l, list): return [str(k) for k in l]
    m = re.match(r"(?:\*\*)?(.{2,42}?)(?:\*\*)? ?: (.+)$", l, re.S); return [m[1], m[2]] if m else [l]
def liste(S, sombre):
    L = [paire(l) for l in S.get("lignes") or []]; n = sum(len(" ".join(l)) for l in L) + len(S.get("texte") or "") + 45 * len(L); f = taille(n, (330, 52), (430, 46), (540, 42), (680, 38), (9999, 34)); c = "b" if sombre else ""; tr = f"{C}33" if sombre else f"{N}22"
    horaire = L and all(len(l) == 2 and len(l[0]) <= 9 for l in L)
    o = "".join(f'<div style="border-top:2px solid {tr};padding:{int(f*(.42 if S.get("photo") else .72))}px 0">' + (f'<div style="display:flex;gap:34px"><b style="font-weight:600;flex:0 0 200px">{t(l[0])}</b><span>{t(l[1])}</span></div>' if horaire else f'<b style="font-weight:600;font-size:1.08em">{t(l[0])}</b><div style="margin-top:4px">{t(" · ".join(l[1:]))}</div>' if len(l) > 1 else t(l[0])) + "</div>" for l in L)
    if S.get("texte"): o = f'<div style="margin-bottom:34px;font-size:{f}px">{t(S["texte"])}</div>' + o
    return bloc(S, f'<div style="font-size:{f}px;line-height:1.32">{o}</div>', c)
def tableau(S, sombre):
    L = [paire(l) if not isinstance(l, list) else l for l in S["lignes"]]; k = max(map(len, L)); L = [l + [""] * (k - len(l)) for l in L]; n = len(L); f = taille(n, (3, 50), (5, 42), (8, 36), (99, 34)); pad = 40 if n < 6 else 28 if n < 8 else 20
    o = "".join(f'<tr>' + "".join(f'<td style="padding:{pad}px 14px {pad}px 0;border-top:2px solid {N}1f;vertical-align:top;{"font-weight:600" if j == 0 else ""}">{t(v)}</td>' for j, v in enumerate(l)) + "</tr>" for l in L)
    return bloc(S, f'<table style="border-collapse:collapse;width:100%;font-size:{f}px;line-height:1.25">{o}</table>' + (f'<div style="margin-top:44px;font-size:38px">{t(S["texte"])}</div>' if S.get("texte") else ""), "b" if sombre else "")
def bloc(S, o, c):
    d = (b("left:64px;right:64px;bottom:48px;font-size:26px", t(S["pied"]), c + " s") if S.get("pied") else "")
    if S.get("photo"): return ph(S["photo"], S.get("pos", "50% 50%"), "left:0;right:0;top:0;height:470px") + b("left:64px;right:64px;top:516px", f'<h2 style="font-size:62px">{t(S["titre"])}</h2><div style="margin-top:30px">{o}</div>', c) + d
    return b("left:64px;right:64px;top:72px", f'<h2 style="width:900px">{t(S["titre"])}</h2><div style="margin-top:52px">{o}</div>', c) + d
def slide(S, i, n):
    k = S["type"]; sombre = S.get("fond", "chaux") == "encre"
    if k == "couverture":
        if S.get("points"): return carte({**S, "texte": None})
        return F.couv(S["photo"], t(S["titre"]), t(S.get("texte") or ""), S.get("pos", "50% 50%"), S.get("haut", False)) if S.get("photo") else p(b("left:64px;right:100px;bottom:64px", f"<h1>{t(S['titre'])}</h1><div style='margin-top:26px'>{t(S.get('texte') or '')}</div>", "b"), N)
    if k == "archive": return p(ph(S["photo"], S.get("pos", "50% 50%"), "left:0;right:0;top:120px;height:820px") + b("left:64px;top:1000px;width:900px", t(S["titre"]), "", "h2") + b("left:64px;top:1100px;width:800px", t(S["texte"])) + b("left:64px;bottom:52px", "Photo : H. Grobe, 1960, CC BY 3.0", "s"))
    if k == "carte" and S.get("points"): return carte(S)
    if k == "tableau": return p(tableau(S, sombre), N if sombre else C)
    if S.get("lignes"): return p(liste(S, sombre), N if sombre else C)
    n_ = len(S.get("texte") or ""); f = taille(n_, (170, 50), (300, 44), (9999, 38)); return p(bloc(S, f'<div style="font-size:{f}px;line-height:1.36">{t(S.get("texte") or "")}</div>', "b" if sombre else ""), N if sombre else C)
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("json"); A.add_argument("ids", nargs="*"); [A.add_argument("--" + k, required=True) for k in ("photos", "videos", "dest")]; a = A.parse_args(); F.PH = Path(a.photos).resolve(); D = Path(a.dest).resolve(); D.mkdir(parents=True, exist_ok=True)
    R = ICI.parent / "donnees/medias.json"; WM = {m["id"]: m["fichier_local"] for m in json.loads(R.read_text("utf-8"))} if R.exists() else {}
    with tempfile.TemporaryDirectory() as tmp:
        for c in json.loads(Path(a.json).read_text("utf-8")):
            if a.ids and c["id"] not in a.ids: continue
            for i, S in enumerate(c["slides"]):
                if S.get("photo") in WM: S["photo"] = WM[S["photo"]]
                Path(tmp, f"{c['id']}-{i+1}.html").write_text(slide(S, i, len(c["slides"])).replace("file:///V/", f"file://{Path(a.videos).resolve()}/"), "utf-8")
        subprocess.run(["node", str(ICI.parents[1] / "quotidien/rendu.js"), tmp, str(D), "1350"], check=True)
