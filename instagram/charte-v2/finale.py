"""Version hybride finale : photo entiere, une seule petite signature (plume ou petit logo), fonds unis. python3 finale.py && node finale.js"""
import os, sys
import variantes as V, flamant as F, signature as S, identite as D, charte as C
from logo_couleurs import logo
from logo_final import CLAIR, BLANC
N, W, B, J, R, CO = D.N, D.W, D.B, D.J, D.R, S.CO; BR = "#F7DED9"
page, at, pages, txt = D.page, D.at, D.pages, S.txt; pages.clear()
# photo : fichier, cadrage, cote et teinte de la plume, logo
PH = {"plage": ("WM-125", "50% 50%", "right", CO, 0), "lagune": ("VDM-P011", "38% 50%", "left", CO, 0), "sport": ("WM-078", "50% 50%", "right", W, 1), "excursion": ("WM-042", "72% 50%", "right", CO, 0), "table": ("WM-481", "50% 50%", "left", CO, 0),
      "artisan": ("WM-116", "60% 50%", "right", R, 1), "terrasse": ("c059", "50% 60%", "right", CO, 0), "mosquee": ("c172", "50% 50%", "left", CO, 0), "bac": ("WM-030", "45% 50%", "right", R, 1), "matin": ("WM-069", "50% 100%", "right", CO, 0), "ruelle": ("c161", "50% 50%", "left", R, 1), "souk": ("WM-104", "50% 50%", "right", R, 1)}
def plume(c, cote="right", h=112, m=72, b=72): return S.plume(h, c, f"position:absolute;{cote}:{m}px;bottom:{b}px")
EMB = (305, 145, 717, 620)                               # l'embleme du logo d'origine, sans les mots : meme dessin, cadre plus serre
def photo(k, sig="plume", t=None, c=W, sz=140, v=R):
    n, pos, cote, teinte, somb = PH[k]; x = V.ph(n, pos)
    if t and t[0].endswith(","): return x + F.tit(t, sz, c, v, 84, 80)
    x += {"plume": plume(R if teinte == W else teinte, cote), "logo": logo(BLANC if somb else D.NOIR, f"position:absolute;width:190px;{cote}:64px;bottom:60px"), "embleme": logo(BLANC if somb else D.NOIR, f"position:absolute;width:150px;{cote}:64px;bottom:60px", EMB), "rien": ""}[sig]
    return x + (F.tit(t, sz, c, v, 84, 80) if t else "")
