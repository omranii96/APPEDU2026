# Contrôle des guides

Fait le 26 décembre 2026. État : **les 19 guides sont contrôlés** (textes des PDF, messages et légendes). Le dernier état est dans « Relecture des PDF corrigés ». Rien n'a été modifié dans `instagram/guides/`.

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
| Au sud d'une ligne frontière algérienne, Tozeur, Douz, Tataouine, Zarzis | Suisse (DFAE) : voyages touristiques et non urgents déconseillés. Les villes de Tozeur, Douz, Tataouine et Zarzis restent possibles avec précautions | **Ksar Ghilane est au sud de cette ligne, d'environ 25 km (calcul approché).** Chenini est aussi un peu au sud, d'environ 10 km. Matmata est nettement au nord |
| Jendouba et Le Kef, à moins de 5 km de l'Algérie | France : à éviter sauf raison impérative | Rester à Tabarka, Bulla Regia, Le Kef et sur les grands axes |
| Monts Chaambi, Selloum, Mghila, Orbata, Semmama | France : fortement déconseillé | Aucune marche dans ces montagnes |
| Entre Kasserine, Sbeitla, Sidi Bouzid et Gafsa | France : prudence, rester sur les grands axes | Sbeitla : de jour, par la route principale |

Ksar Ghilane n'est nommé dans aucun extrait officiel. Elle semble au nord de la ligne française, mais **ce n'est pas confirmé** : le site de France Diplomatie est bloqué d'ici (nouvel essai le 26 décembre 2026). Elle est au sud de la ligne suisse. Pour toute étape du Sud, écrire : « regardez la carte officielle de votre pays avant de partir ».

**Règle : ne plus proposer Ksar Ghilane.** Étape de remplacement : Douz.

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

## Passage à 35 guides

Contrôle du 27 décembre 2026, version `1389690`. Lus en entier : les 16 nouveaux guides, SEMAINE et BUDGET (refaits). Pour les 17 autres, seulement ce qui a changé. Images de publication vues : celles des 18 premiers.

**33 guides sur 35 sont bons. Deux petites corrections à faire :**

| Guide | Où | Problème | Proposition | Publication |
|---|---|---|---|---|
| MER | PDF, page 5 | « Une école à appeler : Global Kite, à Sidi Zaid :. » : le numéro a été retiré, la phrase est cassée | « Une école : Global Kite, à Sidi Zaid. » | 13 février |
| ARTISAN | message envoyé (`reponse`) | « Dans le guide : les adresses et les numéros. » : le PDF n'a plus de numéros | « Dans le guide : les adresses, avec la carte. » | 4 mars |

- Les 35 PDF s'ouvrent sans compte et sont identiques à ceux du dépôt. Tests envois, publication et messages : passés.
- Simulations correctes : AGENDA (27 décembre), SEMAINE (29 décembre), SORTIES (31 décembre).
- Passeport obligatoire pour les Français depuis le 1er janvier 2025, valable au moins 3 mois : confirmé par des extraits de France Diplomatie.
- Calculs justes : 122 dinars pour Djerba Explore, 61 dinars la journée, 168 dinars de taxe de séjour. Jours de la semaine et jours de fermeture cohérents.
- Non revérifiés à la source cette fois : séances de cinéma, soirées du 31 et adresses. Le contrôle porte sur la cohérence.

## Relecture des PDF corrigés

Faite le 26 décembre 2026, commits `911e8b7` et `7089a8a` : textes des 19 PDF, messages, légendes et les 57 images de publication.

- **Les 19 guides sont bons à envoyer.** ECLIPSE a reçu ses deux dernières corrections (lunettes, heures de Houmt Souk), dans le PDF et dans l'image.
- Les 19 PDF s'ouvrent sans compte et sont identiques à ceux du dépôt. La simulation de la publication SEMAINE, le 29 décembre à 19 h, fonctionne.

### Tataouine et Chenini : l'avis français

Source : page « Sécurité » de France Diplomatie et sa version PDF, mise à jour le 15 septembre 2026, lues en extraits de recherche. La carte elle-même n'a pas été vue.

