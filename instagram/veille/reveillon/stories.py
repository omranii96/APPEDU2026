"""Stories du reveillon : UN lieu par story, jamais deux. python3 stories.py SORTIE [numeros] (rien n'est publie). Fond : la vraie photo du lieu si on l'a, sinon une vraie photo de Djerba ou du desert, jamais la terrasse d'un autre lieu.
Faits lus le 26/12/2026 sur l'affiche ou la page de chaque lieu ; aucun prix. Heure absente = non recoupe. Rien d'important dans les 250 px du haut ni les 300 px du bas."""
import subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parents[1] / "quotidien")); sys.dont_write_bytecode = True
import style as Y
from modeles import bloc
# fichier, numero, nom, taille, programme (heure, quoi), invites. Jamais de numero de telephone (demande du 27/12/2026)
L = [("1-radisson-blu-palace", 1, "Radisson<br>Blu Palace", 140, [("20 h", "Dîner"), ("22 h 30", "Concert"), ("Minuit", "DJ")], "Stanbeat Full Band, DJ Raf et DJ Mahdouch"),
 ("2-grand-casino", 2, "Grand<br>Casino", 188, [("20 h", "Dîner de gala")], "Sarrah Smida & Cadence Band,<br>Chahinez et DJ HEN-TN"),
 ("3-sidi-mansour", 3, "Sidi<br>Mansour", 166, [("19 h 30", "Dîner de gala")], "Mohsen Howess, Zaydboun, Mariem Jerbi,<br>Ayoub Hamza, Wassim Marweni, Liba Show"),
 ("4-djerba-castille", 4, "Djerba<br>Castille", 170, [("Grande soirée", "")], "Abdallah Kriden, Mira, Salem Azabou,<br>Hatem Abid et Aymen Rebai"),
 ("5-el-fondouk", 5, "El<br>Fondouk", 170, [("21 h", "Dîner")], "« Étoiles & Rêves », à Houmt Souk"),
 ("6-dar-el-bhar", 6, "Dar<br>El Bhar", 186, [("19 h", "Dîner et animations")], "« Cap sur 2027 »"),  # complet, lu sur le site de l'hotel le 26/12 : ne pas publier
 ("7-villa-azur", 7, "Villa<br>Azur", 170, [("Dîner et DJ", "")], "Soirée animée par DJ Karim.<br>Sur réservation, avant le 30 décembre"),
 ("8-grand-bowling", 8, "Le Grand<br>Bowling", 146, [("Cabaret", "")], "Bassem Salem, Samar Ettayeb, Cheba Mariem,<br>Cheb Ridha, Cheb Abdou, Mohamed Hajji<br>et Aymen Lahmedi"),
 ("9-desert-sabria", 9, "Une nuit<br>à Sabria", 158, [("14 h", "Rendez-vous à Sabria")], "Dromadaires, feu de bois, dîner et musique<br>sous les étoiles, puis nuit sous la tente", "Réveillon dans le désert", "Contacte-nous pour réserver ta place"),
 ("10-la-taverne", 10, "La<br>Taverne", 188, [("Dîner", "")], "Le menu du Nouvel An, dans la zone touristique"),
 ("11-the-moon-club", 11, "The Moon<br>Club", 144, [("DJ et spectacles", "")], "DJ Bench et DJ Amine-K, cabaret,<br>acrobaties aériennes et spectacle de feu"),
 ("12-jardins-de-toumana", 12, "Les Jardins<br>de Toumana", 104, [("19 h 30", "Cocktail"), ("20 h 30", "Dîner de gala")], "Et un DJ pour finir la soirée"),
 ("13-restaurant-haroun", 13, "Haroun", 158, [("Dîner en musique", "")], "Restaurant à la marina de Houmt Souk,<br>soirée animée par Ala et Amani"),
 ("14-hasdrubal-prestige", 14, "Hasdrubal<br>Prestige", 112, [("Dîner", "")], "Le menu de la Saint-Sylvestre,<br>avec cocktail de bienvenue"),
 ("15-djerba-aqua-resort", 15, "Djerba<br>Aqua Resort", 126, [("18 h 30", "Apéritif"), ("20 h", "Dîner de gala"), ("0 h 15", "DJ")], "Et des animations dès 9 h 30 du matin"),
 ("16-restaurant-203", 16, "203", 280, [("Dîner et DJ", "")], "Restaurant 203, dans la zone touristique.<br>Deux menus au choix : la terre ou la mer"),
 ("17-gaia", 17, "Gaïa", 200, [("Dîner et concert", "")], "Un duo tunisien et arabesque,<br>puis Hammouda en live, jazz et soul"),
 ("18-bach-hamba", 18, "Bach<br>Hamba", 196, [("Le menu des fêtes", "")], "Trois formules, avec cocktail de bienvenue offert", "Tous les soirs, jusqu’au 31"),
 ("19-brunch-radisson", 19, "Radisson<br>Blu Palace", 140, [("11 h à 15 h", "Brunch du Nouvel An")], "Au restaurant Turquoise", "Vendredi 1er janvier")]
