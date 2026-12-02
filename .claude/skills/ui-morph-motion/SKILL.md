---
name: ui-morph-motion
description: >
  Film de motion design d'interface « niveau Dribbble » : une seule forme qui ne coupe jamais et se
  transforme d'état en état (bouton, loader, lecteur, curseur de volume, interrupteur, onglets,
  graphique, palette ⌘K, toast…), pilotée par un curseur, en boucle parfaite, rendue en code
  (window.seek(t), ressorts en forme close, rendu Playwright + flou de mouvement, sons sur la grille de
  tempo). Utilise ce skill dès qu'on demande une animation d'UI qui morphe, une vidéo de produit
  « une forme », une boucle d'états d'interface, ou un film produit façon spec d'états.
---

# UI morph motion

Une forme, jamais de coupe : chaque état est **le même élément** qui change de taille, d'arrondi et de
couleur pendant que son contenu change derrière un court flou. Un curseur provoque chaque changement par
de vrais clics et glisser-déposer. La dernière image est la première : ça boucle.

Le moteur (rendu, ressorts, tempo, contrôles) est dans `../motion-film-studio/scripts/` : réutilise-le,
ne le réécris pas. La spec d'origine et une variante « film produit » sont dans
[references/spec.md](references/spec.md) : lis-la avant de commencer.

## Démarrer : demander, puis montrer la grille

Demande d'abord (en une seule question groupée) :
1. **8 à 12 états d'interface** que la forme doit devenir (sinon propose la séquence de référence de la spec) ;
2. **noir et blanc pur, ou une couleur d'accent** ;
3. **un morceau libre de droits vers 120 BPM** (Mixkit, Pixabay… usage commercial gratuit) ou « synthétise » ;
4. pour un film produit : le produit, son URL, les vraies données de chaque état, la charte, les formats.

Puis **montre la liste des états sur la grille de tempo** (mesure → temps → état → action du curseur →
son) et attends l'accord **avant d'écrire du code**.

## Direction

Animation d'UI de haut niveau. Fond gris chaud clair, composants noir et blanc, une police d'interface
nette (Geist, sinon Inter). Ressorts partout, au plus un minuscule dépassement. La caméra zoome pour
que chaque état remplisse le cadre.

Interdits : easing qui rebondit, explosions de particules, lueurs, dégradés sur le chrome d'UI, icônes à
traits incohérents, temps mort, tout ce qui ressemble à un gabarit.

## Construire

1. Un seul fichier HTML, carré 1440×1440 (ou les formats demandés), tout style calculé depuis le temps
   dans `seek(t)` : pas de transition CSS, pas de minuterie, aucun état gardé d'une image à l'autre.
2. Ressorts = réponses indicielles en forme close (`Motion.spring`). Une valeur qui change de cible
   plusieurs fois = somme d'un ressort par changement (`Motion.track`) : elle reste fonction pure du temps.
3. Indicateur d'onglet et bouton d'interrupteur : bords avant et arrière sur des ressorts différents
   (`Motion.indicator`), pour que l'avant s'étire devant l'arrière.
4. Glisser-déposer = manipulation directe : tant que le curseur tient, la valeur se calcule depuis sa
   position ; au relâchement, elle revient en ressort **depuis là où elle était**.
5. Analyse le morceau (`beats.py`) pour la grille ; commence sur un temps fort ; place chaque son d'UI
   sur son pic mesuré (méthode `sound-layer`).
6. Rendu : `node ../motion-film-studio/scripts/render.mjs --fps 60 --sub 4` (4 sous-images par image,
   mélangées pour le flou de mouvement).
7. **Avant le rendu complet**, rends une image par temps (planche) et corrige tout ce qui est hors grille,
   serré ou difficile à lire.

## Pièges

- Jamais de `will-change` sur ce que la caméra met à l'échelle : le texte devient flou.
- Le texte qui change dans un conteneur qui se transforme a besoin de ses propres temps d'entrée et de
  sortie (`Motion.swapAlpha`), sinon les deux textes se superposent.
- La dernière image doit être identique à la première, **position et vitesse du curseur comprises**,
  sinon la boucle saccade. Vérifie avec `qa.sh` (fichier `loop_check.mp4`).

## Contrôle et livraison

Suis la boucle critique de `motion-film-studio` (`templates/critique-pass.txt`) : planche, notes, 3 pires
problèmes, correction, jusqu'à 8/10 partout. Puis `sound-layer` pour le son. Livre la vidéo, la planche,
l'image d'affiche, et dis ce que tu améliorerais ensuite.
