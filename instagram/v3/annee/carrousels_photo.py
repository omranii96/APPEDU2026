"""Carrousels « belles images » (proprietaire, 28/12/2026) : un seul lieu par carrousel, des photos pleine page, un titre sur la premiere seulement.
python3 carrousels_photo.py PHOTOS DEST     PHOTOS : packs/photos du depot prive. Ecrit DEST/ID-n.jpg et carrousels-photo.csv, lu par publier.py : chaque ligne prend la place de la photo seule indiquee dans « remplace »."""
import csv, json, subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; D, S, T = "djerba/", "sahara-et-sud/", "\n\n"
CARTE = "Regarde la carte officielle de ton pays avant de prendre la route du Sud."
FIN = "visiter Djerba, vacances à Djerba, île de Djerba. Djerba island, Tunisia, things to do in Djerba. جربة تونس"
# id, remplace, photos (cadrage apres @), titre, accroche, description, questions, appel, mots-cles, hashtags
L = [
("0111C", "0111P", [D+"lagune-et-ras-rmel/lagune-et-ras-rmel-"+x for x in ("09", "04", "03", "07", "10@50,60", "06")], "La lagune, vue d'en haut",
 "Laquelle tu gardes en fond d'écran ?", "La lagune de Djerba et Ras Rmel en six images : le sable clair, l'eau verte, les chevaux et le soleil qui descend.",
 "Comment aller à Ras Rmel ?\nEn bateau, au départ du port de Houmt Souk, quand la mer est calme.", "Peut-on s'y baigner ?\nSeulement là où c'est surveillé. Les courants peuvent être forts.",
 "Envoie-la à la personne avec qui tu veux partir à Djerba.", "Ras Rmel, lagune de Djerba, plage de Djerba, eau turquoise, sortie en bateau", "#djerba #tunisie #tunisia #plage #lagon"),
("0301C", "0301P", [D+"houmt-souk/houmt-souk-"+x for x in ("11", "09", "08@50,40", "03", "04@30,50", "07")], "Houmt Souk, sans te presser",
 "Tu voulais juste passer cinq minutes.", "Houmt Souk en six images : les bougainvilliers, les arches, les couffins et les chapeaux de paille.",
 "Quel jour aller au marché de Houmt Souk ?\nLe lundi et le jeudi, le matin.", "Peut-on visiter Houmt Souk à pied ?\nOui. Le souk, le port et le fort se font dans la même balade.",
 "Enregistre cette publication pour ton prochain voyage à Djerba.", "Houmt Souk, souk de Djerba, marché, artisanat, bougainvilliers", "#djerba #tunisie #tunisia #houmtsouk #medina"),
("0118C", "0118P", [S+"chenini/chenini-"+x for x in ("10@72,50", "03", "09", "04", "02", "05")], "Un village, dans la montagne",
 "Regarde bien. Il y a des maisons partout.", "Chenini en six images : un village berbère accroché à la montagne, dans le Sud, à voir en excursion depuis Djerba.",
 "C'est loin de Djerba ?\nCompte environ 2 h 15 jusqu'à Tataouine, puis 30 minutes jusqu'à Chenini.", "Faut-il se préparer ?\nDe bonnes chaussures et de l'eau. "+CARTE,
 "Envoie-la à celui qui dit que la Tunisie, c'est juste la plage.", "Chenini, Tataouine, village berbère, Sud tunisien, excursion depuis Djerba", "#djerba #tunisie #tunisia #chenini #tataouine"),
("0405C", "0405P", [D+"cheval-et-caleche/cheval-et-caleche-"+x for x in ("15@78,50", "03", "13@50,50", "05", "14@50,50", "04")], "À cheval, les pieds dans l'eau",
 "Lui, il connaît le chemin. Toi, tu profites.", "Une balade à cheval au bord de l'eau à Djerba, en six images : le sable, la lagune et les palmiers derrière.",
 "Faut-il savoir monter ?\nNon. La balade se fait au pas, avec un guide.", "Quand y aller ?\nLe matin ou en fin de journée, quand il fait plus doux.",
 "Contacte-nous en message privé pour réserver ta balade.", "balade à cheval Djerba, plage, lagune, activité à Djerba", "#djerba #tunisie #tunisia #cheval #plage"),
("0131C", "0131P", [S+"ksar-ghilane/ksar-ghilane-"+x for x in ("07", "04@60,50", "03@62,50", "02", "05", "06")], "Après le désert, la baignade",
 "Oui, il y a de l'eau au bout.", "Ksar Ghilane en six images : une source, des palmiers, un vieux fort dans le sable et les dunes tout autour.",
 "Ksar Ghilane, c'est où ?\nDans le Sud tunisien, aux portes du Sahara. Ça se fait sur deux jours, pas dans la journée.", "Que mettre dans le sac ?\nUn maillot, une écharpe et une grosse veste pour la nuit. "+CARTE,
 "Contacte-nous en message privé pour préparer ton excursion dans le désert.", "Ksar Ghilane, oasis, Sahara tunisien, désert, excursion depuis Djerba", "#djerba #tunisie #tunisia #sahara #oasis"),
("0215C", "0215P", [S+"chott-el-jerid/chott-el-jerid-"+x for x in ("09@55,50", "03@42,50", "06", "07@30,50", "08@50,50", "04")], "Un désert, tout en sel",
 "Non, ce n'est pas de la neige.", "Le Chott el-Jérid en six images : une croûte de sel à perte de vue, et de l'eau qui vire parfois au rose.",
 "Pourquoi l'eau est rose ?\nÀ cause du sel et de tout petits organismes qui y vivent.", "Quand le voir ?\nL'hiver, il reste souvent de l'eau. L'été, tout devient blanc et sec. "+CARTE,
 "Contacte-nous en message privé pour préparer ton excursion dans le désert depuis Djerba.", "Chott el-Jérid, lac salé, Sud tunisien, Tozeur, circuit depuis Djerba", "#djerba #tunisie #tunisia #desert #roadtrip"),
("0314C", "0314P", [D+"poterie-de-guellala/poterie-de-guellala-"+x for x in ("18@50,50", "14", "22@50,50", "13", "21@75,50", "20@72,50")], "À Guellala, la terre tourne",
 "Il fait ça sans regarder. Toi, tu retiens ton souffle.", "Guellala en six images : les mains du potier, l'atelier voûté et les jarres posées dehors.",
 "Peut-on voir un potier travailler ?\nOui, plusieurs ateliers du village ouvrent leur porte. Demande avant de prendre une photo.", "Quoi rapporter ?\nUn bol, un plat ou une petite jarre. Demande un bon emballage pour la valise.",
 "Dis-nous en commentaire ce que tu rapporterais.", "Guellala, poterie de Djerba, potier, artisanat tunisien, atelier", "#djerba #tunisie #tunisia #poterie #artisanat"),
("0322C", "0322P", [S+"chebika-tamerza-mides/chebika-tamerza-mides-"+x for x in ("07", "09@40,50", "08", "05@45,50", "04")], "De l'eau, en pleine montagne",
 "Tu entends la cascade avant de la voir.", "Les oasis de montagne du Sud tunisien en cinq images : une eau bleu clair, des palmiers et de grands canyons.",
 "C'est près de Djerba ?\nNon, c'est de l'autre côté du Sud, vers Tozeur. Ça se fait dans un circuit de plusieurs jours.", "Que prévoir ?\nDes chaussures qui tiennent bien, ça glisse près de l'eau. "+CARTE,
 "Envoie-la à la personne qui conduit.", "Chebika, Midès, Tamerza, oasis de montagne, Tozeur, circuit depuis Djerba", "#djerba #tunisie #tunisia #oasis #roadtrip"),
]
MOIS = {"01": "janvier", "02": "février", "03": "mars", "04": "avril"}
def main(photos, dest):
    P, dest = Path(photos).resolve(), Path(dest).resolve(); F, R = [], []
    for i, rem, ph, titre, acc, desc, q1, q2, fin, cles, tags in L:
        sl = [dict(photo=str(P / (x.partition("@")[0] + ".jpg")), mots=titre if k == 0 else "", **({"pos": "{}% {}%".format(*x.partition("@")[2].split(","))} if "@" in x else {})) for k, x in enumerate(ph)]
        F.append(dict(id=i, modele="nu", slides=sl)); leg = T.join([acc, desc, q1, q2, fin, f"Djerba en {MOIS[i[:2]]}, {cles}, {FIN}", tags]).replace("'", "’")
        assert 300 < len(leg) < 2200 and tags.count("#") == 5 and "Djerba" in desc + q1 + cles, i
        R.append([f"2027-{i[:2]}-{i[2:4]}", "19:00", i, "Carrousel", titre, leg, "", len(sl), "produit", (desc if "Djerba" in desc else "Excursion depuis Djerba. " + desc).replace("'", "’"), rem])
    with tempfile.TemporaryDirectory() as t:
        j = Path(t, "f.json"); j.write_text(json.dumps(F)); subprocess.run([sys.executable, str(ICI.parent / "gabarits/charte.py"), str(j), "--photos", str(P), "--dest", str(dest)], check=True)
    with (ICI / "carrousels-photo.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, delimiter=";"); w.writerow("date heure id format mots_a_l_image legende cadre images statut texte_alternatif remplace".split()); w.writerows(R)
    print(len(R), "carrousels,", sum(len(f["slides"]) for f in F), "images")
if __name__ == "__main__": main(*sys.argv[1:]) if len(sys.argv) == 3 else sys.exit(__doc__)
