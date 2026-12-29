"""« Le savais-tu ? » : neuf publications qui apprennent quelque chose sur l'ile, chacune avec son modele (proprietaire, 28/12/2026). Les faits et leurs sources : ../donnees/savoir.csv. Jamais de source sur l'image.
python3 savoir.py PHOTOS DEST [ID...]     Ecrit DEST/ID-n.jpg et savoir.csv, lu par publier.py. PHOTOS : packs/photos du depot prive."""
import csv, os, re, subprocess, sys, tempfile
from html import escape
from pathlib import Path
ICI = Path(__file__).resolve().parent; RAC = ICI.parents[1]; sys.path[:0] = [str(RAC / "quotidien"), str(RAC / "charte")]
import style as Y, fonds as F_
from style import N, I, J, R
_d = os.getcwd(); os.chdir(RAC / "charte"); import ile, isle_ref; os.chdir(_d)
CORAIL, H, T = "#D9503F", 1350, "\n\n"; PH = Path(".")
CSS = ".t{font:500 42px/1.36 A;letter-spacing:-.005em;text-wrap:pretty}.p{font:500 34px/1.36 A;text-wrap:pretty}.f{font:700 46px/1.2 A;letter-spacing:-.01em;text-wrap:balance}.h{font:800 118px/.96 A;text-transform:uppercase;letter-spacing:-.025em}"
def fr(t): return re.sub(r"(\d) (?=\d{3}\b|km|m\b|°|h\b|av\.)", "\\1\u00a0", re.sub(r" (?=[?!:;»])", "\u00a0", t.replace("'", "’").replace("« ", "«\u00a0")))
def pt(t): return re.sub(r"(?<=[IVX])e(?= siècle)", '<span style="text-transform:none;font-size:.6em;vertical-align:.45em">e</span>', re.sub(r"(?<=\d)[ \u00a0](km|m)$", "<span style='text-transform:none;font-size:.62em;margin-left:.14em'>\\1</span>", t))
def b(x, y, w, t, cl="t", c=I, st=""): return Y.bloc(fr(t), f"left:{x}px;top:{y}px;width:{w}px;color:{c};{st}", cl)
def bas(x, y, w, t, cl="t", c=I): return Y.bloc(fr(t), f"left:{x}px;bottom:{y}px;width:{w}px;color:{c}", cl)
def ph(f, pos="50% 50%", st="inset:0"): p = PH / (f + ".jpg"); assert p.exists(), p; return Y.photo(p, pos, st)
def fp(f, texte=60, pos="50% 50%"): p = PH / (f + ".jpg"); assert p.exists(), p; return F_.plein(p, texte, H, pos, False)   # photo plein cadre, jamais un aplat (proprietaire, 29/12/2026)
def ombre(h, bas_=True, k="F0"): return f'<div class=a style="left:0;right:0;{"bottom" if bas_ else "top"}:0;height:{h}px;background:linear-gradient({0 if bas_ else 180}deg,{N}{k},{N}C4 48%,{N}00)"></div>'
def boite(x, y, w, h, c, r=0): return f'<div class=a style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};border-radius:{r}px"></div>'
def pg(c, f=N): return Y.page(c, f, H).replace("</style>", CSS + "</style>", 1)
LOGO = lambda sombre=True: Y.logo("right:60px;bottom:58px", 116, sombre)
def rubrique(y, c=I): return Y.bloc("Le savais-tu ?".replace(" ?", "\u00a0?"), f"left:72px;top:{y}px;color:{c};font-size:46px", "g")
def couv(f, a, t, pos="50% 50%", s2=118): return pg(ph(f, pos) + ombre(840) + ombre(260, False, "B0") + rubrique(72) + Y.logo("right:60px;top:58px", 116) + Y.bloc(f'<div class=g style="font-size:86px;color:{I}">{Y.virgule(fr(a), R, 86)}</div><div class=k style="font-size:{s2}px;color:{J};margin-top:8px">{fr(t)}</div>', "left:72px;bottom:92px"))
# --- 1. chiffre choc
def chiffre(f, n, unite, texte, pos="50% 50%", s=300, h=1350): return pg(fp(f, 760 if h == 1350 else h - 60, pos) + Y.bloc(f'<div class=k style="font-size:{s}px;line-height:.86;color:{J}">{pt(fr(n))}</div><div class=g style="font-size:78px;color:{I};margin:18px 0 26px">{fr(unite)}</div><div class=t style="color:{I};width:770px">{fr(texte)}</div>', "left:72px;bottom:86px") + LOGO())
def avant():
    w = 936; o = boite(72, 610, round(w * 32 / 188), 92, R, 6) + boite(72, 850, w, 92, J, 6)
    return pg(fp(G + "midoun/midoun-04") + b(72, 92, 930, "En un siècle,", "g", I, "font-size:86px").replace("siècle,", Y.virgule("siècle,", R, 86)) + b(72, 190, 960, "Six fois plus de monde", "h", J) + b(72, 540, 900, "<b>32 000</b> habitants au début du XXe siècle", "t") + b(72, 780, 900, "<b>188 000</b> habitants en 2024", "t") + b(72, 1010, 780, "Et l’été, les familles qui vivent en France rentrent. Là, tu attends ta place au café.", "t") + o + LOGO())
