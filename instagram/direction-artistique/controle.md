# Contrôle visuel, 26 décembre 2026

Vu : 71 stories images et 288 images de publications 2027, en planches à la taille d'un téléphone, puis les cas douteux en grand. Non vus : les vidéos. Rien n'a été modifié ni publié.

**Avis général.** La charte tient : on reconnaît le compte grâce au titre à deux voix, au bleu nuit et au jaune. Les stories A/B sont les plus nettes. Le point faible est la photo : certaines sont douteuses, trop retouchées ou répétées. C'est elle qui donne l'air « banque d'images » ou « IA », pas la mise en page.

## Les 10 défauts, du plus gênant au moins gênant

| # | Défaut | Images | Cause | Correction |
|---|---|---|---|---|
| 1 | **Photos qui ne semblent pas être Djerba.** Longues files de dromadaires, sièges à deux places, plage miroir : cela ressemble beaucoup à Cable Beach, à Broome (Australie). À confirmer. | `0704P-1`, `0825C-1`, `0825C-2`, `0825C-3` | Lieu jamais vérifié | Retirer tant que l'origine n'est pas prouvée. Remplacer par `dromadaires-13`, `-14` et `-16` du pack. |
| 2 | **Photo qui a l'air fabriquée par une IA.** Cheval trop parfait, posé sans attache devant la ruine. Impression visuelle, pas une preuve. | `1025P-1` | Origine non vérifiée | Demander le fichier d'origine. Sinon, remplacer par `cheval-et-caleche-14`. |
| 3 | **Autocollant et taches de couleur dans la photo.** Cœur rouge près du visage ; taches verte et rouge sur les vélos. | `0718P-1`, `0106C-2`, `0908C-1` | Photo déjà retouchée avant usage | Reprendre l'original sans retouche. Sinon : pour `0718P-1`, une autre photo de plage ; pour les deux autres, `houmt-souk-08`. |
| 4 | **Horizon très penché.** Lu comme une erreur, pas comme un style. | `0620P-1`, `0801P-1`, `1018P-1`, `0215P-1`, `1117C-1` | Photo inclinée à la prise de vue | Redresser si le cadre le permet, sinon changer. Règle : plus de 3° d'écart, on refuse. |
| 5 | **Couleurs brûlées.** Ciel bleu électrique, blancs sans détail, contours durs. C'est l'effet filtre de 2016, l'inverse du premium. | `0301P-1`, `0816P-1`, `0222P-1`, `0317C-2`, `0407C-3`, `0926P-1` | Filtre fort dans le fichier | Repartir de l'original. Sinon baisser la saturation de 20 à 30 % et récupérer les blancs ; si le blanc est vide, changer la photo. |
| 6 | **Même photo deux fois dans l'année.** | `0113C-3` = `1205P-1` ; `0113C-4` = `1227P-1` ; `0113C-6` = `0425P-1` ; `0127C-4` = `1220P-1` ; `0106C-4` = `0407C-2` ; `0106C-2` = `0908C-1` ; `0106C-3` = `0906P-1` ; `0208P-1` = `0224C-2` | Aucun contrôle des doublons entre carrousels et photos seules | Changer la photo seule, garder le carrousel. `1229C` reprend aussi des images, mais c'est un bilan de l'année : à garder. |
| 7 | **Le titre passe sur le sujet.** Mots sur l'assiette, sur le mât, sur le bateau. | `2027-01-02-1310`, `2026-12-29-1610`, `2027-01-07-2010`, `2027-01-06-0910`, `0616C-1`, `0804C-1` | Titre toujours en haut, même quand le sujet y est | Descendre la photo pour laisser 520 px libres en haut, ou mettre les mots sur l'aplat du bas. |
| 8 | **Logo perdu dans le décor.** | `0215P-1`, `0405P-1`, `1108P-1`, `0913P-1`, `1018P-1`, `0125P-1`, `2026-12-29-1310`, `2027-01-06-1310` | Le choix clair ou sombre regarde la lumière, pas le désordre | Mesurer aussi le détail sous le logo. S'il est fort, passer dans le coin calme ou ajouter un léger dégradé nuit dessous. Ne pas toucher au dessin. |
| 9 | **Photo trop faible.** Floue, sombre, ou premier plan vide avec un déchet. | `0922C-5`, `0310C-3`, `2026-12-29-1310`, `0505C-1`, `1206P-1` | Petite image agrandie, ou mise au point ratée | Remplacer : `0922C-5` par `barques-et-peche-20`, `0310C-3` par `table-djerbienne-02`, `0505C-1` par `barques-et-peche-03`. |
| 10 | **Stories trop pareilles, petites lignes illisibles.** Trois mises en page reviennent sans cesse. « Envoie-nous A ou B » fait environ 13 px sur un téléphone, le crédit photo 5 px. | Toutes les stories A/B, par exemple `2026-12-27-0910`, `2026-12-28-1310`, `2027-01-05-0910` | Une seule grille ; textes de 36 et 14 px | Consigne à 46 px, crédit à 24 px au moins. Jamais deux A/B de suite. Alterner avec les six modèles. |

À trancher aussi : le nom de l'agence se lit sur le 4x4 de `2027-01-03-1310` et `2027-01-10-1310`. La règle écrite dans `../v3/DECISIONS.md` l'interdit : recadrer ou changer.

## Règle avant de valider une image

1. Le lieu est écrit et sûr. 2. Aucun autocollant, horizon droit, blancs avec du détail. 3. Le titre ne touche pas le sujet. 4. Le logo se lit à 390 px de large. 5. La photo n'a pas déjà servi.

## Les six modèles nouveaux

`python3 modeles.py PHOTOS SORTIE` les refait. On change les mots et les photos en bas du fichier.

| Modèle | L'idée | Photos des exemples et crédit |
|---|---|---|
| 1. Commente MOT | Le mot est l'image, écrit aussi grand que possible | `bac-d-ajim-02`, Houss 2020, CC0 |
| 2. Itinéraire | La vraie île vue du ciel, le trajet dessiné dessus | `vue-du-ciel-01`, NASA, domaine public ; `bac-d-ajim-02`, Houss 2020, CC0 ; autres photos : agence |
| 3. Prénoms | Une liste de prénoms français, la photo debout à côté | `lagune-et-ras-rmel-02`, agence |
| 4. Envoie-la à… | Le dos d'une carte postale, avec le logo en timbre | `dromadaires-01`, Benoît Prieur, CC0 (déjà prévue en `0712P-1` : ne pas publier les deux) |
| 5. Info pratique (story) | Une semaine en sept lignes, les jours utiles en jaune | `houmt-souk-07`, agence |
| 6. Fête officielle | Le français en très grand, l'arabe en petit accent ; deux exemples | `mosquees-40`, Rais67, CC0 ; `borj-el-kebir-03`, El Golli Mohamed, CC BY-SA 4.0 |

À savoir avant usage :
- modèle 1 : ne le publier que si le guide promis existe ;
- modèle 2 : le trait relie les arrêts, il ne suit pas les routes ;
- modèle 5 : jours repris de `../v3/annee/seo.txt`, à revérifier avant publication ;
- modèle 6 : l'image du 20 mars reste sous licence CC BY-SA 4.0, crédit obligatoire en légende.