- Déconseillé sauf raison impérative : au sud et à l'est de la ligne Bir Rjim Maatoug, Borj Bourguiba, Ben Guerdane. Le reste du pays est en vigilance renforcée, avec des exceptions près des frontières et dans les montagnes de l'ouest.
- **Calcul approché : Tataouine est à environ 30 km au nord de cette ligne, Chenini à environ 40 km.** Base : Borj Bourguiba, village de la délégation de Remada (32,205 N, 10,030 E).
- **Réserve** : un ancien site de la ville de Tataouine porte le même nom. Si la ligne passait par lui, Tataouine serait juste dessus. C'est peu probable, mais le texte ne le précise pas.
- Le Royaume-Uni (75 km de la Libye) et la Suisse (ligne Tozeur, Douz, Tataouine, Zarzis) sont plus stricts.
- Décision : garder Tataouine et Chenini, avec la phrase « Regarde la carte officielle de ton pays avant de partir », déjà présente dans SEMAINE, SUD et AMIS.

La suite de ce fichier décrit la première version des guides (`870cd35`). Elle est gardée comme historique.

## Guides contrôlés

Version lue : commit `870cd35`. Page = numéro de page du PDF.

Gravité :
- **Haute** : danger, étape à retirer ou journée trop lourde. À corriger avant tout envoi.
- **Moyenne** : information fausse, incomplète ou trompeuse. À corriger avant publication si possible.
- **Basse** : précision utile.

Sources : `routes.csv` et `grille.csv` sont dans ce dossier. Les codes FA et FB viennent de `v3/donnees/faits-*.json`. « Sécurité » et « Jours » renvoient aux tableaux plus haut. « Calcul » et « Relecture » sont notre raisonnement, pas une source.

### Résumé

| Guide | Verdict | Le plus important |
|---|---|---|
| SEMAINE | **À corriger avant envoi** | Avis officiel absent pour Tataouine, route totale à dire |
| FAMILLE | **À corriger avant envoi** | Jour 7 : plus de 5 h de route avec des enfants |
| SUD | **À corriger avant envoi** | L'été est présenté comme possible, temps du jour 2 absent |
| WEEKEND | À corriger | Quatre taxis, pas trois |
| ECLIPSE | **À corriger avant envoi** | Conseil photo risqué, lunettes absentes de la page des heures |
| BUDGET | À corriger | Conseil faux, prix sans date |
| TUNISIE | **À corriger avant envoi** | Midès à retirer, arrivée de nuit à Tozeur en hiver |
| AMIS | **À corriger avant envoi** | Avis officiel absent, photo sans casque |
| COUPLE | À corriger | Cheval et coucher de soleil se chevauchent |
| RETOUR | **À corriger avant envoi** | Éclipse annoncée sans parler des lunettes |
| FILM | À corriger | Temps de route vers Matmata absent |
| SPORT | À corriger | Deux points de sécurité, une question sans réponse |
| PLUIE | À corriger | Un musée manque |
| CALME, PHOTO, PREMIER, SOLO, TAXI, VALISE | Bon | Seulement les pages communes et des détails |

### Pages communes : une correction pour plusieurs guides

| Page | Guides | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|---|
| Quand venir, mois par mois | SUD p. 7, TUNISIE p. 8 | « Été : Juin à août : 31 à 34°, mer jusqu'à 29°. Visites tôt le matin. » | « Été : 31 à 34° à Djerba, plus chaud dans le désert. De juin à août, pas de désert. » Et préciser sur la page : « Températures de Djerba ». | `grille.csv` (Sud : octobre à avril) | **Haute** |
| Quand venir, mois par mois | CALME p. 6, SPORT p. 6, VALISE p. 5 | Rien ne dit que les chiffres sont ceux de Djerba | Ajouter « Températures de Djerba » | Relecture | Basse |
| Les bons jours | Les 12 guides qui ont cette page | « Houmt Souk : Marché le lundi et le jeudi matin. Criée au poisson vers 9 h. » | Ajouter : « Musée du patrimoine fermé le vendredi. » | Jours (AMVPPC, lu en extrait) | Moyenne |
| Les bons jours | Les mêmes | « Les horaires changent pendant le Ramadan et les fêtes. Vérifie la veille. » | « En 2027, le Ramadan va du 8 février au 8 ou 9 mars environ. Les horaires changent : vérifie la veille. » | Dates 2027 | Moyenne |
| S'il pleut ou s'il y a du vent | Tous les guides qui ont cette page | « Drapeau rouge : pas de baignade. » | « Drapeau rouge : pas de baignade. Orange : grande prudence. » | FB-010 | Moyenne |
| Se déplacer | Tous les guides qui ont cette page | « Bus : 1 dinar. » et « Bus cinq fois par jour. » | « Bus : environ 1 dinar, à vérifier. » et « Environ cinq bus par jour, à vérifier. » | FA-010, prix de source non datée | Basse |

