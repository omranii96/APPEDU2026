"""Deux univers, une marque : l'album (facon Oasis Kite / Destination Djerba) et les sorties (facon Sortir a Djerba), avec le logo, les polices et les couleurs de Visit Djerba.
python3 deux_univers.py && node deux_univers.js"""
import csv
import variantes as V, flamant as F, signature as S, identite as D, charte as C
from logo_couleurs import logo
from logo_final import CLAIR, SOMBRE
N, W, B, J, R, CO = D.N, D.W, D.B, D.J, D.R, S.CO; SA, MER = "#E6D2AF", "#8FC1E6"
page, at, pages = D.page, D.at, D.pages; pages.clear()
vus = []
def ph(n, pos="50% 50%", st="inset:0"): vus.append(n); return f'<div style="position:absolute;{st};background:url(file://{V.src(n)}) {pos}/cover no-repeat"></div>'
def lg(somb, st="right:56px;bottom:56px", w=150): return logo(SOMBRE if somb else CLAIR, f"position:absolute;{st};width:{w}px")
A8 = "font-family:A8;font-weight:800;text-transform:uppercase;letter-spacing:-.025em;line-height:.93"
def virg(t, c, sz): return t[:-1] + S.plume(sz*.56, c, f"margin:0 0 -{sz*.24:.0f}px {sz*.05:.0f}px") if t.endswith(",") else t
# ---- univers 1 : l'album
def couv(n, pos, a, b, y=250, x=90, s1=112, s2=146, somb=1): return ph(n, pos) + f'<div style="position:absolute;inset:0;background:linear-gradient({N}80,{N}50 38%,{N}00 58%)"></div>' + f'<div style="position:absolute;left:{x}px;top:{y}px;color:{W}"><div class=m style="font-size:{s1}px;line-height:1">{virg(a, R, s1)}</div><div style="{A8};font-size:{s2}px;color:{J};margin-top:4px;white-space:nowrap">{b}</div></div>' + lg(somb)
def info(i, t, n, pos="50% 50%", bas=True):
    b = f"position:absolute;left:0;right:0;height:76px;background:{N};{'top' if bas else 'bottom'}:0"
    y = 0 if bas else 606
    return f'<div style="position:absolute;inset:0;background:{W}"></div><div style="{b}"></div>' + ph(n, pos, f"left:0;right:0;height:606px;{'bottom' if bas else 'top'}:0") + f'<div style="position:absolute;left:110px;right:110px;top:{y + (76 if bas else 0)}px;height:668px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;text-align:center;color:{N}"><div class=m style="width:150px;height:150px;border-radius:50%;background:{J};font-size:88px;line-height:1;display:grid;place-items:center"><span style="transform:translateY(8px)">{i}</span></div><div style="font-size:50px;line-height:1.36;text-wrap:balance">{t}</div></div>'
def tri(*L): return "".join(ph(n, p, f"left:0;right:0;top:{i*450}px;height:450px") for i, (n, p) in enumerate(L))
def fin(n, pos, a, b, y=300): return ph(n, pos) + f'<div style="position:absolute;inset:0;background:linear-gradient({N}00 30%,{N}99)"></div><div style="position:absolute;left:0;right:0;top:{y}px;text-align:center;color:{W}"><div class=m style="font-size:104px;line-height:1">{virg(a, R, 104)}</div><div style="{A8};font-size:176px;color:{J}">{b}</div></div>' + lg(1, "left:425px;bottom:90px", 230)
ALB = [couv("WM-098", "22% 50%", "Chez nous,", "à Djerba…"),
  info(1, "…on prend <b>le bac</b> pour rentrer à la maison. Entre Jorf et Ajim, le voyage commence déjà.", "WM-030", "45% 55%"),
  tri(("WM-484", "50% 45%"), ("WM-486", "50% 55%"), ("WM-483", "50% 80%")),
  info(2, "…la terre se travaille encore <b>à la main</b>. C’est à Guellala, le village des potiers.", "WM-116", "50% 55%", False),
  tri(("c079", "50% 60%"), ("c069", "50% 50%"), ("WM-115", "50% 60%")),
  info(3, "…les mosquées sont petites, blanches, et parfois <b>sous la terre</b>.", "c071", "50% 60%"),
  tri(("c145", "50% 60%"), ("c172", "50% 78%"), ("c215", "50% 60%")),
  info(4, "…on sort en mer le matin, et <b>les mouettes</b> savent déjà à quelle heure on rentre.", "WM-062", "60% 80%", False),
  tri(("WM-021", "50% 40%"), ("WM-025", "40% 60%"), ("WM-016", "50% 60%")),
  fin("WM-022", "30% 50%", "Garde-le,", "et viens", 200)]