MEDIA = Path("/home/user/media")   # photos reelles, jamais dans ce depot public : « w052 » et « 1265 » comme dans quotidien/jeux.py, « p204 » dans sources-2027
FONDS = {1: "w052", 2: "p112@35,50", 3: "w016@30,50", 4: "lcastille", 5: "w057", 6: "w022", 7: "p093", 8: "w119@50,40", 9: "lsabria@55,50", 10: "p171", 11: "1028", 12: "ltoumana@50,60", 13: "pD104", 14: "lhasdrubal", 15: "460", 16: "463", 17: "463@75,50", 18: "pD049", 19: "306"}
def photo(k):
    if k[0] == "l": n, _, pos = k[1:].partition("@"); x, y = (pos or "50,50").split(","); return MEDIA / f"prive/sources-2027/lieux/{n}.jpg", f"{x}% {y}%", ""   # la vraie photo du lieu, envoyee par le proprietaire ou prise sur la page officielle du lieu
    if k[0] != "p": import jeux; return jeux.Medias(MEDIA).photo(k)
    n, _, pos = k[1:].partition("@"); import json; x, y = (pos or "50,50").split(","); return json.loads((MEDIA / "pool.json").read_text())[n], f"{x}% {y}%", ""
def story(fond, nom, t, prog, inv, haut="Réveillon, le 31", action="Réserve ta table ou contacte-nous"):
    p = "".join(f'<div style="margin-right:54px"><div class=k style="font-size:{92 if len(prog) == 1 and len(h) < 14 else 74}px;color:{Y.J}">{h}</div><div style="font-size:42px;font-weight:600;margin-top:8px">{q}</div></div>' for h, q in prog)
    f, cadre, cred = photo(fond); H = 1920
    from PIL import Image; w, h = Image.open(str(f).replace("%20", " ").replace("%28", "(").replace("%29", ")").replace("%27", "'")).size
    if h * 2.6 < 1920: H = 1240   # petite photo : bandeau haut, pour rester nette
    return Y.page(Y.photo(f, cadre, f"left:0;right:0;top:0;height:{H}px")
        + f'<div class=a style="inset:0;background:linear-gradient({Y.N}D0,{Y.N}A6 22%,{Y.N}00 46%),linear-gradient({Y.N}00 48%,{Y.N}{'FF' if H < 1920 else 'C4'} 64%,{Y.N}F0 84%)"></div>'
        + bloc(haut, f"left:68px;top:262px;font-size:{76 if len(haut) < 20 else 62}px;color:{Y.I}", "g") + bloc(nom, f"left:62px;top:356px;font-size:{t}px;color:{Y.I};line-height:.9", "k") + Y.logo("right:68px;top:258px", 128)
        + f'<div class=a style="left:68px;right:68px;bottom:312px;color:{Y.I}"><div style="display:flex">{p}</div><div style="font-size:42px;line-height:1.28;margin-top:26px">{inv}</div><div style="display:flex;align-items:baseline;justify-content:space-between;border-top:2px solid {Y.I}55;margin-top:30px;padding-top:24px"><span style="font-size:42px">{action}</span></div></div>' + (bloc(cred, f"left:20px;bottom:12px;color:{Y.I};font-size:24px") if cred else ""), Y.N)
