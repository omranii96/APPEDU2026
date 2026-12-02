---
name: sound-layer
description: >
  Couche sonore d'une vidéo rendue en code (motion design, démo, lancement, showreel) : de vrais
  enregistrements de bruitages placés depuis le timing réel de l'animation, mixage, sonie -14 LUFS et
  une boucle de contrôle que Claude peut VOIR (il n'entend pas). Utilise ce skill dès qu'une vidéo
  faite en code a besoin de son, de bruitages, de « sound design », de synchro musique/coupes, ou quand
  le son actuel ressemble à des bips de synthé bon marché, même si l'utilisateur ne dit pas « skill ».
---

# Sound layer

Claude n'entend pas son propre son. C'est pour ça que la plupart des vidéos en code finissent avec des
bips de synthé. La méthode : de **vrais enregistrements**, placés depuis le **timing de l'image**, vérifiés
par une **boucle de contrôle visuelle**. Un humain fait l'écoute finale. Méthode inspirée du prompt
« Sound design for Opus 5.5 » (dépôt `Bodila51/opus-sound-layer`, introuvable publiquement le 02/12/2026 :
ce skill la réimplémente avec des outils disponibles).

Scripts : `scripts/mix_cues.py` (placement + mixage + sonie), `scripts/audio_qa.sh` (images de contrôle).
Grille de tempo : `../motion-film-studio/scripts/beats.py`.

Règle d'or : **ne jamais réécrire un script de contrôle ni assouplir un seuil pour qu'un test passe.**

## 1. Repères (cues) depuis le timing de l'image

Exporte `audio/cues.json` à partir du timing réel de l'animation (ressorts, courbes, instants où les
données commencent), jamais en tapant des numéros d'image au jugé. Si l'animation expose `window.seek`,
mesure les instants dans le code (cibles des `track()`, débuts de scène) ou en comparant des images.

Ne sonorise que les **actions réelles**, chacune étiquetée :
- `cut` : l'image change entièrement ;
- `move` : l'image où la vitesse est maximale ;
- `land` : l'image où le mouvement s'arrête ;
- `appear` : un élément surgit.

Un **moment fort** toutes les ~4 s environ (logo, révélation) : « thump + tap », avec un court silence
juste avant (`stop_before`) et une montée.

Format : `[{"t": 0.48, "file": "audio/kit/tap.wav", "db": -4, "tag": "appear", "note": "logo"}]`.

## 2. Sons : de vrais enregistrements

- Sources, dans l'ordre : la bibliothèque du skill `sfx-picker` (catalogue Cozer), le résolveur de
  médias HyperFrames (`media-use`), `assetseeker` (Freesound, Pixabay…, licences libres), une banque CC0.
  Note la source et la licence de chaque fichier dans `audio/kit/CREDITS.md`.
- **Ne synthétise jamais** coups, clics ou whooshes ; pas de sons « mèmes ». `sfx.mjs` (synthèse) n'est
  qu'un brouillon de calage, à remplacer avant livraison.
- Pour un type manquant, cherche « <matière> <action> » (par ex. « plastic tap », « paper slide »), puis
  **regarde** son onde (`audio_qa.sh` sur le fichier seul) et rejette : deux événements dans un même clip,
  bruit de fond continu, clics à l'intérieur d'un whoosh, lignes de sinus pures sur un son physique.
- Musique : la piste de l'utilisateur, sinon une boucle CC0. Mesure-la avec `beats.py` et cale les
  moments forts sur les temps forts.

## 3. Construire

```bash
# 1) image muette (rendue par le projet)  2) mixage  3) assemblage  4) contrôle
python3 scripts/mix_cues.py audio/cues.json audio/mix.wav --music audio/track.wav --music-db -16 --duration <s>
ffmpeg -i out/silent.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest out/final.mp4
bash scripts/audio_qa.sh out/final.mp4 audio/cues.json
```

`mix_cues.py` vise -14 LUFS, crête < -1.5 dBTP, et affiche la sonie obtenue. S'il prévient que la cible
n'est pas atteinte (crêtes trop fortes), relance avec `--limit` ou baisse les bruitages les plus forts.
Pas de `-shortest` si la vidéo a un temps de pose final sans son : complète l'audio à la place.

## 4. Vérifier (2 tours maximum)

Corrige chaque échec en changeant les **repères ou les sons**, jamais les seuils. Ouvre
`out/qa/qa.png` (onde sur fond sombre, une ligne orange par repère, graduation chaque seconde) et
`out/qa/spectrum.png`, et **décris ce que tu vois à chaque moment fort** : le son démarre-t-il sur sa
ligne ? deux sons se chevauchent-ils ? un clic tombe-t-il dans un whoosh ? un silence précède-t-il le
moment fort ? la musique écrase-t-elle les bruitages ?

## 5. Livrer

- `out/final.mp4`, `audio/kit/CREDITS.md` ;
- `LISTEN.md` : **5 instants à écouter** (timecode + ce qu'il faut vérifier à l'oreille).

Ne dis jamais que le son « est bon » : rapporte ce que montrent les contrôles (sonie mesurée, crête,
chevauchements trouvés) et laisse le jugement d'oreille à l'humain.
