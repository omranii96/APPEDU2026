"""Identite V3 : une plume rose (virgule des titres, signature des photos, brique des fonds). python3 signature.py && node signature.js"""
import math, random
import identite as D, charte as C
from logo_couleurs import logo
from logo_final import CLAIR, BLANC
N, W, B, J, R = D.N, D.W, D.B, D.J, D.R; CO = "#D9503F"; page, at, pages = D.page, D.at, D.pages; pages.clear()
PL = "M52 2C88 4 106 40 92 76C80 106 46 128 4 138C30 114 38 94 30 70C20 40 22 2 52 2Z"; NERF = "M63 30C74 62 60 98 22 127C68 104 84 66 63 30Z"
def plume(h, c, st="", nerf=True): return f'<svg viewBox="0 0 104 142" style="height:{h}px;{st}"><path fill-rule="evenodd" fill="{c}" d="{PL}{NERF if nerf else ""}"/></svg>'
def semis(items, w, h): return f'<svg viewBox="0 0 {w} {h}" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px">' + "".join(f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.3f}) translate(-52 -70)" fill="{c}" d="{PL}"/>' for x, y, a, s, c in items) + "</svg>"
# --- quatre fonds, une seule brique ----------------------------------------------------------------------------
def envol(w, h, k=1): p = 150 * k; return R, semis([(x * p + (y % 2) * p / 2, y * p * .82, 24, .62 * k, "#EF9486") for y in range(-1, int(h / p / .82) + 2) for x in range(-1, int(w / p) + 2)], w, h)
def lagune(w, h, k=1): p = 150 * k; return B, semis([(x * p + (y % 2) * p / 2, y * p * .56, 78 if y % 2 else 78, .6 * k, "#2F76BC") for y in range(-1, int(h / p / .56) + 2) for x in range(-1, int(w / p) + 2)], w, h)
def rosace(w, h, k=1, cx=.62, cy=.62):
    L = [];  x0, y0 = w * cx, h * cy
    for i in range(14):
        r = (120 + i * 128) * k; n = 8 + i * 7
        L += [(x0 + r * math.cos(2 * math.pi * (j + i * .5) / n), y0 + r * math.sin(2 * math.pi * (j + i * .5) / n), 360 * (j + i * .5) / n - 118, .62 * k, "#F9C650") for j in range(n)]
    return J, semis([q for q in L if -80 < q[0] < w + 80 and -80 < q[1] < h + 80], w, h)
def nuit(w, h, k=1):
    g, L = random.Random(7), []
    for _ in range(4000):
        x, y = g.uniform(0, w), g.uniform(0, h)
        if all((x - a) ** 2 + (y - b) ** 2 > (135 * k) ** 2 for a, b, *_ in L): L.append((x, y, g.choice((-30, 10, 40, 75)), g.choice((.2, .28, .4)) * k, "#17384C"))
    return N, semis(L, w, h)
