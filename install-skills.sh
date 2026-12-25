#!/usr/bin/env bash
# Installe tous les skills du catalogue (SKILLS-CATALOGUE.md) dans un dossier de skills Claude Code.
#
# Usage :
#   ./install-skills.sh                              -> tout installer dans ~/.claude/skills
#   ./install-skills.sh ./.claude/skills             -> tout installer dans le projet courant
#   ./install-skills.sh ~/.claude/skills design video voix
#                                                    -> seulement ces catégories
#   ./install-skills.sh --list                       -> liste les dépôts par catégorie
#   NAMESPACE=1 ./install-skills.sh ~/.claude/skill-library
#                                                    -> mode bibliothèque (pour skill-router) :
#                                                       un sous-dossier par dépôt, rien n'est écrasé
#                                                       et Claude ne charge pas ce dossier seul.
#
# Catégories : fournis socle compte methode design diagrammes projet itsm data formation
#              motion video voix images finance automatisation blender
# Tout installer représente plus de 2 800 skills : Claude lit la description de chaque skill
# installé dans ~/.claude/skills, donc n'y mettre que l'essentiel et ranger le reste dans la
# bibliothèque, où le skill skill-router va chercher les meilleurs à chaque demande.
#
# Le script clone chaque dépôt, cherche les dossiers qui contiennent un SKILL.md,
# et copie chacun d'eux dans le dossier cible. Un skill déjà présent n'est jamais écrasé.
# Lis les skills avant de t'en servir : ce sont des instructions données à Claude.
set -u

