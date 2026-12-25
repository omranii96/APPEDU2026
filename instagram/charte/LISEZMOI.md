# Charte Visit Djerba, sources

- `logo/` : logos SVG (textes vectorisés).
- `sym.py` : symbole et couleurs ; `kit.py` : génère les logos ; `tpl.py` : modèles Instagram (HTML 1080 px) ;
  `motion.py` : animation ; `page.py` : page de la charte.
- `isle_ref.py` : place un lieu (longitude, latitude) sur la silhouette de l'île.

`python3 kit.py` écrit dans `kit/logo/` (dépendances : numpy, fonttools, brotli).
Les photos ne sont pas dans ce dépôt public : `tpl.py` attend `ph/{porte,plage,fresque,lagon}.jpg` et `page.py` attend `site/img/`.
