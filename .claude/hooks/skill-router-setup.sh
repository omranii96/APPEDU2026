#!/usr/bin/env bash
# Hook SessionStart : si la bibliothèque de skills manque (nouvel environnement), la prépare EN ARRIÈRE-PLAN
# pour ne pas retarder la session. Journal : ~/.claude/skill-library-setup.log
[ -f "$HOME/.claude/skill-library/.complete" ] && exit 0
pgrep -f "skill-router/scripts/setup.sh" >/dev/null && exit 0
nohup bash "$CLAUDE_PROJECT_DIR/.claude/skills/skill-router/scripts/setup.sh" \
  > "$HOME/.claude/skill-library-setup.log" 2>&1 &
echo '{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"La bibliothèque de skills se prépare en arrière-plan (~3 min, journal ~/.claude/skill-library-setup.log). En attendant, skill-router cherche parmi les skills actifs."}}'
