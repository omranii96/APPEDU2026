# Contrat commun de la V3

Référence : `pack/01_PROMPT_MAITRE_VISIT_DJERBA.md`, puis 05 (pilote), 06 (sources, droits), 07 (direction artistique, voix), 08 (tests).

- **0 €.** Aucun service payant, essai, carte bancaire, crédit IA. Aucune image ou vidéo générée par IA.
- **Rien d'inventé** : fait, prix, horaire, lieu, citation, statistique, témoignage. Une donnée sans source datée est « à vérifier ».
- **Droits inconnus = bloqué.** Les photos et vidéos déjà publiées sur le compte restent `RIGHTS_UNKNOWN` tant que le propriétaire n'a pas confirmé qu'il en est l'auteur.
- **Jamais un autre lieu présenté comme Djerba.**
- **Voix** : on tutoie, comme un ami qui habite l'île. Mots de tous les jours, une idée par phrase. Pas de poésie, pas de proverbe, pas de question forcée, pas d'emoji automatique, pas de tiret long. Si on peut remplacer « Djerba » par une autre île sans rien changer, on recommence.
- **Publication** : autorisée par le propriétaire le 26 décembre 2026 pour l'édition 2027 et le carrousel de midi, uniquement par `../publier.py`. Aucun message ni commentaire envoyé à qui que ce soit.
- Le dépôt est **public** : ni jeton, ni e-mail personnel, ni photo ou vidéo sans licence libre vérifiée.
- États : IDEA, BRIEFED, SEARCHED, RIGHTS_CLEARED, RENDERED_DRAFT, QA_PASSED, VALIDATION_PENDING, APPROVED, EXPORTED. Blocages : MISSING_ASSET, RIGHTS_UNKNOWN, GEO_UNKNOWN, FACT_EXPIRED, COST_RISK, DUPLICATE, BRAND_MISSING, QA_FAILED.

- **Peu de texte.** Photo ou Story : 0 à 5 mots. Carrousel : 15 mots au plus par image, souvent aucun. Reel : 7 mots par écran. Accroche de la légende : 150 signes ; la suite de la légende porte les mots recherchés (`annee/seo.txt`). La photo raconte 90 % de l'histoire.

- **Identité.** Photo ou vidéo pleine par défaut, avec le petit logo en couleurs et le titre en deux voix (`gabarits/charte.py`, `nu`). Une bande nuit ou ivoire (`aplat`) de temps en temps : une publication sur cinq au plus, jamais deux de suite.

## Dossiers
`annee/` l'édition 2027 produite · `pack/` pack reçu, non modifié · `moteur/` base, contrôles, tests, écran de validation · `calendrier/` idées 2027-2028 · `donnees/` faits sourcés et registre des médias · `gabarits/` dix familles · `montage/` vidéos · `pilote/` les 30 contenus.