### 1. SEMAINE : à corriger avant envoi (publication prévue le 29 décembre à 19 h)

L'ordre des jours est possible et les jours de fermeture sont bons.

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 6 | « Environ 2 h de route à l'aller : pars tôt. » | « Environ 2 h 15 jusqu'à Tataouine, puis 30 min jusqu'à Chenini. Compte 5 h 30 de route dans la journée, sans les arrêts. » | `routes.csv` : 2 × (2 h 12 + 30 min) = 5 h 24 | Moyenne |
| 6 ou 10 | Aucun avis officiel | Ajouter : « Avant d'aller à Tataouine, lis les conseils aux voyageurs de ton pays. » | Sécurité | **Haute** |
| 6 | « Pour Tataouine, évite de rouler de nuit au retour. » | « Pour Tataouine, pars à 7 h et rentre avant la nuit. Pas en plein été. » | `grille.csv` | Moyenne |
| 5 | « la côte ouest vers Sidi Jmour pour le coucher du soleil » | Ajouter : « En taxi, demande au chauffeur de t'attendre pour le retour. » | Relecture, taxis du soir non vérifiés | Basse |

Message et légende : bons.

### 2. FAMILLE : à corriger avant envoi

**Corrigé.** Ce guide s'appelle PARENTS depuis le 27/12/2026 (publication le 6 février). FAMILLE est maintenant le guide « Djerba, en famille ».

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 5 | « Jour 6 : Route vers Tataouine, environ 2 h. Visite du village de Chenini, dormir dans le coin. » | « Jour 6 : Route vers Matmata, environ 2 h 45, avec une pause toutes les heures. Visite des maisons creusées, nuit sur place. » | `routes.csv`, `grille.csv` | **Haute** |
| 5 | « Jour 7 : Matmata et ses maisons creusées dans la terre, puis retour à Djerba. » | « Jour 7 : Matinée calme à Matmata, puis retour à Djerba, environ 2 h 45. » | Tataouine-Matmata 2 h 19 + Matmata-Djerba 2 h 46 = 5 h 05 sans pause. Notre limite famille : 3 h 30 | **Haute** |
| 9 | Aucun avis officiel ni saison pour le Sud | Ajouter : « Le Sud avec des enfants : pas de juin à août. Avant de partir, lis les conseils aux voyageurs de ton pays. » | Sécurité, `grille.csv` | **Haute** |
| 9 | « À la plage : drapeau rouge, on ne se baigne pas. Bouées et matelas restent au bord. » | « À la plage : un adulte reste tout près, même en eau peu profonde. Drapeau rouge : pas de baignade. » | FB-010, FB-011, relecture | **Haute** |
| 9 | « L'été, pas de soleil direct entre 11 h et 16 h, et de l'eau toutes les heures. » | Ajouter : « Ne laisse jamais un enfant dans une voiture garée. » | FA-041 | **Haute** |

**Autre choix possible** : garder Tataouine et Chenini, dormir sur place, puis rentrer directement à Djerba. La photo de la page 5 montre un ksar : elle va avec ce choix, pas avec Matmata.

Message : « puis deux jours dans le Sud, Tataouine, Chenini et les maisons creusées de Matmata » devient « puis deux jours dans le Sud, avec les maisons creusées de Matmata ». Gravité haute.

Légende : « Quel âge pour quelle sortie ? » n'a pas de réponse dans le guide. À retirer. Gravité moyenne.

### 3. SUD : à corriger avant envoi