# --- 2. vrai ou faux
def question(n, f, q, pos="50% 50%"): return pg(ph(f, pos) + ombre(800) + ombre(260, False, "B0") + rubrique(72).replace("Le savais-tu\u00a0?", f"Vrai ou faux, {n} sur 4") + Y.bloc(f'<div class=f style="font-size:74px;line-height:1.1;color:{I};width:900px">{fr(q)}</div>', "left:72px;bottom:210px") + LOGO())
def reponse(vrai, t, d, f, pos="50% 50%"): return pg(fp(f, 60, pos) + b(72, 130, 930, "Vrai." if vrai else "Faux.", "k", J if vrai else R, "font-size:250px;line-height:.9") + b(72, 500, 860, f'<div class=f style="font-size:70px;line-height:1.12;margin-bottom:36px">{t}</div>{d}', "t", I, "font-size:46px") + LOGO())
# --- 3. vingt-quatre monuments, un dessin chacun
def cases():
    D = dict(m='<path d="M8 100V62H20Q50 18 80 62H92V100Z"/><rect x=70 y=14 width=16 height=60 /><path d="M68 16L78 2L88 16Z"/>', g='<path d="M10 100V44L50 14L90 44V100Z"/><path d="M50 40l5 11h12l-9 8 3 12-11-7-11 7 3-12-9-8h12z" fill="{f}"/>', e='<path d="M14 100V52L50 26L86 52V100Z"/><rect x=46 y=0 width=8 height=30 /><rect x=38 y=8 width=24 height=8 />')
    o = ""
    for i in range(24):
        k = "m" if i < 22 else "ge"[i - 22]; x, y = 72 + i % 6 * 158, 440 + i // 6 * 140
        o += f'<svg class=a viewBox="0 0 100 102" style="left:{x}px;top:{y}px;width:112px" fill="{I if k == "m" else J}">{D[k].replace("{f}", N)}</svg>'
    return pg(fp(G + "mosquees/mosquees-37") + b(72, 86, 930, "24 monuments,", "g", I, "font-size:84px").replace("monuments,", Y.virgule("monuments,", R, 84)) + b(72, 186, 940, "Un seul classement", "h", J, "font-size:92px") + o + b(72, 1040, 780, "<b>22 mosquées</b>, <b>une synagogue</b> et <b>une église</b>, protégées ensemble depuis 2023.", "t") + LOGO())
def moitie(f, titre, texte, pos="50% 50%", fond=I, h=720):
    return pg(fp(f, h + 58, pos) + b(72, h + 58, 930, titre, "f", J, "font-size:66px;line-height:1.08") + b(72, h + 58 + 72 * (1 + (len(titre) > 30)) + 28, 790, texte, "t") + LOGO())
