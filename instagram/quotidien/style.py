"""Le style valide le 26/12/2026 (voir ../charte-v2/deux_univers.py) : El Messiri + Archivo tres gras, bleu nuit, ivoire, jaune soleil, rose envol, petit logo en vraies couleurs."""
import re
from pathlib import Path
import modeles as M
V2 = Path(__file__).resolve().parents[1] / "charte-v2"
N, I, J, R = "#051F2F", "#F7F7F2", "#F6B93B", "#F3A597"   # nuit, ivoire, soleil, envol
CSS = "".join(f"@font-face{{font-family:G;font-weight:600;src:url(file://{V2}/polices/el-messiri-{a}-600-normal.woff2){u}}}" for a, u in (("arabic", ";unicode-range:U+0600-06FF"), ("latin", ""))) + ".g{font:600 100px/1 G;letter-spacing:-.025em}.k{font:800 130px/.93 A;text-transform:uppercase;letter-spacing:-.025em;white-space:nowrap}"
_p = (V2 / "logo/plume.svg").read_text("utf-8"); PLUME = _p[_p.index("<svg"):]
def page(corps, fond, h=1920): return M.page(corps, fond).replace("</style>", CSS + "</style>").replace("height:1920px", f"height:{h}px")
def bloc(s, st, cl=""): return M.bloc(s, st, cl)
def logo(st, w=130, fonce=True): return f'<img class=a src="file://{V2}/logo/logo-rose-{"sombre" if fonce else "clair"}.svg" style="width:{w}px;{st}">'
def virgule(t, c, sz):
    """La plume ne remplace qu'une vraie virgule."""
    if not t.endswith(","): return t
    s = re.sub(r"<svg ", f'<svg style="display:inline-block;height:{sz*.56:.0f}px;width:auto;margin:0 0 -{sz*.24:.0f}px {sz*.05:.0f}px" ', re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{c}"', re.sub(r'(<svg[^>]*?) (?:width|height)="[^"]*"', r"\1", re.sub(r'(<svg[^>]*?) (?:width|height)="[^"]*"', r"\1", PLUME))), count=1)
    return t[:-1] + s
def titre(a, b, y, x=64, c=J, c1=I, s1=84, s2=128, v=R): return bloc((f'<div class=g style="font-size:{s1}px;color:{c1}">{virgule(a, v, s1)}</div>' if a else "") + f'<div class=k style="font-size:{s2}px;color:{c};margin-top:6px">{b}</div>', f"left:{x}px;top:{y}px")
def photo(chemin, cadrage, st="inset:0"): return M.photo(chemin, st, cadrage)
def voile(haut=True): return f'<div class=a style="inset:0;background:{f"linear-gradient({N}CC,{N}B8 30%,{N}8C 38%,{N}00 60%)," if haut else ""}linear-gradient({N}00 70%,{N}D9 94%)"></div>'
def ciel(k, w, st, nuage=I): return M.ciel(k, w, st).replace(M.G, J).replace(M.L, nuage)
BEAU = ("soleil", "eclaircies")
def dehors(k, ph, h, ombre=True):
    """Une photo de ciel bleu un jour de pluie mentirait : le dessin du ciel sur fond nuit la remplace."""
    return photo(*ph, f"left:0;right:0;top:0;height:{h}px") + f'<div class=a style="right:0;top:0;width:620px;height:420px;background:radial-gradient(ellipse at 100% 0,{N}B8,{N}80 38%,{N}00 72%)"></div>' * ombre if k in BEAU and ph else f'<div class=a style="left:0;right:0;top:0;height:{h}px;background:{N}"></div>' + ciel(k, h * .56, f"left:{540 - h * .28:.0f}px;top:{h * .24:.0f}px")
def ligne(g, d, h, z=44, filet=I): return f'<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;height:{h}px;border-top:2px solid {filet}38"><div style="min-width:0">{g}</div><b style="font-weight:700;font-size:{z}px;white-space:nowrap">{d}</b></div>'
MASCOTTE = V2 / "mascotte"
def mascotte(pose, st): return f'<img class=a src="file://{MASCOTTE}/{pose}.png" style="{st}">'
def pose_meteo(ciel, maxi, vent):
    """Le temps du jour decide de la pose : pluie, vent fort, chaleur, froid, sinon le soleil ou les nuages."""
    return "orage" if ciel == "orage" else "pluie" if ciel in ("pluie", "averses") else "vent" if vent >= 35 else "chaud" if maxi >= 31 else "froid" if maxi <= 13 else "soleil" if ciel in BEAU else "nuage"
