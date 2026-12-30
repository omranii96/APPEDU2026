# Ce que j'ai gardé du pack, ce que j'ai changé, et pourquoi

Le pack a raison sur le fond : partir de l'idée, bloquer ce dont on ignore les droits, faire valider avant de produire. J'ai gardé la méthode, les états, les 40 tests, la grille de la semaine et les dix familles. Le propriétaire m'a autorisé à trancher ; voici où je l'ai fait.

| Le pack | Ce que j'ai constaté | Ma décision |
|---|---|---|
| 728 « angles » tous différents | Il n'y a que **37 phrases génériques** collées derrière un nom de concept. « Itinéraire concret avec carte, étapes… » revient 25 fois. | La grille et les dates restent. Les idées sont réécrites une par une. |
| 7 publications par semaine dès le 4 janvier | En 2026, les vidéos ont eu 9 « j'aime » en valeur médiane, contre 264 en 2022. Les pires résultats viennent d'une rafale les 5 et 6 mars. | Montée progressive : 3 par semaine en janvier, 4 en février, 5 en mars. On passe à 7 seulement si la médiane remonte. |
| 3 Stories par jour, 2 193 lignes | Une seule consigne identique sur toutes les lignes. | 3 est un maximum. Une Story de service quand l'info est vérifiée, sinon rien. |
| 30 briefs, zéro média | 9 des 12 Reels demandent des images qui n'existent pas. | 12 vrais Reels montés avec ce qui existe, et des fiches de tournage pour le reste. |
| Aucune analyse de votre compte (accès non fourni) | Le compte a déjà un record : 8 356 « j'aime » pour « On compte les jours ». C'est l'attente du voyage qui marche, plus que le paysage. | Le compte à rebours et le retour au pays deviennent un fil régulier, avec nos images et sans mèmes empruntés. |
| Aucune mention de l'éclipse | Éclipse totale à Djerba le lundi 2 août 2027. | Un carrousel dès le pilote, puis un rendez-vous par mois jusqu'au jour J. |
| Les notes « naturel » et « chaleur » ≥ 8/10 | Un modèle qui se note lui-même se donne toujours 8. | Relecture par un agent qui n'a rien écrit, et votre avis tranche. Les notes ne remplacent jamais un veto. |
| Cinq couleurs à revoir (#003344, #DCA12D…) | La charte est déjà tirée du vrai logo, que nous avons. | On garde la nôtre : chaux, encre, or en petites touches. Le logo reste celui d'origine. |

## La règle du texte (demande du propriétaire, valable jusqu'à fin 2028)

« La photo doit raconter 90 % de l'histoire. Fais ressentir Djerba plutôt que l'expliquer. »

| Où | Plafond |
|---|---|
| Photo, Story | aucun texte, ou 5 mots |
| Carrousel | une idée par image, 15 mots au plus, souvent aucun |
| Reel | 7 mots par écran, seulement s'ils servent |
| Légende | Accroche de 150 signes, puis description, questions recherchées, mots-clés, crédit photo et 5 hashtags |

Le moteur refuse tout contenu qui dépasse (`moteur/controles.py`, `sobriete`). Pas de sous-titre, d'encadré ni de ton de presse. Seule exception : le carrousel de midi, parce que des horaires et des numéros de pharmacie doivent se lire.

Dans le pilote, les carrousels UNESCO, budget, sans voiture et la recette étaient trop bavards. Ils sont remplacés par des carrousels de photos et gardés dans `archive/pilote-v3a/`. Les 50 modèles et les anciennes publications à cadres ne servent plus ; rien n'est effacé.

## Ce que ces chiffres ne disent pas
Seuls les « j'aime » et les commentaires sont lisibles aujourd'hui. Instagram refuse la portée, la durée de visionnage, les partages et les enregistrements tant que l'application n'a pas la permission `instagram_manage_insights`. Les écarts entre années sont des constats, pas des preuves de cause.

## L'identité : des cadres, vos couleurs, peu de mots
Le 25 décembre 2026, le propriétaire a refusé les images sans cadre. Une image Visit Djerba se reconnaît donc sans lire le nom du compte. `gabarits/cadres.py` contient tout :

| Cadre | D'où il vient | Pour quoi |
|---|---|---|
| Vague | la vague du logo | le quotidien : lieux, mer, nature |
| Arche | les portes de l'île | portes, architecture, terrasses |
| Couleur | un mot géant sur sa couleur | séries de couleurs |
| Tirage | la photo qu'on rapporte | amis, familles, souvenirs |
| Timbre | la carte postale | saisons, villages |
| Pellicule | l'album de famille | images anciennes |
| Duo | deux photos, une vague | stories « tu choisis » |
| Reel | liseré, languette du logo, vague en bas | toutes les vidéos |

Fonds : chaux, encre, vague, or, corail. Dans la grille, jamais deux fois le même cadre de suite. Typo Archivo large et grasse, ponctuation finale dorée. La photo garde la plus grande place, et la règle du texte ne change pas : trois à cinq mots.

## Les images du compte
Le propriétaire a déclaré le 25 décembre 2026 que les photos et vidéos du compte lui appartiennent toutes. Exceptions, toujours bloquées : toute publication dont la légende crédite quelqu'un d'autre, porte la signature d'un tiers, ou est une capture d'écran (`pilote/compte.py`). Une déclaration d'auteur ne prouve pas un lieu : sans lieu écrit, l'image attend une confirmation.

## 25 décembre 2026 : des cadres, mais pas partout
« C'est top mais ça ne doit pas être systématique. » La photo pleine redevient la norme. Les cadres restent pour environ une publication sur six.

## Les médias de Depart Travel Services
Même propriétaire, donc réutilisables ici, à trois conditions : le lieu est écrit « Djerba » dans la légende d'origine ; ni logo, ni texte, ni appel à réserver de Depart à l'image ; pas de visage reconnaissable au premier plan. Écartés : Hessi Jerbi (Zarzis), les dunes et Ksar Ghilane, les vidéos marquées seulement « Tunisie », les images de dauphins qui bondissent (origine inconnue). Aucun chiffre d'audience de Depart n'est lisible d'ici : le choix est visuel, pas statistique.

## 2027 : quatre publications par semaine
Le calendrier d'idées prévoyait une publication par jour, dont beaucoup à tourner (interviews, familles, artisans). L'édition 2027 ne garde que ce que de vraies images montrent : 208 publications, en plus du carrousel de midi. Les idées à tourner restent dans `calendrier/feed.csv`.

## 26 décembre 2026 : publication lancée
Le propriétaire a demandé la publication automatique de 2027 et, tous les jours, du carrousel météo, vols et pharmacies, « généré le jour même pour que ce soit sûr ». `publier.py` refuse un carrousel de plus de trois heures. Les fichiers finis de 2027 sont rangés dans un dépôt privé ; chacun ne devient public qu'au moment de sa publication. Pour retirer une publication : écrire son identifiant dans `annee/retirees.txt`.

## 26 décembre 2026 : le carrousel de midi parle d'aujourd'hui
Le propriétaire a fait supprimer le premier carrousel : la météo doit être celle du jour, pas du lendemain, et la légende doit dire ce que montrent les images, sans accroche hors sujet. Météo et vols sont donc ceux du jour, avec les pharmacies de la nuit.

Le même jour : ce qui n'est pas confirmé n'apparaît pas, et on n'écrit pas « pas confirmé ». Plus de sources, ni sur les images ni dans la légende. Restent en légende les deux crédits imposés par la licence CC BY : météo (MET Norway) et photo.

## 26 décembre 2026 : tous les jours, aujourd'hui et demain
Demande du propriétaire : stories et publication chaque jour, avec aujourd'hui et demain. À midi : le carrousel (météo des deux jours, pharmacies de cette nuit, vols à venir, vols de demain) et quatre stories (météo du jour, de demain, de la semaine, pharmacies). Les pharmacies de demain ne sont pas annoncées : le site ne les donne que le jour même. Si le carrousel dépasse dix images, les vols du jour sautent. `suivi.csv` note le nombre d'abonnés chaque jour. Objectif du propriétaire : +20 000 abonnés d'ici mars 2027 (départ : 25 554). Jamais d'abonnés achetés ni de robots.

Les Reels commencent le 27 décembre au lieu du 4 janvier, à la demande du propriétaire : `annee/avances.csv`. Les créneaux d'origine qui se libèrent (21 février, 7 mars, 16 avril, 9 et 25 juillet) attendent de nouvelles vidéos.

## 26 décembre 2026 : réponses aux messages privés
Demande du propriétaire : répondre aux nouveaux messages seulement, avec des informations sûres uniquement, sur un ton informel, amical et proche, avec quelques emojis quand c'est pertinent. Outil : `messages.py`. Le dépôt est public : aucun message ni nom n'y est enregistré. Prix, réservations, réclamations, partenariats et tout ce qui n'est pas certain restent au propriétaire.
Accords (demande du propriétaire, 26/12/2026) : avant chaque réponse, relire la conversation pour savoir si la personne parle d'elle au féminin ou au masculin (« je suis ravie », « je suis venu »…) et accorder. Sans indice clair de sa part, ne pas deviner d'après le nom ou la photo : tourner la phrase sans accord. Jamais de double forme du type « frileux ou frileuse ».

Ton (propriétaire, 29/12/2026) : « parle comme un mec sur insta, chill sympa ». `messages.py` le rappelle à chaque lecture. Toujours sans prétendre être une personne.

## 26 décembre 2026 : proposition de charte V2 (en attente du choix du propriétaire)
`charte-v2/` : le flamant du logo actuel seul, El Messiri (titres, français et arabe) et Archivo (infos), cinq couleurs (chaux, nuit, porte, flamant, argile), marge de chaux et flamant en signature. Rien n'est appliqué aux publications avant son accord.
Le propriétaire refuse le flamant seul : le dessin du logo actuel ne change pas, seules ses couleurs peuvent changer (`logo_couleurs.py`, six versions, choix en attente).
Choix du propriétaire : version 3, flamant rose, avec le soleil jaune (`logo_final.py`). Dessin inchangé. Photo de profil : `charte-v2/logo/photo-de-profil.png`.
Identité visuelle proposée (`charte-v2/identite.py`, PDF joint), en attente d'accord avant application : cadre rose flamant sur toutes les images, titres « Djerba, côté… » en El Messiri gras en haut à gauche, un fond uni, une forme géante du logo (soleil, flamant, vague, île, palmier). Demande : « ça doit être reconnaissable direct ». Le logo entier reste inchangé.
Identité « signature » (`charte-v2/signature.py`), remplace la proposition précédente, en attente d'accord. Demande : reconnaissable sans lire le nom, typographie signature, plusieurs fonds récurrents, petit motif rose inspiré du flamant. Réponse : une plume rose qui sert de virgule dans tous les titres (deux lignes, El Messiri), de signature au coin des photos et de brique pour quatre fonds fixes (Envol, Lagune, Soleil, Nuit), avec le cadre rose. Logo entier et inchangé, seulement à l'ouverture du carrousel et en photo de profil.
Identité « le cadre devient flamant » (`charte-v2/flamant.py`, débat dans `charte-v2/DEBAT.md`), remplace « signature », en attente d'accord avant application.
Le propriétaire refuse le flamant partout ; il préfère la plume-virgule ou un petit logo réduit. Version hybride `charte-v2/finale.py` proposée. Rien ne change sur le compte ni dans la production 2027 avant sa validation.
Le propriétaire choisit le petit logo entier dans ses vraies couleurs sur les photos (jamais en blanc ou en bleu seul). Il demande presque la même direction que les publications qu'il a envoyées, avec l'identité, les couleurs et la marque de Visit Djerba. Proposition « deux univers » (`charte-v2/deux_univers.py`, PDF joint) : l'album (phrase coupée, carte, trois photos), les sorties (une activité, un gros titre, une petite phrase), la photo seule avec le petit logo. La plume reste une virgule. En attente de validation avant toute application au compte ou à la production 2027.
Validé par le propriétaire le 26/12/2026 (« Appliquer ce style ») pour le carrousel et les stories de chaque jour : appliqué dans `quotidien/style.py`, `carrousel.py` et `stories.py`, à partir du 27 décembre. Données, contrôles, légendes et crédits inchangés. Les Reels, la production 2027 et la photo de profil ne changent pas sans une nouvelle validation.

## 26 décembre 2026 : la charte à deux voix, partout
Le propriétaire a validé le nouveau style (« Appliquer ce style ») puis demandé de l'appliquer partout. Titre en deux voix (El Messiri puis Archivo en capitales), petit logo inchangé aux vraies couleurs, plume seulement comme virgule, pas de flamant décoratif. Les 288 images et 78 Reels de 2027 ont été refaits avec `gabarits/charte.py`. Le logo prend sa version claire ou sombre selon le fond ; jamais de bande jaune ni rose, où le soleil et le flamant du logo disparaissent.

## Légendes trouvables, 26 décembre 2026

Demande du propriétaire : penser toujours au référencement, aux questions que les gens posent, aux mots recherchés et à des hashtags très pertinents ; légende complète, avec un maximum de mots-clés.

- Mots et questions : relevés dans les suggestions Google et YouTube (France) sur une centaine de recherches, le 26/12/2026. Aucun volume n'est affirmé : ces suggestions n'en donnent pas.
- `v3/annee/seo.txt` : une description par publication (elle sert aussi de texte alternatif), et par sujet les hashtags, les questions et leurs réponses. `seo.py` assemble, `controler.py` vérifie et écrit le calendrier.
- Hashtags : 5 au plus par publication, limite appliquée par Instagram depuis décembre 2025. Toujours #djerba et #tunisie, puis trois du sujet. L'API de recherche de hashtags demande une validation de Meta : aucun chiffre disponible.
- Réponses sans prix, sans promesse, et renvoi au site officiel pour la sécurité et les papiers.
- Carrousel de chaque jour : la légende répond aux mêmes questions avec les seules données du jour.

## Packs et série de fiction, 26 décembre 2026

- Un texte déjà incrusté dans une photo ou une vidéo est accepté. Aucun autre compte, page, agence ou marque de voyage ne doit apparaître : on recadre, on coupe ou on écarte. Contrôle : lecture automatique du texte sur chaque vidéo, puis vérification à l'œil des cas signalés.
- Série « Léa et Sami » : personnages et dialogues inventés, lieux, dates et chiffres réels, avec une fiche de sources par épisode. Phrases de tous les jours, pas de métaphore, pas de titre poétique, pas de voix de documentaire. La première phrase est une réplique.
- Aucune image, musique, logo ou personnage tiré d'un film. Les voix de synthèse sont signalées en légende.

## 27 décembre 2026 : aucun crédit sur les images
Le propriétaire : « AUCUN crédit sur les images, j'ai l'accord pour tout. » Plus aucun nom de photographe, licence ou source sur une image, une story, une vidéo ou un guide PDF. Les images déjà prêtes ont été nettoyées et les fonctions `credit()` de `jeux.py`, `stories.py`, `fetes.py` et `guides/fabrique.py` n'écrivent plus rien. Cette règle remplace les consignes plus anciennes. Les légendes ne changent pas.

## 27 décembre 2026 : Nouvel An et pharmacies
- Nouvel An : le propriétaire a d'abord gardé la version A, puis a choisi « Remplacer par la festive » le 27/12 à 12 h 02. La version festive est programmée ; la version A reste dans fetes/version-a (dépôt privé).
- Pharmacies : la story de 18 h et le carrousel de midi portent « Mis à jour tous les jours à 18 h ».

- 27/12/2026 : Cyclone n'existe plus, ne jamais le citer. La base de 374 fiches du proprietaire est dans le depot prive (sources-2027/base-lieux). « La pepite » : mardi un lieu, vendredi une activite (« Contacte-nous pour reserver »), sans prix. Catamaran et cueillette des olives : hors saison, ne pas publier.

- 27/12/2026, consignes du propriétaire rapportées par la session fêtes, pour les prochains guides : aucun montant, aucune année, aucun événement ponctuel, aucun artiste présenté comme résident sans confirmation. Pour chaque adresse : la raison d'y aller, l'ambiance, un lien Maps, le compte Instagram s'il est identifié. « En saison » seulement quand il le faut. Jamais de page pour faire du volume.
- 27/12/2026, mentions en story : `messages.py` remercie dans la minute et rappelle, une seule fois par personne, de laisser @visitedjerba bien visible pour être partagée. Aucune promesse de partage. Ensuite, un petit merci par jour au plus. S'il y a aussi un texte, une vraie réponse est écrite.
- 27/12/2026, 12 h 31, propriétaire : « Remplacer ENFANTS ». Le guide « Djerba, en famille » (26 pages, mot FAMILLE) sort le 02/01/2027 à 19 h ; le mot ENFANTS reçoit le même PDF. « La Tunisie, en famille » prend le mot PARENTS (06/02/2027). `fusion.py` n'intègre que les mots nommés.
- 27/12/2026, 12 h 32, propriétaire : « Valider le guide SOIR ». La version de 24 pages est en place, sortie le 26/01/2027 à 19 h. Catamaran noté « en saison » page 5.
- 27/12/2026, 13 h 21, propriétaire : « Valider les deux guides ». FAMILLE passe à 32 pages (02/01/2027 à 19 h) et ACTIVITES à 26 pages, 17 activités, sans prix (09/01/2027 à 19 h). ADOS, BEBE, les huit carrousels et les six stories attendent son accord.
- 27/12/2026, 14 h 16 : limite Meta (code 4) atteinte, total_time 126 %. Avant chaque publication, une seule lecture avec `python3 quota.py` ; si le code de sortie est 1, attendre 10 minutes avant de relire. Ne jamais insister : cela prolonge le blocage.
- 27/12/2026, 20 h 39, propriétaire : « pour les réels toujours en TEST ». Tous les Reels partent en Reels d'essai (`trial_params`, `SS_PERFORMANCE`) : montrés d'abord aux non-abonnés, puis aux abonnés si Instagram juge qu'ils marchent. En cas de refus, le Reel ne part pas, et jamais en version ordinaire sans son accord. Le premier Reel (0108R, 27/12) était parti avant, en version ordinaire.
- 27/12/2026, 21 h 08, propriétaire : « Envoyer quand même le guide quand Instagram ne répond pas. » Abonnement inconnu (Instagram refuse de le dire) : le guide part tout de suite. « Non » clair : invitation à s'abonner, pas de guide. Limite de quota : on attend.
- 27/12/2026, 21 h 21, propriétaire : « Abonnés sûrs seulement ». Annule la décision de 21 h 08 : abonnement inconnu, pas de guide. En ligne le 27/12 à 23 h 03, avec son accord.
- 27/12/2026, 23 h 29, propriétaire : « Valider les cinq ». Publications FAMILLE, ACTIVITES, SOIR, ADOS et BEBE en six images (`MOT-envie`), « Commente MOT ou un emoji ». BEBE le 14/1 et ADOS le 23/1 ; TROISJOURS passe au 3/4 et DORMIR au 6/4. Avant FAMILLE (2/1) : un essai réel de commentaire avec un emoji.
- 28/12/2026, 0 h 25, propriétaire : « faire confiance toujours ! », « sans vérification ». Annule « Abonnés sûrs seulement » : l'automate invite à s'abonner, puis le guide part au clic « C'est fait », sans lire l'abonnement.

## 29 décembre 2026, 22 h : carte blanche sur la stratégie
Voir `STRATEGIE.md`. Carrousel de midi arrêté, guides réordonnés selon les vacances et les réservations, essai 21 h du 12 janvier au 31 mars, neuf publications de jours fériés retirées (leurs stories restent), bilan automatique le lundi.
- 30/12/2026, 2 h 35, propriétaire : « Valider les trois choix ». Reels en version normale par défaut (`choix.json`, remplace « toujours en TEST » du 27/12) ; SORTIES du 31 décembre en story, plus de publication ; une seule publication par jour au maximum. Un jour à deux publications garde le guide ou la fête, sinon le Reel (le 10 janvier garde 0106C) ; l'autre va en réserve dans `v3/annee/retirees.txt`.
- 30/12/2026, 12 h 28, propriétaire : « on envoie que si le commentaire est Semaine ou SEMAINE ou semaine !! juste le mot !!! ». Un commentaire ne déclenche un guide que s'il est le mot, et rien d'autre. En service à 12 h 30 ; remplace « Commente MOT ou un emoji » et l'essai avec un emoji avant FAMILLE.
- 30/12/2026, 12 h 27, propriétaire : « Cours de la veille ». Devises à 8 h 30 : derniers cours complets, relevés la veille à 20 h puis à minuit (`quotidien/taux.py`), leur date écrite sur l'image.
- 30/12/2026, 13 h 25, propriétaire : « les voeux c'est demain !! ». La publication des vœux passe du 1er janvier 10 h 40 au 31 décembre 20 h 10. Les stories de minuit et du 1er janvier ne changent pas.
- 30/12/2026, 13 h 31, propriétaire : « pour tous les reels je veux sytématiquement des chansons / musiques d'autres réels qui existent !!! », puis « moi je veux que ce soit le cas !!! ». Chaque Reel part avec un son proposé par Instagram pour cet usage (Audio API), choisi avec `musique.py` et écrit dans `v3/annee/musiques.csv`. Sans musique disponible, le Reel attend. Jamais le son d'un compte de tourisme concurrent : son nom s'affiche sous le Reel. Vérifié le 30/12 : trois brouillons acceptés, jamais publiés.
- 30/12/2026, propriétaire : « TOP pour les chansons c'est déjà bien mais les reels sont TROP courts.. ça passe en story mais jamais en réel ». Les 78 Reels de 2027 durent de 3 à 14 secondes. Chaque coupe tombe sur un temps de la chanson (`v3/annee/longs.py`, `longs.json`). Refaits : 0221R, 0307R, 0725R. Les autres se remontent avant leur date.
- 30/12/2026, 13 h 55, propriétaire : « les reels de moins de 30 secondes uniquement en story ! tout le reste plus 30 seconde jusqu'à 2min ou plus en reel !!! ajouter mention pour dire contactez nous ou un truc comme ça ». `publier.py` refuse un Reel de moins de 30 secondes. Chaque Reel finit sur « Envie de venir ? Contacte-nous », et la même phrase est ajoutée à sa légende. 59 vidéos courtes deviennent des stories de 10 h 10, du 20 janvier au 22 décembre, jamais la veille, le jour ou le lendemain d'une story jeu, jamais pendant le ramadan (`court` dans jeux.txt). Une story ne peut pas porter de chanson par l'API : elles gardent leur son naturel.
