# Règles du studio motion (à copier dans le CLAUDE.md du projet vidéo)

## Contrat de rendu
- Chaque film est une fonction pure du temps : `window.seek(t)` peint l'image t.
- Pas de transitions CSS, pas de setTimeout, pas de requestAnimationFrame en mode rendu, aucun état gardé
  d'une image à l'autre. Bruit déterministe seulement (`Motion.rng`), jamais `Math.random`.
- Rendu : `node render.mjs` ; H.264 yuv420p, CRF 16.

## Look
- Interdits par défaut : titre centré sur dégradé, tout qui apparaît en fondu, étiquettes dans les coins
  et cadres autour de l'image, lueurs sur le chrome d'UI, explosions de particules génériques.
- Une police d'affichage, une police d'interface. Une seule couleur d'accent sauf brief contraire.
- Toutes les 2 à 4 secondes, quelque chose de nouveau à l'écran.

## Son
- Musique fournie : mesurée (`beats.py`). Bruitages : de vrais enregistrements (`sound-layer`) ;
  synthèse seulement comme brouillon de calage.
- Coups sur la grille de tempo mesurée (`beats.json`). Sonie -14 LUFS, crête < -1.5 dBTP.

## Boucle avant de me montrer quoi que ce soit
1. Rendre une image par temps en planche, et la REGARDER.
2. Noter 1-10 : accroche dans les 2 premières secondes, lisibilité en taille téléphone, qualité du
   mouvement, variété, fidélité à la marque, synchro du son.
3. Corriger les 3 pires problèmes. Recommencer jusqu'à 8+ partout.
4. Seulement alors, rendu complet.

## Effort
Opus : effort moyen pour les petites retouches, xhigh pour un nouveau film, max quand les 3 premières
secondes doivent porter un lancement.
