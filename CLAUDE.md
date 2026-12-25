# Règles de travail

## Choisir le meilleur skill à chaque demande

À chaque demande, avant de commencer, utilise le skill `skill-router` : il cherche parmi tous les
skills disponibles (actifs, plugins et bibliothèque `~/.claude/skill-library`), **compare** les
candidats au besoin réel, choisit le meilleur ou **une combinaison** (le meilleur de chacun, chacun
pour sa facette du besoin), puis tu les **charges réellement** et les appliques complètement.

- Annonce ton choix en une ligne avant le travail, avec le rôle de chacun :
  « Skills : `x` (principal : …) + `y` (…) — pourquoi ».
- Pour une demande triviale : « Skills : aucun nécessaire ».
- Si la bibliothèque ou son index manquent (nouvel environnement), lance
  `bash .claude/skills/skill-router/scripts/setup.sh`.

Le hook `.claude/hooks/skill-router-reminder.sh` rappelle cette règle à chaque message.

## Fichiers de ce dépôt

- `SKILLS-CATALOGUE.md` : catalogue des sources de skills, par domaine.
- `install-skills.sh` : installe les skills par catégorie (`NAMESPACE=1` pour le mode bibliothèque).
- `install-blender.sh` : installe Blender et ses deux extensions MCP (serveurs déclarés dans `.mcp.json`).
- `.claude/skills/` : skills du projet, dont `skill-router`.
