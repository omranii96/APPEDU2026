---
name: motion-film-studio
description: >
  Studio complet pour faire une vidéo de motion design rendue en code (showreel, film de lancement,
  vidéo produit, explicatif, clip musical, film d'histoire, boucle d'UI) comme une vraie équipe :
  idéation par plusieurs profils expérimentés, storyboard image par image, production par des motion
  designers, et DEUX directeurs artistiques qui valident chaque étape, avec une boucle critique où
  Claude regarde ses propres images. Fournit le moteur testé (window.seek(t), ressorts en forme close,
  rendu Playwright + flou de mouvement, grille de tempo, bruitages, contrôles). Utilise-le dès qu'on
  demande une vidéo, une animation, du motion design, un showreel ou une pub « faite en code », même
  si l'utilisateur ne parle pas de skill ni d'équipe.
---

# Motion film studio

Opus ne produit pas de vidéo : il écrit **un programme qui dessine chaque image** (`window.seek(t)`),
un navigateur sans écran le rend image par image et ffmpeg assemble. Ce qui sépare une vidéo « moyenne »
d'une vidéo qui marque, ce n'est pas le prompt d'une ligne : c'est **une équipe, un brief, des étapes
validées et une boucle où Claude regarde ses images et les corrige**.

Moteur testé dans `scripts/` (rendu déterministe vérifié : deux rendus = même fichier) :
`index.template.html` · `lib/motion.js` (spring, track, indicator, swapAlpha, loopT, rng) ·
`render.mjs` · `beats.py` · `sfx.mjs` (brouillon de calage) · `qa.sh` (planches, bande, boucle, sonie).
Gabarits dans `templates/`, savoir du cours dans `references/`.

## 0. Choisir le niveau et l'aiguillage

Lis [references/prompt-levels.md](references/prompt-levels.md) et situe la demande :
1. **Une ligne** (« showreel pour un CV ») : teste le moteur, jamais l'idée.
2. **Marque** : URL du produit, vraies captures, logo, musique.
3. **Référence** : une image, une vidéo ou une bibliothèque dont on prend la grammaire, pas le contenu.
4. **Spec d'états** : liste d'états sur la grille de tempo → skill `ui-morph-motion`.
5. **Brief de réalisateur** (production longue, autonome) : `templates/director-brief.md`.

Aiguillage vers les skills existants, sans les dupliquer :
- direction artistique et 14 phases de réalisation : `motion-director` (actif) ;
- portes de validation formelles : `director-gate-check` (actif) ;
- son : `sound-layer` ; boucle d'états d'UI : `ui-morph-motion` ;
- style « récap Apple » Remotion : `apple-motion` ; prompt premium Apple : `apple-premium-motion` ;
- autre pipeline complet de référence : `video-director` (A3-Media) ;
- relecture d'une vidéo rendue : `video-review-loop` (actif) ou `video-review` (A3-Media).

## 1. Règles de la maison

Au début d'un projet, copie `templates/CLAUDE-motion-rules.md` dans le `CLAUDE.md` du projet vidéo
(contrat de rendu, interdits, son, boucle avant de montrer). Copie `scripts/index.template.html` en
`index.html` et `scripts/lib/` dans le projet. Route A (un fichier HTML, zéro dépendance) par défaut ;
Remotion ou HyperFrames seulement si l'utilisateur le demande ou si le projet les utilise déjà.

## 2. L'équipe (lis [references/crew.md](references/crew.md))

### Étape 1 — Idéation : plusieurs profils expérimentés
Fais travailler **3 à 4 profils distincts** (monteur senior, motion designer, directeur de création,
spécialiste du domaine du produit). Si l'outil Agent est disponible et que le projet le mérite, lance-les
en parallèle ; sinon, joue chaque rôle séparément, sans fusionner trop tôt. Chacun propose une idée,
une structure et une image d'accroche (2 premières secondes). Puis confronte : garde la meilleure idée
et le meilleur de chaque proposition. Sortie : `docs/concept.md` (logline, thèse de mouvement, structure).

### Étape 2 — Design : storyboard image par image
Deux designers produit storyboardent **chaque plan** : `docs/shotlist.md` (temps, cadrage, texte à
l'écran, mouvement, son) sur la grille de tempo, puis **une image fixe par plan** rendue avec `seek(t)`
(planche `qa.sh`). Figma seulement si l'utilisateur l'a et le demande ; sinon les images rendues tiennent
lieu de storyboard. Écris `docs/ANIMATION_GUIDE.md` (style commun) avant toute production parallèle.

### Étape 3 — Production : motion designers
Anime le storyboard, plan par plan ou chapitre par chapitre (sous-agents possibles, tous briefés par
`ANIMATION_GUIDE.md`). Ressorts de `lib/motion.js`, jamais `Math.random` ni minuteries. Son avec
`sound-layer`.

### Les deux directeurs artistiques : à chaque étape
Après chaque étape, **deux directeurs artistiques indépendants** relisent : l'un garant de l'**intention
et de la narration** (l'idée se lit-elle ? l'accroche ? le rythme ?), l'autre garant du **métier et de la
finition** (composition, typo, ressorts, lisibilité, cohérence, son). Chacun note, liste ses 3 pires
problèmes avec timecodes, et **bloque** l'étape suivante tant qu'une note est sous 8/10. Utilise les
critères de `director-gate-check` et `templates/critique-pass.txt`. Les avis divergents sont tranchés
explicitement, par écrit, dans `docs/review_log.md`.

« Zéro erreur » ne veut pas dire « ne rien montrer » : ça veut dire que rien ne passe une porte sans
avoir été regardé, mesuré et validé par les deux directeurs.

## 3. La boucle critique (le cœur du métier)

```bash
node scripts/render.mjs --html index.html --out out/silent.mp4 --fps 60 --sub 4
bash scripts/qa.sh out/final.mp4 4.2      # planche, test téléphone, bande autour de 4,2 s, boucle, sonie
```

Ouvre les images produites et **regarde-les vraiment** avec `templates/critique-pass.txt` : notes 1-10,
3 pires problèmes, correction, nouveau rendu des seules secondes touchées, nouvelles notes. Au moins
3 tours, jusqu'à 8+ partout. Itérer est la méthode, pas un échec.

## 4. Livrer

`out/final.mp4` (tous les formats demandés depuis la même timeline, recadrés par mise en page, jamais
par simple rognage), `out/qa/contact.png`, une image d'affiche, `out/qa/loop_check.mp4` si boucle,
`docs/review_log.md`, et ce que tu améliorerais ensuite. Ne qualifie jamais le résultat d'« excellent » :
rapporte les notes, les mesures et ce qui reste à vérifier à l'œil et à l'oreille.

## Prudence

Clés d'API (ElevenLabs, fal, etc.) dans `.env`, jamais dans un prompt ni une capture. Captures, logos et
données du produit : réels uniquement, jamais inventés. Une référence donne la grammaire, jamais le
contenu, les logos ou les personnages d'autrui.