LIST_ONLY=0; [ "${1:-}" = "--list" ] && LIST_ONLY=1
TARGET="${1:-$HOME/.claude/skills}"
shift 2>/dev/null || true
WANTED=" $* "   # catégories demandées (vide = toutes)
NAMESPACE="${NAMESPACE:-0}"
# Skills écartés : consacrés uniquement aux réseaux sociaux.
EXCLUDE_SKILLS=" youtube-stats social short-video-distribution content-engine influencer-marketing "
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# Dépôts contenant des skills (les listes « awesome » sont dans le catalogue, pas ici).
# Format : "propriétaire/dépôt" (tout le dépôt) ou "propriétaire/dépôt|chemin1 chemin2"
# (seulement ces sous-dossiers ; les jokers * sont acceptés). Les très grosses collections
# sont filtrées sur ce qui sert à un directeur de projets / design / ITSM / formation.
REPOS=(
  # --- Les 6 dépôts fournis au départ  [catégorie : fournis] ---
  "fournis:khalifaalmaskari-jpg/emil-kowalski"
  "fournis:kylezantos/design-motion-principles"
  "fournis:delphi-ai/animate-skill"
  "fournis:master5d/claude-design-skills"
  "fournis:alissonsleal/emil-animation-roast"
  "fournis:pbakaus/impeccable|.claude/skills"
  # --- Officiels / socle  [catégorie : socle] ---
  "socle:anthropics/skills"
  "socle:anthropics/knowledge-work-plugins|design/skills product-management/skills productivity/skills operations/skills data/skills customer-support/skills marketing/skills partner-built/brand-voice"
  "socle:obra/superpowers"
  "socle:affaan-m/everything-claude-code|skills/accessibility skills/article-writing skills/brand-* skills/change-impact skills/competitive-* skills/dashboard-builder skills/deep-research skills/design-system skills/docs-governance skills/fal-ai-media skills/frontend-design-direction skills/frontend-slides skills/google-workspace-ops skills/jira-integration skills/knowledge-ops skills/manim-video skills/market-research skills/marketing-campaign skills/motion-* skills/plan-canvas skills/project-flow-ops skills/remotion-video-creation skills/research-ops skills/seo skills/tasteforge-video skills/team-builder skills/ui-canvas skills/ui-demo skills/video-editing skills/videodb"
  # --- Méthode de travail (prompts, réflexion, bonnes pratiques)  [catégorie : methode] ---
  "methode:ndpvt-web/prompt-improver"
  "methode:multica-ai/andrej-karpathy-skills|skills"
  "methode:haddock-development/claude-reflect-system"   # skill /reflect manuel ; son hook automatique n'est pas installé
  # --- Plugins déjà actifs sur ton compte claude.ai  [catégorie : compte] ---
  "compte:ziazon/zizi-skills"
  "compte:khadinakbarlabs/chrome-extension-builder-plugin"
  "compte:vaadin/agent-skills"
  "compte:narutorabby/shopify-polaris-claude-plugin"
  "compte:Shopify/liquid-skills"
  "compte:kgelster/awesome-ecom-skills"
  # --- Web design / UI / UX  [catégorie : design] ---
  "design:nextlevelbuilder/ui-ux-pro-max-skill|.claude/skills"
  "design:Leonxlnx/taste-skill"
  "design:vercel-labs/agent-skills"
  "design:bergside/awesome-design-skills|skills"
  "design:Gustavosilveira23/claude-design-skills"
  "design:southleft/skills-for-figma"
  "design:edenspiekermann/Skills"
  "design:chrometaphore/design-system-skill"
  "design:schudarin/chudarin-design-skills"
  "design:designagentlab/skills"
  "design:rampstackco/claude-skills|skills"
  "design:NickCrew/Claude-Cortex|skills/accessibility-audit skills/canvas-design skills/chart-builder skills/collaboration skills/copywriter skills/dashboard-designer skills/design-* skills/document-skills skills/documentation-production skills/frontend-design skills/interaction-design skills/mapping-suite skills/market-researcher skills/mermaid-diagramming skills/requirements-discovery skills/research-methodology skills/tutorial-design skills/ui-* skills/user-journey-mapping skills/ux-* skills/visual-modes skills/web-researcher skills/writing-skills"
  # --- Diagrammes / processus / BPMN  [catégorie : diagrammes] ---
  "diagrammes:cathrynlavery/diagram-design"
  "diagrammes:Agents365-ai/drawio-skill"
  "diagrammes:jjmargolis/Skills"
  "diagrammes:kuangmi-bit/bpmn-skill"
  "diagrammes:Thanveer1086/whiteBoardDiagram-Skills"
  "diagrammes:axtonliu/axton-obsidian-visual-skills"
  "diagrammes:robonuggets/excalidraw-skill"
  # --- Direction de projet / PMO / produit / conseil / conduite du changement  [catégorie : projet] ---
  "projet:borghei/Claude-Skills|project-management workflow"
  "projet:alirezarezvani/claude-skills"
  "projet:deanpeters/Product-Manager-Skills|skills"
  "projet:product-on-purpose/pm-skills|skills"
  "projet:phuryn/pm-skills"
  "projet:mohitagw15856/pm-claude-skills|plugins/pm-delivery plugins/pm-comms plugins/pm-consulting plugins/pm-planning plugins/pm-decisions plugins/pm-rituals plugins/pm-teaching plugins/pm-learning plugins/pm-uxwriting plugins/pm-visuals plugins/pm-warroom plugins/pm-team-setup"
  "projet:w95/awesome-claude-corporate-skills|01-executive-leadership 07-operations 08-it-engineering 09-product-management 10-data-analytics 11-customer-success"
  "projet:tflynn05/change-management-skill"
  "projet:DogInfantry/claude-skill-management-consultant-B1"
  "projet:netresearch/claude-coach-plugin"
  "projet:coreyhaines31/marketingskills|skills"
  # --- ITSM / ESM / ServiceNow / Jira  [catégorie : itsm] ---
  "itsm:bouob/sysadmin-skills"
  "itsm:btw-claude/servicenow-skills"
  "itsm:Vanka07/servicenow-skill"
  "itsm:Happy-Technologies-LLC/happy-platform-skills|skills/itsm skills/knowledge skills/reporting skills/catalog skills/spm skills/csm skills/hrsd skills/grc"
  "itsm:jschuller/mcp-server-servicenow"
  "itsm:Farzizzz/it-sys-eng-skills"
  "itsm:grandcamel/JIRA-Assistant-Skills"
  "itsm:Jeffallan/claude-skills|plugin/skills"
  "itsm:langpingxue/atlassian-skills"
  # --- Analyse de données / BI  [catégorie : data] ---
  "data:Anandhuvimalan/powerbi-analyst-skill"
  "data:dongzhang84/data-analysis-skill"
  "data:fivetaku/claude-office-skills"
  # --- Formation / présentations  [catégorie : formation] ---
  "formation:Mosapmohamd/course-training-skills"
  "formation:shariefabdelmonem/interactive-html-presentation"
  "formation:chuonglife/curriculum-designer-skill"
  "formation:rhuss/cc-slidev"
  # --- Motion design / animation  [catégorie : motion] ---
  "motion:greensock/gsap-skills"
  "motion:LottieFiles/motion-design-skill"
  "motion:heygen-com/hyperframes"
  "motion:remotion-dev/skills"
  "motion:imMamdouhaboammar/motion-graphics-skills|skills"   # licence propriétaire : usage avec accord de l'auteur
  "motion:IskakovDamir/apple-motion|skill"
  "motion:A3-Media/opus-video-skills|skills"
  "motion:haidrrrry/claude-remotion-skill"
  "motion:echris6/motion-video-kit"
  "motion:mattypark/Motion-graphics-skill|skills"
  "motion:SultanAlfaifi/mashhad-video|skills"
  "motion:HKTITAN/skills|skills"
  "motion:megomaged/claude-motion-studio"
  "motion:Sunwood-ai-labs/hyperframes-motion-reel-skill"
  # --- Vidéo / démos produit  [catégorie : video] ---
  "video:mrpaidsocial/mrpaidsocial-video-editor-agent|.claude/skills"   # video-qa envoie des images à api.typesafe.ai si JEV_API_KEY est fourni
  "video:anujkapoor-arch/video-skills"
  "video:Maartenlouis/elevenlabs-remotion-skill"
  "video:deenukhan/story-animator"
  "video:ashafizullah/promo-video-creator"
  "video:digitalsamba/claude-code-video-toolkit"
  "video:Ranguana/walkthrough-video"
  "video:danil-lashin/product-walkthrough-video"
  "video:alinaqi/demo-video-skill"
  "video:aaitor/skill-video-studio"
  "video:lgarbayo/product-walkthrough-video"
  # --- Voix / audio / transcription  [catégorie : voix] ---
  "voix:elevenlabs/skills"
  "voix:techczech/text-to-speech-skill"
  "voix:zxkane/audio-transcriber"
  "voix:SpillwaveSolutions/whisper-transcribe"
  "voix:jftuga/transcript-critic"
  "voix:claude-world/notebooklm-skill"
  # --- Images  [catégorie : images] ---
  "images:AntonioCardenas/generate-nanobanana"
  "images:AgriciDaniel/banana-claude"
  "images:omkamal/claude-skills"
  # --- Finance / trading / marchés  [catégorie : finance] ---
  "finance:tradermonty/claude-trading-skills|skills"
  # --- Automatisation d'applications via Composio (Jira, Slack, Notion, ServiceNow…)  [catégorie : automatisation] ---
  "automatisation:ComposioHQ/awesome-claude-skills"
  # --- 3D / Blender  [catégorie : blender] --- (kiln et cinematic-city : voir plus bas ; serveurs MCP : .mcp.json)
  "blender:EL4CTEO/blender-skills|skills"
  "blender:arjun988/blender-skills|.claude/skills"
  "blender:majidmanzarpour/blender-game-skills|skills"
  "blender:mromidev/claude-blender-skills|skills"
  "blender:kevinbadi/blender-skills"   # image-to-3d et multi-image-to-3d : clé Meshy (payant) ; aucune licence publiée
)
# Dépôts Blender dont le skill a besoin de fichiers situés hors de son dossier : installation dédiée plus bas.
SPECIAL_REPOS=(
  "blender:elithril/blender-kiln"
  "blender:Prithvi-Web/cinematic-city-blender"
)

