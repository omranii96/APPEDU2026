"""Huit publications inspirees des formats qui marchent chez les magazines de voyage (proprietaire, 29/12/2026) : cartes, valise, choix, mot du pays, et carrousels qui melangent photos et videos. Idees reprises, jamais les images des autres.
python3 idees.py PACKS DEST [ID...]     Ecrit DEST/ID-n.jpg ou .mp4 et idees.csv, lu par publier.py. PACKS : dossier packs du depot prive."""
import csv, json, re, subprocess, sys, tempfile
from pathlib import Path
import savoir as S, cartes as K
from savoir import pt
from savoir import Y, N, I, J, R, CORAIL, H, T, b, bas, ph, fp, ombre, boite, pg, couv, moitie, LOGO, fr, ICI, RAC
C = json.loads((ICI / "cartes.json").read_text("utf-8")); D_ = "djerba/"; TU = "tunisie/"
def deux(x, y, a, t, sa=84, st=112, c=J, c1=I): return Y.bloc(f'<div class=g style="font-size:{sa}px;color:{c1}">{Y.virgule(fr(a), R, sa)}</div><div class=k style="font-size:{st}px;color:{c};margin-top:8px">{fr(t)}</div>', f"left:{x}px;top:{y}px")
def etiq(x, y, t, c=N, f=I, s=40, droite=False, st=""): return f'<div class=a style="{"right" if droite else "left"}:{x:.0f}px;top:{y:.0f}px;background:{f};color:{c};border-radius:12px;padding:10px 20px 12px;font:700 {s}px/1.05 A;white-space:nowrap;text-shadow:none;{st}">{fr(t)}</div>'
# --- la carte des vols. Durees moyennes en vol direct, arrondies : ../donnees/idees.csv
VOLS = [("Paris", 2.35, 48.85, "2 h 50", -150, -34), ("Bruxelles", 4.35, 50.85, "2 h 55", 26, -40), ("Nantes", -1.55, 47.22, "2 h 45", -170, -16), ("Lyon", 4.84, 45.76, "2 h 15", -196, -42), ("Genève", 6.14, 46.2, "2 h 20", 26, -76), ("Toulouse", 1.44, 43.6, "2 h 10", -212, -20), ("Marseille", 5.37, 43.3, "1 h 55", -160, 22), ("Nice", 7.27, 43.7, "1 h 55", 34, -36)]
def vols():
    q = K.projeter(*K.EUROPE); dx, dy = q(10.86, 33.85); h0 = 250
    o = "".join(f'<path d="{d}" fill="{J if n == "Tunisia" else I + "3D"}" stroke="{I}80" stroke-width="2"/>' for n, d in C["europe"].items())
    l = ""; e = ""
    for n, lon, lat, t, ex, ey in VOLS:
        x, y = q(lon, lat); mx, my = (x + dx) / 2 + (dy - y) * .10, (y + dy) / 2 - (dx - x) * .10
        o += f'<path d="M{x} {y}Q{mx:.0f} {my:.0f} {dx} {dy}" fill="none" stroke="{R}" stroke-width="4" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="9" fill="{I}"/>'
        e += Y.bloc(f'<div style="font:600 32px/1 A">{n}</div><div style="font:800 46px/1.05 A;color:{J}">{t.replace(" ", chr(160))}</div>', f"left:{x + ex:.0f}px;top:{y + ey + h0:.0f}px;color:{I};white-space:nowrap;text-shadow:0 0 12px {N},0 0 12px {N}")
    o += f'<circle cx="{dx}" cy="{dy}" r="20" fill="{CORAIL}" stroke="{I}" stroke-width="6"/>'
    return pg(fp(D_ + "lagune-et-ras-rmel/lagune-et-ras-rmel-08") + f'<svg class=a style="left:0;top:{h0}px" width=1080 height=1100 viewBox="0 0 1080 1100">{o}</svg>' + e + deux(72, 62, "Djerba,", "Plus près que tu crois", st=74) + etiq(dx + 34, dy + h0 - 30, "Djerba", N, I, 44) + bas(226, 72, 330, "Vol direct, durée moyenne", "p", I) + Y.logo("left:72px;bottom:58px", 116))
