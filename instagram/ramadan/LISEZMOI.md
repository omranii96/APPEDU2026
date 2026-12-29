# Ramadan à Djerba

Modèles prêts, **rien n'est programmé** : le propriétaire doit d'abord les valider. Uniquement pendant le Ramadan.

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
4. L'adhan part à l'heure la plus tardive des trois localités, jamais avant. En cas de retard, il part en retard.
5. Le 29e jour, l'imsak du lendemain n'est pas affiché : l'Aïd n'est pas encore connu. Le 30e jour ne sort que si l'Aïd est confirmé.

## Créneaux à déplacer pendant le Ramadan (à valider)

Pharmacie de nuit : 18 h → 19 h, pour laisser la place au maghrib (vers 18 h). Météo du lendemain : 20 h → 21 h, les deux soirs d'annonce seulement.

## Lancer

`python3 ramadan.py MOSQUEES SORTIE --exemple` : exemples sur les horaires de 2026, marqués EXEMPLE.
`python3 ramadan.py MOSQUEES SORTIE` : ce qui sort aujourd'hui. `python3 horaires.py --releve` : relevé du jour. `python3 test_ramadan.py` : tests.
Films de l'adhan sans texte : dépôt privé, `ramadan/`. Il faut `pdftotext`, `ffmpeg`, `opencv`.
