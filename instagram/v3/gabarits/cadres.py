"""Les cadres Visit Djerba. Sept cadres, pour une publication sur quatre environ, et la photo pleine (nu) pour toutes les autres. Modeles tires du logo (vague, soleil, ile) et de Djerba (arche des portes). La photo garde la plus grande place, les mots sont rares.
python3 cadres.py ../pilote/images.json [ID ...] --photos DOSSIER --dest DOSSIER
fiche = {id, modele, slides: [{photo, pos, mots, fond, num}]}   modeles : vague, arche, couleur, tirage, timbre, pellicule, duo"""
import argparse, json, re, subprocess, tempfile
from pathlib import Path
import familles as F, ile, lsvg
V3 = Path(__file__).resolve().parents[1]
C, N, G, W, R = "#FBFAF6", "#051F2F", "#DE9623", "#1C6F91", "#F0705F"   # chaux, encre, or, vague, corail
ROSE = "#C2245E"; FONDS = dict(chaux=C, encre=N, **{"or": G}, vague=W, corail=R, rose=ROSE, bleu="#1F4FB0", turquoise="#1B9C93", ocre="#C97B2B")
CLAIRS = {C, G, R}; MAX = 6
CSS = """.t{font-family:A;font-weight:750;font-stretch:125%;letter-spacing:-.03em;line-height:1.02;text-wrap:balance}
.k{font-family:A;font-weight:850;font-stretch:62%;letter-spacing:-.015em;line-height:.8;text-transform:uppercase;white-space:nowrap}"""
def encre(f): return N if f in CLAIRS else C
def accent(f): return {G: C, R: C, C: G}.get(f, G)
def nb(m): return len(re.sub(r"<[^>]+>", " ", m).replace("\u00a0", "").replace(" ?", "?").split())
def ponct(t, c=G): return re.sub(r"([.?!])\s*$", rf'<span style="color:{c}">\1</span>', t)
def bloc(st, x="", cl=""): return f'<div class="a {cl}" style="{st}">{x}</div>'
def corps_(m, large, grand, mini=44):
    """Corps qui fait tenir le mot le plus long sur une ligne et la phrase sur deux."""
    k = min(grand, int(large / (.70 * max(1, len(m)))))
    return k if k >= 66 else max(mini, min(60, int(large / (.70 * max(map(len, m.split() or [""]))))))
def logo(st, f, w=132): return bloc(f"{st};width:{w}px", lsvg.svg(mono=None if f == C else encre(f)))
def ile_(f, w=74): return f'<svg viewBox="-20 -20 640 600" width="{w}" style="display:block"><path d="{ile.BODY}" fill="{accent(f) if f != C else W}"/></svg>'
def source(x):
    if x.startswith("/"): return x
    if x[0] == "@": return str(F.PH.parent.parent / f"photosV3/{x[1:]}.jpg")   # photos simples deja recadrees (hors depot)
    if x.startswith("VDM"): return str(V3 / f"mediatheque/{x}.jpg")
    return str(F.LIBRES / f"{x}.jpg") if x[0] == "c" else str(F.PH / f"{x}.jpg")
def image(x, pos, st):
    if x == "ECLIPSE":
        return bloc(st + ";background:#03101a", '<div class=a style="left:0;right:0;top:0;bottom:0;background:radial-gradient(circle at 50% 46%,#000 0 205px,#fff 208px,#fff8e6cc 214px,#dfe9f266 250px,#9fb6c42e 340px,#9fb6c400 560px),linear-gradient(#030d14,#0b2331 70%,#c9824a 100%)"></div>')
    return bloc(f"{st};background:url(file://{source(x)}) {pos if "/" in pos else pos + "/cover"}")
def flot(w, h):
    """Bord bas en vague, et les deux traits effiles du logo (or puis bleu)."""
    c = f"C{w*.70:.0f} {h+62},{w*.42:.0f} {h-128},0 {h-26}"; bord = f"M0 0H{w}V{h-84}{c}Z"
    def trait(d, e, x0=0, x1=w): return f"M0 {h-26+d}C{w*.42:.0f} {h-128+d},{w*.70:.0f} {h+62+d},{w} {h-84+d}C{w*.70:.0f} {h+62+d+e},{w*.42:.0f} {h-128+d+e},0 {h-26+d}Z"
    return bord, trait