# --- la carte de l'UNESCO
UN = [("Tunis, la médina", 10.171, 36.799, 30, 62), ("Carthage", 10.323, 36.853, 92, 48), ("Sidi Bou Saïd", 10.341, 36.871, 34, -84), ("El Jem", 10.707, 35.296, 66, 26), ("Ichkeul", 9.67, 37.16, -80, -30), ("Kerkouane", 11.1, 36.946, 62, -12), ("Kairouan", 10.1, 35.678, -80, 8), ("Sousse", 10.638, 35.827, 72, -14), ("Dougga", 9.22, 36.42, -76, 14), ("Djerba", 10.86, 33.85, 80, 10)]
def unesco():
    q = K.projeter(*K.TUNISIE); x0, y0 = 40, 330; o = f'<path d="{C["tunisie"]}" fill="{I}"/>'; l = ""
    for i, (n, lon, lat, ex, ey) in enumerate(UN, 1):
        x, y = q(lon, lat); c = CORAIL if n == "Djerba" else N; k = J if n == "Djerba" else I
        o += f'<path d="M{x} {y}L{x + ex} {y + ey}" stroke="{c}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="7" fill="{c}"/><circle cx="{x + ex}" cy="{y + ey}" r="25" fill="{c}" stroke="{I}" stroke-width="4"/><text x="{x + ex}" y="{y + ey + 11}" text-anchor="middle" font-size="31" font-weight="800" fill="{I}">{i}</text>'
        l += Y.bloc(f'<b style="display:inline-block;width:76px;color:{J}">{i}</b>{fr(n)}', f"left:632px;top:{372 + (i - 1) * 74}px;color:{k};font:{800 if n == 'Djerba' else 600} {44 if n == 'Djerba' else 40}px/1 A;white-space:nowrap")
    return pg(fp(D_ + "mosquees/mosquees-42", 60, "40% 50%") + f'<svg class=a style="left:{x0}px;top:{y0}px;overflow:visible;font-family:A" width=560 height=960 viewBox="0 0 560 960">{o}</svg>' + deux(72, 66, "Un petit pays,", "Dix trésors classés", st=82) + l + LOGO())
# --- la valise
def valise():
    A = [("Le couffin", D_ + "souks-et-marches/souks-et-marches-01", "20% 50%"), ("La poterie", D_ + "poterie-de-guellala/poterie-de-guellala-09", "50% 50%"), ("Les babouches", TU + "tapis-et-artisanat/tapis-et-artisanat-02", "50% 80%"),
         ("La fouta", TU + "tapis-et-artisanat/tapis-et-artisanat-10", "50% 50%"), ("Les épices", TU + "epices/epices-02", "40% 60%"), ("La harissa", TU + "cuisine/cuisine-01", "50% 50%"),
         ("L’huile d’olive", TU + "cuisine/cuisine-04", "92% 50%"), ("Le tapis", TU + "tapis-et-artisanat/tapis-et-artisanat-03", "40% 60%"), ("Les bracelets", TU + "tapis-et-artisanat/tapis-et-artisanat-05", "50% 50%")]
    w, h, g, y0 = 336, 336, 12, 276; o = ""
    for i, (n, f, pos) in enumerate(A):
        x, y = 24 + i % 3 * (w + g), y0 + i // 3 * (h + g); o += ph(f, pos, f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px") + etiq(x + 14, y + h - 72, n, s=36)
    return pg(fp(D_ + "souks-et-marches/souks-et-marches-10") + o + deux(72, 52, "Dans ta valise,", "Tu mets quoi ?", st=104))
def choix(L, a, t):
    o = ""
    for i, (n, f, pos) in enumerate(L):
        x, y = i % 2 * 544, 270 + i // 2 * 544; o += ph(f, pos, f"left:{x}px;top:{y}px;width:536px;height:536px") + f'<div class=a style="left:{x + 20}px;top:{y + 20}px;width:92px;height:92px;border-radius:99px;background:{J};color:{N};font:800 58px/92px A;text-align:center">{i + 1}</div>' + etiq(x + 20, y + 446, n, s=42)
    return pg(fp(TU + "epices/epices-03") + o + deux(72, 50, a, t, st=84))