# --- la typographie : un titre, une virgule-plume, deux lignes ---------------------------------------------------
def titre(a, b, sz, c=N, v=CO, st=""): return f'<div class=m style="font-size:{sz}px;line-height:.92;color:{c};{st}">{a}{plume(sz*.56, v, f"margin:0 0 -{sz*.24:.0f}px {sz*.05:.0f}px", sz > 70)}<br>{b}</div>'
POS = "position:absolute;left:56px;top:60px"
def carre(fond, s): f, m = fond(1000, 1270); return D.cadre(f, m + s)
def haut(fond, s): f, m = fond(1080, 1920); return f'<div style="position:absolute;inset:0;background:{f}">{m}{s}</div>'
def envolee(): return f'<svg viewBox="0 0 1080 1350" style="position:absolute;inset:0">' + "".join(f'<g transform="translate({x} {y}) rotate({a}) scale({s}) translate(-52 -70)"><path fill-rule="evenodd" fill="{R}" d="{PL}{NERF}"/></g>' for x, y, a, s in ((936, 1196, 24, 1.2), (806, 1236, 24, .82), (962, 1044, 24, .7))) + "</svg>"
def photo(n, pos, t=None, c=W, v=R): return C.ph(n, "position:absolute;inset:40px", pos) + envolee() + (titre(*t, 164, c, v, "position:absolute;left:96px;top:100px") if t else "")
j1 = carre(rosace, titre("Aujourd’hui,"[:-1], "tout Djerba", 164, N, CO, POS) + logo(D.NOIR, "position:absolute;width:300px;right:56px;bottom:56px"))
j2 = carre(lagune, titre("Dehors", "grand soleil", 164, W, R, POS) + D.soleil(640, 56, 440) + D.T("18°", 300, "left:150px;top:640px") + D.soleil(330, 640, 850, "#FBD06F") + D.T("16°", 150, "left:702px;top:955px") + D.X("Demain", 42, "left:716px;top:780px", W, 600) )
j3 = carre(nuit, titre("Cette nuit", "les pharmacies", 142, W, R, POS) + D.liste(D.PH, 172, W, 440, 50) + D.X("Appelle avant de te déplacer.", 38, "left:56px;bottom:52px", W))
j4 = carre(envol, titre("Aujourd’hui", "les départs", 164, N, CO, POS) + D.liste(D.VO, 134, N, 420, 48))
f1 = carre(envol, D.flamant(850, "left:110px;top:372px") + titre("Djerba", "côté lagune", 164, N, CO, POS))
f2 = carre(lagune, D.ileph("VDM-P006", 930, "left:35px;top:400px", -250, -20, 960) + titre("Tout autour", "la mer", 164, W, R, POS))
s1 = haut(lagune, titre("Dehors", "grand soleil", 150, W, R, "position:absolute;left:88px;top:262px") + D.soleil(900, 90, 640) + D.T("18°", 420, "left:220px;top:920px") + D.X("Samedi 26 décembre", 46, "left:92px;top:556px", W, 500))
def sem(): return "".join(f'<div style="position:absolute;left:88px;right:88px;top:{580+i*143}px;height:143px;display:flex;align-items:center;border-top:2px solid {N}40"><div style="flex:1"><span style="font-size:52px;font-weight:600">{a}</span></div><span style="font-size:42px;font-weight:500;margin-right:40px">{"Ciel voilé" if "voilé" in b else "Grand soleil"}</span><span class=m style="font-size:84px;line-height:1;width:130px;text-align:right">{c}</span></div>' for i, (a, b, c, _) in enumerate(D.SE))
s2 = haut(rosace, titre("Cette semaine", "du beau temps", 138, N, CO, "position:absolute;left:88px;top:262px") + sem())
s3 = haut(nuit, titre("Cette nuit", "les pharmacies", 134, W, R, "position:absolute;left:88px;top:262px") + '<div style="position:absolute;left:32px;right:32px;top:0">' + D.liste(D.PH, 200, W, 640, 56) + "</div>")
s4 = C.ph("c069", "position:absolute;inset:0;background-color:#000", "56% 100%", "auto 66%") + titre("À Guellala", "la terre tourne", 140, W, R, "position:absolute;left:88px;top:262px")
s5 = haut(envol, D.flamant(930, "left:110px;top:660px") + titre("Allez", "à bientôt", 170, N, CO, "position:absolute;left:88px;top:262px"))
# --- document --------------------------------------------------------------------------------------------------
def fondp(f, w=1600, h=1000, k=1): c, m = f(w, h, k); return c, m
h2 = lambda a, b=None, c=N, v=CO: at("left:92px;top:80px", titre(a, b, 92, c, v) if b else f'<div class=m style="font-size:92px;line-height:.95;color:{c}">{a}</div>')
txt = lambda st, s, z=26: at(f"{st};font-size:{z}px;line-height:1.5", s)
c, m = fondp(envol); page(m + D.flamant(800, "left:740px;top:70px") + at("left:92px;bottom:92px", titre("On sait", "c’est Djerba", 170)), c)
page(h2("Ce que j’ai remis en cause") + at("left:92px;right:92px;top:240px", "".join(f'<div style="display:grid;grid-template-columns:400px 1fr;gap:50px;border-top:2px solid {N}30;padding:26px 0 28px;font-size:27px;line-height:1.45"><b style="font-size:33px;line-height:1.25">{a}</b><span>{b}</span></div>' for a, b in (("Le logo comme signature", "Trop de détails en petit. Il signe seulement le début du carrousel et la photo de profil."), ("Le cadre rose tout seul", "Efficace, mais n’importe qui peut le copier. Je le garde et je lui ajoute la plume."), ("Six fonds différents", "Trop pour qu’on les retienne. Il en reste quatre, toujours les mêmes."), ("« Djerba, côté… » partout", "Lassant au bout d’un mois, et il faut lire le nom. C’est la virgule qui devient la signature, avec n’importe quel titre."), ("Le soleil, la vague et le palmier géants", "Tous les comptes de voyage en ont. Je garde le flamant et la forme de l’île.")))), W)
page(at("left:92px;top:70px;width:520px;height:860px;background:" + R, plume(560, CO, "position:absolute;left:62px;top:150px")) + at("left:690px;top:80px;width:820px", f'<div class=m style="font-size:80px;line-height:.95">Une plume du flamant</div>') + txt("left:690px;top:215px;width:800px", "Une seule petite forme rose, tirée de votre oiseau. Elle a trois métiers.", 30)
    + at("left:690px;top:410px;width:818px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px;font-size:24px;line-height:1.45", f'<div><div style="height:290px;background:#fff;display:grid;place-items:center"><div>{titre("Ici", "la mer", 88)}</div></div><b style="display:block;margin-top:18px;font-size:29px">Virgule</b>dans tous les titres</div><div><div style="height:290px;overflow:hidden;position:relative"><div style="position:absolute;right:0;bottom:0">{D.post(photo("c172", "50% 50%"), .55).replace("<div class=vue", "<div class=vue").replace("overflow:hidden", "overflow:hidden", 1)}</div></div><b style="display:block;margin-top:18px;font-size:29px">Signature</b>au coin des photos</div><div><div style="height:290px;position:relative;overflow:hidden;background:{B}">{lagune(300, 290, .55)[1]}</div><b style="display:block;margin-top:18px;font-size:29px">Brique</b>de tous les fonds</div>'), W)
