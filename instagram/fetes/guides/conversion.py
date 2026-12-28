"""python3 conversion.py PHOTOS PDFS SORTIE [MOT ...]   Six images par guide, faites pour donner envie de commenter le mot. Vraies pages du PDF en apercu. Ne publie rien.
Regle : l'offre, la gratuite, l'abonnement et le mot sont lisibles des la premiere image. Un seul geste demande : commenter le mot."""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
from chiffres import lire   # les nombres montres : comptes dans le PDF
ICI = Path(__file__).resolve().parent; a_ = sys.argv; sys.argv = ["x", a_[1], "/tmp/rien", "AUCUN"]
src = (ICI / "fabriquer.py").read_text("utf-8").replace("\nmain(sys.argv[1], sys.argv[2], sys.argv[3:])", "").replace("Path(__file__)", "Path(FICHIER)")
G_ = {"FICHIER": str(ICI / "fabriquer.py"), "__name__": "g"}; exec(src, G_); B, Photos, I_ = G_["B"], G_["Photos"], G_["I_"]; Y = B.Y; N, I, J, R = B.N, B.I, B.J, B.R; RO = "#B0392B"
# mot : pages du PDF, couverture (titre haut, titre bas, phrase, photo), scene (citation, suite), utile tout de suite (titre, photo, lignes, note), dans le guide (lignes, photo), pages montrees, legende, commentaire epingle, mots-diese
C = {
 "FAMILLE": dict(n=32, c=("Tu pars à Djerba", "Avec des enfants ?", "Quoi faire à chaque âge, page par page", "k:bateau-pirate-07@50,60"),
  s=("« On fait quoi aujourd’hui ? »", "Il est 8 h. Tu n’as pas encore bu ton café."),
  u=("À quel âge, quoi ?", "k:djerba-explore-10@50,50", ["Le poney dès 4 ans", "Le cheval dès 6 ans", "Son prénom en arabe dès 7 ans", "Le kitesurf dès 12 ans"], "Des repères : demande toujours à l’équipe avant."),
  d=(["Une page par âge, du bébé à l’ado", "Deux chasses au trésor prêtes à jouer", "Où manger, où dormir, où aller s’il pleut", "Une semaine déjà organisée", "Un diplôme à leur prénom"], "k:poterie-de-guellala-16@50,50"), p=(2, 4, 15, 30),
  l="32 pages pour tes prochaines vacances à Djerba avec tes enfants. Elles sont gratuites 😍\n\nDedans : 14 activités avec l’âge pour chacune, 4 endroits pour sauter et jouer, 9 adresses où ils vont bien manger, 5 hôtels et 2 chasses au trésor. Et quoi faire quand il pleut. Tout est rangé par âge, avec les cartes.\n\nTu veux le guide ? Commente FAMILLE\nC’est gratuit pour nos abonnés : suis @visitedjerba.",
  e="Écris FAMILLE ici, et le guide est pour toi 👇", t="#Djerba #DjerbaEnFamille #VacancesEnFamille #VoyageAvecEnfants #QueFaireADjerba"),
 "ACTIVITES": dict(n=26, c=("Tu ne sais pas", "Quoi faire à Djerba ?", "17 activités, avec la durée, l’âge et la saison", "k:cheval-et-caleche-15@50,60"),
  s=("« On verra sur place. »", "Et le dernier jour, tu découvres tout ce que tu as raté."),
  u=("Regarde le vent avant", "k:catamaran-01@50,66", ["Pas de vent : le bateau ou le paddle", "Du vent : le kitesurf", "Trop chaud : une huilerie sous la terre", "Tôt le matin : la criée de Houmt Souk"], "Garde la mer pour le jour le plus calme."),
  d=(["17 activités, une page pour choisir", "Combien de temps, dès quel âge, quand", "Six questions à poser avant de payer", "Le plan B s’il pleut ou s’il y a du vent", "Une semaine sans courir partout"], "k:kitesurf-12@50,50"), p=(2, 4, 5, 24),
  l="Après ce guide, tu ne diras plus « on fait quoi ? ». Tu diras « on commence par laquelle ? » 😂\n\n17 activités à Djerba, dont 10 en mer ou sur la lagune : combien de temps ça dure, dès quel âge, et à quel moment y aller. Avec 4 idées s’il pleut et une semaine déjà organisée.\n\nTu le veux ? Commente ACTIVITES\nIl est gratuit pour nos abonnés : suis @visitedjerba.",
  e="Écris ACTIVITES ici, et le guide est pour toi 👇", t="#QueFaireADjerba #Djerba #ActivitesDjerba #VacancesTunisie #VoyageTunisie"),
 "SOIR": dict(n=24, c=("Il est 19 h,", "On fait quoi ?", "Plus de 40 adresses pour ce soir, à Djerba", "l:toumana-piscine@50,60"),
  s=("« Choisis, toi. » « Non, toi. »", "Et à 21 h, vous mangez encore à l’hôtel."),
  u=("Pour le coucher du soleil", "k:couchers-de-soleil-12@50,50", ["Va à l’ouest, vers Sidi Jmour", "La zone des hôtels regarde l’est", "Prends une veste, il fait vite frais", "Garde le contact du taxi pour rentrer"], "Le soleil descend vraiment dans la mer, ce côté-là."),
  d=(["Plus de 40 adresses, chacune avec sa carte", "Dîner, café, rooftop, film ou danse", "Des soirées déjà prêtes, à deux ou entre amis", "Des idées sans alcool et avec les enfants", "Ce qui change hors saison"], "l:daroomi-table-nuit@50,70"), p=(2, 3, 8, 20),
  l="Le message « on fait quoi ce soir ? » arrive toujours vers 19 h. Toi, tu auras déjà la réponse 😏\n\n12 tables pour dîner, 8 adresses pour un café ou une glace, 10 bars, rooftops et plages, 4 endroits où danser et 3 pour le coucher du soleil. Tout Djerba le soir, avec les cartes.\n\nTu veux le guide ? Commente SOIR\nIl est gratuit pour nos abonnés : suis @visitedjerba.",
  e="Écris SOIR ici, et ta soirée est trouvée 👇", t="#DjerbaLaNuit #SortirADjerba #Djerba #HoumtSouk #VacancesTunisie"),
 "ADOS": dict(n=13, c=("« Y a rien à faire", "À Djerba. »", "Envoie-lui ce guide, il va choisir tout seul", "k:kitesurf-12@50,50"),
  s=("« Je peux rester à l’hôtel ? »", "Il l’a dit sans lever les yeux du téléphone."),
  u=("Lance-lui un défi photo", "k:djerbahood-05@50,40", ["Une photo prise du sol", "Trois couleurs, pas une de plus", "Une porte et son dessin", "Le soir, toute la famille vote"], "À Djerbahood, une heure, un téléphone chacun."),
  d=(["Ce qu’il a le droit de faire, à son âge", "Kitesurf, padel, bouée, cheval", "Les décors de la Guerre des étoiles", "Où manger un burger sans toi", "Trois journées déjà prêtes"], "k:quad-et-buggy-03@50,55"), p=(2, 3, 6, 11),
  l="Ton ado a déjà dit qu’il allait s’ennuyer ? Ne réponds rien. Donne-lui ça 😂\n\n13 pages pour lui : 10 activités avec l’âge pour chacune, 8 photos à réussir à Djerbahood, 3 décors de la Guerre des étoiles et 5 adresses où manger sans ses parents.\n\nTu veux le guide ? Commente ADOS\nC’est gratuit pour nos abonnés : suis @visitedjerba.",
  e="Écris ADOS ici, et tu lui montres ça ce soir 👇", t="#Djerba #VacancesAvecAdos #DjerbaEnFamille #KitesurfDjerba #QueFaireADjerba"),
 "BEBE": dict(n=13, c=("Tu pars à Djerba", "Avec un bébé ?", "La plage, les siestes, l’hôtel et la valise", "k:plages-16@50,60"),
  s=("« On a pris le doudou ? »", "Tu as vérifié trois fois. On sait."),
  u=("Une journée avec lui", "k:lagune-et-ras-rmel-05@50,50", ["8 h : la plage, quand il fait doux", "10 h 30 : on rentre pour la sieste", "16 h : une petite sortie, une seule", "18 h 30 : on dîne tôt, au calme"], "Et un soir sur deux, un de vous deux sort."),
  d=(["Trois plages simples avec un bébé", "Ce qu’on évite, pour l’instant", "Quoi demander à l’hôtel avant de réserver", "La valise à cocher", "Trois jours sans se presser"], "k:cheval-et-caleche-13@50,50"), p=(2, 3, 7, 11),
  l="Premier voyage avec ton bébé ? Il y a des questions qu’on se pose à 23 h, la valise ouverte ❤️\n\n3 plages simples, 4 petites sorties, 3 endroits où bien dormir et 8 choses à cocher dans la valise : on a tout mis dans un petit guide de 13 pages.\n\nTu le veux ? Commente BEBE\nIl est gratuit pour nos abonnés : suis @visitedjerba.",
  e="Écris BEBE ici, et le guide est pour toi 👇", t="#DjerbaAvecBebe #VoyagerAvecBebe #Djerba #VacancesEnFamille #JeunesParents")}
