"""Stories du reveillon : UN lieu par story, jamais deux. python3 stories.py SORTIE [numeros] (rien n'est publie).
Faits lus le 26/12/2026 sur l'affiche ou la page de chaque lieu ; aucun prix. Heure ou numero absent = non recoupe. Rien d'important dans les 250 px du haut ni les 300 px du bas."""
import subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parents[1] / "quotidien")); sys.dont_write_bytecode = True
import style as Y
from modeles import bloc
# fichier, scene, nom, taille, programme (heure, quoi), invites, telephone
L = [("1-radisson-blu-palace", 1, "Radisson<br>Blu Palace", 140, [("20 h", "Dîner"), ("22 h 30", "Concert"), ("Minuit", "DJ")], "Stanbeat Full Band, DJ Raf et DJ Mahdouch", "99 24 25 19"),
 ("2-grand-casino", 2, "Grand<br>Casino", 188, [("20 h", "Dîner de gala")], "Sarrah Smida & Cadence Band,<br>Chahinez et DJ HEN-TN", "75 757 537"),
 ("3-sidi-mansour", 3, "Sidi<br>Mansour", 166, [("19 h 30", "Dîner de gala")], "Mohsen Howess, Zaydboun, Mariem Jerbi,<br>Ayoub Hamza, Wassim Marweni, Liba Show", "75 745 555"),
 ("4-djerba-castille", 4, "Djerba<br>Castille", 170, [("Grande soirée", "")], "Abdallah Kriden, Mira, Salem Azabou,<br>Hatem Abid et Aymen Rebai", "93 991 891"),
 ("5-el-fondouk", 5, "El<br>Fondouk", 170, [("21 h", "Dîner")], "« Étoiles & Rêves », à Houmt Souk", "28 988 276"),
 ("6-dar-el-bhar", 6, "Dar<br>El Bhar", 186, [("19 h", "Dîner et animations")], "« Cap sur 2027 »", "75 757 350"),  # complet, lu sur le site de l'hotel le 26/12 : ne pas publier
 ("7-villa-azur", 7, "Villa<br>Azur", 170, [("Dîner et DJ", "")], "Soirée animée par DJ Karim.<br>Sur réservation, avant le 30 décembre", "75 757 257"),
 ("8-grand-bowling", 8, "Le Grand<br>Bowling", 146, [("Cabaret", "")], "Bassem Salem, Samar Ettayeb, Cheba Mariem,<br>Cheb Ridha, Cheb Abdou, Mohamed Hajji<br>et Aymen Lahmedi", "23 220 235"),
 ("9-desert-sabria", 9, "Une nuit<br>à Sabria", 158, [("14 h", "Rendez-vous à Sabria")], "Dromadaires, feu de bois, dîner et musique<br>sous les étoiles, puis nuit sous la tente", "97 504 584", "Réveillon dans le désert", "Réserve ta place"),
 ("10-la-taverne", 10, "La<br>Taverne", 188, [("Dîner", "")], "Le menu du Nouvel An, dans la zone touristique", "54 06 06 06"),
 ("11-the-moon-club", 11, "The Moon<br>Club", 144, [("DJ et spectacles", "")], "DJ Bench et DJ Amine-K, cabaret,<br>acrobaties aériennes et spectacle de feu", "50 888 287"),
 ("12-jardins-de-toumana", 12, "Les Jardins<br>de Toumana", 118, [("Dîner", "")], "Le menu de la Saint-Sylvestre", None),
 ("13-restaurant-haroun", 13, "Haroun", 158, [("Dîner en musique", "")], "Restaurant à la marina de Houmt Souk,<br>soirée animée par Ala et Amani", "75 650 488"),
 ("14-hasdrubal-prestige", 14, "Hasdrubal<br>Prestige", 124, [("Dîner", "")], "Le menu de la Saint-Sylvestre,<br>avec cocktail de bienvenue", "75 759 259"),
 ("15-djerba-aqua-resort", 15, "Djerba<br>Aqua Resort", 126, [("18 h 30", "Apéritif"), ("20 h", "Dîner de gala"), ("0 h 15", "DJ")], "Et des animations dès 9 h 30 du matin", None),
 ("16-restaurant-203", 16, "203", 280, [("Dîner et DJ", "")], "Restaurant 203, dans la zone touristique.<br>Deux menus au choix : la terre ou la mer", "54 682 024"),
 ("17-gaia", 17, "Gaïa", 260, [("Dîner et concert", "")], "Un duo tunisien et arabesque,<br>puis Hammouda en live, jazz et soul", "23 842 342"),
 ("18-bach-hamba", 18, "Bach<br>Hamba", 196, [("Le menu des fêtes", "")], "Trois formules, avec cocktail de bienvenue offert", "29 814 067", "Tous les soirs, jusqu’au 31"),
 ("19-brunch-radisson", 19, "Radisson<br>Blu Palace", 140, [("11 h à 15 h", "Brunch du Nouvel An")], "Au restaurant Turquoise", "99 24 25 19", "Vendredi 1er janvier")]
def story(scene, nom, t, prog, inv, tel, haut="Réveillon, le 31", action="Réserve ta table"):
    p = "".join(f'<div style="margin-right:54px"><div class=k style="font-size:{92 if len(prog) == 1 and len(h) < 14 else 74}px;color:{Y.J}">{h}</div><div style="font-size:42px;font-weight:600;margin-top:8px">{q}</div></div>' for h, q in prog)
    return Y.page(f'<img class=a src="file://{scene}" style="inset:0;width:1080px;height:1920px">'
        + f'<div class=a style="inset:0;background:linear-gradient({Y.N}99,{Y.N}59 24%,{Y.N}00 42%),linear-gradient({Y.N}00 54%,{Y.N}9E 68%,{Y.N}D9 84%)"></div>'
        + bloc(haut, f"left:68px;top:262px;font-size:{76 if len(haut) < 20 else 62}px;color:{Y.I}", "g") + bloc(nom, f"left:62px;top:356px;font-size:{t}px;color:{Y.I};line-height:.9", "k") + Y.logo("right:68px;top:258px", 128)
        + f'<div class=a style="left:68px;right:68px;bottom:312px;color:{Y.I}"><div style="display:flex">{p}</div><div style="font-size:42px;line-height:1.28;margin-top:26px">{inv}</div><div style="display:flex;align-items:baseline;justify-content:space-between;border-top:2px solid {Y.I}55;margin-top:30px;padding-top:24px"><span style="font-size:42px">{action if tel else 'Réserve ta table directement auprès de l’hôtel'}</span>' + (f'<b style="font-size:58px;font-weight:700;white-space:nowrap">+216 {tel}</b>' if tel else '') + f'</div></div>', Y.N)
if __name__ == "__main__":
    if sys.argv[2:3] and sys.argv[2].endswith(".json"):  # la veille du jour : memes champs que L, dans une liste JSON
        import json; L = [tuple(x) for x in json.loads(Path(sys.argv.pop(2)).read_text("utf-8"))]
    out = Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        V = [x for x in L if len(sys.argv) < 3 or str(x[1]) in sys.argv[2].split(",")]
        subprocess.run(["node", str(ICI / "scenes.js"), d, ",".join(str(x[1]) for x in V)], check=True)
        for f, s, *x in V: Path(d, f + ".html").write_text(story(f"{d}/{s}.png", *x), "utf-8")
        subprocess.run(["node", str(ICI.parents[1] / "quotidien/rendu.js"), d, str(out)], check=True)