# ---- univers 2 : les sorties
def sortie(n, pos, t, l, c=J, sz=132, h=64, y=165, b=48):
    return ph(n, pos) + f'<div style="position:absolute;inset:{100-h}% 0 0;background:linear-gradient({N}00,{N}D9 58%,{N})"></div><div style="position:absolute;left:64px;right:40px;bottom:{y}px"><div style="{A8};font-size:{sz}px;color:{c};white-space:nowrap">{t}</div><div style="font-size:44px;color:{W};margin-top:22px;font-weight:500;max-width:740px;line-height:1.25">{l}</div></div>' + lg(1, f"right:56px;bottom:{b}px", 128)
FL = f'<svg viewBox="0 0 560 60" width="560" style="display:block"><path d="M0 30H545M515 6L547 30L515 54" fill="none" stroke="{W}" stroke-width="8"/></svg>'
def ouv(n, pos, p, t, l): return ph(n, pos) + f'<div style="position:absolute;inset:34% 0 0;background:linear-gradient({N}00,{N}E0 52%,{N})"></div><div style="position:absolute;left:64px;bottom:92px;right:40px"><div class=m style="font-size:78px;line-height:1;color:{W}">{virg(p, R, 78)}</div><div style="{A8};font-size:186px;color:{J};margin-top:10px;white-space:nowrap">{t}</div><div style="font-size:44px;color:{W};margin:26px 0 30px;font-weight:500">{l}</div>{FL}</div>' + lg(1, "right:56px;bottom:60px", 128)
SOR = [ouv("WM-042", "78% 50%", "Aujourd’hui,", "on fait<br>quoi ?", "Six idées, même pour les paresseux"),
  sortie("WM-078", "50% 50%", "Décolle<br>un peu", "Le kite, côté lagune."),
  sortie("WM-153", "50% 40%", "Embouteillage<br>local", "Il a la priorité.", R, 106),
  sortie("WM-082", "42% 50%", "Pédale,<br>respire", "À vélo, sans se presser.", SA),
  sortie("c022", "50% 50%", "Tu rames<br>ou tu dors ?", "En kayak, les deux marchent.", J),
  sortie("c069", "42% 50%", "Mets la main<br>à la terre", "La poterie, à Guellala.", R, 126),
  sortie("WM-481", "50% 40%", "Encore<br>une assiette ?", "Il n’y a qu’une bonne réponse.", SA, 116),
  sortie("WM-195", "70% 50%", "Et toi, tu fais<br>quoi demain ?", "Dis-le en commentaire.", J, 116)]
# ---- photo seule, facon Destination Djerba
def seule(n, pos, somb, st="right:56px;bottom:56px"): return ph(n, pos) + lg(somb, st)
SEU = [seule("WM-125", "50% 50%", 0), seule("c059", "50% 60%", 1, "left:56px;top:56px"), seule("WM-024", "60% 50%", 0), seule("WM-023", "50% 50%", 0, "right:56px;top:56px"), seule("c160", "60% 50%", 0), seule("WM-104", "50% 50%", 1), seule("WM-059", "50% 70%", 0, "left:56px;top:56px")]
# ---- quotidien
SAM = "Samedi 26 décembre"
def liste(t, L, note, c=J): return f'<div style="position:absolute;inset:0;background:{N}"></div><div style="position:absolute;left:64px;top:76px;color:{W}"><div style="{A8};font-size:118px;color:{c}">{t}</div><div style="font-size:44px;font-weight:600;margin-top:22px">{SAM}</div></div>' + F.lignes(L, W, 500, 146, 44, 64, 64) + D.X(note, 40, "left:64px;bottom:96px;width:720px;line-height:1.3", W) + lg(1)
JOUR = [couv("WM-069", "50% 100%", "Aujourd’hui,", "à Djerba", 130, s2=160, somb=0), 
  f'<div style="position:absolute;inset:0;background:{W}"></div>' + ph("VDM-P006", "36% 50%", "left:0;right:0;top:0;height:710px") + f'<div style="position:absolute;left:0;right:0;bottom:0;height:76px;background:{N}"></div><div style="position:absolute;left:64px;bottom:120px;color:{N}"><div class=m style="font-size:92px;line-height:1">Grand soleil</div><div style="{A8};font-size:300px;letter-spacing:-.05em;margin-top:14px">18°</div><div style="font-size:42px;font-weight:600;margin-top:16px">Demain, 16° et grand soleil</div></div>' + lg(0, "right:64px;bottom:128px", 190),
  liste("Pharmacies<br>de cette nuit", F.PH, "Appelle avant de te déplacer."), liste("Les départs", F.VO[:4], "Départs 1/2", R)]
