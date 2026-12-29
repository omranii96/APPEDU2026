# Consignes des tâches planifiées, rythme allégé du 29 décembre 2026
Le propriétaire a demandé : « alleger le reste pas tous les jours », « passer à 15h », « arriver jusqu'à minimum Décembre prochain ». Les horaires des tâches sont déjà réglés, seul le texte change. Dans chaque tâche, garder les règles existantes : un seul nouvel essai après deux minutes, aucun autre moyen de publier, aucun contrôle assoupli, Reels toujours en Reel d'essai, jamais de poussée forcée.

**Appliqué le 29 décembre 2026 au soir, avec l’accord du propriétaire.** À savoir : quand les fêtes de `fetes/en-attente.csv` seront validées, ajouter 9 h à la tâche « jeux et fêtes », car leurs publications sont prévues à 9 h 10.

## Publication de 15 h, un jour sur deux (`trig_013kyXwaHqLZzLqaVKNPYSry`, 14 h 43)
- Jusqu'au 31 décembre 2027, puis les guides jusqu'à fin janvier 2028. Ne pas désactiver la tâche après le 10 février.
- Lancer `python3 publier.py annee`, puis `python3 publier.py guides`. « Rien à publier » est normal un jour sur deux. Deux jours de suite sans rien, sauf les 29 et 30 janvier 2027 : le signaler.
- Avant un guide : l'adresse du PDF (champ url de `automate/donnees.json`) répond 200. Revérifier prix, horaires et tarifs des guides qui en donnent (TAXI, BUDGET, ACTIVITES, PRATIQUE, RAMADAN). SORTIES, le 31 décembre : revérifier lagoradjerba.tn. Information devenue fausse : ne pas publier, le signaler.
- 0208P, 0310C et 0517P : seulement si la date religieuse est confirmée, et si la fête n'est pas déjà publiée par `publier.py fetes`.
- Ouvrir les images et les vidéos. Un carrousel peut mélanger photos et vidéos (première fois : 0108I, le 8 janvier).
- « À ASSOCIER » n'est pas un échec si la légende contient « Commente MOT ». Donner au propriétaire le commentaire à épingler (champ epingle de `guides/guides.json`).

## Soir, 19 h (`trig_01MBNB19Yc7Zfa4mf6A3F9aw`, 18 h 47)
- Reel le vendredi, et environ un dimanche sur deux. Mercredi 30 décembre : 0709R.
- Les guides et photos partent à 15 h. Cette tâche rattrape seulement une publication de 15 h manquée. Le reste du temps, « Rien à publier » est normal.

## Jeux et fêtes (`trig_016Xoi8JL3pjekYcHaXzg2kY`, 8 h 10, 10 h 10, 20 h 10, 21 h 10)
- Un jeu tous les quatre jours environ, à 10 h 10 ; la réponse d'un quiz le même jour à 21 h 10. 20 h 10 ne sert plus après le 29 décembre 2026.
- « STOCK BIENTÔT VIDE » : préparer la suite au même rythme, jamais un jeu par jour.

## Stories utiles (`trig_01WDdAknodUTvMT2bA3SWXrG`, 11 h 28 et 14 h 28)
- Lundi la semaine pratique, jeudi la pépite ou une question (une semaine sur deux), samedi enfants ou gratuit (une semaine sur deux). Les autres jours, rien.
- Le bac seulement s'il y a une heure d'attente ou plus.

## Rappel du 1er janvier, guide FAMILLE (`trig_01M9yBEKd2VBLVm3x7kGLsnD`)
- Le guide part le 2 janvier à 15 h, plus à 19 h.

## Stories du jour, horaires du 29 décembre 2026
Le propriétaire a demandé : « tous les jours à 16h30 », « jamais des stories trop rapprochées », et pas de fond uni : « je préfère les images de qualité suprême en arrière-plan, même pour les stories quotidiennes ».
- Ce soir à Djerba (`trig_0154tztBFVxEtDKVnioTzph5`) : tous les jours à 16 h 30. Le 31 décembre, garder seulement les soirées confirmées.
- Week-end (`trig_01XZDvrG63xCuYr4J9vEGLCP`) : le jeudi à 13 h 30.
- Pharmacies de garde (`trig_01AmYgRgMNiKttidECTbgMj4`) : 7 h 40, dimanches et jours fériés.
- Vols de Tunis (`trig_01A5WbEd8LnxkggeiGQZ54ik`) : 0 h 36. Vols de Djerba : 0 h 02.
- Réveillon (`trig_01J54aduMwqmibw5kG9c7gDE`) : 12, 13, 14, 15, 17, 19, 20, 21 et 22 h 10, les 29 et 30 décembre.
- Jamais deux stories à moins de 25 minutes. En retard, ne pas rattraper une story juste avant ou après une autre. Seules exceptions : une alerte météo, et les vœux du 1er janvier.
- Le fond est une photo différente chaque jour (`quotidien/fonds.py`, dépôt privé `fonds/`). « photo de secours » dans le résultat : publier quand même et le signaler. Ouvrir l'image avant de publier : photo visible, tableau lisible.