# --- 4. la carte
V = dict(hs=(10.8574, 33.8758), mi=(10.9923, 33.8081), er=(10.8594, 33.8139), gu=(10.8656, 33.7325), aj=(10.7566, 33.7264))
def carte(noms, choisi=None, x=40, y=430, w=1000):
    k = w / 616; q = lambda v: (x + (isle_ref.xy(*V[v])[0] + 8) * k, y + (isle_ref.xy(*V[v])[1] + 8) * k); o = f'<svg class=a viewBox="-8 -8 616 572" style="left:{x}px;top:{y}px;width:{w}px"><path d="{ile.BODY}" fill="{I}"/></svg>'
    for v, t in noms.items():
        a, c = q(v); on = v == choisi; r = 26 if on else 13; o += boite(a - r, c - r, 2 * r, 2 * r, CORAIL if on or not choisi else N + "66", 99)
        if on or not choisi: o += Y.bloc(t, (f"left:{a + r + 12:.0f}px" if v not in ("hs", "mi") else f"right:{1080 - a + r + 12:.0f}px") + f";top:{c:.0f}px;transform:translateY(-50%);color:{N};white-space:nowrap;font-size:{44 if on else 38}px", "f")
    return o
NOMS = dict(hs="Houmt Souk", mi="Midoun", er="Erriadh", gu="Guellala", aj="Ajim")
def village(v, f, t, pos="50% 50%"): return pg(fp(f, 812, pos) + b(72, 812, 600, NOMS[v], "h", J, "font-size:80px;white-space:nowrap") + b(72, 920, 560, t, "t") + carte({v: ""}, v, 700, 830, 310) + LOGO())
# --- 5. le plan du menzel
def plan():
    t = lambda x, y, n: f'<circle cx={x} cy={y} r=30 fill="{CORAIL}"/><text x={x} y={y+12} text-anchor=middle font-size=34 font-weight=800 fill="{I}">{n}</text>'
    arbre = "".join(f'<circle cx={x} cy={y} r=24 fill="{N}" fill-opacity=.82 />' for x, y in [(150, 130), (240, 110), (330, 140), (140, 230), (235, 215), (320, 240), (150, 330), (245, 320), (150, 520), (240, 545), (330, 520), (160, 615), (260, 630), (720, 560), (800, 600), (720, 640), (810, 510)])
    d = f'<rect x=60 y=50 width=816 height=640 fill="none" stroke="{N}" stroke-width=16 stroke-dasharray="70 9" stroke-linejoin=round />' + arbre + f'<path d="M480 170H760V400H480Z" fill="{N}"/><rect x=545 y=235 width=150 height=100 fill="{I}"/><rect x=462 y=152 width=70 height=70 fill="{N}"/><rect x=708 y=152 width=70 height=70 fill="{N}"/><circle cx=560 cy=560 r=58 fill="none" stroke="{N}" stroke-width=12 /><circle cx=560 cy=560 r=26 fill="{N}"/>' + t(60, 370, 1) + t(400, 330, 2) + t(620, 285, 3) + t(560, 470, 4)
    L = [("1", "Un talus de terre tout autour"), ("2", "Des oliviers et des palmiers"), ("3", "La maison, avec sa cour au milieu"), ("4", "La citerne, pour garder la pluie")]
    d = d.replace(N, "#X").replace(f'<rect x=545 y=235 width=150 height=100 fill="{I}"/>', f'<rect x=545 y=235 width=150 height=100 fill="{N}"/>').replace("#X", I)
    return pg(fp(G + "menzels-et-houchs/menzels-et-houchs-12") + b(72, 66, 930, "Le plan d’un menzel", "f", J, "font-size:72px") + f'<svg class=a viewBox="0 0 936 740" style="left:72px;top:176px;width:936px;font-family:A">{d}</svg>' + "".join(b(72, 950 + 80 * i, 760, f'<b style="color:{J};display:inline-block;width:56px">{n}</b>{x}', "t") for i, (n, x) in enumerate(L)) + LOGO())
