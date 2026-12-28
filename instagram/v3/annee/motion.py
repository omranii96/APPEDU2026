"""Ecrit motion.csv : videos animees de v3/motion. Chacune prend la place de la video indiquee dans « remplace ». Toujours en Reel d'essai (regle du compte)."""
import csv
from pathlib import Path
R = [dict(date="2027-01-24", heure="19:00", id="0124M", format="Reel", mots_a_l_image="Tu crois connaître Djerba ?", images="1", statut="programmé", remplace="0124R",
 texte_alternatif="Vidéo animée sur Djerba : 514 km², presque cinq fois Paris, 188 000 habitants en 2024, un sommet à 53 mètres, la mer de 16 à 29 degrés et plus de deux millions de passagers à l'aéroport.",
 legende="Notre montagne fait 53 mètres. On en est très fiers.\n\nDjerba, c'est 514 km² : Paris rentre presque cinq fois dedans. Près de 188 000 personnes y vivent, six fois plus qu'au début du siècle dernier. Et la mer est plus chaude en octobre qu'en juin.\n\nLequel tu ne savais pas ? Dis-le en commentaire.\n\nQuelle est la superficie de Djerba ?\n514 km², la plus grande île d'Afrique du Nord.\n\nQuand la mer est-elle la plus chaude ?\nEn août, autour de 29 degrés. En octobre, elle est encore à 27.\n\nDjerba en chiffres, superficie de Djerba, population de Djerba, température de la mer à Djerba, aéroport Djerba-Zarzis, visiter Djerba, vacances à Djerba, île de Djerba. Djerba island, Tunisia, facts about Djerba. جربة تونس\n\n#djerba #tunisie #tunisia #lesaviezvous #voyage")]
C = ["date", "heure", "id", "format", "mots_a_l_image", "legende", "images", "statut", "texte_alternatif", "remplace"]
if __name__ == "__main__":
    with (Path(__file__).parent / "motion.csv").open("w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, C, delimiter=";"); w.writeheader(); w.writerows(R)
