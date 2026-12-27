# Automate des guides (Cloudflare, gratuit)

Un passage toutes les 20 à 120 secondes selon le quota, jour et nuit, sans IA : commentaire ou message avec le mot d'un guide, contrôle de l'abonnement, puis le PDF. Personne non abonnée : une invitation, jamais le guide. Instagram refuse de dire l'abonnement (code 230) : jamais le guide (propriétaire, 27/12/2026, 21 h 21 : « Abonnés sûrs seulement »). Sous un commentaire, une proposition avec le bouton du mot ; en message, comme une panne. Panne : vérification silencieuse (propriétaire, 21 h 18), rien n'est écrit, on relit de moins en moins souvent (20 secondes puis 1 heure au plus) ; après 10 minutes, une ligne « ALERTE ». `compte` : demandes, guides, invitations, refus 230, pannes. « Commente FAMILLE, un emoji ou ce que tu veux » dans la légende (le mot du guide doit y être) : tout commentaire vaut le mot, sous cette publication seulement, une fois par personne s'il ne contient pas le mot ; un emoji fâché (😡 👎) et la question « robot ? » sont laissés à une personne, une question avec « ? » reçoit le guide et une ligne « À LIRE ». `essai.mjs` : essai en lecture seule d'une nouvelle clé (secret `JETON_ESSAI`). Les vraies questions restent à la session « Publication Visit Djerba ».

- `regles.mjs`, `passage.mjs`, `worker.mjs` : le programme. `donnees.json` : mots, textes et PDF, relus toutes les 10 minutes.
- Guide ou PDF changé : commiter et pousser, puis `python3 automate/preparer.py`, commiter et pousser `donnees.json`.
- Règle changée dans `envois.py` : la reporter dans `regles.mjs` ; `test_automate.py` compare les deux.
- Tests : `python3 automate/test_automate.py` et `node --test automate/test_passage.mjs`.
- Mise en place : `python3 automate/installer.py` (contrôle), puis `--apply` (simulation), puis `--actif oui --apply`.
- **Jamais deux envois à la fois** : quand l'automate est actif, `envois.py` et l'envoi des guides de `messages.py veiller` sont arrêtés.
- PDF : contrôle par `python3 automate/controle_pdf.py`. **Jamais de contrôle par Instagram** : il partage le quota des vrais envois (blocage du 27/12/2026).
- Quota : le quota de l'application (en-tête X-App-Usage) est partagé avec les publications. Au-delà de 60 %, ou en cas de blocage, l'automate n'envoie rien et attend 10 à 15 minutes ; les demandes attendent et partent une seule fois, jamais après 24 h (messages) ou 6 jours et 20 h (commentaires).

## Publication associée à un guide (D1)
`publier.py` écrit l'identifiant de chaque publication de guide et son guide dans la base D1 `visitdjerba-guides` (à la main : `python3 automate/associer.py ID MOT`). L'automate lit cette table à chaque passage : tout commentaire vaut le guide, sans mot dans la légende. D1 l'emporte sur la légende, qui ne sert plus qu'aux publications non associées. D1 illisible : la dernière liste connue sert. Une réclamation (« arnaque », « jamais reçu », « ne marche pas », 😡) n'a aucune réponse automatique : ligne « À LIRE ». Sans le droit D1 sur la clé Cloudflare, l'installation s'arrête avant tout changement. `envois.py`, à la main, ne lit que les légendes.

Mesure après clic : `clics`, `clics_lus`, `clics_230` sur la page d'état (l'abonnement est-il lisible après le clic sur la réponse rapide ?).
