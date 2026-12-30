# Sources à lire chaque matin

Essais du 26 décembre 2026, depuis cet environnement. « Bloqué » veut dire que les réglages réseau d'ici refusent le site. Il s'ouvre peut-être normalement ailleurs.

## Ce qui s'ouvre

| Source | Ce qu'on y trouve | À savoir |
|---|---|---|
| [Sortir à Djerba, agenda](https://www.sortiradjerba.com/events/) | soirées, concerts, films, invités | Le plus complet pour les soirées. Seul à les donner : à confirmer auprès de l'établissement. Lire les pages 1 à 3, et ouvrir chaque fiche. |
| [Sortir à Djerba, articles](https://www.sortiradjerba.com/feed/) | vols, tourisme | Bon point de départ, pas une source officielle. |
| [The Comedy Nights](https://the-comedy-nights.com/) | stand-up à Tunis, Sousse et Djerba (Dar Djerba en été) | Lu par `soirees.py`. « hors Djerba » : pas de story, sauf demande du propriétaire. |
| [Jardins de Toumana](https://toumana.com/en/events) | DJ, jazz, karaoké, brunchs, expositions | Page officielle, lue par `soirees.py`. |
| [Dar Oomi](https://daroomi.com/evenements/) | maison d'hôtes à louer pour un mariage ou une fête, près de Zarzis | Pas d'agenda public : la page ne donne aucune date. À lire une fois par mois. |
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

## Le réflexe « où sortir » (demande du propriétaire, 26 décembre 2026)

Visit Djerba doit devenir le réflexe pour savoir où sortir, quoi faire et ce qui se passe sur l'île.

- `python3 veille/soirees.py 14` lit l'agenda, les recherches et les pages officielles des lieux, puis montre les nouveautés et les soirées complètes. Ajouter à `LIEUX` chaque nouvelle page officielle trouvée.
- Chaque jour, compléter par des recherches web : hôtels, restaurants, bars, clubs, désert, presse, blogs, et ce que Google montre de Facebook, Instagram et TikTok.
- **Comptes Instagram des lieux (demande du propriétaire, 30 décembre 2026 : « systématique »).** L'accès officiel de Meta permet maintenant de lire les publications des comptes professionnels. `soirees.py` les lit donc chaque jour, avec `comptes.py` : Bach Hamba, El Fondouk, L'Agora, Grand Casino, Radisson Blu, Djerba Resort, Sunset Beach.
  1. Ouvrir **toutes** les images des lignes NOUVEAU : beaucoup d'affiches n'ont aucun texte.
  2. Une date, une heure ou un programme lu sur le compte du lieu est officiel : l'ajouter à `agenda.csv`, avec le lien de la publication. Vérifier l'année et le jour de la semaine. Aucun prix.
  3. Ensuite seulement : `python3 veille/comptes.py vu`, puis enregistrer `comptes-lus.json`. ILLISIBLE ne veut pas dire « rien de nouveau ».
  4. Leurs images servent à lire l'information. Jamais republiées sans leur accord.
  5. Les stories des autres comptes ne sont pas lisibles par cet accès. Ne pas contourner.
  6. Un compte de plus : une ligne dans `sources-registre.csv`, lien instagram.com et `lecture_automatique` à « oui ».
- « Ce soir à Djerba » : une story par jour, un seul lieu, vers 16 h 10. Images : `python3 veille/reveillon/stories.py SORTIE liste.json`, dix-neuf décors, un différent chaque jour.
- « Ce week-end à Djerba » : le jeudi, une image par sortie, jamais deux lieux sur la même.
- Une heure ou un numéro n'est publié que s'il est sur l'affiche, dans le texte, ou recoupé ailleurs. Le champ « Heure de début » de l'agenda est souvent une valeur par défaut (vu : 23 h au Radisson, alors que l'affiche dit 19 h).

## Lieux de sortie : dernière soirée annoncée (relevé du 27 décembre 2026)

**Confirmé par le propriétaire le 27 décembre 2026 : Sunset, La Tavla, Mùja, Boléro et Vega sont ouverts. Flamingo est le bar du Radisson Blu.** Ses informations passent avant les dates ci-dessous.

Dates lues sur les pages de sortiradjerba.com, une seule source. Une annonce ne prouve pas que le lieu est ouvert ce soir : vérifier avant toute story. Relevé partiel : les deux premières pages de recherche pour chaque nom.

| Lieu | Dernière date annoncée | Ce qu'on peut dire |
|---|---|---|
| The Moon Club | 26 décembre 2026, puis réveillon | actif cet hiver |
| Osiris Club | 26 décembre 2026 (aussi vu sur Tunis Events) | actif cet hiver |
| Sunset Beach | 2 décembre 2026 (matchs diffusés) | ouvert (propriétaire) ; ferme à 2 h en été, normalement à minuit en hiver (propriétaire, 27/12/2026) |
| La Tavla, aux Jardins de Toumana | 15 août 2026 | ouvert (propriétaire) ; programme d'hiver non trouvé |
| Mùja | 30 août 2026 | ouvert (propriétaire) ; programme d'hiver non trouvé |
| Boléro | 27 septembre 2025 | ouvert (propriétaire) ; programme récent non trouvé |
| Vega Lounge | 4 août 2024 | ouvert (propriétaire) ; programme récent non trouvé |
| Flamingo | aucune | bar du Radisson Blu, orthographe confirmée par le propriétaire |

À savoir (transmis par la discussion principale le 27 décembre 2026) : d'après le propriétaire, Cyclone n'existe plus, ne jamais le citer. Nouvelles adresses à suivre : Ferme de Lotos (Temlel), Valera Farm (Oued Zbib, Ajim), Dar Jilani, Dar Bibine. Réveillon du Grand Bowling : affiche de l'agenda, confirmé par le propriétaire le 27 décembre 2026.

## Le radar éditorial (demande du propriétaire, 30 décembre 2026)

Une fois par semaine, le lundi : Tunisie.co, Tunez Magazine, TunisiaMag et les chroniques de Webdo. Chaque jour : La Presse, page du mot-clé Djerba. Lire en français, en anglais et en arabe. Les adresses sont dans `sources-registre.csv`, les idées dans `radar.csv`.

1. Garder ce qui touche Djerba : lieux, personnes, archives, culture d'aujourd'hui, transports, initiatives locales. Laisser politique et faits divers.
2. Chercher d'abord le sujet dans notre stock : calendrier, guides et catalogue de photos. Un doublon enrichit l'existant.
3. Noter de 0 à 4 : intérêt, partage, saison, utilité, preuve. Une reprise du même article ne compte pas comme deuxième source.
4. Un fait n'est publié qu'avec une source officielle ou deux sources indépendantes. Deux chiffres différents : ne rien publier.
5. Réécrire entièrement. Jamais leurs textes, leurs images ou leur style. Aucune source citée dans la publication, sauf un crédit photo imposé par une licence.
6. Une bonne idée remplace une publication plus faible. Elle ne s'ajoute pas. Rien ne bouge au calendrier sans l'accord du propriétaire.
7. Un témoignage est réel et publié avec l'accord de son auteur, jamais inventé.