page(at("left:92px;top:76px", titre("Cette nuit", "les pharmacies", 190)) + at("left:92px;top:470px;width:1416px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:34px 40px", "".join(titre(a, b, 74) for a, b in (("Djerba", "côté lagune"), ("Dehors", "grand soleil"), ("À Guellala", "la terre tourne"), ("Aujourd’hui", "les départs"), ("Le dimanche", "le souk")))
    + f'<div class=m dir=rtl style="font-size:80px;line-height:1.1;text-align:left">جربة{plume(44, CO, "transform:rotate(180deg);margin:0 8px -4px 0", False)}<br>جزيرة الأحلام</div>') + txt("left:92px;bottom:64px;width:1380px", "Toujours deux lignes, toujours une virgule rose, toujours en haut à gauche. El Messiri en gras pour les titres, Archivo pour les horaires et les numéros. En arabe, la virgule se retourne : la plume aussi.", 25), W)
def pan(f, a, b, c, v):
    k, m = f(400, 1000, .8); return f'<div style="position:relative;overflow:hidden;background:{k};color:{c}">{m}<div style="position:absolute;left:34px;top:80px" class=m><span style="font-size:76px;line-height:1">{a}</span></div><div style="position:absolute;left:34px;bottom:60px;right:30px;font-size:27px;line-height:1.4;font-weight:600">{b}</div></div>'