# ---- planches
def cad(x, k, h=1350, w=1080): return f'<div style="flex:none;width:{w*k:.0f}px;height:{h*k:.0f}px;overflow:hidden"><div style="width:1080px;height:{h}px;transform:scale({k});transform-origin:0 0;position:relative;overflow:hidden;margin-left:-{(1080-w)/2*k:.1f}px">{x}</div></div>'
def grille(L, k, col, g=16, **a): return f'<div style="display:grid;grid-template-columns:repeat({col},max-content);gap:{g}px">' + "".join(cad(x, k, **a) for x in L) + "</div>"
def H(t, s=""): return at("left:72px;top:60px", f'<div class=m style="font-size:84px;line-height:1">{t}</div>') + (at("right:72px;top:66px;width:640px;text-align:right;font-size:27px;line-height:1.4", s) if s else "")
# stories et couvertures de Reels : rien d'important sous 300 px en haut et 340 px en bas
def st_liste(t, L, c): return f'<div style="position:absolute;inset:0;background:{N}"></div><div style="position:absolute;left:72px;top:270px;color:{W}"><div style="{A8};font-size:114px;color:{c}">{t}</div><div style="font-size:48px;font-weight:600;margin-top:24px">{SAM}</div></div>' + F.lignes(L, W, 740, 172, 50, 72, 72) + lg(1, "right:72px;bottom:270px", 150)
STO = [ph("VDM-P006", "36% 50%", "left:0;right:0;top:0;height:1020px") + f'<div style="position:absolute;left:0;right:0;bottom:0;height:900px;background:{W}"></div><div style="position:absolute;left:72px;top:1090px;color:{N}"><div class=m style="font-size:104px;line-height:1">Grand soleil</div><div style="{A8};font-size:310px;letter-spacing:-.05em;margin-top:16px">18°</div></div>' + lg(0, "right:72px;bottom:350px", 220),
  st_liste("Pharmacies<br>de cette nuit", F.PH, J), sortie("WM-078", "50% 50%", "Décolle<br>un peu", "Le kite, côté lagune.", J, 150, 60, 420, 330), sortie("WM-153", "60% 50%", "Embouteillage<br>local", "Il a la priorité.", R, 106, 60, 420, 330), couv("c009", "50% 50%", "À Guellala,", "ça tourne", 300, 72, 112, 146) .replace("bottom:56px", "bottom:330px")]
page(H("L’album", "Le rythme du carrousel Oasis Kite : une phrase coupée, une carte, trois photos, et on recommence.") + at("left:72px;top:206px", grille(ALB, .263, 5, 12)), W)
page(at("left:72px;top:44px", cad(ALB[0], .655)) + at("left:821px;top:44px", cad(ALB[1], .655)) + at("left:72px;top:948px;font-size:24px", "La couverture ouvre la phrase, la carte la termine. Le rond jaune est le soleil de votre logo."), W)
page(H("Les sorties", "La recette de Sortir à Djerba : une activité, un gros titre, une petite phrase drôle.") + at("left:72px;top:188px", f'<div style="display:grid;grid-template-columns:repeat(4,max-content);justify-content:space-between;row-gap:14px;width:1456px">{"".join(cad(x, .285) for x in SOR)}</div>' ), W)
page(at("left:72px;top:44px", cad(SOR[0], .655)) + at("left:821px;top:44px", cad(SOR[4], .655)) + at("left:72px;top:948px;font-size:24px", "Leur fondu noir devient bleu nuit. L’adresse du site répétée partout disparaît."), W)
page(H("Les photos seules", "Comme Destination Djerba : la photo parle, le petit logo signe. Sombre ou clair selon le fond.") + at("left:72px;top:210px", f'<div style="display:flex;gap:24px">{cad(SEU[0], .523)}{grille(SEU[1:7], .2555, 3, 16)}</div>'), W)
def col(t, s, L, f, a, b): return f'<div><div style="font-size:27px;font-weight:700">{t}</div><div style="font-size:23px;line-height:1.4;margin:6px 0 22px;min-height:64px">{s}</div>{a}<div style="display:flex;margin-top:26px">' + "".join(f'<div style="flex:1;height:170px;background:{h};color:{c};padding:16px;font-size:20px;line-height:1.35;{"box-shadow:inset 0 0 0 1px "+N+"30" if h==W else ""}"><b>{n}</b><br>{h}</div>' for n, h, c in L) + f'</div><div style="font-size:23px;line-height:1.45;margin-top:22px">{b}</div></div>'
def tl(f, t, l): return f'<div style="border-top:2px solid {N}30;padding:14px 0 10px"><div style="{f};color:{N}">{t}</div><div style="font-size:20px;margin-top:8px">{l}</div></div>'
page(H("Polices et fonds") + at("left:72px;right:72px;top:200px;display:grid;grid-template-columns:1fr 1fr;gap:64px",
  col("L’album", "Chez eux : une police à caractère, de grosses capitales jaunes, fond blanc, bande noire, rond bleu pétrole.", (("Ivoire", W, N), ("Nuit", N, W), ("Soleil", J, N), ("Envol", R, N)), "", tl("font-family:G;font-weight:600;font-size:76px;line-height:1", "Chez nous, à Djerba", "El Messiri 600, la voix") + tl("font-size:36px;line-height:1.3", "On prend <b>le bac</b> pour rentrer.", "Archivo 400 et 700, le texte"), "Ivoire à la place du blanc, Nuit à la place du noir, le soleil du logo à la place du rond.") +
  col("Les sorties", "Chez eux : League Spartan et Montserrat, fondu noir, titres jaunes, orange, turquoise.", (("Nuit", N, W), ("Soleil", J, N), ("Envol", R, N), ("Sable", SA, N)), "", tl(f"{A8};font-size:72px;white-space:nowrap", "Décolle un peu", "Archivo 800 en capitales, le cri") + tl("font-size:36px;line-height:1.3;font-weight:500", "Le kite, côté lagune.", "Archivo 500, la petite phrase"), "Toujours un seul titre de couleur par image. Le logo reste en bas à droite.")), W)
