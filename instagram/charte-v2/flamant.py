"""Identite finale issue du debat des deux agents : le cadre rose devient le flamant. python3 flamant.py && node flamant.js"""
import signature as S, identite as D, charte as C
from logo_couleurs import logo
from logo_final import CLAIR
N, W, B, J, R, SA = D.N, D.W, D.B, D.J, D.R, "#E6D2AE"; CO = S.CO
page, at, pages = D.page, D.at, D.pages; pages.clear()
CX, CY = 60, 44                                     # cadre : 60 px sur les cotes (26 restent dans la grille 3:4), 44 en haut et en bas
def oiseau(w, cote="right", x=68, bas=0, c=R, b=N): return D.flamant(w, f"{cote}:{x}px;bottom:{bas}px", c, c, b)   # bec : nuit sur clair, chaux sur sombre
def tit(t, sz, c=N, v=CO, x=CX + 46, y=CY + 50):
    a, *b = t if isinstance(t, tuple) else (t,)
    g = S.plume(sz * .56, v, f"margin:0 0 -{sz*.24:.0f}px {sz*.05:.0f}px") if a.endswith(",") else ""
    return f'<div class=m style="position:absolute;left:{x}px;top:{y}px;font-size:{sz}px;line-height:.94;white-space:nowrap;color:{c}">{a.rstrip(",")}{g}{"<br>" + b[0] if b else ""}</div>'