page(at("inset:0;display:grid;grid-template-columns:repeat(4,1fr)", pan(envol, "Envol", "Nature, vols,<br>rencontres", N, CO) + pan(lagune, "Lagune", "Mer, plages,<br>météo du jour", W, R) + pan(rosace, "Soleil", "Accueil du jour,<br>météo de la semaine", N, CO) + pan(nuit, "Nuit", "Soirées,<br>pharmacies", W, R)))
rang = lambda P, k, h, g: f'<div style="display:flex;gap:{g}px">' + "".join(D.post(p, k, 1080, h) for p in P) + "</div>"
page(h2("Les publications") + at("left:92px;top:290px", rang([photo("c161", "50% 50%"), photo("c160", "56% 50%"), f1, f2], .3085, 1350, 27)) + txt("left:92px;top:770px;width:1300px", "Sur une photo, pas de logo : le cadre rose perd ses plumes dans le coin, et c’est signé."), W)
page(h2("Chaque jour", "le carrousel") + at("left:92px;top:340px", rang([j1, j2, j3, j4], .3085, 1350, 27)), W)
page(h2("Stories et Reels") + at("left:92px;top:250px", rang([s1, s2, s3, s4, s5], .2445, 1920, 24)), W)
gr = [photo("c160", "56% 50%"), f1, photo("c161", "50% 50%"), j3, C.mosaique(("c059", "50% 60%"), ("c172", "50% 50%"), ("c036", "60% 60%")) + envolee(), photo("VDM-P014", "50% 60%"), photo("c069", "48% 50%"), f2, photo("c172", "50% 50%")]
page(at("left:92px;top:80px", titre("Votre page", "demain", 120)) + at("left:92px;top:410px;display:flex;align-items:center;gap:30px", f'<div style="width:200px;height:200px;border-radius:50%;background:#fff;box-shadow:0 0 0 1px {N}26;display:grid;place-items:center">{logo(CLAIR, "height:152px;margin-top:-4px")}</div><div style="font-size:30px"><b>visitedjerba</b><br>Visit Djerba</div>') + at("left:800px;top:60px;display:grid;grid-template-columns:repeat(3,auto);gap:8px", "".join(D.post(x, .212) for x in gr)), W)
def anonyme(x): return x
test = [photo("c161", "50% 50%"), j3, photo("c069", "48% 50%"), j2, carre(envol, D.flamant(850, "left:110px;top:372px") + titre("Au loin", "des flamants", 158, N, CO, POS)), photo("c172", "50% 50%", ("À midi", "repos"))]
page(h2("Le test", "sans logo ni nom") + at("left:92px;top:330px", rang(test, .2, 1350, 24)) + at("left:92px;top:660px", rang(test, .075, 1350, 16)) + at("left:760px;top:660px;filter:grayscale(1)", rang(test, .1, 1350, 16)) + txt("left:92px;top:800px;width:560px", "En tout petit, comme dans la recherche.", 24) + txt("left:760px;top:820px;width:700px", "Sans couleur : le cadre, les plumes et les titres tiennent encore.", 24)
    + at("left:92px;bottom:34px;width:1416px;font-size:12px;line-height:1.4;opacity:.7", "Photos d’exemple, Wikimedia Commons. CC0 : Houss 2020. CC BY 2.0 : Bellyglad. CC BY 4.0 : Henzo80, Rais67. CC BY-SA 4.0 : Manel makdoly, Bill.pix. Images recadrées. Contour de l’île : Natural Earth. Météo : MET Norway, CC BY 4.0."), W)
if __name__ == "__main__":
    css = open(f"{C.I}/identite.html").read().split("<style>")[1].split("</style>")[0]
    open(f"{C.I}/signature.html", "w").write(f"<!doctype html><html lang=fr><meta charset=utf-8><title>Visit Djerba, identité signature</title><style>{css}</style>{''.join(pages).replace('°</', D.DEG)}")
    open(f"{C.I}/logo/plume.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 104 142"><path fill-rule="evenodd" fill="#E9796A" d="{PL}{NERF}"/></svg>')