def mot(f, ar, m, t, pos="50% 50%"): return pg(ph(f, pos) + ombre(900) + Y.bloc(ar, f"right:64px;top:40px;font-size:190px;line-height:1.25;color:{J};direction:rtl;text-shadow:0 0 40px {N}", "g") + bas(72, 270, 940, m, "k", J).replace('class="', 'class="') + bas(72, 150, 780, t, "f") + LOGO())
def plein(f, a="", t="", pos="50% 50%", st=112): return pg(ph(f, pos) + (ombre(620) + Y.bloc(f'<div class=g style="font-size:84px;color:{I}">{Y.virgule(fr(a), R, 84)}</div><div class=k style="font-size:{st}px;color:{J};margin-top:8px">{fr(t)}</div>', "left:72px;bottom:72px") if a else "") + (Y.logo("right:60px;top:58px;filter:drop-shadow(0 0 10px #051F2FCC) drop-shadow(0 0 26px #051F2F99)", 116) if a else ""))
def video(f, deb, dur, texte="", haut=.5, zoom=1): return dict(f=f, deb=deb, dur=dur, texte=texte, haut=haut, zoom=zoom)
POISSON = "poisson"   # image tiree de notre video « poisson grille », faite dans main
def moment(t): return Y.page(etiq(64, 1200, t, s=54), "transparent", H)
def tout(): return [
("0108I", "2027-01-08", "0104P", "Non, ce n'est pas la Grèce", lambda: [plein(D_ + "djerbahood/djerbahood-13", "Non,", "Ce n’est pas la Grèce", st=80), video("plages/cabanes-bleues-sur-la-plage-c080", 1, 7), plein(D_ + "houmt-souk/houmt-souk-11"), video("plages/mer-turquoise-et-baigneurs-c089", 2, 7, "", 1, 1.12), plein(D_ + "houmt-souk/houmt-souk-08"), plein(D_ + "lagune-et-ras-rmel/lagune-et-ras-rmel-09", "C’est ici,", "À Djerba")],
 "On nous la fait à chaque fois.", "Des portes bleues, des murs blancs, une mer turquoise : c'est la Tunisie, et c'est Djerba.", "Où trouver ces ruelles ?\nÀ Erriadh, le village des fresques, et dans la vieille ville de Houmt Souk.", "Envoie-la à la personne qui a déjà réservé Santorin.", "🇬🇧 No, this isn’t Greece. This is Djerba, Tunisia.", "portes bleues, Erriadh, Houmt Souk, plage de Djerba", "#djerba #tunisie #tunisia #djerbahood #erriadh", "Carrousel de photos et de vidéos de Djerba : une porte bleue à Erriadh, des cabanes bleues sur la plage, un bougainvillier, une mer turquoise et la lagune vue du ciel."),
("0118I", "2027-01-18", "0201P", "Djerba, plus près que tu crois", lambda: [vols(), plein(D_ + "plages/plages-16", "Ce midi,", "Les pieds dans l’eau", st=84)],
 "Le temps d'un film et d'un café, tu y es.", "Durée moyenne d'un vol direct vers Djerba : environ 1 h 55 depuis Nice ou Marseille, 2 h 10 depuis Toulouse, 2 h 15 depuis Lyon, 2 h 20 depuis Genève, 2 h 45 depuis Nantes, 2 h 50 depuis Paris et 2 h 55 depuis Bruxelles.", "Il y a des vols toute l'année ?\nPas depuis toutes les villes. Certains ne volent qu'en saison, alors regarde tes dates avant de rêver.", "Tu pars d'où, toi ? Dis-le en commentaire.", "🇬🇧 Djerba is closer than you think.", "vol direct Djerba, durée de vol Djerba, aéroport de Djerba, week-end au soleil", "#djerba #tunisie #tunisia #voldjerba #weekendausoleil", "Carte des vols directs vers Djerba avec leur durée moyenne : Nice et Marseille 1 h 55, Toulouse 2 h 10, Lyon 2 h 15, Genève 2 h 20, Nantes 2 h 45, Paris 2 h 50, Bruxelles 2 h 55."),
("0120I", "2027-01-20", "0111P", "Le Club Med de Djerba, tout part d'une éponge", club,
 "Club Med de Djerba : le premier village de Tunisie, on le doit un peu aux éponges.", "En 1895, un armateur grec, Sakellaris Kindynis, s'installe à Djerba pour les éponges, parmi les plus belles de Méditerranée. Son petit-fils, Laris, naît sur l'île. Il pêche le mérou dans une crique déserte, et finit par en parler à Gérard Blitz, le fondateur du Club Méditerranée.\n\nEn 1954, les premières tentes s'installent à la Seguia. Les cases arrivent en 1955. Après quatre ans de fermeture, le village rouvre en juin 1960, avec Laris comme chef de village.", "Djerba la Fidèle ou Djerba la Douce ?\nCe sont deux villages du Club Med. Le premier, celui de 1954, est devenu « la Fidèle », pour ceux qui revenaient chaque année. Il a fermé en 2012. « La Douce » a ouvert en 1971, un peu plus loin.\n\nQue reste-t-il des pêcheurs d'éponges à Djerba ?\nL'église grecque Saint-Nicolas, près du port de Houmt Souk, bâtie sur un terrain offert par le grand-père en 1906. Et juste à côté, l'hôtel du Lotos, l'ancienne maison de la famille.", "Tu y étais, ou tes parents ? Raconte. Et garde tes vieilles photos sous la main, on en reparle bientôt.", "🇬🇧 Tunisia’s first Club Med opened in Djerba in 1954, thanks to a family of Greek sponge fishers.", "Club Med Djerba, Djerba la Fidèle, Djerba la Douce, histoire du Club Med, Gérard Blitz, plage de la Seguia, pêcheurs d'éponges, église grecque de Houmt Souk", "#djerba #tunisie #clubmed #djerbalafidele #djerbaladouce", "Photos d'archives du village du Club Med de Djerba, des tentes de 1954 aux cases blanches, et une page qui raconte toute l’histoire, de 1895 à 2021."),
("0128I", "2027-01-28", "0117P", "Dans ta valise, tu mets quoi ?", lambda: [valise(), moitie(D_ + "musees-et-parure/musees-et-parure-07", "Et ça, tu laisses.", "Vieilles pièces, morceaux de mosaïque, poteries anciennes : les sortir du pays est interdit sans autorisation.", fond=N)],
 "La valise pesait 14 kilos à l'aller.", "Neuf idées à rapporter de Djerba : un couffin, une poterie, des babouches, une fouta, des épices, de la harissa, de l'huile d'olive, un tapis, des bracelets.", "Où acheter ses souvenirs à Djerba ?\nAu souk de Houmt Souk, au marché de Midoun le vendredi, et chez les potiers de Guellala.", "Tu n'as droit qu'à trois. Tu prends lesquels ?", "🇬🇧 You can only pack three. Which ones?", "souvenirs de Djerba, artisanat tunisien, marché de Midoun, poterie de Guellala", "#djerba #tunisie #tunisia #souvenirs #artisanattunisien", "Neuf souvenirs à rapporter de Djerba en photos : couffin, poterie, babouches, fouta, épices, harissa, huile d'olive, tapis et bracelets."),
("0131I", "2027-01-31", "0118P", "Une journée à Djerba", lambda: [plein(D_ + "souks-et-marches/souks-et-marches-10", "Une journée,", "À Djerba"), video("plages/vagues-sur-le-sable-clair-c085", 1, 6, "Le matin"), plein(TU + "couscous/couscous-01"), video("poterie/potier-au-tour-p3", 0, 6, "L’après-midi"), plein(D_ + "couchers-de-soleil/couchers-de-soleil-10"), video("couchers-de-soleil/barques-au-couchant-c059", 5, 7, "Le soir", .9)],
 "On n'a rien prévu. C'était parfait.", "Une journée à Djerba, en photos et en vidéos : le marché aux poissons, la mer, le couscous, un potier de Guellala, et les barques au coucher du soleil.", "Que faire à Djerba en une journée ?\nLe souk et la criée de Houmt Souk le matin, la plage, puis Guellala dans l'après-midi. Garde le soir pour la mer.", "Tu restes à quelle étape, toi ?", "🇬🇧 One day in Djerba. Which part would you stay for?", "que faire à Djerba, une journée à Djerba, Guellala, Houmt Souk", "#djerba #tunisie #tunisia #guellala #houmtsouk", "Carrousel de photos et de vidéos d'une journée à Djerba : marché aux poissons, vagues, couscous, potier et barques au coucher du soleil."),
("0210I", "2027-02-10", "0125P", "Dix trésors classés, dont une île", lambda: [unesco(), plein(D_ + "mosquees/mosquees-42", "Le numéro 10,", "C’est chez nous", "40% 50%", 96)],
 "Le dernier arrivé, c'est Sidi Bou Saïd, en juillet 2026.", "La Tunisie compte dix sites au patrimoine mondial de l'UNESCO : neuf sites culturels et un parc naturel, Ichkeul. Djerba y est entrée en 2023.", "Peut-on en voir plusieurs depuis Djerba ?\nEl Jem et Kairouan se font en voiture, en dormant sur la route. Compte plusieurs jours.", "Tu en as vu combien sur dix ?", "🇬🇧 Ten UNESCO sites in Tunisia, and Djerba is one of them. How many have you seen?", "UNESCO Tunisie, patrimoine mondial, Sidi Bou Saïd, El Jem, Carthage", "#djerba #tunisie #tunisia #unesco #patrimoinemondial", "Carte des dix sites tunisiens du patrimoine mondial : Tunis, Carthage, Sidi Bou Saïd, El Jem, Ichkeul, Kerkouane, Kairouan, Sousse, Dougga et Djerba."),
("0218I", "2027-02-18", "0131P", "Tu prends lequel ?", lambda: [choix([("Le brik", TU + "cuisine/cuisine-05", "60% 50%"), ("Le couscous", TU + "couscous/couscous-01", "50% 50%"), ("Le pain et l’huile", TU + "cuisine/cuisine-03", "25% 60%"), ("Le poisson", POISSON, "50% 50%")], "Un seul,", "Tu prends lequel ?")],
 "Choisir, c'est se fâcher avec une tante.", "Quatre goûts d'ici : le brik qui coule, le couscous, le pain trempé dans l'huile d'olive et le poisson du matin.", "Que manger à Djerba ?\nDu poisson, beaucoup. Le couscous au poisson, le brik à l'œuf et le riz djerbien cuit à la vapeur.", "Réponds 1, 2, 3 ou 4. Et défends-toi.", "🇬🇧 Pick only one: 1, 2, 3 or 4?", "que manger à Djerba, cuisine tunisienne, brik, couscous tunisien", "#djerba #tunisie #tunisia #cuisinetunisienne #couscous", "Quatre photos à choisir : un brik, un couscous, du pain avec de l'huile d'olive, du poisson."),
("0228I", "2027-02-28", "0215P", "Le mot du pays : yezzi", lambda: [mot(TU + "epices/epices-03", "يزّي", "Yezzi", "Ça suffit. Sauf qu’on te ressert quand même.")],
 "Dit par ta grand-mère, ça ne marche que dans un sens.", "Yezzi, en tunisien, c'est « ça suffit ». On le dit au serveur qui remplit l'assiette, au cousin qui exagère, au soleil d'août.", "Comment on le prononce ?\nYez-zi, en appuyant sur le z. La main levée aide beaucoup.", "On fait quel mot, la prochaine fois ?", "🇬🇧 Yezzi means “enough”. You’ll still get a second plate.", "mot tunisien, apprendre le tunisien, dialecte tunisien, vocabulaire tunisien", "#djerba #tunisie #tunisia #motdujour #dialectetunisien", "Le mot tunisien yezzi, qui veut dire « ça suffit », sur une photo d'épices.")]
