# Voix du Passeur — à générer quand le compte Higgsfield aura des crédits

Modèle : ElevenLabs v4 (`elevenlabs_v4`), voix préréglée « Callum », stability 0,3. Une réplique par génération,
pour caler chaque ligne sur l'image. Coût estimé : ~0,23 crédit par ligne, ~2 crédits au total.
Ligne 1 déjà générée : `audio/raw/vo1.mp3` (et utilisée dans le mixage).

| # | Instant | Texte (balises de jeu ElevenLabs) |
|---|---|---|
| 1 | 0,25 | `[whispers] Chut… Ne bouge pas.` ✅ |
| 2 | 2,2 | `[whispers] Chaque jour, des millions de gens rêvent de partir… [sighs] et ils restent.` |
| 3 | 5,9 | `[mischievously] Pas toi.` |
| 4 | 7,3 | `[excited, speeding up] Un billet. Un hôtel. Une plage. Et soudain…` (à découper : 7,35 · 8,95 · 10,55 · 12,3) |
| 5 | 14,0 | `[shouting] TOUT S'OUVRE !` |
| 6 | 22,0 | `[playfully, fast] Le billet ? Fait. L'hôtel ? Fait. Le voyage ? Fait.` (découper : 22,05 · 25,35 · 28,65) |
| 7 | 32,4 | `[whispers] Le secret ? Tu n'as rien à organiser.` |
| 8 | 35,05 | `[softly] On s'occupe de tout. [chuckles] Toi… tu pars.` |
| 9 | 41,0 | `[whispers intensely] Départ.` |

Après génération : ajouter chaque fichier dans `audio/cues.json` (tag `voice`), baisser la musique de 4 dB sous la voix,
relancer `mix_cues.py`, puis l'assemblage ffmpeg.