if [ "$LIST_ONLY" = 1 ]; then printf '%s\n' "${REPOS[@]}" "${SPECIAL_REPOS[@]}" | cut -d'|' -f1 | sed -E 's|^([a-z]+):|\1\thttps://github.com/|'; exit 0; fi

mkdir -p "$TARGET"
installed=0; skipped=0; failed=()

for entry in "${REPOS[@]}"; do
  cat="${entry%%:*}"; entry="${entry#*:}"
  [ "$WANTED" != "  " ] && [[ "$WANTED" != *" $cat "* ]] && continue
  repo="${entry%%|*}"; paths=""; [ "$entry" != "$repo" ] && paths="${entry#*|}"
  dir="$WORK/${repo//\//__}"
  if ! git clone -q --depth 1 "https://github.com/$repo.git" "$dir" 2>/dev/null; then
    failed+=("$repo"); continue
  fi
  roots=("$dir")
  if [ -n "$paths" ]; then
    roots=(); for p in $paths; do for m in "$dir"/$p; do [ -e "$m" ] && roots+=("$m"); done; done
  fi
  [ ${#roots[@]} -eq 0 ] && { failed+=("$repo (chemins introuvables)"); continue; }
  # Dossiers contenant un SKILL.md ; on ignore tests, exemples, traductions et copies pour d'autres outils.
  while IFS= read -r skill_md; do
    src="$(dirname "$skill_md")"
    name="$(basename "$src")"
    [ "$src" = "$dir" ] && name="$(basename "$repo")"   # SKILL.md à la racine du dépôt
    [[ "$EXCLUDE_SKILLS" == *" $name "* ]] && continue
    dest="$TARGET/$name"; [ "$NAMESPACE" = 1 ] && dest="$TARGET/${repo//\//__}/$name"
    if [ -e "$dest" ]; then skipped=$((skipped+1)); continue; fi
    mkdir -p "$(dirname "$dest")"
    cp -r "$src" "$dest" && rm -rf "$dest/.git" && installed=$((installed+1))
  done < <(find "${roots[@]}" -name SKILL.md -not -path '*/.git/*' \
             -not -path '*/test*' -not -path '*/example*' -not -path '*/fixtures/*' \
             -not -path '*/node_modules/*' -not -path '*/i18n/*' -not -path '*/skills-i18n/*' \
             -not -path '*/docs/*' -not -path '*/dist/*' -not -path '*/cursor-plugin/*' \
             -not -path '*/.cursor/*' -not -path '*/.gemini/*' -not -path '*/.codex/*' \
             -not -path '*/.agents/*' -not -path '*/.agent/*' -not -path '*/.github/*' \
             -not -path '*/.opencode/*' -not -path '*/.kiro/*' -not -path '*/.trae*' \
             -not -path '*/.qoder/*' -not -path '*/.pi/*' -not -path '*/.grok/*' \
             -not -path '*/.vibe/*' -not -path '*/.dsh/*' -not -path '*/.omp/*' \
             -not -path '*/.devin/*' -not -path '*/.veto/*' -not -path '*/.hermes/*' \
             -not -path '*/.rovodev/*' -not -path '*/.windsurf/*' -not -path '*/.continue/*' \
           | awk '{ print length, $0 }' | sort -n | cut -d' ' -f2-)
done

# Cas particuliers Blender
if [ "$WANTED" = "  " ] || [[ "$WANTED" == *" blender "* ]]; then
  # arjun988 : les skills citent ../references/*.md, un dossier commun placé à côté d'eux.
  src="$WORK/arjun988__blender-skills/.claude/skills/references"
  base="$TARGET"; [ "$NAMESPACE" = 1 ] && base="$TARGET/arjun988__blender-skills"
  [ -d "$src" ] && [ ! -e "$base/references" ] && cp -r "$src" "$base/references"

  for entry in "${SPECIAL_REPOS[@]}"; do
    repo="${entry#*:}"; dir="$WORK/${repo//\//__}"
    base="$TARGET"; [ "$NAMESPACE" = 1 ] && base="$TARGET/${repo//\//__}"
    case "$repo" in
      elithril/*)    name="kiln" ;;
      Prithvi-Web/*) name="cinematic-blender-shots" ;;
    esac
    if [ -e "$base/$name" ]; then skipped=$((skipped+1)); continue; fi
    if ! git clone -q --depth 1 "https://github.com/$repo.git" "$dir" 2>/dev/null; then failed+=("$repo"); continue; fi
    mkdir -p "$base"
    if [ "$name" = kiln ]; then
      cp -r "$dir/plugin" "$base/$name"
    else   # son install.sh réunit le skill, les chapitres, les exemples et la bibliothèque de scripts
      CLAUDE_SKILLS_DIR="$base" bash "$dir/install.sh" >/dev/null
    fi && installed=$((installed+1)) || failed+=("$repo")
  done
fi

# Dépôts sans SKILL.md (un prompt ou un projet d'exemple) : on crée un petit skill qui renvoie au fichier utile.
# Format : "catégorie|dépôt|nom-du-skill|fichier-principal|description"
PROMPT_REPOS=(
  "motion|ethan1-2/apple-premium-motion-design-guide|apple-premium-motion|PROMPT.md|Premium Apple-style motion video prompt (Opus 5.5): turns a brief and assets into a visual system, key stills, storyboard, motion, sound and delivery standards; gives shot-by-shot production notes if rendering is impossible. Use for premium product films and keynote-style motion."
  "motion|pulkitxm/opus-in-motion|opus-in-motion-reference|README.md|Reference Remotion project: a 15 s motion design showreel, 32 beats at 128 BPM, 1920x1080 60fps, every frame and sound generated from code (kinetic type, Bauhaus grid, metaballs, Three.js tunnel, bento layouts, particles). Use as a worked example of beat-grid choreography and code-generated sound."
)
for entry in "${PROMPT_REPOS[@]}"; do
  IFS='|' read -r cat repo name main desc <<< "$entry"
  [ "$WANTED" != "  " ] && [[ "$WANTED" != *" $cat "* ]] && continue
  dest="$TARGET/$name"; [ "$NAMESPACE" = 1 ] && dest="$TARGET/${repo//\//__}/$name"
  if [ -e "$dest" ]; then skipped=$((skipped+1)); continue; fi
  dir="$WORK/${repo//\//__}"
  if ! git clone -q --depth 1 "https://github.com/$repo.git" "$dir" 2>/dev/null; then failed+=("$repo"); continue; fi
  mkdir -p "$dest" && cp -r "$dir"/. "$dest"/ && rm -rf "$dest/.git"
  printf -- '---\nname: %s\ndescription: %s\n---\n\n# %s\n\nSource : https://github.com/%s\n\nLis `%s` dans ce dossier en entier, puis suis-le pour la demande en cours.\n' \
    "$name" "$desc" "$name" "$repo" "$main" > "$dest/SKILL.md"
  installed=$((installed+1))
done

# Commande /emil-roast (fichier de commande, pas un skill)
if [ "$WANTED" = "  " ] || [[ "$WANTED" == *" fournis "* ]]; then
CMD_DIR="$(dirname "$TARGET")/commands"; mkdir -p "$CMD_DIR"
[ -e "$CMD_DIR/emil-roast.md" ] || curl -fsSL \
  https://raw.githubusercontent.com/alissonsleal/emil-animation-roast/main/command/emil-roast.md \
  -o "$CMD_DIR/emil-roast.md" 2>/dev/null || true
fi

echo "Skills installés : $installed   déjà présents (non écrasés) : $skipped"
echo "Dossier : $TARGET"
[ ${#failed[@]} -gt 0 ] && printf 'Dépôts non téléchargés : %s\n' "${failed[*]}"
echo "Relance Claude Code pour charger les nouveaux skills."
