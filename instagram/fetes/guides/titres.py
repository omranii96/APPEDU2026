"""python3 titres.py : range les 150 titres du proprietaire en sujets uniques et ecrit titres.csv. Aucun volume de recherche : seulement ce que Google propose en complement (releve du 27/12/2026, suggestions-google.txt)."""
import csv
from pathlib import Path
ICI = Path(__file__).resolve().parent
# sujet ; numeros du proprietaire ; titre retenu ; serie ; format d'abord ; appui (guide) ; Google le propose ; etat
T = """Que faire à Djerba|1 8 41 42 43 44 46 50|Que faire à Djerba ?|Que faire à Djerba|carrousel, article|ACTIVITES|oui|prêt à valider
Que visiter à Djerba|2 3 4 5 6 7 9|Que visiter à Djerba en premier ?|Que faire à Djerba|carrousel|TROISJOURS|non relevé|article prêt, carrousel à faire
Se présenter|12 13 14 15 16 17 18 111|Ça, c’est Djerba.|Que faire à Djerba|Reel|aucun|non relevé|images à tourner
Au-delà de la plage|10 11 19 115|Tu pensais que Djerba, c’était juste la plage ?|Que faire à Djerba|carrousel|ACTIVITES|non relevé|prêt à valider (Une journée sans plage)
Guide complet|20|Tout Djerba, dans un seul guide|Que faire à Djerba|PDF|DJERBA|non relevé|en dernier
Que visiter en Tunisie|21 22 23 24 25 26 27 28 37 38 40 112|Que visiter en Tunisie ?|Au-delà de Djerba|carrousel|EXCURSION|oui|à écrire
Tunisie autrement|29 30 36 114|Oui, cet endroit existe vraiment en Tunisie|Au-delà de Djerba|Reel|EXCURSION|non relevé|images à choisir
Villages et paysages|31 32 34 80|Quatre villages du Sud à voir une fois|Au-delà de Djerba|carrousel|EXCURSION|non relevé|à écrire
Plages|33|Quelle plage choisir à Djerba ?|Que faire à Djerba|carrousel|PLAGES|oui|à écrire
Expériences|35 64 65 48 49|Rater un bol chez un potier|Que faire à Djerba|Reel|ACTIVITES|non relevé|plan écrit
Du nord au sud|39 84|De Tunis à Djerba, on s’arrête où ?|Au-delà de Djerba|article|EXCURSION|oui|à écrire
En mer|47|Que faire en mer à Djerba ?|Que faire à Djerba|carrousel|ACTIVITES|non relevé|textes prêts dans le guide
En famille|51 52 96|Que faire à Djerba en famille ?|Djerba en famille|carrousel, PDF|FAMILLE|oui|prêt à valider
Avec des ados|53|Que faire à Djerba avec tes ados ?|Djerba en famille|PDF|ADOS|non relevé|prêt à valider
En couple|54 97|Que faire à Djerba en couple ?|Que faire à Djerba|carrousel|COUPLE|oui|à écrire
Entre amis|55 98|Que faire à Djerba entre amis ?|Que faire à Djerba|carrousel|AMIS|non relevé|à écrire
Sensations|56 58|Djerba, pour ceux qui ne tiennent pas en place|Que faire à Djerba|Reel|ACTIVITES|non relevé|images à tourner
Culture|57|Une matinée à Houmt Souk|Que faire à Djerba|carrousel|TROISJOURS|non relevé|à écrire
Dehors|59 63|Sortir de l’hôtel, une fois au moins|Que faire à Djerba|carrousel|ACTIVITES|non relevé|à écrire
Le soir|60|Que faire à Djerba le soir ?|Djerba le soir|PDF, carrousel|SOIR|oui|guide validé, carrousel à faire
Quand il pleut|61|Que faire à Djerba quand il pleut ?|Que faire à Djerba|carrousel|ACTIVITES|oui|prêt à valider
En hiver|62 108|Djerba en hiver : on fait quoi ?|Mois par mois|carrousel, article|HIVER|oui|à écrire en premier
Excursions|45 66 67 68 69|Quelle excursion choisir depuis Djerba ?|Au-delà de Djerba|carrousel, article|EXCURSION|oui|à écrire
Autour de Djerba|70 71|Que faire autour de Djerba ?|Au-delà de Djerba|carrousel|EXCURSION|non relevé|à écrire
Désert|72 73 74 77 78 79|Le désert depuis Djerba : combien d’heures de route ?|Au-delà de Djerba|carrousel, article|EXCURSION|oui|à écrire
Nuit au Sahara|75 76|Dormir une nuit dans le désert|Au-delà de Djerba|Reel|EXCURSION|non relevé|images à tourner
Road trip|81 82|Trois jours en voiture depuis Djerba|Au-delà de Djerba|article|EXCURSION|non relevé|à écrire
Tour de l’île|83|Le tour de Djerba en une journée|Que faire à Djerba|carrousel|TOUR|non relevé|à écrire
Star Wars|85|La Guerre des étoiles, à Djerba et autour|Au-delà de Djerba|carrousel, article|EXCURSION|oui|à écrire
Envie de partir|86 87 88 89 90 94 95 117 119 123 128 129|On échange ton bureau contre cette vue ?|Tu reconnais ?|Reel|aucun|non relevé|images à choisir
Préparer son voyage|91 92 93|Ce qu’il faut savoir avant de venir à Djerba|Que faire à Djerba|carrousel, article|INFOS|oui|à écrire
Partir seul|99|Djerba, si tu pars seul ou seule|Que faire à Djerba|article|SOLO|oui|à écrire
Première fois|100|Ta première fois à Djerba|Que faire à Djerba|carrousel|ERREURS|non relevé|à écrire
Combien de jours|101 102 103 104 105 106|Une journée, trois jours ou une semaine à Djerba ?|Que faire à Djerba|carrousel, article|TROISJOURS, SEMAINE|non relevé|à regrouper en un seul article
Saisons|107 109 110|Djerba en avril (puis un par mois)|Mois par mois|carrousel, article|QUAND|oui|à écrire en premier
Quiz|113 116|Tu reconnais cet endroit ?|Tu reconnais ?|quiz, story|aucun|non relevé|prêt à valider
Envoie à quelqu’un|118 130|À qui tu enverrais ça ?|Tu reconnais ?|Reel|aucun|non relevé|images à choisir
La vie ici|120 122 125|La journée d’un potier de Guellala|Tu reconnais ?|Reel|aucun|non relevé|accord et tournage nécessaires
Djerba te manque|121 124 126 127|Le plus dur à Djerba, c’est le vol du retour|Tu reconnais ?|publication|aucun|non relevé|texte prêt
Things to do|131 132 144 148 150|Things to do in Djerba|Things to do in Djerba|carousel, article|aucun en anglais|oui|prêt à valider
Places to visit|133 135 138 139 140 143|Places to visit in Djerba|Things to do in Djerba|carousel|aucun en anglais|oui|à écrire
Tunisia|134 146|Best places to visit in Tunisia|Things to do in Djerba|article|aucun en anglais|oui|à écrire
Travel guide|136 137|Djerba travel guide|Things to do in Djerba|PDF|aucun en anglais|non relevé|après validation d’ACTIVITES
With kids|141|Djerba with kids|Things to do in Djerba|carousel|aucun en anglais|oui|à traduire
For couples|142|Djerba for couples|Things to do in Djerba|carousel|aucun en anglais|oui|à écrire
Day trips|145 149|Day trips from Djerba|Things to do in Djerba|carousel, article|aucun en anglais|oui|à écrire
One week|147|One week in Djerba|Things to do in Djerba|article|aucun en anglais|non relevé|à écrire"""
L = [x.split("|") for x in T.split("\n")]; assert all(len(x) == 8 for x in L), [x for x in L if len(x) != 8]
n = sorted(int(k) for x in L for k in x[1].split()); assert n == list(range(1, 151)), (set(range(1, 151)) - set(n), [k for k in n if n.count(k) > 1])
with (ICI / "titres.csv").open("w", encoding="utf-8-sig", newline="") as f: w = csv.writer(f, delimiter=";"); w.writerow(["sujet", "numeros", "titre retenu", "serie", "format d'abord", "guide", "propose par Google", "etat"]); w.writerows(L)
from collections import Counter; print(len(L), "sujets", Counter(x[3] for x in L), "Google", sum(x[6] == "oui" for x in L))
