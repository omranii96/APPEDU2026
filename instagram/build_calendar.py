"""Source du calendrier : écrit calendar.json (lu par publish.py) et CALENDRIER.md (lisible)."""
import json
from pathlib import Path

HERE = Path(__file__).parent
R, C = "REELS", "CAROUSEL"
# (jour, heure de Paris, format, titre, à filmer / photographier, légende, hashtags)
POSTS = [
 ("2027-01-04","12:30",R,"Attends… c'est la Tunisie ?","5 plans de 2 s : ruelle blanche, porte bleue, mer, palmier, sourire d'un habitant. Commencer par le plan le plus surprenant.","Attends… c'est la Tunisie, ça ? 🇹🇳\n\nOui. Et plus précisément Djerba.\n\nEnvoie ce Reel à la personne avec qui tu veux partir en 2027 ✈️","#djerba #visitedjerba #tunisie #voyage"),
 ("2027-01-06","12:30",C,"5 endroits à enregistrer","5 photos : Houmt Souk, Djerbahood (Erriadh), Guellala, Borj El Kebir, une plage. La plus belle en premier.","5 endroits à enregistrer avant ton voyage à Djerba 📌\n\n1. Houmt Souk et ses marchés\n2. Djerbahood, le street art d'Erriadh\n3. Guellala, le village des potiers\n4. Borj El Kebir, le fort face à la mer\n5. La plage, évidemment\n\nTu commences par lequel ? 👇","#djerba #visitedjerba #houmtsouk #djerbahood #tunisie"),
 ("2027-01-08","18:30",R,"15 secondes de calme","Un seul plan fixe de vagues, son réel, sans musique ni parole.","15 secondes de calme. Mets le son 🔊🌊\n\nEnregistre pour les jours où tu en as besoin.","#djerba #visitedjerba #mer #detente"),
 ("2027-01-10","12:30",R,"Djerba en janvier, ça donne quoi ?","Filmer le jour même : ciel, terrasse, plage, tenue portée. Montrer la vraie météo.","Djerba en janvier, ça donne quoi ? ☀️🧥\n\nDes journées douces, des soirées fraîches et une île très calme. Pas la saison pour se baigner, mais parfaite pour se balader.\n\nTu viendrais en hiver ? Oui ou non 👇","#djerba #visitedjerba #tunisie #hiverausoleil"),
 ("2027-01-11","12:30",R,"Une porte toutes les 2 secondes","8 portes différentes, même cadrage, une coupe toutes les 2 s.","Une porte de Djerba toutes les 2 secondes 🚪💙\n\nLaquelle est ta préférée ? Donne son numéro 👇","#djerba #visitedjerba #architecture #tunisie"),
 ("2027-01-13","12:30",C,"Djerbahood en 6 murs","6 photos de fresques à Erriadh. Citer les artistes quand leur nom est visible.","Un village entier devenu galerie à ciel ouvert 🎨\n\nDjerbahood, à Erriadh : des artistes du monde entier ont peint les murs du village, et on le visite simplement en marchant.\n\nSwipe et dis-nous ta fresque préférée 👉","#djerbahood #djerba #visitedjerba #streetart #erriadh"),
 ("2027-01-15","18:30",R,"Les mains du potier","Gros plans à Guellala : tour, argile, eau. Son réel. Demander l'accord de l'artisan.","Des mains, de l'argile et beaucoup de patience 🏺\n\nÀ Guellala, la poterie fait partie de la vie du village.\n\nEnvoie-le à quelqu'un qui aime l'artisanat 🤍","#guellala #djerba #visitedjerba #poterie #artisanat"),
 ("2027-01-17","12:30",R,"Djerba en 3 mots","Micro-trottoir : 4 à 5 vraies personnes, 3 mots chacune. Accord de chaque personne filmée.","On leur a demandé de décrire Djerba en 3 mots 🎤\n\nÀ toi : tes 3 mots ? 👇","#djerba #visitedjerba #microtrottoir #tunisie"),
 ("2027-01-18","12:30",R,"Une journée parfaite","Matin café, midi marché, après-midi village, soir coucher de soleil. 4 plans de 3 s, heure affichée.","Une journée parfaite à Djerba ⏰\n\n☕ Le matin : café à Houmt Souk\n🐟 Le midi : poisson grillé\n🎨 L'après-midi : balade à Djerbahood\n🌅 Le soir : coucher de soleil\n\nEnregistre-la pour ton voyage 📌","#djerba #visitedjerba #itineraire #voyage"),
 ("2027-01-20","12:30",C,"À goûter absolument","5 photos : brik, couscous au poisson, poisson grillé, thé, pâtisserie. Lumière naturelle.","À goûter au moins une fois à Djerba 🍽️\n\n1. Le brik, bien croustillant\n2. Le couscous au poisson\n3. Le poisson grillé du jour\n4. Le thé\n5. Les pâtisseries\n\nOn a oublié quoi ? 👇","#djerba #visitedjerba #cuisinetunisienne #food"),
 ("2027-01-22","18:30",R,"Le brik qui croustille","Friture puis première bouchée, micro tout près. Son réel.","Écoute ce croustillant 🔊🤤\n\nTague la personne qui te doit un brik.","#brik #djerba #visitedjerba #food #tunisie"),
 ("2027-01-24","12:30",R,"Les flamants roses","Flamants à distance, au zoom, sans les déranger ni utiliser de drone. À remplacer s'il n'y en a pas.","Non, ce n'est pas un filtre 🦩\n\nDes flamants roses à Djerba. On les regarde de loin, on ne les dérange pas.\n\nTu savais qu'on pouvait en voir ici ?","#djerba #visitedjerba #flamantsroses #nature"),
 ("2027-01-25","12:30",R,"Avant que l'île se réveille","Lever du jour : rues vides, pêcheurs, première lumière.","Djerba, avant que tout le monde se réveille 🌅\n\nTeam lever de soleil ou team grasse matinée ? 👇","#djerba #visitedjerba #leverdesoleil #tunisie"),
 ("2027-01-27","12:30",C,"Préparer son voyage","5 photos : aéroport ou avion, valise, rue, plage, hébergement.","Tu prépares Djerba ? Enregistre ce post 📌\n\n✈️ L'île a son propre aéroport : Djerba-Zarzis\n🧥 En hiver, prévois une veste pour le soir\n👟 De bonnes chaussures pour les villages\n💵 Un peu de liquide pour les marchés\n🤝 Demande toujours avant de photographier quelqu'un\n\nUne question ? Pose-la en commentaire 👇","#djerba #visitedjerba #conseilsvoyage #tunisie"),
 ("2027-01-29","18:30",R,"Mer ou village ?","Écran coupé en deux : mer d'un côté, village de l'autre.","Tu n'as qu'une journée à Djerba. Tu choisis quoi ?\n\nA. La mer 🌊\nB. Les villages 🏘️\n\nA ou B en commentaire 👇","#djerba #visitedjerba #voyage #tunisie"),
 ("2027-01-31","12:30",R,"On compte les jours","Reprendre l'idée de votre meilleur Reel (mars 2026) avec de nouvelles images : verre, mer, soleil.","On compte les jours avant l'été 🍹🏝️\n\nTu viens avec qui ?","#djerba #visitedjerba #ete2027 #vacances"),
]
JOURS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split()

