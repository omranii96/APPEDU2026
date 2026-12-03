# Storyboard plan par plan — master 59 s, 1080 × 1920, 60 i/s, 120 BPM (1 temps = 0,5 s)

Chaque plan a une image fixe de référence rendue par `seek(t)` dans `out/storyboard/` (planche :
`deliverables/storyboard_sheet.png`). Le son est détaillé dans `audio/cues.json` (mesuré dans le code).

| Plan | Temps | Cadrage / caméra | À l'écran | Mouvement | Texte | Son |
|---|---|---|---|---|---|---|
| 1.1 | 0,00-1,40 | Plan fixe légèrement plongeant, studio calcaire | Téléphone en lévitation (inclinaison 3D), carte de la Méditerranée à l'écran ; l'épingle d'or tombe du haut | Chute de l'épingle (gravité puis ressort snappy à 0,55 s) ; onde circulaire sur l'écran | — | goutte + pulse GPS à 0,55 |
| 1.2 | 1,40-2,80 | Poussée vers l'écran | La Tunisie s'illumine sous l'onde, le contour se trace en or | Le contour se dessine (0,9→1,9 s) ; le téléphone grandit, ses bords sortent du cadre | — | montée (riser) |
| 1.3 | 2,80-4,20 | Plongée à travers l'écran : vue zénithale → 38° | Le pays s'extrude en diorama de calcaire ; la mer ondule autour | Caméra pitch 90°→38°, épaisseur 0→1 | — | souffle d'air, vagues |
| 1.4 | 4,20-7,00 | Lente orbite (yaw +8°) | Palmiers qui éclosent, dunes qui montent au sud, routes qui se dessinent, monuments (El Jem, coupoles de Djerba, ksour), le fil part de Djerba | Croissance procédurale ordonnée nord→sud | « Et si votre prochaine aventure commençait *ici* ? » (4,3-6,8) | petits « pops » de matière, première note de musique pleine à 4,0 |
| 2.1 | 7,00-8,60 | Plongée vers Djerba, les cartes s'ouvrent autour | 3 cartes en verre en éventail : Sahara (dunes + 4x4 miniature), Djerba (vagues + coupole), Ksour (ghorfas qui s'empilent) ; pastilles : Oasis, Villages, Gastronomie, Privé, Groupe | Entrée en cascade (ressort default) ; dioramas vivants | — | clics doux |
| 2.2 | 8,60-9,80 | Fixe | Le doigt touche « Sahara » : la carte s'agrandit et devient le décor | Morph carte → plein écran | « *Choisissez.* » | tap + whoosh |
| 2.3 | 9,80-11,40 | Fixe, interface en verre | Calendrier : deux dates se sélectionnent, plage dorée ; voyageurs 1→2→4 | Ressorts snappy | « Choisissez. *Réservez.* » | clics, compteur |
| 2.4 | 11,40-12,50 | Fixe | Bouton « Demander la réservation » → se contracte en cercle | Morph bouton → cercle | — | tap |
| 3.1 | 12,50-14,20 | Studio sombre chaud | Carte bancaire générique (sans réseau) en métal brossé, reflet qui balaie ; le téléphone approche | Inclinaison 3D, reflet | — | glissé métallique |
| 3.2 | 14,20-15,30 | Gros plan | Ondes sans contact en or → anneau de progression → coche | Ondes ×3, anneau 0→100 %, coche snappy | « Choisissez. Réservez. *Évadez-vous.* » | bip sans contact + carillon de confirmation à 15,0 |
| 3.3 | 15,30-17,00 | Fixe | La confirmation devient un billet (perforé), qui se plie deux fois et devient une épingle 3D ; l'épingle tombe | Pliage (cos), morph contour, chute | — | papier plié ×2, chute |
| 4.1 | 17,00-18,60 | Isométrique haut | Hôtel miniature (cubes blancs, arcs, piscine turquoise, jardins, palmiers) ; l'épingle s'y plante ; « Votre hôtel » | Ressort heavy des bâtiments | — | impact doux |
| 4.2 | 18,60-20,00 | Isométrique, recul | Le 4x4 blanc monte du sol ; le fil-GPS se trace du véhicule à l'hôtel ; pastille de navigation : 2,4 km | Tracé du fil (snappy) | — | pulse GPS |
| 4.3 | 20,00-24,60 | Caméra qui suit le véhicule | Rues, rond-point, route de palmiers, front de mer ; la route s'illumine sous les roues ; distance qui décroît, barre de progression | Véhicule sur trajectoire, roues, suspension, ombre | — | moteur, passage |
| 4.4 | 24,60-25,60 | Rapprochement | Arrivée : notification « Votre chauffeur est arrivé » ; identification « 4x4 · Depart » | Ressort snappy | — | notification |
| 4.5 | 25,60-26,40 | La caméra descend : iso → niveau du sol | Même monde, horizon qui apparaît | Pitch 55°→6° | — | whoosh grave |
| 4.6 | 26,40-28,00 | Niveau du sol, cinématographique | Voyageurs (couple + enfant) sortent sous l'arche ; le chauffeur les accueille ; bagages chargés ; la portière se ferme ; la caméra plonge dans le liseré doré | Personnages en ressort playful ; portière | « Votre aventure commence *à votre hôtel*. » (26,2-28,2) | pas, coffre, portière à 27,6 |
| 5.1 | 28,00-29,60 | Panorama latéral, parallaxe 4 couches | Le liseré devient route : chaussée d'El Kantara, mer des deux côtés | Défilement constant, roues | — | vagues, moteur |
| 5.2 | 29,60-31,20 | id. | Ksar Ouled Soltane : ghorfas sur 4 niveaux | Ksar qui monte (heavy) | étiquette lieu | vent |
| 5.3 | 31,20-32,80 | id. | Matmata en coupe : cour troglodyte creusée, lumière qui descend | Coupe qui s'ouvre (masque) | étiquette lieu | — |
| 5.4 | 32,80-34,40 | id., le ciel se dore | Douz : la route devient crête de dune ; la boussole grandit et devient le soleil | Morph route → crête ; boussole → soleil | « La Tunisie comme vous ne l'avez *jamais vécue*. » (32,6-35,8) | vent du désert, montée |
| 5.5 | 34,40-36,00 | id., coucher | Ksar Ghilane : l'épingle plante sa tige et éclot en palmier ; l'oasis pousse | Morph épingle → palmier | — | — |
| 6.1 | 36,00-40,00 | Plan frontal, sol de calcaire | Groupes de voyageurs (2, 4, 7, 25) ; chaque groupe se change en véhicule adapté : 4x4 privé, SUV familial, monospace, minibus, autocar | Morph points → silhouettes, alignement | « À chaque voyageur, *son aventure*. » | « clac » mécanique par véhicule |
| 7.1 | 40,00-43,50 | Vue de dessus, table | Billets, clés, plan, post-it, horaires en désordre qui tremblent → se plient en une seule fiche d'itinéraire | Désordre → ordre (ressorts décalés) | « On s'occupe du voyage. Vous profitez de *chaque instant*. » | papiers, glissés |
| 8.1 | 43,50-45,20 | Plein cadre, coucher sur les dunes | Famille à contre-jour sur une crête ; l'obturateur se ferme et fige l'image | Diaphragme 6 lames | — | déclencheur à 45,0 |
| 8.2 | 45,20-47,60 | Galerie 3D | La photo devient tirage ; 5 autres souvenirs arrivent (couple à Djerba, amis en 4x4, enfant et dromadaires à Douz, brik et thé, potier de Guellala) et tournent en orbite | Orbite en perspective | « Bien plus que des excursions. *Des souvenirs pour la vie.* » | papier, whooshes doux |
| 8.3 | 47,60-49,00 | id. | Une photo part le long de fils vers des proches (partage) ; les souvenirs se rangent dans le passeport | Fils qui pulsent | — | notifications légères |
| 9.1 | 49,00-52,50 | Passeport ouvert | 4 tampons-lieux tombent ; carte : routes parcourues illuminées, nouveaux points qui s'allument à l'horizon | Tampons playful | « Une aventure se termine. *Une autre vous attend.* » | tampons ×4 |
| 10.1 | 52,50-55,00 | Recul : petite planète | Tous les décors enroulés autour d'un mini-monde ; le 4x4 en fait le tour ; épingles, photos, billets convergent | Rotation lente, recul | — | crescendo |
| 10.2 | 55,00-58,20 | Signature | Le fil quitte la planète et écrit « Depart » ; « Travel Services » ; « Découvrez. Vivez. Revenez. » ; « Votre prochaine aventure commence ici. » « Contactez-nous pour réserver. » | Écriture du fil, ressorts heavy | (textes finaux) | coup final à 55,6 |
| 10.3 | 58,20-59,00 | Retour au studio | L'épingle se détache du logo et remonte ; le téléphone revient : image finale = image 0 | Boucle | — | queue de réverbération |