Le découpage en trois jours tient. La mention de l'avis officiel est présente, pages 6 et 8.

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 7 | Page commune « Quand venir » | Voir pages communes : pas de désert de juin à août | `grille.csv` | **Haute** |
| 6 | « L'été, on roule tôt et on s'arrête entre 11 h et 16 h. » | « De juin à août, on ne part pas dans le désert. En mai et en septembre, on roule tôt. » | `grille.csv` | **Haute** |
| 4 | « Par les pistes, il faut un 4x4 et quelqu'un qui connaît. » | « Depuis Tataouine : environ 2 h 30 par la route goudronnée. Par la piste : 4x4 avec chauffeur seulement. » | `routes.csv`, sources divergentes | Moyenne |
| 5 | « puis retour à Djerba » | « puis retour à Djerba, environ 2 h 45 depuis Matmata, sans le détour. Pars en début d'après-midi. » | `routes.csv` | Moyenne |
| 5 | « Un arrêt à Tamezret ou à Toujane » | Garder un seul arrêt, et prévenir : « La journée est longue : au moins 4 h 45 de route. » | 2 h du guide + 2 h 46 = 4 h 46, détour non chiffré | Moyenne |
| 3 | « Environ 2 h jusqu'à Tataouine. » | « Environ 2 h 15 jusqu'à Tataouine, puis 30 min jusqu'à Chenini. » | `routes.csv` | Basse |
| 3 | « Fais le plein avant de quitter la ville » | « Fais le plein à Tataouine avant Ksar Ghilane » | Relecture | Basse |

**Choix retenu le 26 décembre 2026 avec l'équipe des guides, par prudence** : Ksar Ghilane est retirée de tous les guides et remplacée par Douz. Elle est au sud de la ligne où la Suisse déconseille le tourisme (voir Sécurité), et la carte française n'a pas pu être lue. Les corrections du tableau qui citent Ksar Ghilane ne servent donc plus.

- Jour 1 : Djerba, Tataouine, Chenini. Environ 2 h 15, puis 30 min. Avec la mention de l'avis officiel.
- Jour 2 : Tataouine, Matmata, Douz. Environ 3 h 50, plus 30 min si la nuit est à Chenini.
- Jour 3 : Douz à Djerba. Environ 4 h.

Temps sans arrêt, source `routes.csv`. Dunes de Douz : avec un guide, jamais vers le sud. Pas de juin à août.

### 4. WEEKEND : à corriger

La règle « si ton deuxième jour est un samedi, échange les deux jours » est juste.

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 4 | « Trois trajets en taxi suffisent pour cette journée. » | « Compte quatre trajets en taxi. Pour le dernier, demande au chauffeur de t'attendre au coucher du soleil. » | Houmt Souk, Erriadh, Guellala, côte ouest, Houmt Souk : quatre trajets | Moyenne |
| 3 | « Le fort Borj El Kebir, puis la plage » | « Le fort Borj El Kebir (horaires à vérifier), puis la plage » | Horaires non trouvés | Basse |

Message et légende : bons.

### 5. ECLIPSE : à corriger avant envoi

Date, heures, durée et norme des lunettes sont justes.

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 4 | « Prends la photo après. Pendant ces quatre minutes, regarde. » | « Regarde pendant que le Soleil est entièrement caché. Dès qu'il revient, remets tes lunettes. Pas de photo du Soleil, ni de jumelles, sans filtre adapté. » | Après, le Soleil est de nouveau dangereux. Notices de lunettes et presse, lues en extraits | **Haute** |
| 3 | « 8 h 56 : La Lune commence à passer devant le Soleil, à Houmt Souk. » | Ajouter : « Lunettes sur les yeux. » | Règle déjà écrite page 7 | **Haute** |
| 3 | « 10 h 09 : Il fait nuit. Le Soleil est entièrement caché. » | « Vers 10 h 09 : Quand le Soleil est entièrement caché, et pas avant, tu peux enlever tes lunettes. » | Même règle | **Haute** |
| 3 | « 10 h 14 : Le jour revient. » | « Vers 10 h 14 : Remets tes lunettes dès le premier rayon, sans attendre l'heure. » | La fin varie selon l'endroit | **Haute** |
| 7 | Rien sur les enfants | Ajouter : « Avec des enfants : un adulte garde les yeux sur eux et vérifie leurs lunettes. » | info.gouv.fr et notices, lus en extraits | **Haute** |
| 7 | « Achète tes lunettes avant de partir. » | « Achète tes lunettes avant de partir. Marquage CE, et pas de rayure. » | Marquage : notices. Rayure : relecture | Moyenne |
| 3 | « La nuit aura duré entre 4 min 33 et 4 min 51 » | « Le Soleil aura été caché entre 4 min 33 et 4 min 51 » | Il fait sombre, pas nuit noire | Basse |
| 4 | « le matin, le Soleil est de ce côté » | « à 10 h, le Soleil est à l'est et déjà haut » | Calcul : environ 56° de hauteur | Basse |