# --- l'histoire du Club Med : photos d'archives envoyees par le proprietaire (29/12/2026), depot prive archives-club-med/
CM = lambda n: str(S.PH.parents[1] / "archives-club-med" / n)
def an(f, d, t, pos="50% 50%", s=250, v=600): return pg(ph(f, pos) + ombre(v) + Y.bloc(f'<div class=k style="font-size:{s}px;line-height:.86;color:{J}">{Y.virgule(fr(d), R, s)}</div><div class=f style="font-size:58px;line-height:1.14;color:{I};margin-top:26px;width:760px">{fr(t)}</div>', "left:72px;bottom:72px") + LOGO())
def coupure(f, fond, w, rot, y, d, t, s=250): return pg(ph(fond) + f'<div class=a style="inset:0;background:{N}80"></div><img class=a src="file://{f}.jpg" style="left:{(1080 - w) // 2}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);border:14px solid #FBF6E9;box-shadow:0 26px 60px #000A">' + ombre(760) + Y.bloc(f'<div class=k style="font-size:{s}px;line-height:.86;color:{J}">{Y.virgule(fr(d), R, s)}</div><div class=f style="font-size:58px;line-height:1.14;color:{I};margin-top:26px;width:760px">{fr(t)}</div>', "left:72px;bottom:72px") + LOGO())
HISTOIRE = [
    ("Fin du XIXe siècle", "Les pêcheurs grecs viennent chaque année chercher les éponges de Djerba, parmi les plus belles de Méditerranée. Les Djerbiens, eux, plongent en apnée jusqu’à 20 mètres. Les Grecs apportent la lunette à fond vitré, la gangave (un chalut en métal), puis le scaphandre."),
    ("1895", "Sakellaris Kindynis, armateur de l’île de Kalymnos, s’installe face au port de Houmt Souk. Il y construit son entrepôt d’éponges, puis sa maison."),
    ("1906", "Il offre un terrain aux Grecs de l’île. L’église Saint-Nicolas y est bâtie."),
    ("La guerre", "La mer devient dangereuse, la pêche s’arrête. L’entrepôt et la maison deviennent l’hôtel du Lotos."),
    ("Années 1950", "Laris, le petit-fils, chasse le mérou dans une crique déserte, près du phare de Taguermess. À Paris, il en parle à Gérard Blitz, le fondateur du Club."),
    ("1954", "Le premier Club Med de Tunisie ouvre à la Seguia : des tentes sous des toits de palmes. Trois semaines coûtent 43 200 anciens francs. On vient en DC‑3 par Tunis, trois fois par semaine, puis en caïque."),
    ("1955", "Des cases remplacent les tentes."),
    ("19 juin 1960", "Fermé quatre ans après l’indépendance, le village rouvre en plus petit. Laris en est le chef. Il partira ensuite quarante ans en Polynésie, puis reviendra finir sa vie à Djerba."),
    ("1971", "Un second village ouvre : la Douce, pour son climat. Le premier s’appelle la Fidèle, pour ses habitués."),
    ("1998", "Les cases, sans sanitaires ni électricité, sont refaites en dur."),
    ("2012", "La Fidèle ferme. La Douce continue."),
    ("2021", "Saint-Nicolas, restaurée, retrouve sa première messe depuis 60 ans. L’hôtel du Lotos est toujours là, à côté.")]
