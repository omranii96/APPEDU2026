# Journal de revue — deux directeurs artistiques (DA image, DA marque/mouvement)

Méthode : planche d'images rendues par `seek(t)`, regardée à chaque tour ; notes /10 sur la grille du
studio ; les 3 pires problèmes corrigés avant le tour suivant. Rendu complet seulement après.

## Problèmes trouvés et corrigés (extraits)
| Tour | Vu sur la planche | Correction |
|---|---|---|
| Ch. 1 | Contours terrestres à l'envers, « douve » turquoise autour des frontières, plateau qui ressemblait à de l'eau | anneaux remis dans le sens trigonométrique, terres voisines neutres, socle calcaire |
| Ch. 1 | Textures qui « flottaient » sur le relief | placage subdivisé corrigé en perspective |
| Ch. 2 | Sélection du calendrier décalée d'un jour, bouton hors zone sûre | grille `cell()`, panneau remonté |
| Ch. 3–4 | Deux épingles à l'écran au raccord paiement → hôtel | l'épingle du billet s'efface à 16,92 s |
| Ch. 4 | Plan au sol bouché par des palmiers au premier plan ; tous les palmiers penchés | élimination du premier plan, balancement sinusoïdal |
| Ch. 5 | Bande de paysage trop mince en vertical | idée de « coupe de maquette » sous la route (mer, strates, troglodytes, nappe) |
| Ch. 6 | Véhicules sortant du sol par le bas | sortie par le toit, masque au niveau du sol |
| Ch. 8 | Silhouettes géantes, enfant aux bras en croix, rectangle parasite à l'entrée | personnages réduits sur la crête, iris d'entrée |
| Ch. 9 | Tampons débordant de la page | positions absolues dans la page |
| Ch. 10 | Mer en « part de tarte » sur la planète ; deux épingles pendant la boucle | baie circulaire ; l'épingle de fin rejoint exactement la pose de l'épingle d'ouverture (`S01.pinPose`) |
| Ch. 10 | Appel à l'action lisible ~1 s seulement ; texte à 939 px (marge droite 930) | signature avancée de 0,75 s (≈ 2 s de lecture), corps 46 px : 173 → 903 px |
| Son | Portière et obturateur noyés dans la musique | respirations musicales 0,25–0,3 s avant chaque moment fort (+7 à +20 dB à l'impact) |
| Son | Crête vraie −0,4 dBTP après encodage AAC | saturation douce de la musique, coups les plus forts baissés : −1,6 dBTP |
| Rendu | Deux segments plantés (rayon négatif dans `rrect`) | rayon borné à ≥ 0 ; le script parallèle échoue désormais bruyamment |

## Notes finales (honnêtes, sur planches et mesures — pas sur une écoute)
| Critère | DA image | DA marque/mouvement | Commentaire |
|---|---|---|---|
| Accroche (2 premières s) | 8 | 8 | épingle qui tombe dans un téléphone, onde, la Tunisie apparaît : clair et rapide |
| Lisibilité téléphone | 8 | 8 | titres 90–104 px dans la bande 250–640 px ; libellés d'interface parfois petits (pilules de lieux 24 px) |
| Qualité du mouvement | 8 | 8 | ressorts partout, raccords sans coupe 1→2, 3→4, 4→5, 10→1 |
| Variété | 9 | 8 | un dispositif neuf toutes les 2–4 s |
| Fidélité à la marque | 7 | 7 | logo provisoire (aucun logo officiel fourni) — à remplacer |
| Synchro son | — | — | repères mesurés dans le code ; jugement à l'oreille : voir `LISTEN.md` |

Mesures : 59,000 s, 3540 images, 1080 × 1920, 60 i/s, H.264 yuv420p CRF 16 ; −13,9 LUFS, −1,6 dBTP.
15 s : 900 images, −13,9 LUFS, −4,6 dBTP. Boucle : image 59 s = image 0 (écart 0 sur tous les pixels).
