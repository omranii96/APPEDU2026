# Rubriques du jour

`python3 jour.py` prépare les visuels et légendes de demain dans `sortie/DATE/` (`--date AAAA-MM-JJ`, `--demo` pour des exemples tamponnés). Rien n'est publié.

- Météo : automatique (MET Norway, CC BY 4.0). Spot du jour : automatique, 12 lieux en rotation.
- Vols : remplir `donnees/vols.csv`. Pharmacies : remplir `donnees/pharmacies.csv` depuis le tableau officiel, avec la date de vérification (7 jours maximum).
- Restaurant, hôtel, excursion, activité : ajouter des fiches dans `donnees/fiches.json`.

Une rubrique sans donnée fiable est sautée et signalée « à compléter ». Tests : `python3 test_jour.py`.
Les photos ne sont pas dans le dépôt : leurs crédits sont dans `fiches.json`.