def dates(f, a, t, L):
    c = lambda L: "".join(f'<div style="margin-bottom:15px"><div style="font:800 32px/1.1 A;color:{J};margin-bottom:5px">{pt(fr(d))}</div><div style="font:500 26px/1.25 A;color:{I};text-wrap:pretty">{fr(x)}</div></div>' for d, x in L)
    return pg(ph(f) + f'<div class=a style="inset:0;background:{N}DB"></div>' + deux(64, 40, a, t, st=82, sa=62) + Y.logo("right:56px;top:46px", 108) + Y.bloc(c(L[:5]), "left:64px;top:222px;width:456px") + Y.bloc(c(L[5:]), "left:562px;top:222px;width:456px"))
def club(): return [
    plein(CM("bar"), "Le Club Med de Djerba,", "Tout part d’une éponge", st=67),
    dates(CM("palmiers"), "Le Club Med de Djerba,", "Toute l’histoire", HISTOIRE),
    an(CM("voiles"), "1895", "Un armateur grec s’installe à Djerba, pour les éponges."),
    plein(D_ + "phares/phares-06", "Son petit-fils,", "A un coin secret", "47% 50%", 90),
    coupure(CM("journal"), CM("palmiers"), 600, -2.5, 54, "1954", "Il en parle au fondateur du Club. Les tentes arrivent."),
    an(CM("cases"), "1955", "Les cases remplacent les tentes.", v=800),
    coupure(CM("trident"), CM("voiles"), 860, 2, 80, "1960", "Quatre ans de pause, puis on rouvre. Et c’est lui le chef."),
    an(CM("ciel"), "La Fidèle", "Son nom, il le doit à ceux qui revenaient chaque année.", s=150, v=500),
    an(CM("murs"), "1998", "Les mêmes cases, en dur. Et l’électricité, enfin."),
    an(CM("fin"), "2012", "Le village ferme. Tu y étais, toi ?")]
