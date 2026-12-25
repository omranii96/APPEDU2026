# Moteur Visit Djerba V3

Il vérifie chaque contenu avant que tu le valides. Il ne publie rien et n'appelle ni Instagram ni Facebook.

## Lancer

```
python3 ecran.py            # écran de validation, http://127.0.0.1:8330
python3 etats.py            # état et blocages de chaque contenu
python3 etats.py revue R01  # modèle de note à ajouter dans pilote/revues.json
python3 etats.py exporter R01
python3 stats.py FICHIER.json
python3 doublons.py calibrer [DOSSIER_IMAGES]
python3 demo.py DOSSIER && python3 ecran.py --dossier DOSSIER   # jeu d'essai fictif
python3 test_moteur.py
```

## Fichiers lus

- `pilote/pilote.json`, `pilote/revues.json`, `donnees/medias*.json`, `donnees/faits*.json`
- `moteur/fournisseurs.json` : tout est fermé au départ
- `moteur/marque.json` : `[{"nom": "...", "sha256": "..."}]`, les logos originaux approuvés
- `moteur/decisions.json` : tes choix. Une validation tombe dès que le contenu change.

`moteur.sqlite` se reconstruit tout seul, git l'ignore. Un champ absent reste « inconnu ».

## Champs qui débloquent

- **Média** : `auteur`, `licence` (CC0, CC BY, CC BY-SA, propriétaire, autorisation écrite…), `licence_url` (CC), `source_page`, `preuve`, `commercial` et `adaptation` (hors CC), `droits_personnes`, `droits_oeuvres`, `droits_audio` (vidéo) : `ok`, `accord` ou `sans objet`. `partage_compatible` pour CC BY-SA. `lieu` et `gps` ou `preuve_geo`. `largeur`, `hauteur`, `filigrane` (true ou false).
- **Contenu** : `credits`, `logo` (`"sans"` ou `{fichier, boite: [largeur, hauteur]}`), `voix` (true ou false), `sous_titres`, `zones` (`[{texte, boite: [x, y, l, h], corps, couleur, fond}]`), `auteur` (par défaut « atelier V3 »), `date`, `heure`, `lieu`, `cta`.
- **Exception de doublon** : `exceptions: [{type, motif, nouveaute, par}]`, type `archive`, `accroche`, `concept` ou `serie`.

## Limites

- Les seuils de doublons ont été mesurés sur des paires fabriquées. Ils restent provisoires.
- Deux phrases de même sens sans mot commun ne sont pas reconnues.
- Une photo animée avec du grain, des particules ou de la 3D ajoutés peut passer. Un plan filmé très fixe peut être signalé.
- Un filigrane, une personne, une fresque, une musique, un sujet mal coupé : la machine ne les voit pas. Une personne doit remplir le champ.
- Le moteur vérifie qu'un nom est donné pour valider, pas que c'est vraiment cette personne.