# indices de couverture : page du guide, ce qu'on y trouve, et entre crochets un vrai nom du guide, floute
K = {"FAMILLE": [(15, "Une chasse au trésor"), (30, "Un diplôme à son prénom"), (13, "La ferme peu connue : [Lotos]")],
 "ACTIVITES": [(6, "Où chercher les dauphins"), (7, "La plage de sable blanc : [Hessi Jerbi]"), (22, "Le plan B s’il pleut")],
 "SOIR": [(4, "Le meilleur coucher de soleil"), (8, "Le dîner à deux : [Dar Dhiafa]"), (17, "Où danser jusqu’à tard")],
 "ADOS": [(7, "Le décor de cinéma : [Matmata]"), (6, "Un défi photo"), (9, "Où manger un burger")],
 "BEBE": [(4, "La plage la plus simple : [Sidi Mehrez]"), (6, "Ce qu’on évite"), (11, "La valise à cocher")]}
def flou(x): a, _, b = x.partition("["); return B.e(a.strip()) + (f'<span style="filter:blur(9px);margin-left:-6px">{B.e(b[:-1])}</span>' if b else "")
def bande(m, x): return Y.bloc("", f"left:0;right:0;bottom:0;height:400px;background:{J}") + Y.bloc("Commente", f"left:64px;bottom:312px;color:{N};font-size:48px;font-weight:800") + B.fit(f'<div class=k style="font-size:1em">{m}</div>', f"left:64px;width:780px;bottom:122px;color:{N}", 180, 172, 90, 780) + Y.bloc(f"Gratuit pour nos abonnés, {x} pages", f"left:64px;bottom:54px;color:{N};font-size:36px;font-weight:700") + Y.logo("right:48px;bottom:56px", 140, False)
def indices(m): return "".join(f'<div class=a style="left:64px;top:{560 + 122 * k}px;display:flex;align-items:center;gap:22px;background:{I};color:{N};border-radius:20px;padding:20px 30px 20px 20px;font-size:40px;font-weight:700"><span style="background:{RO};color:{I};border-radius:12px;padding:8px 16px;font-size:32px;font-weight:800;white-space:nowrap">page {p}</span>{flou(x)}</div>' for k, (p, x) in enumerate(K[m]))
def liste(L, co, cn, h): return "".join(f'<div style="display:flex;gap:.7em;border-top:2px solid {co}33;padding:.46em 0"><span style="color:{cn};font-weight:800">{k}</span><span>{B.e(x)}</span></div>' for k, x in enumerate(L, 1))
def compte(L): return "".join(f'<div style="display:grid;grid-template-columns:2.9em 1fr;align-items:center;border-top:2px solid {I}33;padding:.2em 0"><span class=k style="font-size:2.05em;line-height:1;color:{J}">{n}</span><span>{B.e(x)}</span></div>' for n, x in L)
def ouvre(m, M, pdf, nb):
    g = C[m]; a, b, _, ph = g["c"]; s = nb[0]; f, p, _ = M.photo(ph); num = lambda i, c: Y.bloc(f"{i}/6", f"right:60px;bottom:26px;color:{c};font-size:26px;font-weight:700")
    P = [B.page(Y.photo(f, p) + B.voile(1000, .88) + Y.bloc("Guide gratuit", f"left:64px;top:70px;background:{R};color:{N};padding:14px 30px;border-radius:99px;font-size:36px;font-weight:800") + B.titre(a, b, "left:64px;top:160px", 310, 950, 124, I, J) + B.fit(B.e(s), f"left:64px;width:960px;top:{440 if len(b) < 15 else 486}px;color:{I};font-weight:800;line-height:1.2", 64, 44, 30, 960) + indices(m) + bande(m, g["n"]), N)]
    q, r = g["s"]; P.append(B.page(B.fit(f'<div class=g style="font-size:1em;line-height:1.08;text-wrap:balance">{B.e(q)}</div>', f"left:64px;width:950px;top:250px;color:{N}", 470, 150, 90) + B.fit(B.e(r), f"left:64px;width:820px;top:800px;color:{N};font-weight:600;line-height:1.3;text-wrap:balance", 230, 56, 40) + Y.logo("left:64px;bottom:70px", 130, False) + num(2, N), R))
    t, ph, L, nt = g["u"]; f, p, _ = M.photo(ph); P.append(B.page(Y.photo(f, p, "left:0;right:0;top:0;height:560px") + B.fit(f'<div class=k style="font-size:1em;white-space:normal;line-height:1;text-wrap:balance">{B.e(t)}</div>', f"left:64px;width:810px;top:606px;color:{N}", 150, 74, 48) + Y.logo("right:56px;top:606px", 100, False) + B.fit(liste(L, N, RO, 0), f"left:64px;right:64px;top:780px;color:{N};font-weight:600;line-height:1.25", 380, 46, 32) + B.fit(B.e(nt), f"left:64px;width:800px;top:1200px;color:{N};background:{J};padding:18px 26px;font-weight:700;line-height:1.25", 110, 32, 26) + num(3, N), I))
    L, ph = g["d"]; f, p, _ = M.photo(ph); P.append(B.page(Y.photo(f, p, "left:0;right:0;top:0;height:430px") + B.titre("Et dans le guide,", "Il y a quoi ?", "left:64px;top:476px", 210, 800, 96, I, J) + Y.logo("right:56px;top:490px", 104, True) + B.fit(compte(nb[1]), f"left:64px;right:64px;top:712px;color:{I};font-weight:600;line-height:1.15", 575, 46, 32) + num(4, I), N))
    v = "".join(f'<img class=a src="file://{pdf}/{m}-{k}.png" style="width:{w}px;left:{x}px;top:{y}px;transform:rotate({z}deg);border-radius:12px;box-shadow:0 18px 50px #0008">' for k, (w, x, y, z) in zip(g["p"], ((470, 60, 330, -5), (470, 555, 300, 4), (450, 90, 790, 3), (450, 560, 780, -4))))
    P.append(B.page(B.titre("Les vraies pages,", "Regarde un peu", "left:64px;top:64px", 210, 800, 96, I, J) + Y.logo("right:56px;top:70px", 104, True) + v, N))
    li = "".join(f'<div style="display:flex;gap:.6em;align-items:baseline;padding:.28em 0"><span class=k style="font-size:1.1em">{k}</span><span>{x}</span></div>' for k, x in enumerate(("Abonne-toi à @visitedjerba", f"Commente {m}", "Ouvre tes messages"), 1))
    P.append(B.page(B.titre("Tu le veux ?", "Il est gratuit", "left:64px;top:110px", 300, 940, 140, N, N, R) + B.fit(li, f"left:64px;width:950px;top:460px;color:{N};font-weight:700;line-height:1.2", 330, 60, 44) + f'<div class=a style="left:64px;right:64px;top:850px;height:230px;background:{N};border-radius:36px"></div>' + B.fit(f'<div class=k style="font-size:1em;text-align:center">{m}</div>', f"left:100px;width:880px;top:900px;color:{J}", 140, 140, 80, 880) + Y.logo("left:64px;bottom:56px", 118, False) + num(6, N), J)); return P