# Soirees avec artistes : composition d'affiche (lieu et date centres, artistes en tres grand). numero -> (tete d'affiche, suite, mention)
AFFICHE = {1: (["Stanbeat", "Full Band"], "DJ Raf et DJ Mahdouch", "Dîner 20 h · Concert 22 h 30 · DJ à minuit"), 2: (["Sarrah Smida", "& Cadence Band"], "Chahinez et DJ HEN-TN<br>Au menu : langouste, veau en croûte de pistaches<br>et pièce montée du Nouvel An", "Dîner de gala à 20 h"),
 3: (["Mohsen Howess", "Zaydboun", "Mariem Jerbi"], "Ayoub Hamza, Wassim Marweni, Liba Show", "Dîner de gala à 19 h 30"), 4: (["Abdallah Kriden", "Mira", "Salem Azabou"], "Hatem Abid et Aymen Rebai", "Grande soirée"),
 8: (["Bassem Salem", "Samar Ettayeb", "Cheba Mariem"], "Cheb Ridha, Cheb Abdou, Mohamed Hajji<br>et Aymen Lahmedi", "Cabaret"), 11: (["DJ Bench", "× DJ Amine-K"], "Cabaret, acrobaties aériennes et spectacle de feu", "La nuit du Nouvel An"),
 17: (["Hammouda", "en live"], "Jazz et soul, après un duo tunisien et arabesque", "Dîner et concert")}
def affiche(fond, nom, t, tete, suite, mention):
    f, cadre, cred = photo(fond); s = min(150, int(940 / (.70 * max(map(len, tete)))))
    return Y.page(Y.photo(f, cadre) + f'<div class=a style="inset:0;background:linear-gradient({Y.N}E6,{Y.N}99 24%,{Y.N}00 44%),linear-gradient({Y.N}00 42%,{Y.N}B8 60%,{Y.N}F2 82%)"></div>' + Y.logo("left:484px;top:252px", 112)
        + f'<div class=a style="left:60px;right:60px;top:{436 if "ï" in nom else 396}px;text-align:center;color:{Y.I}"><div class=k style="font-size:{int(t * .74)}px;line-height:.92">{nom}</div><div style="display:flex;align-items:center;justify-content:center;gap:26px;margin-top:26px;font-size:44px;font-weight:700;text-shadow:0 0 8px {Y.N},0 0 16px {Y.N},0 0 30px {Y.N}"><i style="width:90px;height:3px;background:{Y.J}"></i>Jeudi 31 décembre<i style="width:90px;height:3px;background:{Y.J}"></i></div></div>'
        + f'<div class=a style="left:60px;right:60px;bottom:312px;text-align:center;color:{Y.I}"><div class=g style="font-size:{60 if len(mention) < 30 else 44}px;white-space:nowrap">{mention}</div><div class=k style="font-size:{s}px;color:{Y.J};line-height:.98;margin-top:20px;white-space:nowrap">{"<br>".join(tete)}</div><div style="font-size:42px;line-height:1.28;margin-top:24px;font-weight:600">{suite}</div><div style="font-size:42px;font-weight:700;margin-top:26px;padding-top:24px;border-top:2px solid {Y.I}55">Réserve ta table ou contacte-nous</div></div>' + (bloc(cred, f"left:20px;bottom:12px;color:{Y.I};font-size:24px") if cred else ""), Y.N)
if __name__ == "__main__":
    if sys.argv[2:3] and sys.argv[2].endswith(".json"):  # la veille du jour : memes champs que L, dans une liste JSON ; le numero est remplace par la photo de fond (« w119@50,40 », « losiris »...)
        import json; AFFICHE.clear(); L = [tuple(x) for x in json.loads(Path(sys.argv.pop(2)).read_text("utf-8"))]
    out = Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        V = [x for x in L if len(sys.argv) < 3 or str(x[1]) in sys.argv[2].split(",")]
        for f, s, *x in V: Path(d, f + ".html").write_text(affiche(FONDS.get(s, s), x[0], x[1], *AFFICHE[s]) if s in AFFICHE else story(FONDS.get(s, s), *x), "utf-8")
        subprocess.run(["node", str(ICI.parents[1] / "quotidien/rendu.js"), d, str(out)], check=True)
