# Visit Djerba V3

Rien n'est publié ni programmé. La production en série attend la validation du lot pilote.

- `CONTRAT.md` : les règles. `DECISIONS.md` : ce qui a été gardé ou changé, et la règle du texte.
- `pilote/` : les 30 contenus. `python3 construire.py --compte DOSSIER` fabrique `pilote.json`, `python3 page.py --dest DOSSIER` la page de validation.
- `annee/` : l'édition 2027. `2027.txt` se lit et se corrige à la main ; `produire.py` fabrique ; `page.py` crée la page privée de relecture ; `controler.py` vérifie et écrit `calendrier-2027.csv`.
- `gabarits/cadres.py` : les cadres de la charte, pour photos, carrousels et stories. `montage/montage.py` : Reels, à partir de vrais plans filmés.
- `moteur/` : contrôles et tests (`python3 test_moteur.py`).
- `mediatheque/` : photos libres de droits et leur registre.
- `calendrier/` : idées 2027 et 2028.

Les photos et vidéos du compte ne sont pas dans ce dépôt, qui est public.
