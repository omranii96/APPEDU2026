# Visit Djerba V3

Rien n'est publié ni programmé. La production en série attend la validation du lot pilote.

- `CONTRAT.md` : les règles. `DECISIONS.md` : ce qui a été gardé ou changé, et la règle du texte.
- `pilote/` : les 30 contenus. `python3 construire.py --compte DOSSIER` fabrique `pilote.json`, `python3 page.py --dest DOSSIER` la page de validation.
- `annee/` : l'édition 2027. `2027.txt` (images et accroches) et `seo.txt` (descriptions, questions, mots-clés, hashtags) se lisent et se corrigent à la main ; `produire.py` fabrique ; `page.py` crée la page privée de relecture ; `controler.py` vérifie et écrit `calendrier-2027.csv`.
- `gabarits/charte.py` : la charte en place depuis le 26 décembre 2026 (deux polices, petit logo en couleurs, bandes nuit ou ivoire). `annee/titres.txt` : la coupe des titres en deux voix. `gabarits/cadres.py` : les anciens cadres, gardés pour les contrôles. `montage/montage.py` : Reels, à partir de vrais plans filmés.
- `moteur/` : contrôles et tests (`python3 test_moteur.py`).
- `mediatheque/` : photos libres de droits et leur registre.
- `calendrier/` : idées 2027 et 2028.

Les photos et vidéos du compte ne sont pas dans ce dépôt, qui est public.