# --- 6. la mer, mois par mois
sys.path.insert(0, str(RAC / "v3/gabarits")); import familles as F
def mer():
    top, k = 1010, 17.5; o = ""
    for i, v in enumerate(F.MER):
        x = 72 + i * 79; h = round(v * k); chaud = round(v) >= 24; o += boite(x, top - h, 58, h, J if chaud else R, 0).replace("border-radius:0px", "border-radius:6px 6px 0 0") + Y.bloc(f"{v:.0f}°", f"left:{x-10}px;top:{top-h-52}px;width:78px;text-align:center;color:{I};font-size:36px", "f") + Y.bloc("JFMAMJJASOND"[i], f"left:{x}px;top:{top+18}px;width:58px;text-align:center;color:{I};font-size:36px", "f")
    return pg(fp(G + "plages/plages-17") + b(72, 80, 930, "La mer,", "g", I, "font-size:86px").replace("mer,", Y.virgule("mer,", R, 86)) + b(72, 178, 930, "Mois par mois", "h", J) + o + b(72, 1120, 800, f"En jaune, les mois où l’eau est à 24° ou plus. Au large, au milieu du mois.", "p") + LOGO())
# --- 7. la frise : un trait qui passe d'une image a l'autre
def date(i, n, f, d, t, x, pos="50% 50%", s=170): return pg(fp(f, 740, pos) + boite(0, 690, 1080, 14, J) + "".join(boite(97 + 148 * j if j != i else 72 + 148 * j, 697 - (14 if j != i else 34), 28 if j != i else 68, 28 if j != i else 68, N if j > i else CORAIL if j == i else J, 99).replace("border-radius", f"border:6px solid {J};box-sizing:border-box;border-radius") for j in range(n)) + b(72, 790, 940, pt(d), "k", J, f"font-size:{s}px;line-height:.95") + b(72, 800 + s, 930, t, "f", I, "font-size:56px") + b(72, 800 + s + 88, 780, x, "t") + LOGO())
# --- 8. le petit dictionnaire
def mot(ar, m, nature, d, ex, f):
    s, c = True, I
    return pg(fp(f) + Y.bloc(ar, f"right:72px;top:96px;font-size:250px;line-height:1.25;color:{J if s else CORAIL};direction:rtl", "g") + b(72, 520, 930, m, "f", c, "font-size:130px;line-height:1") + b(72, 672, 900, nature, "g", J if s else CORAIL, "font-size:52px") + boite(72, 766, 936, 3, c + "44") + b(72, 806, 900, d, "t", c, "font-size:50px;line-height:1.3") + b(72, 1100, 770, ex, "p", c) + LOGO())