## Adaptation 15 s (même timeline, montage par mise en page)
0,0-3,6 plans 1.1-1.3 · 3,6-6,6 plans 4.2-4.3 (prise en charge) · 6,6-8,6 plan 4.6 (accueil + portière) ·
8,6-11,0 plans 5.4-5.5 (dune, soleil, palmier) · 11,0-15,0 plan 10.2 (signature + appel à l'action),
avec retour de boucle.

## Minutage final tel que rendu (fait foi sur les tableaux ci-dessus)

| Chapitre | Début → fin (s) | Fichier | Instants clés (mesurés dans le code) |
|---|---|---|---|
| 1 Accroche | 0 → 7,6 | `scenes/s01_hook.js` | épingle posée 0,55 · plongée 1,7–2,75 · extrusion 2,9 · titre 4,15 |
| 2 Réservation | 7,0 → 12,9 | `s02_booking.js` | TAP_SAHARA 8,85 · dates 10,15 / 10,5 · voyageurs 11,0 / 11,3 · bouton 11,95 |
| 3 Paiement | 12,35 → 17,25 | `s03_payment.js` | carte 14,15 · CHECK 15,0 · billet plié 16,0 · épingle 16,85 |
| 4 Prise en charge | 16,9 → 28,0 | `s04_pickup.js` | épingle sur l'hôtel 17,3 · départ 19,85 · arrivée 24,75 · portière 27,42 |
| 5 Voyage | 28,0 → 36,4 | `s05_journey.js` | soleil 32,55 · épingle → palmier 34,35 |
| 6 Flotte | 36,2 → 40,6 | `s06_fleet.js` | 2 / 4 / 6 / 12 / 28 voyageurs : 36,75 → 39,55 |
| 7 Itinéraire | 40,3 → 44,2 | `s07_itinerary.js` | ORDER 41,75 |
| 8 Souvenirs | 44,0 → 49,6 | `s08_memories.js` | obturateur 45,05 · partage 47,6 |
| 9 Carnet | 49,35 → 53,1 | `s09_passport.js` | tampons 50,35 → 51,1 · nouvelles épingles 51,5 |
| 10 Final | 52,85 → 59,0 | `s10_final.js` | signature 54,4 · épingle 55,67 · appel à l'action 55,85 → 57,75 · envol 58,0 · boucle 59 = 0 |

Montage 15 s (`?cut=15`, `EDIT15` dans `index.html`) : 0–3,4 · 19,3–21,8 · 26,0–28,0 · 32,5–34,9 · 54,3–59,0.
