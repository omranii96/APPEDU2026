# Voix off : à générer en une seule prise (règle de la fiche agence)

Fiche DTS :
- voix par défaut « Manche Tourisme » ;
- une seule prise ;
- prononciation française pure ;
- sous-titres.

Le texte ci-dessous se dit d'un trait, avec des pauses. Une fois la prise enregistrée, on la découpe aux silences pour caler chaque
réplique sur son instant.

La v1 utilisait la voix « Callum » pour la ligne 1. Elle est retirée du mixage, car elle n'est pas la voix de la marque.
Les sous-titres portent le texte en attendant.

Le compte Higgsfield n'a plus de crédits : la génération est en attente d'une recharge.

| # | Instant | Réplique |
|---|---|---|
| 1 | 0,25 | Chut… ne bouge pas. |
| 2 | 2,2 | Du nord au sud, une seule destination… |
| 3 | 4,6 | …le Sahara. |
| 4 | 5,75 | Et toi ? |
| 5 | 7,35 ; 8,95 ; 10,55 | Un 4x4. Un camp dans le désert. Une oasis. |
| 6 | 12,3 | Et soudain… |
| 7 | 14,0 | Toute la Tunisie ! |
| 8 | 22,05 ; 25,35 ; 28,65 | Le 4x4 ? Le nôtre. Le guide ? Le nôtre. L'itinéraire ? Sur mesure. |
| 9 | 32,4 | Le secret ? Une famille, depuis 2019. |
| 10 | 35,05 | On ne visite pas la Tunisie… on la vit. |
| 11 | 41,0 | Départ. |

Après génération :
1. Ajouter chaque morceau dans `audio/cues.json` (tag `voice`).
2. Baisser la musique de 4 dB sous la voix.
3. Relancer `mix_cues.py --limit`, puis l'assemblage ffmpeg.