# --- 9. les etapes
def etape(n, f, t, x, pos="50% 50%"): return pg(fp(f, 912, pos) + b(56, 40, 300, str(n), "k", J, "font-size:380px;line-height:.9") + b(72, 912, 930, t, "f", J, "font-size:70px") + b(72, 1012, 790, x, "t") + LOGO())
G, B, Q = "djerba/", "djerba/borj-el-kebir/borj-el-kebir-", "djerba/poterie-de-guellala/poterie-de-guellala-"
# id, remplace, titre, images, accroche, description, questions, appel, mots-cles, hashtags
def tout(): return [
("0104S", "0104P", "Djerba en chiffres", lambda: [couv(G + "plages/plages-15", "Djerba,", "En chiffres"),
  chiffre(G + "lagune-et-ras-rmel/lagune-et-ras-rmel-02", "514", "kilomètres carrés", "Presque cinq fois Paris. C’est la plus grande île d’Afrique du Nord."), avant(),
  chiffre(G + "menzels-et-houchs/menzels-et-houchs-12", "53 m", "le point le plus haut", "Il est à Guellala. Oui, c’est ça, notre montagne."),
  chiffre(G + "barques-et-peche/barques-et-peche-20", "2 km", "de mer jusqu’au continent", "C’est tout ce qui nous sépare du reste du pays, en face d’Ajim.", "88% 50%", 260, 850),
  chiffre(G + "djerbahood/djerbahood-07", "250", "fresques en un été", "C’était en 2014, à Erriadh. Des artistes d’une trentaine de pays sont venus peindre les murs.", "62% 50%", 260, 900)],
 "Garde le 53 mètres pour ton prochain quiz.", "Djerba en chiffres : 514 km², près de 188 000 habitants en 2024 et un sommet à 53 mètres.", "Djerba, c'est grand comment ?\n514 km², presque cinq fois Paris. Tu traverses l'île en moins d'une heure en voiture.", "Combien de personnes y vivent ?\nPrès de 188 000 au recensement de 2024, contre 32 000 il y a un siècle.", "Lequel tu ne connaissais pas ? Dis-le en commentaire.", "Djerba en chiffres, population de Djerba, superficie, le savais-tu, culture générale", "#djerba #tunisie #tunisia #lesaviezvous #djerbahood"),
("0117S", "0117P", "Vrai ou faux ?", lambda: [couv(G + "phares/phares-07", "Djerba,", "Vrai ou faux ?", "50% 50%", 108),
  question(1, G + "cote-et-tournages/cote-et-tournages-07", "Star Wars a été tourné à Djerba."), reponse(True, "En avril 1976, à Ajim.", "Une vieille boulangerie du port a servi pour l’extérieur de la cantina. Elle est toujours là, vide.", G + "cote-et-tournages/cote-et-tournages-07"),
  question(2, B + "10", "Pour venir ici, il faut prendre un bateau ou un avion."), reponse(False, "Une route traverse la mer.", "Elle fait un peu plus de six kilomètres et part d’El Kantara. Les Romains passaient déjà par là.", B + "10"),
  question(3, G + "mosquees/mosquees-41", "Toutes les mosquées de l’île se visitent.", "62% 50%"), reponse(False, "Celles où l’on prie, non.", "Si tu n’es pas musulman, tu regardes de l’extérieur. Et franchement, c’est déjà très beau.", G + "mosquees/mosquees-41", "62% 50%"),
  question(4, G + "la-ghriba/la-ghriba-15", "La Ghriba se visite tous les jours."), reponse(False, "Pas le samedi.", "C’est le jour du shabbat. Viens plutôt un matin, avec les épaules et les genoux couverts.", G + "la-ghriba/la-ghriba-15")],
 "Joue sans tricher. On te voit.", "Vrai ou faux sur Djerba : Star Wars, la route sur la mer, les mosquées et la Ghriba.", "Où a été tourné Star Wars à Djerba ?\nÀ Ajim, pour l'extérieur de la cantina, et près de la mosquée Sidi Jmour.", "Peut-on venir à Djerba en voiture ?\nOui, par la route d'El Kantara, ou avec le bac entre Jorf et Ajim.", "Combien de bonnes réponses ? Écris ton score.", "Star Wars Djerba, Ajim, Ghriba, mosquées de Djerba, quiz, vrai ou faux", "#djerba #tunisie #tunisia #starwars #quiz"),
("0125S", "0125P", "Djerba à l'UNESCO", lambda: [couv(G + "mosquees/mosquees-42", "Djerba,", "À l’UNESCO, pourquoi ?", "40% 50%", 72), cases(),
  moitie(G + "menzels-et-houchs/menzels-et-houchs-13", "Ce n’est pas pour une plage.", "C’est pour une façon de vivre. L’eau manquait, alors on s’est installé loin les uns des autres, chacun sur sa terre."),
  moitie(G + "mosquees/mosquees-37", "Des mosquées qui surveillaient la mer.", "Certaines sont posées sur la côte, à portée de voix. Un danger arrivait ? L’alerte passait de l’une à l’autre.", "50% 60%", N),
  moitie(B + "12", "Depuis le 18 septembre 2023.", "Il y a sept zones et 24 monuments à protéger, un peu partout sur l’île.")],
 "On n'est pas classés pour le bronzage.", "Djerba à l'UNESCO : 22 mosquées, une synagogue et une église, classées ensemble depuis 2023.", "Pourquoi Djerba est classée à l'UNESCO ?\nPour sa façon d'habiter une île où l'eau manque, avec des fermes dispersées depuis le IXe siècle.", "Le fort de Houmt Souk en fait partie ?\nNon, et beaucoup de gens le croient. La visite vaut quand même le détour.", "Envoie-la à celui qui dit qu'il connaît l'île par cœur.", "Djerba UNESCO, patrimoine mondial, mosquées de Djerba, Ghriba, menzel", "#djerba #tunisie #tunisia #unesco #patrimoine"),
("0201S", "0201P", "Cinq noms à retenir", lambda: [pg(fp(G + "lagune-et-ras-rmel/lagune-et-ras-rmel-09") + rubrique(72) + Y.logo("right:60px;top:58px", 116) + b(72, 170, 930, "Une île,", "g", I, "font-size:86px").replace("île,", Y.virgule("île,", R, 86)) + b(72, 268, 940, "Cinq noms à retenir", "h", J, "font-size:78px") + carte(NOMS)),
  village("hs", G + "houmt-souk/houmt-souk-06", "La grande ville. Le souk, le port et le fort. Marché le lundi et le jeudi."),
  village("mi", G + "midoun/midoun-04", "Près des hôtels. On y va le vendredi matin, pour le marché."),
  village("er", G + "djerbahood/djerbahood-11", "Des fresques sur les murs, et la Ghriba juste à côté."),
  village("gu", Q + "12", "Les potiers. Et un musée tout blanc, sur la hauteur."),
  village("aj", G + "barques-et-peche/barques-et-peche-21", "Le port de pêche. C’est aussi là que part le bac.")],
 "Avec ces cinq-là, tu peux donner ton avis.", "La carte de Djerba avec cinq noms à retenir : Houmt Souk, Midoun, Erriadh, Guellala et Ajim.", "Où dormir à Djerba ?\nPrès de Midoun pour la plage et les hôtels. À Houmt Souk ou Erriadh pour l'ambiance de village.", "Quels jours sont les marchés ?\nLe lundi et le jeudi à Houmt Souk, le vendredi à Midoun.", "Enregistre la carte pour ton voyage.", "carte de Djerba, villages de Djerba, Houmt Souk, Midoun, Erriadh, Guellala, Ajim", "#djerba #tunisie #tunisia #houmtsouk #midoun"),
("0222S", "0222P", "Le menzel", lambda: [couv(G + "menzels-et-houchs/menzels-et-houchs-12", "Ici, la maison", "Est une ferme", "60% 50%", 100), plan(),
  pg(fp(G + "menzels-et-houchs/menzels-et-houchs-13", 60, "70% 50%") + b(72, 100, 930, "2 à 3", "k", J, "font-size:330px;line-height:.86") + b(72, 420, 930, "hectares", "g", I, "font-size:96px") + b(72, 600, 850, "C’est la taille habituelle d’un menzel.", "f", I, "font-size:62px") + b(72, 800, 800, "Trois ou quatre terrains de foot, avec une seule famille au milieu. Alors oui, le voisin, on l’appelle fort.", "t") + LOGO()),
  moitie(G + "menzels-et-houchs/menzels-et-houchs-13", "Tout se passe à l’intérieur.", "La maison s’appelle le houch. Les pièces donnent sur la cour. Dehors, tu vois surtout du blanc.", "70% 50%", N)],
 "Trois terrains de foot, et une seule famille.", "Le menzel de Djerba expliqué en un plan : la maison, la cour, les oliviers et la citerne.", "C'est quoi un menzel ?\nLe domaine d'une famille : sa maison, ses arbres et son eau. Il fait en général 2 à 3 hectares.", "Où en voir à Djerba ?\nDans la campagne, au milieu de l'île. Beaucoup sont habités, alors reste sur le chemin.", "Tu pourrais y vivre ? Dis-nous.", "menzel, houch, architecture de Djerba, maison djerbienne, campagne", "#djerba #tunisie #tunisia #architecture #menzel"),
("0308S", "0308P", "La mer, mois par mois", lambda: [couv(G + "plages/plages-17", "Elle est bonne ?", "Regarde le mois", "50% 50%", 90), mer(),
  moitie(G + "plages/plages-16", "Octobre gagne contre juin.", "L’eau garde la chaleur de l’été. En juin, il fait déjà beau, mais la mer a encore du retard.", "60% 50%"),
  moitie(G + "couchers-de-soleil/couchers-de-soleil-09", "Et en mars ?", "Tu trempes les pieds, tu cries un peu, et tu vas boire un thé.", "50% 40%", N)],
 "La vraie question, celle que tout le monde pose.", "La température de la mer à Djerba mois par mois, au large et au milieu du mois.", "Quand se baigner à Djerba ?\nDe juin à octobre, c'est le plus agréable. L'eau est au plus chaud en août.", "Peut-on se baigner en mars à Djerba ?\nLes courageux, oui. L'eau reste fraîche.", "Enregistre-la avant de poser tes congés.", "température de la mer Djerba, quand partir à Djerba, se baigner, météo", "#djerba #tunisie #tunisia #plage #vacances"),
("0315S", "0315P", "L'île en sept dates", lambda: [couv(B + "11", "Une île,", "Sept dates", "40% 50%")] + [date(i, 7, *x) for i, x in enumerate([
  (G + "la-ghriba/la-ghriba-16", "586 av. J.-C.", "Ce que raconte la Ghriba", "Des familles juives quittent Jérusalem et arrivent ici. C’est la tradition, transmise jusqu’à nous.", "50% 50%", 118),
  (G + "couchers-de-soleil/couchers-de-soleil-12", "Rome", "Le temps de la pourpre", "Meninx, au sud de l’île, fabrique une teinture hors de prix avec des coquillages."),
  (G + "mosquees/mosquees-37", "VIIIe siècle", "Les ibadites s’installent", "C’est un courant de l’islam attaché à la simplicité. Regarde les mosquées de l’île.", "50% 70%", 130),
  (G + "menzels-et-houchs/menzels-et-houchs-13", "IXe siècle", "Chacun sa terre", "Les fermes se dispersent dans toute l’île. On vit encore un peu comme ça.", "50% 50%", 130),
  (B + "13", "1560", "Bataille en mer", "La flotte ottomane bat celle de l’Espagne et de ses alliés. Le fort de Houmt Souk est assiégé."),
  (G + "midoun/midoun-03", "1956", "L’indépendance", "Le 20 mars, la Tunisie devient indépendante, et Djerba avec elle."),
  (G + "mosquees/mosquees-41", "2023", "Le monde nous regarde", "Djerba entre au patrimoine mondial de l’UNESCO, le 18 septembre.")])],
 "Glisse. Le fil ne casse pas.", "L'histoire de Djerba en sept dates, de la Ghriba à l'UNESCO, en passant par la pourpre et 1560.", "Quelle est l'histoire du fort de Houmt Souk ?\nIl date du Moyen Âge et a été assiégé en 1560, pendant la guerre entre Ottomans et Espagnols.", "C'était quoi, Meninx ?\nLa grande ville romaine de l'île, près d'El Kantara, connue pour sa teinture pourpre.", "Quelle date t'a surpris ? Dis-le en commentaire.", "histoire de Djerba, Meninx, ibadites, Borj El Kebir, Ghriba, UNESCO", "#djerba #tunisie #tunisia #histoire #patrimoine"),
("0328S", "0328P", "Cinq mots d'ici", lambda: [couv(G + "midoun/midoun-05", "Cinq mots,", "Et tu es du coin", "50% 40%", 92),
  mot("حوش", "houch", "la maison", "Des pièces autour d’une cour. On y vit, on y mange, on y dort l’été.", "« Entre dans le houch, il fait trop chaud dehors. »", G + "menzels-et-houchs/menzels-et-houchs-13"),
  mot("منزل", "menzel", "le domaine", "La maison, le champ, les arbres et l’eau. Tout ce qui est à la famille.", "« Mon grand-père connaît chaque olivier du menzel. »", G + "menzels-et-houchs/menzels-et-houchs-12"),
  mot("حومة", "houma", "le quartier", "Plusieurs menzels qui se connaissent depuis toujours. Houmt Souk vient de là : le quartier du marché.", "« Dans la houma, tout se sait. »", G + "houmt-souk/houmt-souk-06"),
  mot("غابة", "ghaba", "la campagne", "Le mot veut dire forêt. Ici, ce sont surtout des oliviers et des palmiers.", "« Dimanche, on déjeune dans la ghaba. »", G + "mosquees/mosquees-41"),
  mot("فسقية", "fesguia", "la citerne", "Un grand réservoir creusé sous la terre, pour garder l’eau de pluie.", "« Il a plu toute la nuit. La fesguia est contente. »", G + "mosquees/mosquees-37")],
 "Place-en un au café, tu vas voir leur tête.", "Cinq mots de Djerba pour comprendre l'île : houch, menzel, houma, ghaba et fesguia.", "Que veut dire Houmt Souk ?\nLe quartier du marché. Houma, c'est le quartier, et le souk, tu connais.", "Quelle langue parle-t-on à Djerba ?\nL'arabe tunisien, et le berbère dans quelques villages comme Guellala. Beaucoup parlent aussi français.", "Tu connais un autre mot d'ici ? Écris-le.", "mots tunisiens, dialecte tunisien, houch, menzel, vocabulaire de Djerba", "#djerba #tunisie #tunisia #dialecte #culture"),
("0412S", "0412P", "Comment naît une jarre", lambda: [couv(Q + "09", "De la terre,", "À la jarre", "50% 50%"),
  etape(1, Q + "20", "On descend la chercher", "L’argile est sous la colline de Guellala. Certaines galeries vont jusqu’à 45 mètres de profondeur.", "72% 50%"),
  etape(2, Q + "10", "On la laisse sécher", "Compte cinq ou six jours. Ensuite, on l’écrase, on la mouille et on la pétrit."),
  etape(3, Q + "21", "On la tourne", "Tout se fait à la main, au pied et à l’œil. Il ne mesure rien, et ça tombe juste.", "80% 50%"),
  etape(4, Q + "22", "L’eau choisit la couleur", "Avec l’eau douce, la poterie sort rouge. Avec l’eau de mer, elle devient blanche."),
  etape(5, Q + "14", "Et puis le feu", "Le four est en partie sous terre. On le nourrit avec du bois d’olivier et des palmes.")],
 "L'eau de mer la rend blanche. Personne n'y croit au début.", "La poterie de Guellala à Djerba en cinq étapes, de l'argile sous la colline jusqu'au four.", "Où voir un potier à Djerba ?\nÀ Guellala, dans le sud de l'île. Plusieurs ateliers se visitent.", "Pourquoi certaines poteries sont blanches ?\nÀ cause de l'eau de mer mélangée à l'argile.", "Envoie-la à la personne qui ramène toujours une jarre dans sa valise.", "poterie de Guellala, potier de Djerba, argile, artisanat tunisien", "#djerba #tunisie #tunisia #poterie #guellala")]