Page 6 : le 2 août 2027 est un lundi. Ajouter « Ce jour-là : marché à Houmt Souk, Djerba Explore fermé. » Gravité basse.

Message : ajouter « et tu les remets dès qu'il revient » à la fin. Gravité haute.

### 6. BUDGET : à corriger

Les conversions en euros sont justes.

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 3 | « Un repas local par jour et un casse-croûte : c'est ce qui change le plus ton budget. » | « La chambre pèse le plus lourd : compare avant de réserver. » | FB-048 : 25 à 45 dinars par personne sur un total de 42 à 85 | Moyenne |
| 3 | « Serré : 42 à 85 dinars » | Ajouter sur la page : « Estimation, décembre 2026. » | FB-048, confiance basse. Un autre guide annonce 80 à 120 dinars, activités comprises | Moyenne |
| 4 | Trois prix sans date | Ajouter : « Prix relevés en décembre 2026. » | FB-034 | Moyenne |
| 5 | « 1 dinar », « environ 5 dinars » sans date | Ajouter : « Décembre 2026. » | Règle « pas de prix sans date » | Moyenne |

Légende : « Faut-il changer avant de partir ? » n'a pas de réponse. Ajouter page 8 : « Change sur place : on ne peut ni entrer ni sortir des dinars. » Source : guides de change, lus en extraits. Gravité moyenne.

### 7. TUNISIE : à corriger avant envoi

L'ordre des étapes est bon, et finir à Djerba évite plus de 7 h de route.

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 4 | « Les oasis de montagne : Chebika, Tamerza, Midès. » | « Les oasis de montagne : Chebika, puis Tamerza si l'avis officiel de ton pays le permet. » | Sécurité : Midès est à l'ouest de la ligne belge | **Haute** |
| 4 | « Kairouan le matin. L'après-midi, la plus longue route du voyage, jusqu'à Tozeur. » | « Kairouan tôt, puis la plus longue route : environ 4 h 30, 5 h 30 avec les pauses. Pars à 11 h au plus tard en hiver, et reste sur les grands axes. » | `routes.csv` (calcul). Partir après midi fait arriver de nuit en hiver | **Haute** |
| 8 | Page commune « Quand venir » | Voir pages communes | `grille.csv` | **Haute** |
| 10 | « Le 4x4, c'est pour les pistes, au sud de Douz. » | « Le 4x4 avec chauffeur, c'est pour les pistes. » | Ne pas envoyer vers le grand Sud. Sécurité | **Haute** |
| 3 | « Route vers le sud : l'amphithéâtre d'El Jem, puis la nuit à Kairouan » | « Environ 2 h 50 jusqu'à El Jem, puis 1 h 15 jusqu'à Kairouan. En hiver, El Jem ferme vers 17 h : pars le matin. » | `routes.csv`, Jours | Moyenne |
| 4 | « Entre 1 h 30 et 2 h de route. » | « Environ 2 h de route. » | `routes.csv` : 1 h 52 | Basse |
| 5 | « Descente par Toujane, puis Djerba. » | « Au moins 2 h 45 de route, plus le détour par Toujane. » | `routes.csv`, détour non chiffré | Basse |

Texte long (`contenu.py`, ligne 180) : retirer aussi Midès. Message et légende ne le citent pas.

