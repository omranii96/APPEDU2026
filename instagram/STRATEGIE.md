# Stratégie éditoriale Visit Djerba, 2027

Écrite le 29 décembre 2026 au soir (carte blanche du propriétaire : « publier mieux, au bon moment, avec le bon contenu et pour la bonne audience »).
En cas de conflit avec un ancien document de calendrier, celui-ci l'emporte. Les règles de fond (charte, photos, prix, sources, essai des Reels) restent dans `v3/DECISIONS.md`.

## Ce que les chiffres disent
325 publications relues, de 2019 à 2026. Seuls les « j'aime » et les commentaires sont lisibles ; vues, enregistrements, partages et audience sont refusés par Meta. Ceux des stories reviennent toujours à 0 : inutilisables.
Chaque publication est comparée à la médiane de son trimestre (1 = normal), car le compte a beaucoup changé d'une année à l'autre.
| Ce qu'on compare | Résultat | Confiance |
|---|---|---|
| Carrousel | 1,15 | bonne, mais 18 seulement |
| Légende courte (60 à 200 signes) contre presque vide | 1,18 contre 0,88 | bonne |
| Coucher de soleil, Houmt Souk | 1,16 et 1,29 | moyenne, 13 et 11 publications |
| 21-23 h contre 12-17 h | 1,19 contre environ 0,90 | piste à tester |
| Jour de la semaine | presque aucune différence | ne pas en tenir compte |
| Nombre de publications par semaine | aucune différence nette | publier plus n'apporte rien |
Depuis la reprise : « Djerba en chiffres » 25 j'aime, les autres entre 0 et 12. Compte endormi depuis fin 2022 : priorité à réveiller les abonnés existants.

## Quatre promesses, un seul compte
1. **Je prépare mon voyage** : guides, saisons, budget, où dormir. Janvier à juin surtout.
2. **Je suis sur l'île** : stories du jour, sorties, pharmacies, activités. Pic d'avril à octobre.
3. **Je découvre mon île** : infographies, mots du pays, savoir-faire, villages.
4. **Djerba me manque** : retour au pays, photos d'avant, « on compte les jours » (meilleure publication de l'histoire du compte : 8 356 j'aime).

## Rythme
- **Une publication tous les deux jours**, plus un ou deux Reels d'essai (vendredi et dimanche, 19 h). Une participative sur cinq. Un guide « Commente MOT » tous les dix jours.
- **Heure** : 15 h (choix du propriétaire). Du 12 janvier au 31 mars, 7 publications sur 16 passent à 21 h pour comparer. Décision le 1er avril ; sans écart net, on garde 15 h.
- **Carrousel météo et vols de midi : arrêté** le 29 décembre. Tout est déjà en story, et il repoussait les vraies publications.
- **Stories du jour** : horaires du propriétaire inchangés. À juger avec ses captures d'écran des vues, jamais avec l'API.

## Calendrier utile
| Période | Quoi | Ce qu'on met |
|---|---|---|
| 6 février - 8 mars | vacances d'hiver en France (C 6-22/2, A 13/2-1/3, B 20/2-8/3) | HIVER le 22 janvier, COUPLE, FLAMANTS |
| vers le 8 février - 9 mars | Ramadan (date officielle à attendre) | RAMADAN le 2 février, ton calme, rien de festif en journée |
| vers le 9 ou 10 mars, vers le 16 ou 17 mai | Aïds | seulement après l'annonce officielle |
| janvier - juin | réservation de l'été | BUDGET, ECLIPSE, SAISON, DORMIR, VOYAGE, PREMIER, BEBE |
| 3 avril - 3 mai | vacances de printemps (C 3-19/4, A 10-26/4, B 17/4-3/5) ; Belgique à partir du 26/4 | ACTIVITES, TROISJOURS |
| mai | Ghriba : dates 2027 pas encore annoncées | rien avant l'annonce |
| juillet - août | haute saison, retour des familles, éclipse du 2 août | RETOUR, SOIR, HOUMTSOUK, PHOTO, ZERO |
| octobre | vacances de la Toussaint (dates 2027 à vérifier), bonne saison du désert | ADOS, SUD, FILM |

## Ce qui manque (à créer, dans cet ordre)
1. Participatives de la mi-février à décembre : il n'y en a que quatre, jusqu'au 6 février. Une sur cinq, donc une tous les dix jours.
2. « Djerba me manque » : un seul guide (RETOUR). Suite de « On compte les jours », une fois par mois.
3. Infographies dans la veine de « Djerba en chiffres » : seulement huit pour l'année.
4. Éclipse : relances en mai et juin, entre le guide de mars et le compte à rebours du 28 juillet.
5. Le guide DORMIR (28 mars) : remplacer les prix directs par des fourchettes sûres avant de le publier.
Ces nouveautés remplacent une photo seule ; elles ne s'ajoutent jamais.

## Fêtes
Une publication seulement pour Saint-Valentin, 20 mars, fête des mères, 25 juillet, 13 août, 17 décembre et Noël. Les autres jours fériés restent en story. Quand une fête validée tombe le même jour qu'une publication ordinaire, l'ordinaire passe en réserve.

## Ajustement automatique
Chaque lundi : `python3 bilan.py --ecrire`.
- Deux fois la médiane de son format : on en fait une déclinaison dans les dix jours.
- Cinq publications de suite d'un format sous la médiane : le format s'arrête.
- Moins de cinq publications : aucune conclusion.
- Points d'étape : 1er février, 1er avril (fin de l'essai d'heure), 1er juillet, 1er octobre.
