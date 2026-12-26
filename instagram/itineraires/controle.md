# Contrôle des guides

Fait le 26 décembre 2026. État : le dossier `instagram/guides/` n'est pas encore sur la branche. Aucun guide n'est donc contrôlé à ce jour.

## Limites de ce travail

- Les trois sites d'agence ont été lus directement.
- Les autres sources (calculateurs de route, France Diplomatie, AMVPPC, guides) n'ont pas pu être ouvertes d'ici. Leurs chiffres viennent d'extraits de recherche.
- Sur 66 trajets, 23 ont deux sources proches, 8 ont deux sources qui divergent, 28 n'ont qu'une source, 3 sont des calculs et 4 restent sans chiffre sûr. Le détail est dans `routes.csv`.
- « Une source » veut dire : écrire « environ », jamais un temps à la minute.

## Sécurité : ce que disent les avis officiels

Lu en extraits. À relire sur les sites officiels avant chaque publication.

| Zone | Avis | Conséquence pour un guide |
|---|---|---|
| Extrême Sud, près de la Libye et de l'Algérie | France : formellement déconseillé | Ne jamais proposer |
| Sud et est de la ligne Bir Rjim Maatoug, Borj Bourguiba, Ben Guerdane | France : déconseillé sauf raison impérative | Ne pas proposer |
| Ben Guerdane | France et Royaume-Uni : formellement déconseillé | Ne pas proposer |
| Moins de 75 km de la frontière libyenne, dont Remada, mais sans Zarzis | Royaume-Uni : déconseillé sauf raison essentielle | **Tataouine est à environ 75 km selon notre calcul approché, et Ksar Ouled Soltane plus près.** À vérifier sur la carte britannique |
| Ouest de l'axe Jendouba, Le Kef, Kasserine, Fériana, Tameghza | Belgique : formellement déconseillé | **Midès est à l'ouest de Tamerza (Tameghza).** Ne pas l'écrire comme étape. Tamerza est sur la ligne : seulement avec la mention de la carte officielle. Haïdra : même prudence que Midès |
| Jendouba et Le Kef, à moins de 5 km de l'Algérie | France : à éviter sauf raison impérative | Rester à Tabarka, Bulla Regia, Le Kef et sur les grands axes |
| Monts Chaambi, Selloum, Mghila, Orbata, Semmama | France : fortement déconseillé | Aucune marche dans ces montagnes |
| Entre Kasserine, Sbeitla, Sidi Bouzid et Gafsa | France : prudence, rester sur les grands axes | Sbeitla : de jour, par la route principale |

Ksar Ghilane n'est nommé dans aucun extrait officiel. Elle semble au nord de la ligne française, mais **ce n'est pas confirmé**. Écrire : « regardez la carte officielle de votre pays avant de partir ».

Les agences vendent bien Midès, Tataouine et Ksar Ghilane. Cela ne remplace pas l'avis officiel, qui peut jouer sur l'assurance du voyageur.

Désert : guide et véhicule adaptés. La Belgique signale une autorisation du gouvernorat de Tataouine pour le grand Sud. Pas de conduite de nuit, surtout sur les routes isolées.

## Jours et horaires

