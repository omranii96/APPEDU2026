# Charte Visit Djerba, sources

Le logo est le logo actuel du compte, inchangé (`logo.jpg`). Ne pas le remplacer.

- `logo.py` : vectorise `logo.jpg` vers `logo.json` (contours et dégradés) ; `lsvg.py` : produit les SVG ; `logo/` : fichiers prêts.
- `ile.py` : couleurs et contour de l'île ; `isle_ref.py` : place un lieu (longitude, latitude) sur ce contour.
- `tpl.py` : modèles Instagram (HTML 1080 px) ; `motion.py` : animation du logo ; `page.py` : page de la charte.

Dépendances : numpy, scipy, pillow, potracer. Les photos ne sont pas dans ce dépôt public :
`tpl.py` attend `ph/{porte,plage,fresque,lagon}.jpg` et `page.py` attend `site/img/`.
