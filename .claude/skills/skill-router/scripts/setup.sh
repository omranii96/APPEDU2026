#!/usr/bin/env bash
# Prépare skill-router dans un nouvel environnement :
#  1. index immédiat des skills déjà présents (quelques secondes) ;
#  2. téléchargement de la bibliothèque complète (~3 min), puis index complet.
# Usage : bash setup.sh [--update]      (--update retélécharge même si la bibliothèque existe)
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJECT="${CLAUDE_PROJECT_DIR:-$(cd "$HERE/../../../.." && pwd)}"   # racine du dépôt
LIB="$HOME/.claude/skill-library"

python3 "$HERE/build_index.py" --project "$PROJECT"          # 1. index rapide

INSTALL=""
for cand in "$PROJECT/install-skills.sh" "$HOME/.claude/install-skills.sh"; do
  [ -f "$cand" ] && INSTALL="$cand" && break
done
if [ ! -f "$LIB/.complete" ] || [ "${1:-}" = "--update" ]; then
  if [ -n "$INSTALL" ]; then
    echo "Téléchargement de la bibliothèque dans $LIB (quelques minutes)…"
    NAMESPACE=1 bash "$INSTALL" "$LIB" && date -u +%FT%TZ > "$LIB/.complete"
    python3 "$HERE/build_index.py" --project "$PROJECT"      # 2. index complet
  else
    echo "install-skills.sh introuvable : seuls les skills déjà présents sont indexés."
  fi
fi