def uni(f, s, h=1350): return f'<div style="position:absolute;inset:0;background:{f}"></div>{s}'
def tete(t, d, c, sz=140, y=84, x=84, dy=None): return F.tit(t, sz, c, CO if c == N else R, x, y) + D.X(d, 44, f"left:{x+4}px;top:{dy or y+sz*(1.94 if len(t)>1 else 1)+24:.0f}px", c, 600)
SAM = "Samedi 26 décembre"
c1 = photo("matin", "plume", ("Aujourd’hui", "à Djerba"), W, 150) + D.X(SAM, 44, "left:90px;top:400px", W, 600)
c2 = uni(B, tete(("Grand soleil",), SAM, W) + D.soleil(600, 84, 420) + D.T("18°", 290, "left:200px;top:575px") + D.X("Demain, 16° et grand soleil", 44, "left:88px;top:1190px", W, 600) + plume(R))
c3 = uni(N, tete(("Pharmacies", "de cette nuit"), SAM, W, 130) + F.lignes(F.PH, W, 500, 146, 44, 88, 88) + D.X("Appelle avant de te déplacer.", 42, "left:88px;top:1205px", W) + plume(R))
c4 = uni(R, tete(("Les départs",), SAM + ", 1/2", N) + F.lignes(F.VO[:4], N, 440, 160, 46, 88, 88) + plume(CO))
def sem(): return "".join(f'<div style="position:absolute;left:92px;right:92px;top:{650+i*112}px;height:112px;display:flex;align-items:center;border-top:2px solid {N}38"><b style="flex:1;font-size:50px">{a}</b><span style="font-size:42px;margin-right:40px">{"Ciel voilé" if "voilé" in b else "Grand soleil"}</span><span class=m style="font-size:78px;line-height:1;width:125px;text-align:right">{c}</span></div>' for i, (a, b, c, _) in enumerate(D.SE))
P9 = dict(h=130, m=88, b=320)
s1 = uni(B, tete(("Grand soleil",), SAM, W, 150, 260, 88) + D.soleil(760, 160, 620) + D.T("18°", 370, "left:305px;top:815px") + plume(R, **P9))
s2 = uni(J, tete(("La semaine", "à Djerba"), "26 décembre au 1er janvier", N, 140, 240, 88) + sem() + plume(CO, **{**P9, "b": 290}))
s3 = uni(N, tete(("Pharmacies", "de cette nuit"), SAM, W, 140, 260, 88) + F.lignes(F.PH, W, 720, 180, 52, 92, 92) + plume(R, **P9))
s4 = V.ph("WM-116", "60% 50%") + F.tit(("À Guellala,", "la terre tourne"), 140, W, R, 88, 260)
s5 = V.ph("WM-042", "78% 50%") + F.tit(("Alors,", "tu viens ?"), 170, W, R, 88, 260)
g1 = uni(BR, F.tit(("Alors,", "tu viens ?"), 218, N, CO, 80, 400) )
g2 = uni(W, F.tit(("Le bac", "d’Ajim"), 170, N, CO, 84, 84) + f'<div style="position:absolute;left:0;right:0;bottom:0;height:820px;background:url(file://{V.src("WM-030")}) 45% 60%/cover"></div>' + plume(R))
g3 = uni(N, F.tit(("Une virée", "à Guellala"), 160, W, R, 84, 84) + f'<div style="position:absolute;left:0;right:0;bottom:0;height:850px;background:url(file://{V.src("WMP-003")}) 50% 50%/cover"></div>' + plume(R))
def rang(L, k, h=1350, g=20): return f'<div style="display:flex;gap:{g}px">' + "".join(cad(x, k, h) for x in L) + "</div>"
def cad(x, k, h=1350): return f'<div style="flex:none;width:{1080*k:.0f}px;height:{h*k:.0f}px;overflow:hidden"><div style="width:1080px;height:{h}px;transform:scale({k});transform-origin:0 0;position:relative;overflow:hidden">{x}</div></div>'
def crop(x, k): return f'<div style="width:{1012*k:.0f}px;height:{1350*k:.0f}px;overflow:hidden"><div style="margin-left:-{34*k:.1f}px">{cad(x, k)}</div></div>'
h1 = lambda *t, z=92: F.tit(t, z, x=92, y=76)
NEUF = ["plage", "sport", "table", "excursion", "artisan", "mosquee"]
page(h1("Plume ou petit logo ?") + "".join(at(f"left:92px;top:{225+i*250}px", f'<div style="display:flex;gap:16px;align-items:center"><b style="width:210px;font-size:28px;line-height:1.3">{l}</b>{"".join(cad(photo(k, s), .172) for k in NEUF)}</div>') for i, (s, l) in enumerate((("plume", "La plume"), ("logo", "Le logo entier, petit"), ("embleme", "Le logo sans les mots")))), W)
page(at("left:92px;top:110px", cad(photo("sport"), .57)) + at("left:760px;top:110px", cad(photo("table"), .28)) + at("left:1092px;top:110px", cad(photo("artisan"), .28)) + at("left:760px;top:540px;width:760px", '<div class=m style="font-size:92px;line-height:.98">Toute la photo,<br>une seule plume</div>') + txt("left:762px;top:760px;width:720px", "Rose clair sur une zone foncée, corail sur une zone claire. À droite ou à gauche, jamais sur le sujet.", 28), W)
def ln(a, f, z, w=600): return f'<div style="border-top:2px solid {N}30;padding:14px 0 2px;display:grid;grid-template-columns:300px 1fr;align-items:center"><b style="font-size:26px;line-height:1.35">{a}</b><span style="font-family:{f};font-weight:{w};font-size:{z}px;line-height:1.12;letter-spacing:-.02em">Alors, tu viens à Djerba ?</span></div>'
page(h1("La police") + at("left:92px;right:92px;top:220px", ln("El Messiri 600<br>retenue", "G", 92) + ln("El Messiri 700", "G7", 92) + ln("Fraunces 600", "FR", 82) + f'<div style="border-top:2px solid {N}30;padding:12px 0;display:grid;grid-template-columns:300px 1fr;align-items:center"><b style="font-size:26px;line-height:1.35">En arabe,<br>même police</b><span class=m dir=rtl style="font-size:88px;line-height:1.25;text-align:left">جربة، جزيرة الأحلام</span></div>') + txt("left:92px;bottom:64px;width:1400px", "Fraunces est belle, mais elle n’écrit pas l’arabe et ressemble à beaucoup de magazines. El Messiri garde une seule voix dans les deux langues. Archivo reste pour les chiffres.", 26), W)
def pan(f, a, b, c): return f'<div style="position:relative;background:{f};color:{c}"><div class=m style="position:absolute;left:34px;top:44px;font-size:56px;line-height:1">{a}</div><div style="position:absolute;left:34px;bottom:36px;font-size:25px;line-height:1.4;font-weight:600">{b}</div></div>'
page(at("inset:0;display:grid;grid-template-rows:3fr 2fr", f'<div style="display:grid;grid-template-columns:2fr 1.4fr 1fr">{pan(W, "Ivoire", "La base, pour les guides", N)}{pan(N, "Nuit", "La base foncée,<br>et les pharmacies", W)}{pan(BR, "Rose brume", "Les petits mots", N)}</div><div style="display:grid;grid-template-columns:repeat(3,1fr)">{pan(B, "Lagune", "Météo du jour", W)}{pan(J, "Soleil", "Météo de la semaine", N)}{pan(R, "Envol", "Les vols", N)}</div>'))
page(h1("Chaque jour, le carrousel" ) + at("left:92px;top:260px", rang([c1, c2, c3, c4], .312, 1350, 24)) + txt("left:92px;top:730px;width:1300px", "Il s’ouvre sur une vraie photo : la page reste belle, même avec des infos tous les jours.", 28), W)
page(h1("Stories et couvertures de Reels") + at("left:92px;top:240px", rang([s1, s2, s3, s4, s5], .2445, 1920, 24)) + txt("left:92px;top:770px;width:1400px", "Le Reel démarre directement par l’action. Le titre reste sur la couverture.", 28), W)
gr = [photo("plage"), g1, photo("sport"), photo("table"), c1, photo("artisan"), photo("mosquee"), photo("excursion", "rien"), g2]
page(at("left:0;top:0", F.tit(("Votre page",), 120, x=92, y=76)) + at("left:92px;top:300px;display:flex;align-items:center;gap:30px", f'<div style="width:200px;height:200px;border-radius:50%;background:#fff;box-shadow:0 0 0 1px {N}26;display:grid;place-items:center">{logo(CLAIR, "height:152px;margin-top:-4px")}</div><div style="font-size:30px"><b>visitedjerba</b><br>Visit Djerba</div>') + txt("left:92px;top:580px;width:560px", "Sur neuf images : cinq photos avec la plume, une photo nue, deux images à titre, un carrousel du jour.", 28) + at("left:800px;top:62px;display:grid;grid-template-columns:repeat(3,auto);gap:6px", "".join(crop(x, .213) for x in gr)), W)
RES = (("Photo nue", "0 sur 6", "4", "8"), ("Une plume", "6 sur 6", "0", "8"), ("Ligne et petit flamant", "6 sur 6", "0", "7,5"), ("Flamant seul", "6 sur 6", "0", "6"), ("Cadre et trois plumes", "6 sur 6", "1", "5"), ("Cadre et flamant", "6 sur 6", "1", "5"))
page(h1("Le test à l’aveugle") + at("left:92px;right:92px;top:220px", f'<div style="display:grid;grid-template-columns:2fr 1fr 1fr 1fr;font-size:30px;line-height:1.3"><b>Version</b><b>Reconnues</b><b>Erreurs</b><b>Plaisir sur 10</b>' + "".join(f'<div style="grid-column:1/5;border-top:2px solid {N}30;display:grid;grid-template-columns:subgrid;padding:17px 0;{"background:"+BR if a == "Une plume" else ""}">' + "".join(f'<span style="{"font-weight:700;" if a == "Une plume" else ""}">{x}</span>' for x in (a, b, c, d)) + "</div>" for a, b, c, d in RES) + "</div>")
    + txt("left:92px;bottom:104px;width:1400px", "Un juge IA par version, avec des vignettes de 120 pixels mêlées à huit images d’autres styles. C’est une indication, pas une preuve : il reste à le montrer à cinq vraies personnes.", 25)
    + at("left:92px;bottom:30px;width:1416px;font-size:11px;line-height:1.4;opacity:.75", "CREDITS"), W)
