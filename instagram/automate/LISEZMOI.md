# Automate des guides (Cloudflare, gratuit)

Un passage toutes les 2 minutes, jour et nuit, sans IA : commentaire ou message avec le mot d'un guide, contrôle de l'abonnement, puis le PDF. Pas d'abonnement confirmé, pas de guide. Les vraies questions restent à la session « Publication Visit Djerba ».

- `regles.mjs`, `passage.mjs`, `worker.mjs` : le programme. `donnees.json` : mots, textes et PDF, relus toutes les 10 minutes.
- Guide ou PDF changé : commiter et pousser, puis `python3 automate/preparer.py`, commiter et pousser `donnees.json`.
- Règle changée dans `envois.py` : la reporter dans `regles.mjs` ; `test_automate.py` compare les deux.
- Tests : `python3 automate/test_automate.py` et `node --test automate/test_passage.mjs`.
- Mise en place : `python3 automate/installer.py` (contrôle), puis `--apply` (simulation), puis `--actif oui --apply`.
- **Jamais deux envois à la fois** : quand l'automate est actif, `envois.py` et l'envoi des guides de `messages.py veiller` sont arrêtés.
- PDF : contrôle par `python3 automate/controle_pdf.py`. **Jamais de contrôle par Instagram** : il partage le quota des vrais envois (blocage du 27/12/2026).
- Quota : le quota de l'application (en-tête X-App-Usage) est partagé avec les publications. Au-delà de 60 %, ou en cas de blocage, l'automate n'envoie rien et attend 10 à 15 minutes ; les demandes attendent et partent une seule fois, jamais après 24 h (messages) ou 6 jours et 20 h (commentaires).
