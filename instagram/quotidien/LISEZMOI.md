# Rubriques du jour

`python3 jour.py --soir`, chaque soir après 19 h 30 : pharmacies de cette nuit, puis météo, vols et adresses de demain. Images et légendes dans `sortie/DATE/`. Rien n'est publié.

Règle : une source officielle, ou deux sources concordantes, sinon la rubrique est sautée. Chaque relevé garde sa preuve dans `donnees/releves/`.

| Rubrique | Source | Contrôle |
|---|---|---|
| Vols | OACA, page publique de l'aéroport de Djerba | officiel ; relevé incomplet, illisible ou identique deux jours de suite refusé |
| Pharmacies | pharmaciedegarde.tn et djerba.com.tn | même numéro sur les deux sites, page du jour, relevé de moins de 24 h |
| Météo | MET Norway (CC BY 4.0) | prévisions complètes exigées |
| Hôtels | Overture Maps et djerba.com.tn | même nom, une seule position, mise à jour de moins de 60 jours |
| Restaurants, visites | Overture Maps, puis « oui » dans `donnees/a-valider.csv` | une seule source libre : votre accord est la seconde |
| Excursions | vos fiches dans `donnees/fiches.json` | vos propres prestations |

`python3 collecte.py adresses` (une fois par mois, demande `pyarrow`) renouvelle le catalogue et garde vos « oui ».
Tests : `python3 test_jour.py`.

Sources écartées après essai : med.tn (bloque les robots), ApothiCare (tableau refusé aux robots, accès à demander à apothicare@cnopt.tn), tunisiaairports.com (reproduction interdite sans accord écrit), Open-Meteo gratuit (usage commercial interdit), serveurs publics OpenStreetMap (connexion refusée depuis cet environnement).
Overture Maps : © Overture Maps Foundation, licences CDLA-Permissive 2.0 et Apache 2.0 selon le lieu ; données filtrées et mises en forme.
`certificats/` : certificat public intermédiaire que le serveur de l'OACA oublie d'envoyer ; il est lui-même vérifié contre l'autorité racine.