def cadre_vague(x, pos, f, w=1016, h=1118, g=32, t=32):
    bord, trait = flot(w, h); a = accent(f); b2 = W if f in (C, G, R) else C
    if f == W: b2 = N
    return image(x, pos, f"left:{g}px;top:{t}px;width:{w}px;height:{h+10}px;clip-path:path('{bord}')") + f'<svg class=a style="left:{g}px;top:{t}px;overflow:visible" width={w} height={h}><path d="{trait(12, 17)}" fill="{a}"/><path d="{trait(36, 9)}" fill="{b2}"/></svg>'
def page(corps, f, h=1350): return F.p(corps, f).replace("</style>", CSS + f"body{{height:{h}px;color:{encre(f)}}}</style>", 1)
def pied(m, f, haut=1192):
    if m: return bloc(f"left:56px;top:{haut}px;width:780px;height:120px;display:flex;align-items:center;font-size:{corps_(m, 780, 84)}px", f"<div>{ponct(m, accent(f))}</div>", "t")
    return bloc(f"left:56px;top:{haut + 22}px;display:flex;align-items:center;gap:22px;font-size:34px;font-weight:650;font-stretch:112%", ile_(f) + "<span>@visitedjerba</span>")
# --- les modeles -------------------------------------------------------------------------------------------------
def vague(s, f): return page(cadre_vague(s["photo"], s["pos"], f) + pied(s["mots"], f) + logo("right:48px;top:1154px", f, 134), f)
def arche(s, f):
    w, h, x, y = 884, 1092, 98, 58; r = w / 2; A = lambda e: f"M{-e} {h}V{r}A{r+e} {r+e} 0 0 1 {w+e} {r}V{h}"
    o = f'<svg class=a style="left:{x}px;top:{y}px;overflow:visible" width={w} height={h}><path d="{A(22)}" fill=none stroke="{accent(f)}" stroke-width=9 /></svg>'
    corps = o + image(s["photo"], s["pos"], f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;clip-path:path('{A(0)}Z')")
    if s.get("num"): corps += bloc(f"left:56px;top:1030px;width:232px;height:232px;border-radius:50%;background:{C if f == G else G};color:{N};display:grid;place-items:center;font-size:138px;padding-bottom:6px", str(s["num"]), "t")
    m, g = s["mots"], 316 if s.get("num") else 98; l = 850 - g
    if m: corps += bloc(f"left:{g}px;top:1184px;width:{l}px;height:124px;display:flex;align-items:center;font-size:{corps_(m, l, 76)}px", f"<div>{ponct(m, accent(f))}</div>", "t")
    elif not s.get("num"): corps += pied("", f).replace("left:56px", "left:98px")
    return page(corps + logo("right:52px;top:1168px", f, 122), f)
def couleur(s, f):
    m = s["mots"]; t = re.sub(r"[.]$", "", m); k = min(400, int(985 / (.47 * max(3, len(t)))))
    if nb(m) > 1: return vague(s, f)
    c = C if f != C else N
    return page(cadre_vague(s["photo"], s["pos"], f, h=1030) + bloc(f"left:0;right:0;bottom:{46 if k > 330 else 62}px;text-align:center;font-size:{k}px;color:{c}", t, "k") + fanion(32, 32, f), f)
def fanion(d, t, f=C):
    """Le fanion : le logo en couleurs sur chaux, accroche au bord haut."""
    return bloc(f"right:{d+44}px;top:{t}px;width:168px;height:216px;background:{C};border-radius:0 0 84px 84px", bloc("left:26px;top:20px;width:116px", lsvg.svg()))
def tirage(s, f):
    a = s.get("angle", -1.6); m = s["mots"]
    q = image(s["photo"], s["pos"], "left:36px;top:36px;width:868px;height:1010px") + bloc(f"left:44px;top:1062px;width:700px;height:130px;display:flex;align-items:center;color:{N};font-size:{corps_(m, 700, 70)}px", f"<div>{ponct(m)}</div>", "t") + bloc("right:40px;top:1064px;width:104px", lsvg.svg())
    return page(bloc(f"left:70px;top:68px;width:940px;height:1214px;background:{C};transform:rotate({a}deg);box-shadow:0 26px 60px #051F2F55", q), f)
def timbre(s, f):
    m = s["mots"]; w, h, d = 960, 1230, 48; import math
    nx, ny = w // d, round(h / d); trous = "".join(f'<circle cx="{(i+.5)*w/nx:.1f}" cy="{y}" r="15"/>' for i in range(nx) for y in (0, h)) + "".join(f'<circle cx="{x}" cy="{(i+.5)*h/ny:.1f}" r="15"/>' for i in range(ny) for x in (0, w))
    corps = f'<svg class=a style="left:60px;top:60px;overflow:visible" width={w} height={h}><rect width={w} height={h} fill="{C}"/><g fill="{f}">{trous}</g></svg>'
    corps += image(s["photo"], s["pos"], "left:104px;top:104px;width:872px;height:940px") + bloc(f"left:110px;top:1070px;width:690px;height:160px;display:flex;align-items:center;color:{N};font-size:{corps_(m, 690, 84)}px", f"<div>{ponct(m)}</div>", "t") + bloc("right:112px;top:1072px;width:120px", lsvg.svg())
    return page(corps, f)
def pellicule(s, f):
    trous = lambda y: "".join(f'<div class=a style="left:{18+i*88}px;top:{y}px;width:52px;height:38px;border-radius:9px;background:{C}"></div>' for i in range(12))
    return page(trous(34) + image(s["photo"], s["pos"], "left:0;right:0;top:104px;height:980px") + trous(1116) + pied(s["mots"], N, 1200) + logo("right:52px;top:1182px", N, 116), N)
def duo(s, f):
    """Story : deux photos, la vague entre les deux, la question sur la chaux. La place du sondage reste libre dessous."""
    a, b = s["photo"], s["photo2"]; w = 1080; c1 = f"M0 0H{w}V700C740 850,430 640,0 770Z"; c2 = f"M0 90C430 -40,740 170,{w} 20V840H0Z"
    return page(image(a, s["pos"], f"left:0;top:0;width:1080px;height:860px;clip-path:path('{c1}')") + image(b, s["pos2"], f"left:0;top:1080px;width:1080px;height:840px;clip-path:path('{c2}')")
        + f'<svg class=a style="left:0;top:0" width=1080 height=1920><path d="M0 786C430 656,740 866,1080 716C740 886,430 676,0 786Z" fill="{G}"/><path d="M0 1156C430 1026,740 1236,1080 1086C740 1218,430 1010,0 1156Z" fill="{W}"/></svg>'
        + bloc(f"left:64px;top:872px;width:950px;text-align:center;font-size:96px", ponct(s["mots"]), "t") + bloc(f"right:44px;top:250px;width:168px;height:216px;background:{C};border-radius:84px", bloc("left:26px;top:34px;width:116px", lsvg.svg())), C, 1920)
def languette(h=0, k=1.0, t=56):
    """Le logo en couleurs, petit, accroche au bord droit : la seule marque d'une publication sans cadre."""
    return bloc(f"right:0;top:{t}px;width:{122*k:.0f}px;height:{136*k:.0f}px;background:{C};border-radius:{70*k:.0f}px 0 0 {70*k:.0f}px", bloc(f"left:{29*k:.0f}px;top:{17*k:.0f}px;width:{78*k:.0f}px", lsvg.svg()))
def nu(s, f):
    """Photo pleine, sans cadre : le cas normal. Le logo et les mots n'apparaissent que sur la premiere image."""
    m = s["mots"]; k = corps_(m, 860, 104, 60) if m else 0
    corps = image(s["photo"], s["pos"], "left:0;top:0;width:1080px;height:1350px")
    if m: corps += bloc("left:0;right:0;bottom:0;height:560px;background:linear-gradient(#051F2F00,#051F2F55 45%,#051F2FCC)") + bloc(f"left:60px;bottom:64px;width:880px;font-size:{k}px;color:{C}", ponct(m), "t")
    return page(corps + (languette() if s.get("premier") else ""), N)
M = dict(vague=vague, arche=arche, couleur=couleur, tirage=tirage, timbre=timbre, pellicule=pellicule, duo=duo, nu=nu)
def rendre(c):
    for i, s in enumerate(c["slides"]):
        s = {"pos": "50% 50%", "mots": "", "premier": i == 0, **s}; assert nb(s["mots"]) <= MAX, f"{c['id']} : {s['mots']}"
        yield i + 1, M[s.get("modele", c["modele"])](s, FONDS[s.get("fond", c.get("fond", "chaux"))])
# --- les Reels : calque pose sur la video ------------------------------------------------------------------------
def calque_reel(fond="encre"):
    """Lisere de chaux, logo dans une languette accrochee au bord droit, vague d'encre en bas (sous l'interface d'Instagram)."""
    f = FONDS[fond]; b = 20
    return (f'<div class=a style="left:0;top:0;right:0;bottom:0;border:{b}px solid {C};border-bottom:0"></div>'
        + bloc(f"right:0;top:236px;width:190px;height:216px;background:{C};border-radius:108px 0 0 108px", bloc("left:46px;top:32px;width:116px", lsvg.svg()))
        + f'<svg class=a style="left:0;top:1560px" width=1080 height=360><path d="M0 150C430 -10,740 230,1080 40V360H0Z" fill="{f}"/><path d="M0 142C430 -18,740 222,1080 32C740 200,430 -44,0 142Z" fill="{G}"/></svg>')
def calque_nu():
    """Reel sans cadre : l'image entiere, et la languette du logo."""
    return languette(t=250, k=1.1)
def etiquette_reel(t, style):
    """Les mots d'un Reel : bloc de chaux, typo large, ponctuation doree."""
    if style == "titre":   # Reel sans cadre : les mots poses sur l'image
        L = t.split("<br>"); k = min(104, int(800 / (.70 * max(map(len, L)))))
        return bloc("left:0;right:0;top:860px;height:760px;background:linear-gradient(#051F2F00,#051F2F8c 48%,#051F2F00)") + bloc(f"left:64px;top:{1360 - int(k * 1.08 * len(L))}px;width:880px;font-size:{k}px;line-height:1.06;color:{C}", "<br>".join(L[:-1] + [ponct(L[-1])]), "t")
    if style == "num": return bloc(f"left:64px;top:1230px;width:230px;height:230px;border-radius:50%;background:{G};color:{N};display:grid;place-items:center;font-size:136px;padding-bottom:6px", t, "t")
    h = 1080 if style == "phrase" else 330
    lignes = t.split("<br>"); n = max(map(len, lignes)); k = min(74, int(700 / (.68 * n))) if style != "lieu" else 54
    corps = "<br>".join(lignes[:-1] + [ponct(lignes[-1])])
    if style == "lieu": corps = f'<span style="display:flex;align-items:center;gap:20px">{ile_(C, 62)}{corps}</span>'
    return bloc(f"left:0;top:{h}px;background:{C};color:{N};padding:26px 44px 30px 64px;border-radius:0 28px 28px 0;font-size:{k}px;line-height:1.08", corps, "t")
def html_reel(x): return page(x, C, 1920).replace("background:" + C + "}</style>", "}</style>").replace("</style>", "body{background:transparent!important}</style>", 1)
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("json"); A.add_argument("ids", nargs="*"); A.add_argument("--photos", required=True); A.add_argument("--dest", required=True); a = A.parse_args()
    F.PH = Path(a.photos).resolve(); D = Path(a.dest).resolve(); D.mkdir(parents=True, exist_ok=True)
    L = [c for c in json.loads(Path(a.json).read_text("utf-8")) if not a.ids or c["id"] in a.ids]
    for haut in (1350, 1920):
        with tempfile.TemporaryDirectory() as t:
            for c in L:
                if (c["modele"] == "duo") != (haut == 1920): continue
                for i, h in rendre(c): Path(t, f"{c['id']}{'' if len(c['id']) == 3 and c['id'][0] == 'P' else f'-{i}'}.html").write_text(h, "utf-8")
            if list(Path(t).glob("*.html")): subprocess.run(["node", str(V3.parent / "quotidien/rendu.js"), t, str(D), str(haut)], check=True)
