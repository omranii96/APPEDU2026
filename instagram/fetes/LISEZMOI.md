# Fêtes et journées de Tunisie et de France

`python3 fetes.py MEDIAS SORTIE dates-2027.csv [id ...]` crée les stories, les publications, les légendes et le planning. Rien n'est publié.

- `dates-2027.csv` : les dates et leurs sources. Pour 2028 : copier le fichier, changer les dates, relancer.
- `textes.txt` : photo, titre, phrase et légende de chaque fête. Les textes ne changent pas d'une année à l'autre.
- `MEDIAS` : clone du dépôt privé (`packs/photos` et son catalogue). Les images finies y sont rangées dans `fetes/`.

Six modèles : photo, carte, année (le zéro est posé sur le vrai soleil de la photo), compte à rebours, choix A/B/C, sobre.

Fêtes lunaires (Ramadan, les deux Aïds, Hégire, Mouled) : la date du fichier est une prévision. Attendre l'annonce officielle avant de publier ; ni l'image ni la légende ne portent de date, et le nom du fichier commence par `lune-`.

Sobres, en story seulement, sans jeu ni question : 9 avril, 8 mai, 1er novembre, 11 novembre.

Le 14 janvier n'est plus férié en Tunisie : le décret 2021-223 l'a remplacé par le 17 décembre.

## Versions festives et animées (propositions)

`festif/preparer.py` découpe les décors, `festif/festif.py` rend les six visuels du Nouvel An en image, et les stories en vidéo de 7 s sans son avec `--anime`. Il faut `scipy` et `ffmpeg`.

## Fêtes en attente d'accord

`en-attente.csv` : fêtes de 2027 à partir de la Saint-Valentin. Le propriétaire n'a validé que le Nouvel An. `publier.py` ne lit pas ce fichier : après son accord, remettre les lignes dans `publication.csv`. Première date : 14 février 2027.
