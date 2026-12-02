#!/usr/bin/env bash
# Prépare skill-router : télécharge la bibliothèque de skills puis construit l'index.
# Usage : bash setup.sh [--update]      (--update retélécharge même si la bibliothèque existe)
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
LIB="$HOME/.claude/skill-library"

# Le script d'installation est à la racine du dépôt (trois niveaux au-dessus de ce dossier),
# ou copié dans ~/.claude/install-skills.sh.
INSTALL=""
for cand in "$HERE/../../../../install-skills.sh" "$HOME/.claude/install-skills.sh"; do
  [ -f "$cand" ] && INSTALL="$cand" && break
done

if [ ! -d "$LIB" ] || [ "${1:-}" = "--update" ]; then
  if [ -n "$INSTALL" ]; then
    echo "Téléchargement de la bibliothèque dans $LIB (quelques minutes)…"
    NAMESPACE=1 bash "$INSTALL" "$LIB"
  else
    echo "install-skills.sh introuvable : seuls les skills déjà présents seront indexés."
  fi
fi

python3 "$HERE/build_index.py" --project "${CLAUDE_PROJECT_DIR:-$PWD}"