MOIS = {"01": "janvier", "02": "février", "03": "mars", "04": "avril"}
def main(photos, dest, *ids):
    global PH; PH = Path(photos).resolve(); D = Path(dest).resolve(); L = []
    with tempfile.TemporaryDirectory() as t:
        for i, rem, titre, im, acc, desc, q1, q2, fin, cles, tags in tout():
            P = im(); assert 2 <= len(P) <= 10, i
            if not ids or i in ids: [Path(t, f"{i}-{n}.html").write_text(h, "utf-8") for n, h in enumerate(P, 1)]
            leg = fr(T.join([acc, desc, q1, q2, fin, f"Djerba en {MOIS[i[:2]]}, {cles}, visiter Djerba, île de Djerba. Djerba island, Tunisia, travel guide. جربة تونس", tags])); assert 300 < len(leg) < 2200 and len(set(tags.split())) == 5 and not re.search("[—–]", leg), i
            L.append([f"2027-{i[:2]}-{i[2:4]}", "19:00", i, "Carrousel", titre, leg, "", len(P), "produit", fr(desc), rem])
        D.mkdir(parents=True, exist_ok=True); subprocess.run(["node", str(RAC / "quotidien/rendu.js"), t, str(D), "1350"], check=True)
    with (ICI / "savoir.csv").open("w", encoding="utf-8", newline="") as h: w = csv.writer(h, delimiter=";"); w.writerow("date heure id format mots_a_l_image legende cadre images statut texte_alternatif remplace".split()); w.writerows(L)
    print(len(L), "publications,", sum(r[7] for r in L), "images")
if __name__ == "__main__": main(*sys.argv[1:]) if len(sys.argv) > 2 else sys.exit(__doc__)
