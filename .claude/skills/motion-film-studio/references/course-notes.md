# Notes du cours « motion en code avec Opus 5.5 » (fourni par l'utilisateur)

## Ce qui se passe vraiment
- Le modèle écrit un programme, pas une vidéo : `seek(t)` peint l'image de n'importe quel instant ; un
  navigateur sans écran l'appelle 900 fois pour 15 s à 60 i/s ; ffmpeg assemble. Rendu identique à
  chaque fois, une correction = une ligne + un nouveau rendu.
- Par défaut, Opus choisit la « route A » : un seul index.html, Playwright, ffmpeg, zéro dépendance, même
  si Remotion ou HyperFrames sont disponibles. Pour un framework, le demander explicitement.
- La boucle de retour (rendre, regarder ses images, corriger) fait toute la différence entre un premier
  essai « moyen » et les vidéos virales ; elle exige un agent avec un shell (Claude Code).

## Installation (studio en 10 minutes)
Node 22+, ffmpeg, Python (numpy, librosa, soundfile), Playwright + Chromium. Optionnel :
`npx skills add remotion-dev/skills`, `npx skills add heygen-com/hyperframes`,
`claude plugin marketplace add buildwithhanif/claude-animation-skill` (look dessiné à la main).
Effort : moyen pour les retouches, xhigh pour un nouveau film, max pour un lancement.

## Ressorts : pourquoi ça fait « cher »
Un mouvement bon marché suit une courbe fixe de A à B ; un mouvement cher a une masse : il accélère,
dépasse d'un cheveu, se pose. Quand une valeur change plusieurs fois de cible, on ne redémarre pas le
ressort : on ajoute un ressort par changement (`track`). Le mouvement reste continu et l'image 812 se
calcule sans simuler les 811 précédentes.
Préréglages : vif (boutons, interrupteurs, bords avant), défaut (cartes, conteneurs, caméra),
lourd (grand texte, objets 3D, logo), joueur (mascottes, stickers : dépassement visible).

## Son
Deux chemins : une piste fournie se mesure (beats.py) ; sinon synthèse sur la même timeline que l'image.
(Le prompt « sound layer » fourni par l'utilisateur va plus loin : de vrais enregistrements plutôt que
de la synthèse ; c'est ce qu'applique le skill sound-layer.)

## De la vidéo au studio
- Tous les formats depuis une timeline : écrire les scènes contre une fonction de mise en page, pas des
  pixels fixes ; recadrer typo et UI par format, ne pas rogner un 16:9 en vertical.
- Empaqueter le pipeline en skill : la vidéo suivante tient en une phrase.
- Offre de service type : musique, mascotte, fonctionnalités du produit, offre finale, toutes langues,
  3 retouches ; ancre de prix : ~1 000 $ payés pour ce type de vidéo il y a un an.

## Exemples cités (pour s'inspirer, jamais copier)
- Showreel une ligne : @stephanlivera (max), @robj3d3 (xhigh, son compris), @himanshutwtxs.
- Marque : @tdinh_me (TypingMind, < 30 min) ; @achxvi (mascotte + voix ElevenLabs, offre de service).
- Référence : @rexan_wong (analyse des vidéos virales), @pleometric (une image de référence ; galerie PC-98).
- Spec d'états : @twoclipping (boucle UI, 907 k vues), @verbove (MakerMap), @NFT_Chen (éditeur dessiné).
- Son en code : @oozn (biopic Steve Jobs, Remotion + SVG, 120 BPM), @Voxyz_ai (« small print »).
- Brief long : @donaldjewkes (« Claude Pop », ~9 500 caractères, 12 h autonome, 2,1 M vues),
  @pradeepXkapoor (« Pip », 19 000 caractères), dépôt PDoom de John Heibel (ANIMATION_GUIDE.md,
  STORYBOARD.md, sous-agents par chapitre).
- Itération assumée : @mablesjoseph (163 appels, ~7 h), @devteamdrew (1,7 M vues, plusieurs passes).
- Remarque de @trq212 (équipe Claude Code) : « le post dit one-shot, le prompt fait 10 k caractères avec
  des skills, des exemples et des clés ».
