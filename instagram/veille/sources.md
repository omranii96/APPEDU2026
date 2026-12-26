# Sources à lire chaque matin

Essais du 26 décembre 2026, depuis cet environnement. « Bloqué » veut dire que les réglages réseau d'ici refusent le site. Il s'ouvre peut-être normalement ailleurs.

## Ce qui s'ouvre

| Source | Ce qu'on y trouve | À savoir |
|---|---|---|
| [Sortir à Djerba, agenda](https://www.sortiradjerba.com/events/) | soirées, concerts, films, invités | Le plus complet pour les soirées. Seul à les donner : à confirmer auprès de l'établissement. Lire les pages 1 à 3, et ouvrir chaque fiche. |
| [Sortir à Djerba, articles](https://www.sortiradjerba.com/feed/) | vols, tourisme | Bon point de départ, pas une source officielle. |
| [Webdo, flux](https://www.webdo.tn/fr/feed/) et [recherche « djerba »](https://www.webdo.tn/fr/?s=djerba) | musées, soldes, fêtes, vie locale | Laisser de côté politique et faits divers. |
| [Mosaïque FM](https://www.mosaiquefm.net/fr) | annonces des ministères | Le texte des articles se lit dans le code de la page. |
| [TAP, agence officielle](https://www.tap.info.tn/fr) | annonces nationales | La page s'ouvre avec l'outil de lecture web, pas avec curl (certificat incomplet). |
| [OACA, aéroports](https://www.oaca.nat.tn/) | vols du jour | Même certificat incomplet. Le carrousel de midi a déjà sa solution dans `quotidien/`. |
| [Pharmacies de garde](https://www.pharmaciedegarde.tn/medenine/) | pharmacies de nuit | Déjà utilisé par le carrousel de midi. |

## Ce qui est bloqué ici, par ordre d'utilité

Pour ces sites, seul le résumé du moteur de recherche est lisible. Les autoriser dans les réglages réseau permettrait d'ouvrir les pages.

| Site | Pourquoi l'autoriser |
|---|---|
| www.diplomatie.gouv.fr | passeport, conseils aux voyageurs |
| www.education.gouv.fr | vacances scolaires françaises |
| www.service-public.gouv.fr | mineurs, papiers |
| www.douane.gov.tn | argent, bagages |
| www.lapresse.tn | Ramadan, fêtes, annonces officielles |
| kapitalis.com, businessnews.com.tn, www.tuniscope.com | deuxième source tunisienne |
| www.meteo.tn | alertes météo tunisiennes |
| www.discovertunisia.com | office du tourisme |
| djerbachessfestival.com | nouvelles dates du festival d'échecs |
| djerba.com.tn | services de l'île |
| teskerti.tn, tunis.events | billets de concerts |
| rntt.tn | attente au bac ; site non officiel à notre connaissance, à vérifier |

## La lecture du matin

1. Agenda des sorties : aujourd'hui et les sept jours suivants.
2. Webdo, Mosaïque FM et TAP : chercher Djerba, bac, vols, Ramadan, férié, musées.
3. Recherche web : « Djerba » avec le mois en cours.
4. Mettre à jour `agenda.csv`, avec la date de lecture.
5. Une source officielle, ou deux sources indépendantes : « sûr ». Sinon « à confirmer », et pas de story.
6. Relire la source le jour même, avant d'écrire la story.

À écarter : politique, accidents, faits divers, rumeurs, et les pages qui parlent d'une année passée.
Piège vu ce jour : « Réveillon 2026 » désigne souvent la soirée du 31 décembre 2025.
