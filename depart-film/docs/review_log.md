# Journal de revue : « The Line » (Depart Travel Services)

Deux directeurs artistiques relisent chaque étape :
- **DA-1, intention et narration** : l'idée se lit-elle, est-ce qu'elle accroche, quel est le rythme, et le message commercial est-il honnête ?
- **DA-2, métier et finition** : composition, typographie, ressorts, lisibilité sur téléphone, raccords, son.

Notes sur 10. Une étape est bloquée tant qu'une note reste sous 8.

## Étape 1 : concept et plan de tournage (`docs/concept.md`, `docs/shotlist.md`)

| Critère | DA-1 | DA-2 |
|---|---|---|
| Idée lisible sans le son | 8 | 8 |
| Message commercial (prise en charge à l'hôtel, simplicité, authenticité) | 9 | — |
| Faisabilité en code | — | 8 |

- **Divergence.** DA-2 craignait que les 10 plans soient trop nombreux pour 45 s.
- **Arbitrage.** On garde les 10 plans, mais tout passe par la ligne safran : aucune coupe franche, chaque plan naît du précédent.
- **Promesses vérifiées.** Aucun prix, aucune garantie, aucune application ni suivi en temps réel.
  - Le « tap » sur les arches est un geste narratif, pas une interface présentée comme réelle.
  - La conversation de messagerie ne montre qu'un échange entre amis, sans fonction de réservation.

## Étape 2 : premières images (tour 1)

Pires problèmes relevés, puis corrigés :
1. **0:03–0:07.** L'hôtel n'était pas sur la vraie côte. Le zoom intermédiaire était vide et les étiquettes se chevauchaient.
   - Correction : hôtel recalé sur le polygone de la côte, caméra retimée, traits de haut-fond plafonnés.
2. **0:15–0:21.** Les dunes sortaient noires (bug de couleur), puis en bandes « carton ».
   - Correction : `rgb()` lit maintenant les chaînes `rgb(...)`, et les ombres sont triangulaires sous le vent.
3. **0:11–0:15.** Voile laiteux sur le mur d'arches, causé par une découpe semi-transparente.
   - Correction : remplissage opaque avant `destination-out`.

## Étape 3 : raccords (tour 2)

Les coupes à 3,2 / 11,25 / 15 / 21 / 26,25 / 31,5 / 36 / 41 s ont été vérifiées image par image, ainsi que la boucle 45→0.

Défauts corrigés :
- rectangle pâle dans le portail (14,7 s) ;
- trou sous la scène du thé (21,0 s) ;
- ligne de vapeur coupée (26,25 s) ;
- disque sombre qui apparaissait d'un coup (31,5 s).

Le moteur de rendu n'attendait pas l'initialisation (`window.READY`) : corrigé.

## Étape 4 : film complet muet (tour 3, `out/silent.mp4`, 60 i/s, flou de mouvement ×2)

| Critère | DA-1 | DA-2 |
|---|---|---|
| Accroche (0–2 s) | 8 | 8 |
| Lisibilité au format téléphone (360 px) | 8 | 7 → 8 |
| Qualité du mouvement | 8 | 8 |
| Variété | 9 | 9 |
| Composition | 8 | 7 → 8 |
| Fidélité à la marque | 7 | 7 |

Pires problèmes :
1. **0:26,3–0:28,4.** La constellation formait une tache sans lecture (DA-1 : « une main ? un fantôme ? »).
   - Correction : la constellation devient une **arche djerbienne d'étoiles**, qui annonce l'arche-signature du logo. La mosaïque de souvenirs se forme à l'intérieur.
   - La queue de vapeur se rétracte dans l'arche au lieu de la traverser.
2. **0:28,4–0:31,5.** Les fondus de la ligne ne marchaient pas : `drawTheLine` écrasait l'opacité extérieure. La constellation restait pleine puis disparaissait sèchement à 31,5 s.
   - Correction : l'opacité est maintenant multipliée, et l'arche s'efface entre 30,5 et 31,35 s.
   - Seules les secondes 26 à 32 ont été rendues à nouveau.
3. **Marque (non corrigeable ici).** Aucun logo officiel trouvé. « DEPART » est un **logotype provisoire** (Fraunces 600), d'où le 7 en fidélité à la marque. À remplacer par le vrai logo : il suffit de remplacer `js/glyphs.js`, qui contient les contours vectoriels.

**Réserves acceptées, non bloquantes :**
- **0:05,5.** Le zoom traverse une plage presque vide pendant environ 0,4 s. C'est un temps de respiration, pas une image morte : la ligne bouge.
- **0:32–0:35.** Les bulles de messagerie (Inter 58) restent petites sur téléphone, mais lisibles.
- **0:37–0:41.** « TRAVEL SERVICES » (Inter 34, espacement 14) est à la limite de lisibilité sur téléphone. On l'accepte, car le nom DEPART porte la marque.
- **0:39,7–0:41,3.** Logo fixe pendant environ 1,5 s. C'est voulu : c'est le plan de fin à capturer.

## Étape 5 : son (`audio/cues.json`, `audio/mix.wav`)

Le son est vérifié à l'œil (forme d'onde avec repères, sonie) ; Claude ne peut pas l'écouter.
- **Sources.** 23 enregistrements réels Epidemic Sound (voir `audio/kit/CREDITS.md`), placés sur les instants mesurés dans le code.
- **Placement.** 79 bruitages au total. Le bendir à 80 BPM est calé sur la grille de tempo du film (11,25 s = temps 15).

| Critère | DA-1 | DA-2 |
|---|---|---|
| Synchro (repères orange sur les attaques) | 8 | 8 |
| Respiration avant le logo | 8 | 8 |

- **Correction.** Trou de silence de 39,8 à 41 s sous le logo : ajout de la seconde phrase de cordes sur l'arche-signature et d'un souffle léger.
- **Mesures.** −13,9 LUFS intégrés, crête −3,4 dBFS.
- **Reste à écouter** : voir `audio/kit/LISTEN.md` (5 passages).

## Ce que j'améliorerais ensuite
1. Intégrer le vrai logo, et les vraies couleurs si Depart en a.
2. Une version 15 s (lift → carte → arches → logo) pour les publicités payantes.
3. Des sous-titres FR/AR pour les quatre phrases du film.
4. Un mixage final écouté par une personne, en priorité sur les tesselles de 28,5 s.