if __name__ == "__main__":
    import csv
    cr = {}
    for l in csv.DictReader(open(f"{V.I}/v3/mediatheque/registre.csv", encoding="utf-8-sig"), delimiter=";"): cr[l["id"]] = f'{l["auteur"]} ({l["licence"]})'
    for l in csv.reader(open(f"{V.I}/quotidien/photos-libres/CREDITS.csv", encoding="utf-8-sig"), delimiter=";"): cr[l[0][:-4]] = l[1]
    vus = [n for n in [v[0] for k, v in PH.items() if k not in ("lagune", "terrasse", "ruelle", "souk")]]
    for n in vus: print(n, cr.get(n))
    cred = "Photos, Wikimedia Commons, recadrées : " + ", ".join(dict.fromkeys(cr.get(n) or "Rais67 (CC BY 4.0)" for n in vus)) + ". Météo : MET Norway, CC BY 4.0."
    css = open(f"{C.I}/identite.html").read().split("<style>")[1].split("</style>")[0] + f"@font-face{{font-family:G7;font-weight:700;src:url(file://{C.I}/polices/el-messiri-latin-700-normal.woff2)}}@font-face{{font-family:G7;font-weight:600;src:url(file://{C.I}/polices/el-messiri-latin-700-normal.woff2)}}@font-face{{font-family:FR;font-weight:600;src:url(file:///tmp/claude-0/s/170306185809/scratchpad/fraunces-latin-600-normal.woff2)}}"
    open(f"{C.I}/finale.html", "w").write(f"<!doctype html><html lang=fr><meta charset=utf-8><title>Visit Djerba, identité</title><style>{css}</style>{''.join(pages).replace('°</', D.DEG).replace('CREDITS', cred)}")