page(H("Chaque jour", "Les mêmes codes pour la météo, les pharmacies et les vols.") + at("left:72px;top:210px;display:flex;gap:40px;align-items:center", f'<b style="width:190px;font-size:27px;line-height:1.35">Le carrousel</b>{grille(JOUR, .235, 4, 16)}') + at("left:72px;top:550px;display:flex;gap:40px;align-items:center", f'<b style="width:190px;font-size:27px;line-height:1.35">Les stories et les Reels</b>{grille(STO, .212, 5, 16, h=1920)}'), W)
GR = [ALB[0], SEU[1], SOR[1], SEU[0], JOUR[0], SEU[3], SOR[2], SEU[4], couv("c009", "50% 60%", "À Guellala,", "ça tourne", 110, 72, 112, 146)]
page(at("left:92px;top:110px;display:flex;align-items:center;gap:30px", f'<div style="width:200px;height:200px;border-radius:50%;background:#fff;box-shadow:0 0 0 1px {N}26;display:grid;place-items:center">{logo(CLAIR, "height:152px;margin-top:-4px")}</div><div style="font-size:30px"><b>visitedjerba</b><br>Visit Djerba</div>') + at("left:92px;top:400px;width:600px;font-size:28px;line-height:1.5", f'<div class=m style="font-size:92px;line-height:1;margin-bottom:28px">Votre page</div>Sur neuf images : quatre photos seules, deux sorties, deux albums, un carrousel du jour.') + at("left:800px;top:50px", grille(GR, .217, 3, 6, w=1012)) + at("left:92px;bottom:36px;width:640px;font-size:11px;line-height:1.4", "CREDITS"), W)
if __name__ == "__main__":
    cr = {}
    for l in csv.DictReader(open(f"{V.I}/v3/mediatheque/registre.csv", encoding="utf-8-sig"), delimiter=";"): cr[l["id"]] = f'{l["auteur"]} ({l["licence"]})'
    for l in csv.reader(open(f"{V.I}/quotidien/photos-libres/CREDITS.csv", encoding="utf-8-sig"), delimiter=";"): cr[l[0][:-4]] = l[1]
    import json
    def par(o):
        if isinstance(o, dict):
            if "asset_id" in o: cr.setdefault(o["asset_id"], f'{o["auteur"]} ({o["licence"]})')
            [par(x) for x in o.values()]
        elif isinstance(o, list): [par(x) for x in o]
    par(json.load(open(f"{V.I}/v3/mediatheque/01_REGISTRE_MEDIAS.json")))
    for n in dict.fromkeys(vus):
        if not cr.get(n): print("credit manquant", n)
    cred = "Photos, Wikimedia Commons, recadrées : " + ", ".join(dict.fromkeys(cr.get(n, "VDM") for n in vus)) + ". Météo : MET Norway, CC BY 4.0."
    css = open(f"{C.I}/identite.html").read().split("<style>")[1].split("</style>")[0] + "@font-face{font-family:A8;font-weight:800;src:url(file://%s/polices/archivo-latin-800-normal.woff2)}" % C.I
    open(f"{C.I}/deux_univers.html", "w").write(f"<!doctype html><html lang=fr><meta charset=utf-8><title>Visit Djerba, deux univers</title><style>{css}</style>{''.join(pages).replace('°</', D.DEG).replace('CREDITS', cred)}")