def fond(f, s, h=1350): return f'<div style="position:absolute;left:{CX if h==1350 else 32}px;right:{CX if h==1350 else 32}px;top:{CY if h==1350 else 32}px;bottom:{CY if h==1350 else 32}px;background:{f};overflow:hidden">{s}</div>'
def date(s, c, x=CX + 50, y=400, z=44): return D.X(s, z, f"left:{x}px;top:{y}px", c, 600)
COIN = {"c069": ("right", W), "c059": ("right", W), "c172": ("left", N), "c161": ("left", N), "VDM-P014": ("left", N)}   # coin et bec choisis par photo : jamais sur le sujet
def photo(n, pos, t=None, c=W, v=R, w=290): return C.ph(n, f"position:absolute;left:{CX}px;right:{CX}px;top:{CY}px;bottom:{CY}px", pos) + oiseau(w, COIN.get(n, ("right", N))[0], b=COIN.get(n, ("right", N))[1]) + (tit(t, 150, c, v) if t else "")
def lignes(L, c, y, h, z=44, x=CX + 50, r=CX + 50): return "".join(f'<div style="position:absolute;left:{x}px;right:{r}px;top:{y+i*h}px;height:{h}px;display:flex;align-items:center;justify-content:space-between;border-top:2px solid {c}38;color:{c}"><div style="line-height:1.18"><b style="font-size:{z}px">{a}</b><br><span style="font-size:{z*.8:.0f}px">{b}</span></div><b style="font-size:{z*1.12:.0f}px">{d}</b></div>' for i, (a, b, d) in enumerate(L))
PH = [x[:3] for x in D.PH]; VO = [x[:3] for x in D.VO]
SAM = "Samedi 26 décembre"
j1 = fond(J, D.soleil(1000, 200, 470, "#FACB62")) + tit(("Aujourd’hui,", "tout Djerba"), 150) + date(SAM, N) + oiseau(290) + logo(D.NOIR, "position:absolute;width:250px;left:110px;bottom:96px")
j2 = fond(B, "") + tit(("Dehors,", "grand soleil"), 150, W, R) + date(SAM, W) + D.soleil(560, 110, 530) + D.T("18°", 270, "left:220px;top:670px") + oiseau(290) + D.X("Demain, 16° et grand soleil", 44, "left:110px;top:1170px", W, 600)
j2p = fond("#5F7F99", "") + tit(("Demain,", "la pluie"), 150, W, R) + date("Exemple de mauvais temps", W) + D.soleil(560, 110, 530, W) + D.T("14°", 270, "left:220px;top:670px") + oiseau(290)
j3 = fond(N, D.lune(250, 750, -90, "#D9B98A", N)) + tit(("Cette nuit,", "les pharmacies"), 126, W, R, y=CY + 90) + date(SAM, W, y=400) + lignes(PH, W, 490, 138) + oiseau(200, b=W) + D.X("Appelle avant de te déplacer.", 40, "left:110px;top:1130px", W)
j4 = fond(W, D.iles(900, "left:330px;top:-190px", "#EADBBF")) + tit(("Aujourd’hui,", "les départs"), 150) + date(SAM + ", 1/2", N) + lignes(VO[:4], N, 490, 138) + oiseau(200)
f1 = fond("#F6B6A9", "") + D.flamant(840, "left:150px;top:400px") + tit(("Djerba,", "côté lagune"), 150)
f2 = fond(B, "") + D.ileph("VDM-P006", 830, "left:90px;top:400px", -250, -20, 960) + tit(("Tout autour,", "la mer"), 150, W, R) + oiseau(290)
H = dict(x=92, y=250)
def st(f, s): return fond(f, s, 1920)
def bas(w=400, b=N): return oiseau(w, "left", 0, b=b)
s1 = st(B, "") + tit(("Dehors,", "grand soleil"), 150, W, R, **H) + date(SAM, W, 96, 560, 46) + D.soleil(640, 340, 680) + D.T("18°", 310, "left:465px;top:835px") + bas(480)
def sem(): return "".join(f'<div style="position:absolute;left:96px;right:96px;top:{640+i*88}px;height:88px;display:flex;align-items:center;border-top:2px solid {N}38"><b style="flex:1;font-size:46px">{a}</b><span style="font-size:38px;margin-right:36px">{"Ciel voilé" if "voilé" in b else "Grand soleil"}</span><span class=m style="font-size:66px;line-height:1;width:105px;text-align:right">{c}</span></div>' for i, (a, b, c, _) in enumerate(D.SE))
s2 = st(J, D.soleil(1100, 260, 1000, "#FACB62")) + tit(("Cette semaine,", "du beau temps"), 128, **H) + date("26 décembre au 1er janvier", N, 96, 520, 46) + sem() + bas()
s3 = st(N, D.lune(300, 740, -40, "#D9B98A", N)) + tit(("Cette nuit,", "les pharmacies"), 130, W, R, 92, 300) + date(SAM, W, 96, 570, 46) + lignes(PH, W, 670, 140, 46, 96, 96) + bas(b=W)
s4 = C.ph("c069", "position:absolute;inset:0;background-color:#000", "56% 60%", "auto 66%") + tit(("À Guellala,", "la terre tourne"), 138, W, R, **H) + bas(420, W)
s5 = st("#F6B6A9", "") + D.flamant(1040, "left:20px;top:600px") + tit("À bientôt", 190, **H)
# --- document
def rang(P, k, h, g): return S.rang(P, k, h, g)
def grille(x, k): return f'<div style="width:{1012*k:.0f}px;height:{1350*k:.0f}px;overflow:hidden"><div style="margin-left:-{34*k:.1f}px">{D.post(x, k)}</div></div>'
h1 = lambda t, z=92: tit(t, z, x=92, y=76)
txt = S.txt
page(D.flamant(760, "right:40px;bottom:-130px", R, R) + tit(("On sait,", "c’est Djerba"), 170, x=92, y=90), W)
page(h1("Ce qu’ils ont décidé") + at("left:92px;right:92px;top:230px", "".join(f'<div style="display:grid;grid-template-columns:410px 1fr;gap:50px;border-top:2px solid {N}30;padding:23px 0 25px;font-size:27px;line-height:1.42"><b style="font-size:32px;line-height:1.25">{a}</b><span>{b}</span></div>' for a, b in (("Les petites plumes", "Retirées des photos et des fonds : on y voyait des gouttes, et l’ensemble faisait papier cadeau."), ("Le cadre rose", "Élargi pour rester visible dans la grille, et il se transforme en flamant. C’est la grande idée du débat."), ("La fenêtre en voûte", "Dessinée, puis abandonnée : elle coupait les minarets et le flamant y devenait minuscule."), ("Les infos", "La date partout. Quatre lignes par image au plus, puis une deuxième image."), ("La plume en virgule", "Gardée, seulement quand la phrase a vraiment une virgule."), ("Le mauvais temps", "Il a son propre fond. Le grand soleil n’apparaît que s’il est annoncé.")))), W)
page(at("left:92px;top:70px", D.post(photo("c160", "56% 50%"), .637)) + at("left:870px;top:86px;width:650px", '<div class=m style="font-size:100px;line-height:.95">Le cadre<br>devient flamant</div>') + txt("left:870px;top:330px;width:620px", "C’est le même rose : l’oiseau sort de la bordure. C’est celui de votre logo, toujours en bas, du côté qui gêne le moins la photo. Son bec est foncé sur fond clair, blanc sur fond sombre.", 30) + at("left:870px;top:600px", rang([photo("c161", "50% 50%"), photo("c069", "48% 50%"), photo("VDM-P014", "50% 60%")], .185, 1350, 20)), W)
page(at("left:0;top:0", tit(("Cette nuit,", "les pharmacies"), 190, x=92, y=70)) + at("left:92px;top:500px;width:1416px;display:grid;grid-template-columns:repeat(3,1fr);gap:0", "".join(f'<div style="position:relative;height:190px">{tit(t, 74, x=0, y=0)}</div>' for t in (("Djerba,", "côté lagune"), ("Dehors,", "grand soleil"), ("Demain,", "la pluie"), ("Vols annulés",), ("Le dimanche,", "le souk"), ("À bientôt",)))) + txt("left:92px;bottom:60px;width:1380px", "El Messiri en gras, deux lignes au plus, en haut à gauche. La plume remplace la virgule quand il y en a une. Archivo pour les dates, les horaires et les numéros.", 26), W)
def pan(f, forme, a, b, c): return f'<div style="position:relative;overflow:hidden;background:{f};color:{c}">{forme}<div class=m style="position:absolute;left:30px;top:70px;font-size:66px;line-height:1">{a}</div><div style="position:absolute;left:30px;bottom:56px;font-size:26px;line-height:1.4;font-weight:600">{b}</div></div>'
page(at("inset:0;display:grid;grid-template-columns:repeat(5,1fr)", pan("#F6B6A9", D.flamant(300, "left:4px;top:300px"), "Flamant", "Nature,<br>au revoir", N) + pan(B, D.vague(760, "left:-190px;top:420px", "#2F76BC"), "Mer", "Plages,<br>météo du jour", W) + pan(J, D.soleil(520, 60, 300, "#FACB62"), "Soleil", "Accueil du jour,<br>météo de la semaine", N) + pan(N, D.lune(330, 40, 330, "#D9B98A", N), "Nuit", "Soirées,<br>pharmacies", W) + pan(W, D.iles(560, "left:-60px;top:290px", SA), "Île", "Vols,<br>adresses", N)))
page(h1("Les publications") + at("left:92px;top:270px", rang([photo("c161", "50% 50%"), photo("c172", "50% 50%", ("À midi,", "repos")), f1, f2], .3085, 1350, 27)) + txt("left:92px;top:750px;width:1300px", "Deux photos pour une image de couleur. L’oiseau garde la même taille partout, plus petit sous les listes."), W)
page(h1(("Chaque jour,", "le carrousel")) + at("left:92px;top:340px", rang([j1, j2, j3, j4], .3085, 1350, 27)) + txt("left:92px;top:810px;width:1300px", "Une date sur chaque image. Aucun texte sous l’oiseau."), W)
page(h1("Stories et Reels") + at("left:92px;top:250px", rang([s1, s2, s3, s4, s5], .2445, 1920, 24)) + txt("left:92px;top:780px;width:1400px", "Ici l’oiseau passe à gauche : les boutons des Reels sont à droite."), W)
gr = [photo("c160", "56% 50%"), f1, photo("c161", "50% 50%"), j3, photo("c059", "50% 60%"), photo("VDM-P014", "50% 60%"), photo("c069", "48% 50%"), f2, photo("c172", "50% 50%")]
page(at("left:0;top:0", tit(("Votre page,", "demain"), 120, x=92, y=76)) + at("left:92px;top:410px;display:flex;align-items:center;gap:30px", f'<div style="width:200px;height:200px;border-radius:50%;background:#fff;box-shadow:0 0 0 1px {N}26;display:grid;place-items:center">{logo(CLAIR, "height:152px;margin-top:-4px")}</div><div style="font-size:30px"><b>visitedjerba</b><br>Visit Djerba</div>') + txt("left:92px;bottom:80px;width:520px", "Recadrée comme dans la grille d’Instagram, en trois quarts.", 25) + at("left:800px;top:62px;display:grid;grid-template-columns:repeat(3,auto);gap:6px", "".join(grille(x, .213) for x in gr)), W)
T = [photo("c161", "50% 50%"), j3, photo("c069", "48% 50%"), j2p, photo("c059", "50% 60%"), photo("c172", "50% 50%", ("À midi,", "repos"))]
page(h1(("Le test,", "sans logo ni nom")) + at("left:92px;top:320px", rang(T, .2, 1350, 24)) + at("left:92px;top:650px", rang(T, .075, 1350, 16)) + at("left:760px;top:650px;filter:grayscale(1)", rang(T, .1, 1350, 16)) + txt("left:92px;top:790px;width:560px", "En tout petit, comme dans la recherche.", 24) + txt("left:760px;top:810px;width:700px", "Sans couleur, le flamant reste.", 24)
    + at("left:92px;bottom:34px;width:1416px;font-size:12px;line-height:1.4;opacity:.75", "Photos d’exemple, Wikimedia Commons. CC0 : Houss 2020. CC BY 2.0 : Bellyglad. CC BY 4.0 : Henzo80, Rais67. CC BY-SA 4.0 : Manel makdoly, Bill.pix. Images recadrées. Contour de l’île : Natural Earth. Météo : MET Norway, CC BY 4.0."), W)
if __name__ == "__main__":
    css = open(f"{C.I}/identite.html").read().split("<style>")[1].split("</style>")[0]
    open(f"{C.I}/flamant.html", "w").write(f"<!doctype html><html lang=fr><meta charset=utf-8><title>Visit Djerba, identité</title><style>{css}</style>{''.join(pages).replace('°</', D.DEG)}")