MOIS = {"01": "janvier", "02": "février"}
def credits(P, packs):
    import openpyxl; F = {r[0]: r for r in openpyxl.load_workbook(packs / "CATALOGUE-VISIT-DJERBA.xlsx", read_only=True)["Photos"].iter_rows(values_only=True)}; o = []
    for h in P:
        for f in re.findall(r"/packs/photos/([^\"')]+\.jpg)", h) if isinstance(h, str) else []:
            c = F[f][9]; c = c and str(c).replace(", via Wikimedia Commons", "").split(" from ")[0] + (re.search(r", CC.*", str(c)).group().replace(", via Wikimedia Commons", "") if " from " in str(c) else "")
            if c and "CC" in c and c not in o: o.append(c)
    return "Crédits photo : " + " ; ".join(o) + " (recadrées)." if o else ""
def monter(v, sortie, t):
    """4:5 comme la premiere image, sans son. La video courte est lue une seule fois."""
    pct, W, H_ = v["haut"], round(540 * v["zoom"]) * 2, round(675 * v["zoom"]) * 2; vf = f"scale={W}:{H_}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1350:(iw-1080)/2:(ih-1350)*{pct},fps=30,format=yuv420p"; png = []
    if v["texte"]:
        h = Path(t, "txt.html"); p = Path(t, "txt.png"); h.write_text(moment(v["texte"]), "utf-8"); png = ["-i", str(p)]
        subprocess.run(["node", "-e", "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+process.argv[1]);await p.addStyleTag({content:'html,body{background:transparent!important}'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],omitBackground:true});await b.close()})()", str(h), str(p)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(v["deb"]), "-t", str(v["dur"]), "-i", str(v["src"]), *png, "-filter_complex", f"[0:v]{vf}[a]" + (";[a][1:v]overlay=0:0,format=yuv420p[o]" if png else ";[a]null[o]"), "-map", "[o]", "-an", "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-movflags", "+faststart", str(sortie)], check=True)