def main(ph, pdfs, sortie, cles):
    M = Photos(ph); out = Path(sortie); out.mkdir(parents=True, exist_ok=True); cles = cles or list(C)
    with tempfile.TemporaryDirectory() as h, tempfile.TemporaryDirectory() as v:
        for m in cles:
            f = Path(pdfs) / f"Visit-Djerba-{m}.pdf"; n = int(next(l.split()[1] for l in subprocess.run(["pdfinfo", f], capture_output=True, text=True, check=True).stdout.splitlines() if l.startswith("Pages:"))); assert n == C[m]["n"], (m, n)
            for k in C[m]["p"]: subprocess.run(["pdftoppm", "-png", "-f", str(k), "-l", str(k), "-scale-to-x", "940", "-scale-to-y", "-1", "-singlefile", f, f"{v}/{m}-{k}"], check=True)
            for i, x in enumerate(ouvre(m, M, v, lire(m, f)), 1): Path(h, f"{m}-envie-{i}.html").write_text(x, "utf-8")
        subprocess.run(["node", str(I_ / "quotidien/rendu.js"), h, str(out), "1350"], check=True)
        for f in Path(h).glob("*.html"): i = out / (f.stem + ".jpg"); im = Image.open(i).convert("RGB"); assert im.size == (1080, 1350) and not any(r > 200 and v < 60 and b > 200 for r, v, b in im.resize((108, 135), 0).get_flattened_data()), (i.name, "photo pas chargee"); im.save(i, quality=88, optimize=True)
    L = "".join(f"\n== {m}\n\nLégende\n{g['l']}\n\n{g['t']}\n\nCommentaire à épingler\n{g['e']}\n" for m, g in C.items()); assert "—" not in L; (ICI / "conversion.txt").write_text("Publications qui donnent envie de commenter. Validées par le propriétaire le 27/12/2026. À publier seulement après un essai réel de commentaire réussi.\n" + L, "utf-8")
main(a_[1], a_[2], a_[3], a_[4:])
