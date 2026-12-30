# Ramadan à Djerba

**Validé par le propriétaire le 29 décembre 2026 au soir**, avec sa règle : l'appel à la prière commence obligatoirement par le début. Uniquement pendant le Ramadan.

| Quand | Quoi | Fichier |
|---|---|---|
| La veille, 20 h | Annonce et vœux (story + publication) | `annonce` |
| 1er jour | Le mois complet : Houmt Souk, Midoun, Ajim | `mois` |
| Tous les jours, 12 h | Iftar du soir et imsak du lendemain | `midi` |
| Tous les jours, à l'heure du maghrib | Adhan complet en trois stories, une formule différente chaque soir | `maghrib` + `film.py` |
| Veille de l'Aïd, 20 h | Annonce et vœux de l'Aïd | `annonce` |

## Règles

1. **Horaires** : `python3 horaires.py 2027` lit l'imsakia officielle de l'INM (PDF du gouvernorat de Médenine, une page par localité). Code 2 : pas encore publiée. En 2026 elle est sortie deux jours avant le Ramadan ; la chercher chaque jour à partir du 25 janvier 2027.
2. **Dates** : ligne à ajouter dans `confirmation.csv` seulement après l'annonce du Mufti (Diwan Al Ifta, ministère des Affaires religieuses, TAP), avec la source. Sans elle, rien ne sort. L'API AlAdhan se trompait d'un jour en 2026.
3. **AlAdhan (méthode 18) et le calcul du soleil contrôlent, ils ne remplacent pas** : leur maghrib tombait environ 3 minutes avant l'heure officielle, donc trop tôt pour rompre le jeûne. Écart de plus de 6 minutes : arrêt, un humain tranche.
4. L'adhan commence toujours par le premier « Allahou Akbar » : 0,8 s de silence avant (`TETE`), trois stories dans l'ordre, et aucune suite si la précédente n'est pas en ligne. Il part à l'heure la plus tardive des trois localités, jamais avant, et plus du tout 15 minutes après.
5. Le 29e jour, l'imsak du lendemain n'est pas affiché : l'Aïd n'est pas encore connu. Le 30e jour ne sort que si l'Aïd est confirmé.

## Créneaux déplacés pendant le Ramadan (validé)

Pharmacie de nuit : 18 h → 19 h, pour laisser la place au maghrib (vers 18 h). Météo du lendemain : au moins 25 minutes après l'annonce, les deux soirs d'annonce seulement.
Une seule publication par jour (choix du propriétaire) : les 7 et 8 février et les 8, 9 et 10 mars 2027 restent sans autre publication, pour laisser la place aux vœux.
L'annonce de la veille remplace les publications 0208P et 0310C : `publier.py annee` les saute alors toute seule.

## Lancer

Publier : `python3 publication.py midi|adhan|veille MOSQUEES [--apply]`, voir l'en-tête du fichier. Lancer `adhan` 30 à 80 minutes avant le maghrib, il attend l'heure tout seul.

`python3 ramadan.py MOSQUEES SORTIE --exemple` : exemples sur les horaires de 2026, marqués EXEMPLE.
`python3 ramadan.py MOSQUEES SORTIE` : ce qui sort aujourd'hui. `python3 horaires.py --releve` : relevé du jour. `python3 test_ramadan.py` : tests.
Coupure pendant l’adhan : attendre deux minutes et relancer la même commande ; Meta dit ce qui est déjà parti, jamais de double. `INCERTAIN` ou doute : rien ne repart.
Films de l'adhan sans texte : dépôt privé, `ramadan/`. Il faut `pdftotext`, `ffmpeg`, `opencv`.