def main():
    from datetime import date
    out, md = [], ["# Calendrier Instagram @visitedjerba, janvier 2027", "",
        "Heures de Paris. Déposez les fichiers dans `instagram/media/` avec le nom indiqué.",
        "Une publication sans fichier est ignorée, jamais remplacée.", "",
        "| N° | Date | Format | Sujet | Fichiers | À filmer |", "|---|---|---|---|---|---|"]
    for n, (d, h, f, t, brief, cap, tags) in enumerate(POSTS, 1):
        i = f"{n:02d}"
        out.append({"id": i, "date": d, "time": h, "format": f, "title": t, "brief": brief, "caption": f"{cap}\n\n{tags}"})
        j = JOURS[date.fromisoformat(d).weekday()]
        fichiers = f"`{i}.mp4`" if f == R else f"`{i}-1.jpg`, `{i}-2.jpg`…"
        md.append(f"| {i} | {j} {d[8:]}/{d[5:7]} {h} | {'Reel' if f==R else 'Carrousel'} | {t} | {fichiers} | {brief} |")
    md += ["", "## Légendes", ""]
    for p in out:
        md += [f"### {p['id']}. {p['title']}", "", *("> " + l for l in p["caption"].split("\n")), ""]
    (HERE/"calendar.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    (HERE/"CALENDRIER.md").write_text("\n".join(md))

if __name__ == "__main__":
    main()
