# Course du loup, vue par ses yeux

- `loup-pov.mp4` : la vidéo (15,5 s, 1280×720, avec le son)
- `scene.blend` : la scène Blender 5.3 complète et animée
- `CREDITS.md` : crédits à joindre à toute publication ; `LISTEN.md` : moments à écouter

## Refaire la vidéo

Depuis ce dossier :

1. `blender -b --factory-startup --python wolves.py` : prépare le loup et sa fourrure (`wolves.blend`)
2. `blender -b --factory-startup --python build.py` : construit la scène (`scene.blend`, `motion.json`)
3. `blender -b scene.blend --python rend.py -- final 75 10 1 1 336` : rend les 336 images, reprenable (environ 1 h 30 sur 4 cœurs, avec deux processus)
4. `uv run --with numpy,scipy python snd.py` : cale les bruitages sur les foulées
5. `python3 ../../.claude/skills/sound-layer/scripts/mix_cues.py audio/cues.json audio/mix.wav --duration 15.5 --lufs -16`
6. `bash fin.sh` : étalonnage et assemblage

Point à améliorer : les pattes sont trop claires et trop lisses en plein soleil (`PoilPatte`, `limb` dans `build.py`).