### 8. AMIS : à corriger avant envoi

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 5 ou 9 | Aucun avis officiel pour Tataouine | Ajouter : « Avant d'aller dans le Sud, lisez les conseils aux voyageurs de votre pays. » | Sécurité | **Haute** |
| 5 | « environ 2 h de route à l'aller » | « environ 5 h 30 de route dans la journée, sans les arrêts. Prenez un chauffeur, et évitez l'été. » | `routes.csv`, `grille.csv` | Moyenne |
| 4 | Photo : la personne en jaune semble sans casque, au-dessus de « Casque obligatoire » | Changer la photo | Vu dans le PDF | Moyenne |
| 4 | « Quad ou buggy sur les pistes. » | « Quad ou buggy avec un guide. Pas d'alcool avant de conduire. » | `grille.csv` | Moyenne |

### 9. CALME : bon

Seulement les pages communes.

### 10. COUPLE : à corriger

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 4 | « Réservez la balade en fin d'après-midi, quand il fait moins chaud. » | « Réservez la balade tôt le matin, quand il fait moins chaud. » | Le même soir, le guide envoie sur la côte ouest | Moyenne |
| 4 | « Côte ouest, vers Sidi Jmour, pour le coucher du soleil. » | Ajouter : « En taxi, demandez au chauffeur d'attendre. » | Relecture | Basse |

### 11. FILM : à corriger

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 4 | « C'est sur le continent : prévois la journée depuis Djerba. » | « Environ 2 h 45 de route par trajet. Prends un chauffeur ou dors sur place. » | `routes.csv` | Moyenne |
| 8 | « Pour Mos Espa, passe par quelqu'un qui connaît la piste. » | « Pour Mos Espa : 4x4 avec chauffeur, et pas en été. » | `routes.csv`, `grille.csv` | Moyenne |
| 5 | « Trop loin pour une journée depuis Djerba. » | Ajouter : « Environ 5 h 30 de route par trajet. » | `routes.csv` | Basse |

### 12. PHOTO : bon

Seulement la page commune des jours. La côte ouest le soir : prévoir le taxi du retour. Gravité basse.

### 13. PLUIE : à corriger

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 3 | Deux musées cités | Ajouter : « Musée du patrimoine, à Houmt Souk : fermé le vendredi. L'hiver, de 9 h 30 à 16 h 30. » | Jours (AMVPPC, lu en extrait) | Moyenne |

La légende promet « les musées et leurs jours de fermeture » : avec cet ajout, c'est vrai.

### 14. PREMIER : bon

Page 3, à ajouter : « Franco-Tunisiens : présentez votre passeport tunisien. » Source : FB-046. Gravité basse.

### 15. RETOUR : à corriger avant envoi

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 8 | « Le 2 août 2027 : éclipse totale, à 10 h 09 à Houmt Souk. » | « Le 2 août 2027, à 10 h 09 : éclipse totale. Lunettes ISO 12312-2 obligatoires avant et après, surtout pour les enfants. » | Règle du guide ECLIPSE | **Haute** |
| 8 | Rien sur le passeport | Ajouter : « Franco-Tunisiens : présentez votre passeport tunisien. » | FB-046 | Moyenne |

### 16. SOLO : bon

Le chiffre de 46 % des noyades est bien repris (FB-011). Seulement les pages communes.

### 17. SPORT : à corriger

| Page | Texte actuel | Texte juste | Source | Gravité |
|---|---|---|---|---|
| 3 | « Reste à moins de 300 m du bord. » | « Reste près du bord, avec un gilet. Vent vers le large : on ne sort pas. » | FB-009 : la règle des 300 m est française. Gilet : relecture | Moyenne |
| 4 | « Quad ou buggy sur les pistes, casque sur la tête. » | « Quad ou buggy avec un guide, casque sur la tête. » | `grille.csv` | Moyenne |

**Doute** : « tôt le matin, quand le vent est faible » n'a pas de source. Écrire « quand le vent est faible ».

Légende : « Faut-il un permis pour le paddle ? » n'a pas de réponse dans le guide, et nous n'avons pas de source. À retirer. Gravité moyenne.

### 18. TAXI : bon

Les trois taxis sont bien comptés. Page 5, à préciser : « Erriadh - Midoun : demande une estimation avant de partir. » Gravité basse. Les taxis demandent une hausse, sans décision connue au 25 décembre 2026 : à revérifier en janvier.

### 19. VALISE : bon

Seulement les pages communes.