| Lieu | Jour ou horaire | Fiabilité |
|---|---|---|
| Marché de Houmt Souk | Lundi et jeudi matin | Haute |
| Marché de Midoun | Vendredi matin | Haute |
| Marché de Douz | Jeudi, fini vers midi | Haute |
| Marché de Tataouine | Lundi. Le second jour est jeudi ou mardi selon la source | Lundi : moyenne |
| Marché de Zarzis | Lundi et vendredi | Une source |
| Marché de Nabeul | Vendredi | Haute |
| Marché de Sousse | Dimanche | Moyenne |
| Marché de Tozeur, Matmata, Kairouan, Gabès | Non trouvé | Ne rien écrire |
| Ghriba | Fermée le samedi, souvent le vendredi après-midi. Matin : 9 h à 12 h | Haute pour le samedi |
| Djerba Explore | Fermé le lundi. 9 h à 17 h | Moyenne |
| Musée du patrimoine, Houmt Souk | **Fermé le vendredi.** Hiver 9 h 30 à 16 h 30, été 9 h à 17 h | Haute (AMVPPC). Fait absent des fichiers `faits-*.json` |
| Musée de Guellala | Tous les jours, 8 h à 18 h | Moyenne |
| Bardo, Tunis | Fermé le lundi. Hiver 9 h 30 à 16 h 30, été 9 h à 17 h | Haute (AMVPPC, page ancienne) |
| El Jem | Hiver 7 h 30 à 17 h, été 7 h à 18 h 30, Ramadan 8 h à 17 h | Moyenne |
| Dougga | Hiver 8 h 30 à 17 h 30, été 8 h à 19 h, Ramadan 8 h à 17 h | Moyenne |
| Carthage | Hiver 8 h 30 à 17 h 30, été 8 h à 19 h | Une source |
| Grande Mosquée de Kairouan | Cour ouverte aux visiteurs, pas la salle de prière. De 8 h à 14 h. Vendredi : les sources se contredisent | Moyenne |
| Borj Ghazi Mustapha, Bulla Regia, Sbeitla, Kerkouane | Non trouvé | Écrire « horaires à vérifier » |
| Bac Ajim-Jorf | Traversée d'environ 15 min. Service de nuit : les sources se contredisent | Ne pas promettre la nuit |

## Dates 2027 qui changent un programme

- Ramadan : du 8 février au 8 ou 9 mars environ. Date officielle annoncée la veille. Horaires réduits, beaucoup de restaurants fermés le jour.
- Aïd el-Fitr : 9 ou 10 mars environ.
- Aïd al-Adha : vers le 16 mai.
- Éclipse totale à Djerba : lundi 2 août, vers 10 h 09. Forte demande possible, et Djerba Explore est fermé le lundi.
- Pèlerinage de la Ghriba 2027 : date non trouvée. Ne rien écrire.

## Liste de contrôle pour chaque guide

1. Chaque jour de la semaine est compatible avec le tableau ci-dessus. Si le guide dit « Jour 3 » sans jour précis, il doit prévenir : « pas un vendredi », par exemple.
2. La route totale de la journée ne dépasse pas la limite du voyageur dans `grille.csv`.
3. Les temps viennent de `routes.csv`, avec « environ » et sans l'attente au bac.
4. Tout passage par le bac a une solution : la chaussée d'El Kantara.
5. Aucune étape dans une zone du tableau de sécurité sans la mention de l'avis officiel.
6. Désert de juin à août : refusé, ou limité avec un avertissement clair.
7. Piste, dunes, Mos Espa : 4x4 avec chauffeur.
8. Baignade : drapeaux, surveillance, vent.
9. Arrivée avant la nuit.
10. Un plan pluie et un plan vent par guide.
11. Aucun prix d'agence, aucun texte copié des sites.

## Erreurs probables à surveiller

- « Ksar Ghilane à 2 h de Djerba » : faux. 198 km, environ 3 h 25 sans arrêt.
- « Tozeur dans la journée depuis Djerba » : non. Environ 5 h 30 par trajet.
- « Matmata à 1 h 30 de Djerba » : non. Environ 2 h 45 par la chaussée, ou environ 2 h 15 par le bac, attente en plus.
- « Tour de Tunisie en boucle » : le retour de Djerba à Tunis prend plus de 7 h.
- « El Jem, plus grand amphithéâtre après Rome » : les deux sites se contredisent (deuxième pour l'un, septième pour l'autre). Écrire « l'un des plus grands du monde romain ».
- « Star Wars tourné à Ksar Ouled Soltane » : affirmé par une page d'agence, non confirmé. Ne pas l'écrire. Ajim, Ksar Hadada, l'hôtel Sidi Driss et Mos Espa figurent sur plusieurs pages des sites.
- Une page d'agence appelle « Bienvenue à Tunis » le premier jour d'un circuit qui commence à Djerba. À corriger sur le site.

## Guides contrôlés

Aucun pour l'instant. Une ligne par correction, ici, dès l'arrivée de `guides.json` :

| Guide | Phrase actuelle | Problème | Phrase corrigée | Source |
|---|---|---|---|---|