def main(packs, dest, *ids):
    global POISSON; packs = Path(packs).resolve(); S.PH = packs / "photos"; D = Path(dest).resolve(); D.mkdir(parents=True, exist_ok=True); L = []
    with tempfile.TemporaryDirectory() as t:
        POISSON = str(Path(t, "poisson")); subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "9.4", "-i", str(packs / "videos/djerba/cuisine/poisson-grille-et-coucher-de-soleil-006.mp4"), "-frames:v", "1", "-q:v", "2", POISSON + ".jpg"], check=True)
        for i, d, rem, titre, im, acc, desc, q, fin, en, cles, tags, alt in tout():
            P = im(); V = [n for n, x in enumerate(P, 1) if isinstance(x, dict)]; assert 1 <= len(P) <= 10 and 1 not in V, i
            for n, x in enumerate(P, 1):
                if ids and i not in ids: continue
                if isinstance(x, dict): x["src"] = packs / "videos/djerba" / (x["f"] + ".mp4"); monter(x, D / f"{i}-{n}.mp4", t)
                else: Path(t, f"{i}-{n}.html").write_text(x, "utf-8")
            leg = fr(T.join(filter(None, [acc, desc, q, fin, en, credits(P, packs), f"Djerba en {MOIS[d[5:7]]}, {cles}, visiter Djerba, île de Djerba. Djerba island, Tunisia, travel guide. جربة تونس", tags]))); assert 300 < len(leg) < 2200 and len(set(tags.split())) == 5 and not re.search("[—–]", leg), i
            L.append([d, "15:00", i, "Carrousel" if len(P) > 1 else "Photo", titre, leg, "", len(P), "produit", fr(alt), rem, ",".join(map(str, V))])
        Path(t, "txt.html").unlink(missing_ok=True); subprocess.run(["node", str(RAC / "quotidien/rendu.js"), t, str(D), "1350"], check=True)
    with (ICI / "idees.csv").open("w", encoding="utf-8", newline="") as h: w = csv.writer(h, delimiter=";"); w.writerow("date heure id format mots_a_l_image legende cadre images statut texte_alternatif remplace videos".split()); w.writerows(L)
    print(len(L), "publications,", sum(r[7] for r in L), "images et videos")
if __name__ == "__main__": main(*sys.argv[1:]) if len(sys.argv) > 2 else sys.exit(__doc__)
