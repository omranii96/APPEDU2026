# Niveaux de prompt (du cours « motion en code avec Opus 5.5 »)

Une ligne teste le moteur ; un brief fait le film. Plus on monte, plus le résultat est unique.

## Sommaire
1. Une ligne (showreel) · 2. Marque · 3. Référence · 4. Spec d'états · 5. Brief de réalisateur

## 1. Une ligne : le showreel
```
make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are,
like it's your showreel for a résumé. go all out.
```
Pourquoi ça marche : « showreel pour un CV » fixe un genre aux règles connues (coupes rapides, une
technique nouvelle par plan, le meilleur d'abord) ; le modèle est le sujet (rien à inventer sur un
produit) ; 15 s tient en une passe (6 à 8 plans) ; « go all out » s'ajoute à l'effort xhigh ou max.
Limite : la « contagion du brief » : des centaines de prompts identiques donnent des reels qui se
ressemblent. Sert à tester l'installation, puis passer à la suite.

Variantes qui ont marché :
- 60 s, 16:9, « S-tier sound design, no generic synth pads », partition piano originale, chaque coupe
  calée dessus, export 1080p.
- 10 s, « avoid frames and text in the corners, the usual giveaways of AI-made video ».
- Une histoire au lieu de techniques : « the history of [SUJET] from [DÉBUT] to today, surprise me with
  the storyboard. 45 seconds, vertical 9:16. »
- Persona d'agence : « a 30-second showreel as if you were a niche branding studio for [CIBLE]. Create
  every graphic from scratch. One accent color. Every shot is a different technique. »

## 2. Marque : pointer le reel sur le produit
Trois lignes de plus changent tout : l'URL, « utilise les vraies captures, logo et éléments », « il faut
de la musique ». Garder une session par marque (le moteur et le son sont déjà là au 2e film).
```
Make a dynamic 20-second motion graphics video for [PRODUCT] ([URL]), with the energy of a motion
designer's showreel. Go all out.
Assets
- Visit the site. Use real screenshots (Playwright), the real logo, real colors and fonts.
  Save everything to ./assets and list what you found before you animate.
- Never redraw the product UI from imagination. Crop and animate the real thing.
Story (one beat each, 2 to 4 seconds)
1. Hook: the problem in 5 words of huge kinetic type.
2. The product appears, the UI assembles itself piece by piece.
3. Three features, each as a UI moment with a cursor doing a real action.
4. One number that proves it works: [METRIC].
5. Logo lockup + [CTA].
Sound: original music, 120 BPM. UI clicks and whooshes on the beat (real recordings, see sound-layer).
Format: 1080x1920 (9:16) first, then 1:1 and 16:9 from the same timeline.
Before the full render, show me a contact sheet of one frame per beat.
```

## 3. Référence : nommer un look, fournir une image
Sans référence, le modèle retombe sur son défaut (texte centré, dégradé, tout en fondu). Nommer un style
bat le décrire ; une image ou une vidéo donne rythme, typo et transitions.
- Une image : dire ce qu'on prend (palette, typo, grain) et ce qu'on ne prend pas (le sujet).
- Une vidéo : extraire des images avec ffmpeg et décrire le rythme plan par plan avant de coder.
- Une bibliothèque : faire écrire un style_guide.md à partir de ses propres images (inimitable).
```
Reference: ./refs/launch.mp4 (and ./refs/frames/*.png)
1. Extract one frame every 0.5s with ffmpeg. Study them.
2. Write ./docs/style_guide.md: palette (hex), type (family, weight, tracking), shot lengths, transition
   types, camera moves, texture/grain, how text enters and exits.
3. Write ./docs/shotlist.md for a [DURATION]s video about [SUBJECT] in THAT style.
   Take the grammar of the reference, never its content, logos or characters.
4. Show me both files. Wait for my OK before any code.
```
Donner le look et les contraintes, pas la bibliothèque technique : laisser le modèle choisir la technique.

## 4. Spec d'états
Voir le skill `ui-morph-motion` (structure inputs → direction → structure → build → gotchas → start).

## 5. Brief de réalisateur (production longue)
Voir `templates/director-brief.md`. Les briefs des films viraux longs (9 500 à 19 000 caractères)
« engagent une équipe » : logline, références, outils et clés, bible des personnages, beat sheet, texte à
l'écran, portes de validation, boucle critique, livrables. Astuce « générer puis tracer » : un modèle
vidéo rend des plans de base (personnages, physique), puis le code redessine tout par-dessus pour un
look cohérent et maîtrisé.
