# Depart Travel Services — « Le Fil d'Or »

Film de motion design vertical (9:16) pour Instagram Reels, TikTok et Facebook, entièrement rendu en code.

| Livrable | Fichier |
|---|---|
| Master 59 s, 1080 × 1920, 60 i/s, son −14 LUFS, boucle parfaite | `deliverables/depart_master_59s.mp4` |
| Adaptation 15 s | `deliverables/depart_15s.mp4` |
| Affiche (image finale) | `deliverables/poster.png` |
| Planche storyboard (23 images) | `deliverables/storyboard_sheet.png` |
| Concept, logline, inventions, refus, conformité | `docs/concept.md` |
| Storyboard plan par plan + minutage final + plan 15 s | `docs/shotlist.md` |
| Guide de style (palette, typographie, zones sûres, ressorts) | `docs/ANIMATION_GUIDE.md` |
| Journal de revue des deux DA | `docs/review_log.md` |
| Son : repères, crédits, instants à écouter | `audio/cues.json`, `audio/CREDITS.md`, `LISTEN.md` |

## Voir et modifier
Ouvrir `index.html` dans Chrome : le film tourne en boucle. `index.html?cut=15` montre la version 15 s.
Chaque image est une fonction pure du temps : `window.seek(t)`. Un chapitre = un fichier dans `scenes/`.

## Remplacer le logo provisoire
Aucun logo officiel n'a été fourni : la signature « Depart / TRAVEL SERVICES » est provisoire.
Déposer le logo officiel en PNG transparent dans `brand/logo.png` : il remplace automatiquement le mot-marque
(écrit par le fil d'or, cadre 760 × 260 px), puis relancer le rendu.

## Rendre
```bash
bash scripts/render_par.sh out/silent.mp4 59 6 2
bash scripts/render_par.sh out/silent15.mp4 15 3 2 "?cut=15"
```
Son (kits reconstruits depuis les MP3 téléchargés, non versionnés) :
```bash
python3 scripts/build_kit.py audio/raw audio/kit
python3 scripts/music.py audio/music.wav --dur 59
python3 scripts/cues.py > audio/cues.json
python3 scripts/mix_cues.py audio/cues.json audio/mix.wav --music audio/music.wav --music-db -12 --duration 59 --limit
ffmpeg -i out/silent.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart out/depart_master_59s.mp4
```
Contrôles : `bash scripts/qa.sh out/depart_master_59s.mp4` et `bash scripts/audio_qa.sh out/depart_master_59s.mp4 audio/cues.json`.
Images fixes : `node scripts/stills.mjs out/st 12.5 30 45`.

## À confirmer par Depart avant diffusion
- **Logo et nom** officiels (placeholder actuel).
- **Paiement sans contact** : montré avec une carte générique sans réseau ni banque ; à retirer si ce moyen n'est pas proposé.
- **Interfaces** : purement illustratives (aucune application Depart n'est présentée comme existante) ; distances et notifications sont illustratives.
- **Flotte** : catégories seulement (4x4, SUV familial, monospace, minibus, autocar), sans marque — à aligner sur la flotte réelle.
- **Destinations** : Djerba, El Kantara, Ksar Ouled Soltane, Matmata, Douz / Grand Erg, Ksar Ghilane, Guellala — à confirmer comme excursions proposées. Les épingles « à venir » du carnet n'ont volontairement pas de nom.
- **Aucun programme de fidélité** n'est montré : le carnet est un souvenir, sans points ni avantages.
- **Licence son** Epidemic Sound pour la diffusion commerciale (voir `audio/CREDITS.md`) ; musique originale.
- **Personnages** : silhouettes stylisées sans visage, pas de personnes réelles.
