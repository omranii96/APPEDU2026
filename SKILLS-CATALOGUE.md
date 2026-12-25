# Catalogue de skills Claude — direction de projets, design, ITSM/ESM, UX, motion, vidéo, voix, formation

Mis à jour le 25/12/2026. **Chaque lien GitHub a été vérifié** (le dépôt existe). Les descriptions viennent
des dépôts eux-mêmes ou de leur page de présentation ; je n'ai pas testé chaque skill en situation réelle.

**Pour tout installer ailleurs :** utilise le script [`install-skills.sh`](install-skills.sh) (voir la fin du document).

**Choix automatique du meilleur skill :** le skill [`skill-router`](.claude/skills/skill-router/SKILL.md) cherche,
à chaque demande, les meilleurs skills parmi ~3 080 (actifs, plugins et bibliothèque `~/.claude/skill-library`),
les annonce, les charge et les applique. Un hook (`.claude/hooks/skill-router-reminder.sh`) et `CLAUDE.md`
imposent son usage à chaque message dans ce projet.

Légende des notes : 🔑 = demande une clé d'API ou un compte payant · 🖥️ = demande un logiciel installé
(ffmpeg, draw.io, Python…) · ⚠️ = point d'attention.

---

## 1. Ce que tu as déjà

### 1.1 Les 6 dépôts que tu m'as donnés (installés dans ce dépôt, dossier `.claude/`)

| Dépôt | Ce qu'il apporte |
|---|---|
| https://github.com/khalifaalmaskari-jpg/emil-kowalski | `emil-design-eng` : la philosophie d'Emil Kowalski sur la finition d'interface et les animations |
| https://github.com/kylezantos/design-motion-principles | `design-motion-principles` : créer ou auditer des animations (rapport HTML avec démos) |
| https://github.com/delphi-ai/animate-skill | `animate` : recettes d'animation Next.js/React (survol, modale, listes en cascade…) |
| https://github.com/master5d/claude-design-skills | `baseline-ui`, `fixing-accessibility`, `fixing-metadata`, `fixing-motion-performance`, `interface-design` |
| https://github.com/alissonsleal/emil-animation-roast | commande `/emil-roast` : critique franche de tes animations |
| https://github.com/pbakaus/impeccable | `impeccable` : boîte à outils de design (critique, audit, polish, animate, typeset…) + 5 agents |

### 1.2 Sur ton compte claude.ai (131 skills professionnels)

**Skills Anthropic intégrés** (rien à télécharger, ils sont fournis par Claude) : `docs`, `docx`, `pptx`, `xlsx`, `pdf`,
`google-workspace`, `deep-research`, `skill-creator`, `computer-use`, `chrome-browser`, `built-in-browser`,
`import-memory`, `morning`. Les versions ouvertes de `docx`/`pptx`/`xlsx`/`pdf` et d'autres sont dans
https://github.com/anthropics/skills.

**Plugins de l'annuaire Anthropic activés sur ton compte :**

| Plugin | Source | Ce qu'il apporte |
|---|---|---|
| zizi-skills | https://github.com/ziazon/zizi-skills | 36 skills : planning, design-guide, information-architecture, plain-language, project-manager, data-analytics, i18n… |
| vectorlab-ux-skills | https://vectorlab.com.au (pas de dépôt public trouvé) | 20 règles UX : espacements, typographie, couleurs, formulaires, clavier, animations, états vides… |
| audit-suite | https://orbit.build/plugin (pas de dépôt public trouvé) | 15 audits par métier (a11y, UX, design, perf…) + emil-design-engineering, web-animation-design |
| superdesign | https://superdesign.dev | Maquettes d'interface, présentations et visuels sur le canevas Superdesign |
| chrome-extension-builder | https://github.com/khadinakbarlabs/chrome-extension-builder-plugin | Construire, auditer et publier des extensions Chrome |
| vaadin-skills | https://github.com/vaadin/agent-skills | Interfaces Java Vaadin |
| shopify-polaris | https://github.com/narutorabby/shopify-polaris-claude-plugin | Composants Shopify Polaris |
| liquid-skills | https://github.com/Shopify/liquid-skills | Thèmes Shopify Liquid |
| ecom | https://github.com/kgelster/awesome-ecom-skills | Landing pages e-commerce, SEO, catalogue Shopify |

**Connecteurs (pas des skills, mais utiles) :** Higgsfield (génération d'images, vidéos, voix, avatars, montage),
Claude Docs, Asana.

### 1.3 Déclaré dans ce dépôt (`.claude/settings.json`)

| Dépôt | Ce qu'il apporte |
|---|---|
| https://github.com/affaan-m/everything-claude-code | Énorme collection (~330 skills + agents + hooks), surtout orientée développement ; contient aussi design-system, frontend-slides, motion, video-editing, remotion, jira, deep-research… |

---

## 2. Socle officiel et méthode de travail

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/anthropics/skills | Skills officiels Anthropic : frontend-design, canvas-design, theme-factory, brand-guidelines, internal-comms, docx/pptx/xlsx/pdf, skill-creator, webapp-testing | ⚠️ docx/pptx/xlsx/pdf sous licence propriétaire Anthropic |
| https://github.com/anthropics/knowledge-work-plugins | Plugins métiers officiels : design (user-research…), product-management (roadmap, stakeholders), productivity, operations, data, customer-support, marketing, sales, finance, RH, juridique | |
| https://github.com/anthropics/claude-plugins-official | Le catalogue officiel de plugins Claude Code | À ajouter avec `/plugin marketplace add` |
| https://github.com/obra/superpowers | Méthode de travail : brainstorming, rédaction de plans, exécution par sous-agents, TDD, débogage | |
| https://github.com/vercel-labs/agent-skills | Skills Vercel : bonnes pratiques React/Next.js, règles d'interface web | |

## 3. Web design, UI et design system

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Base de données de styles, palettes, associations de polices et graphiques, pour plusieurs frameworks | 🖥️ Python |
| https://github.com/Leonxlnx/taste-skill | Anti « design générique d'IA » : interfaces haut de gamme, variantes minimaliste, brutaliste… | |
| https://github.com/bergside/awesome-design-skills | 67 styles prêts à l'emploi (DESIGN.md) : vintage, brutaliste, skeuomorphique, shadcn… | |
| https://github.com/Gustavosilveira23/claude-design-skills | 6 rôles : chercheur UX, stratège UX, artisan visuel, design system, motion, mise en page Figma | |
| https://github.com/southleft/skills-for-figma | Figma : export/import de tokens, contrôle WCAG, documentation de composants, Slides, FigJam | 🔑 Figma MCP |
| https://github.com/edenspiekermann/Skills | Audit et application d'un design system dans Figma | 🔑 Figma MCP |
| https://github.com/chrometaphore/design-system-skill | Faire respecter n'importe quel design system (MUI, Chakra, shadcn, Radix…) | |
| https://github.com/schudarin/chudarin-design-skills | Agent de design qui travaille dans ton fichier Figma avec tes composants | 🔑 Figma |
| https://github.com/designagentlab/skills | Claude → Figma Desktop, design system depuis du code ou Storybook | 🔑 Figma |
| https://github.com/rampstackco/claude-skills | ~110 skills : recherche UX, tests utilisateurs, SEO, rédaction de tickets, communication aux parties prenantes, onboarding d'équipe… | |
| https://github.com/NickCrew/Claude-Cortex | ~160 skills ; côté design : ux-researcher, user-journey-mapping, design-critiquer, dashboard-designer, tutorial-design, mermaid… | |
| https://github.com/zhuyansen/awesome-claude-design-skills | Liste (pas des skills) : skills de design classés et notés côté sécurité | Pour aller plus loin |

## 4. UX, recherche utilisateur et parcours

| Dépôt | Ce qu'il apporte |
|---|---|
| https://github.com/anthropics/knowledge-work-plugins (`design/skills/user-research`) | Guides d'entretien, tests d'utilisabilité, synthèse en thèmes et recommandations |
| https://github.com/alirezarezvani/claude-skills (`product-team/skills/ux-researcher-designer`) | Personas, cartes de parcours, protocoles de tests, synthèse |
| https://github.com/rampstackco/claude-skills (`skills/ux-research`, `usability-testing`) | Conception d'entretiens, recrutement, synthèse qualitative |
| https://github.com/deanpeters/Product-Manager-Skills (`customer-journey-mapping-workshop`) | Atelier de cartographie du parcours client |

## 5. Diagrammes, processus et BPMN (cartographie ITSM, architecture, ateliers)

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/Agents365-ai/drawio-skill | Diagrammes draw.io modifiables à partir de texte, code, SQL, OpenAPI… BPMN (couloirs), export Mermaid/HTML/PPTX | 🖥️ draw.io ≥ 30 pour Mermaid |
| https://github.com/jjmargolis/Skills | BPMN 2.0.2 complet, version allégée, croquis BPMN en Mermaid | |
| https://github.com/kuangmi-bit/bpmn-skill | Diagrammes de processus BPMN 2.0 au format draw.io | |
| https://github.com/cathrynlavery/diagram-design | 52 types de diagrammes « éditoriaux » en HTML + SVG | |
| https://github.com/Thanveer1086/whiteBoardDiagram-Skills | Schémas style tableau blanc dessiné à la main (Mermaid, SVG, Excalidraw, HTML) | |
| https://github.com/axtonliu/axton-obsidian-visual-skills | Canvas, Excalidraw et Mermaid pour Obsidian | |
| https://github.com/robonuggets/excalidraw-skill | Excalidraw en direct via MCP, 10 techniques visuelles | 🖥️ serveur MCP |

## 6. Direction de projets, PMO, produit, conseil, conduite du changement

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/borghei/Claude-Skills | Section `project-management` : senior-pm (santé de portefeuille, RAG, risques, capacité, cartographie des parties prenantes, RACI, rapports de direction), agile-coach, discovery, stratégie | Très grosse collection (~400) |
| https://github.com/alirezarezvani/claude-skills | ~400 skills : gestion de projet, équipe produit, conduite du changement (ADKAR), modèles Jira/Confluence, opérations, conseil de direction, marketing, ingénierie, qualité/conformité | Installé en entier |
| https://github.com/deanpeters/Product-Manager-Skills | ~100 skills produit : PRD, user stories, story mapping, animation d'ateliers, cartographie des parties prenantes, SWOT, planification de sprint | |
| https://github.com/product-on-purpose/pm-skills | 68 skills produit (Triple Diamond, Design Sprint, Foundation Sprint) + 6 sous-agents + exemples | |
| https://github.com/phuryn/pm-skills | ~70 skills : exécution, discovery, stratégie produit, études de marché, go-to-market, data | |
| https://github.com/mohitagw15856/pm-claude-skills | ⚠️ ~3 200 skills (beaucoup hors sujet) ; utiles : pm-delivery, pm-comms, pm-consulting, pm-planning, pm-decisions, pm-rituals, pm-teaching, pm-warroom… | Le script ne prend que ces dossiers |
| https://github.com/w95/awesome-claude-corporate-skills | 166 skills par fonction d'entreprise : direction, opérations, IT, produit, data, relation client, achats | |
| https://github.com/tflynn05/change-management-skill | Plan de conduite du changement : carte des résistances, maturité ADKAR, plan de communication et de formation, indicateurs d'adoption | |
| https://github.com/DogInfantry/claude-skill-management-consultant-B1 | Consultant en management : animation d'ateliers, dynamique de groupe, ADKAR, Kotter | |
| https://github.com/netresearch/claude-coach-plugin | Skill de coaching | ⚠️ licence Creative Commons |
| https://github.com/coreyhaines31/marketingskills | ~50 skills marketing : rédaction, SEO, optimisation de landing pages, emailing, lancement | |

## 7. ITSM / ESM (ITIL, ServiceNow, Jira Service Management)

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/bouob/sysadmin-skills | ITIL : incidents, changements avec revue CAB, problèmes (cause racine, base des erreurs connues), communication d'état | Sans outil, pur processus |
| https://github.com/Happy-Technologies-LLC/happy-platform-skills | ~185 skills ServiceNow : ITSM, base de connaissances, catalogue, reporting, SPM, CSM, HRSD (ESM), GRC | 🔑 instance ServiceNow |
| https://github.com/btw-claude/servicenow-skills | Interroger incidents, changements, problèmes, catalogue, CMDB | 🔑 ServiceNow |
| https://github.com/Vanka07/servicenow-skill | Développement ServiceNow : scripts, architecture, ITSM, ITOM, HRSD, CSM, SecOps (28 modules) | |
| https://github.com/jschuller/mcp-server-servicenow | Serveur MCP ServiceNow (tables, CMDB, schéma) + 4 skills guidés | 🔑 ServiceNow |
| https://github.com/Farzizzz/it-sys-eng-skills | 24 skills IT dont `jsm-service-desk` (types de demandes, files, SLA, automatisations) | |
| https://github.com/grandcamel/JIRA-Assistant-Skills | Jira et Jira Service Management : base de connaissances, SLA, files d'attente | 🔑 Jira |
| https://github.com/Jeffallan/claude-skills | 71 skills, surtout développement (langages, frameworks, architecture, tests) ; dont `atlassian-mcp` : requêtes JQL/CQL, tickets, sprints via le MCP Atlassian | 🔑 Atlassian pour atlassian-mcp |
| https://github.com/langpingxue/atlassian-skills | Jira, Confluence, Bitbucket : tableaux, sprints | 🔑 Atlassian |

## 8. Analyse de données et tableaux de bord

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/Anandhuvimalan/powerbi-analyst-skill | CSV/Excel → livrables Power BI : Power Query (M), relations, mesures DAX, plan de visualisation | |
| https://github.com/dongzhang84/data-analysis-skill | Analyse de données de bout en bout, rapport HTML avec graphiques interactifs | |
| https://github.com/fivetaku/claude-office-skills | Les skills « Claude dans Excel / PowerPoint » en version Claude Code : modèles financiers, mise à jour de présentations | |
| https://github.com/NickCrew/Claude-Cortex (`dashboard-designer`, `chart-builder`) | Choix des KPI, structure et hiérarchie visuelle d'un tableau de bord | |

## 9. Formations, présentations et démos

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/Mosapmohamd/course-training-skills | Concevoir une formation complète : besoins → ingénierie pédagogique → supports → guide formateur | |
| https://github.com/chuonglife/curriculum-designer-skill | Programmes par compétences : modules, objectifs mesurables, volumes horaires, évaluation (export Word) | |
| https://github.com/shariefabdelmonem/interactive-html-presentation | Présentations HTML animées et interactives pour ateliers et classes | |
| https://github.com/rhuss/cc-slidev | Présentations techniques avec Slidev (diagrammes Mermaid intégrés) | 🖥️ Node |
| https://github.com/minicoursegenerator/skills-for-course-creators | Liste (pas des skills) : skills pour formateurs, ingénieurs pédagogiques et équipes L&D | Pour aller plus loin |

## 10. Motion design et animation

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/greensock/gsap-skills | Skills officiels GSAP : timelines, ScrollTrigger, React | |
| https://github.com/LottieFiles/motion-design-skill | Principes de motion design appliqués aux animations Lottie | |
| https://github.com/heygen-com/hyperframes | HyperFrames (HeyGen) : vidéo générée à partir de HTML/CSS/GSAP, ~20 skills | 🖥️ ffmpeg |
| https://github.com/remotion-dev/skills | Skills officiels Remotion (vidéo en React) | ⚠️ Remotion : licence payante au-delà d'une petite équipe |
| https://github.com/A3-Media/opus-video-skills | 4 skills : `video-director` (brief → style → musique d'abord → storyboard sur la grille → production → revue → son), `video-review`, `video-sound`, `video-style-lab` (apprend un style depuis une référence) | 🖥️ Node 22, ffmpeg, Bun, Chrome · 🔑 ElevenLabs optionnel |
| https://github.com/haidrrrry/claude-remotion-skill | `remotion-motion-graphics` : créer et éditer des vidéos de motion design avec Remotion | 🖥️ Remotion |
| https://github.com/echris6/motion-video-kit | `business-motion-film` : planifier, construire et contrôler une pub courte premium pour une vraie entreprise | 🔑 génération d'images/vidéo selon le cas |
| https://github.com/mattypark/Motion-graphics-skill | `motion-video-director` : motion 2D/3D dessiné en code et montages (reels, accroches, explicatifs SaaS, têtes parlantes) | ⚠️ pas de licence déclarée |
| https://github.com/SultanAlfaifi/mashhad-video | `mashhad-video` : concevoir, rendre et affiner des vidéos de motion, explicatifs, films produit, habillages | |
| https://github.com/HKTITAN/skills | 21 skills dont `khe-ui` (finition d'interface chiffrée), `khe-sound` (son et haptique d'UI), `khe-launch-film` (film de lancement mesuré sur 47 films), `khe-demo`, `khe-diagram`, `khe-svg`, `khe-sticker`, `khe-auto` (aiguilleur) + des « brains » (réponses tirées de corpus publics d'auteurs) | |
| https://github.com/ethan1-2/apple-premium-motion-design-guide | Prompt « Apple Premium Motion Design Guide » (système visuel, images clés, storyboard, mouvement, son, livraison), installé comme skill `apple-premium-motion` | ⚠️ pas de licence : usage personnel |
| https://github.com/pulkitxm/opus-in-motion | Projet Remotion d'exemple : showreel de 15 s sur 32 temps à 128 BPM, image et son entièrement en code ; installé comme `opus-in-motion-reference` | Exemple, pas un skill |
| https://github.com/IskakovDamir/apple-motion | `apple-motion` : vidéos Remotion au rythme des récaps Apple (typographie animée, ressorts, transitions, synchro voix/musique), avec des réglages mesurés sur de vraies vidéos | 🖥️ Remotion (⚠️ licence payante au-delà d'une petite équipe) |
| https://github.com/megomaged/claude-motion-studio | Studio de motion design : typographie animée, sous-titres arabes/RTL, synchro voix, scripts After Effects, export vertical (formats courts) | |
| https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill | Showreel synchronisé sur la musique (HyperFrames, GSAP, SVG) | |
| https://github.com/imMamdouhaboammar/motion-graphics-skills | ~65 skills : direction de création (`motion-director`, `motion-studio`), charte de marque (`brand-intake`), films de lancement, explicatifs style Vox, titres 3D, Lottie, export Reels, revue vidéo… | ⚠️ licence propriétaire : utilisé avec l'accord de l'auteur ; à ne pas republier dans un dépôt public |
| https://github.com/frankxai/awesome-motion-design-agent-skills | Liste (pas des skills) : GSAP, Motion, Remotion, Lottie, Rive | Pour aller plus loin |

## 11. Vidéo et démos produit

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/Ranguana/walkthrough-video | Vidéo de démonstration commentée d'un site ou d'une appli : enregistrement Playwright, voix off par étape, sous-titres, miniature | 🖥️ Playwright, ffmpeg |
| https://github.com/danil-lashin/product-walkthrough-video | Démo commentée en 4K60 : voix de synthèse, incrustations, curseur, musique | 🖥️ ffmpeg |
| https://github.com/alinaqi/demo-video-skill | Démos sous-titrées qui servent aussi de tests automatiques | 🖥️ Playwright |
| https://github.com/aaitor/skill-video-studio | Vidéos produit : capture navigateur, habillage aux couleurs de la marque, mastering | 🖥️ ffmpeg |
| https://github.com/lgarbayo/product-walkthrough-video | Vidéo explicative de 2 à 5 min à partir du code et de l'appli | 🔑 ElevenLabs |
| https://github.com/mrpaidsocial/mrpaidsocial-video-editor-agent | 21 skills de montage : pipeline de montage, pub de marque, recap, sound design, contrôle qualité vidéo, b-roll, découpe d'accroches, export CapCut… | ⚠️ pas de licence déclarée ; `video-qa` envoie des images à api.typesafe.ai si une clé JEV est fournie ; 🔑 ElevenLabs/OpenAI selon les skills |
| https://github.com/anujkapoor-arch/video-skills | Idée → vidéo verticale commentée (Remotion/Revideo), sous-titres mot à mot, mascotte | 🔑 ElevenLabs |
| https://github.com/Maartenlouis/elevenlabs-remotion-skill | Voix off par scène pour Remotion, presets de personnages, dictionnaire de prononciation | 🔑 ElevenLabs |
| https://github.com/deenukhan/story-animator | Idée → histoire animée 2D commentée, entièrement dessinée en code | 🔑 ElevenLabs |
| https://github.com/ashafizullah/promo-video-creator | Vidéos promotionnelles Remotion avec voix off | 🔑 ElevenLabs |
| https://github.com/digitalsamba/claude-code-video-toolkit | Kit vidéo avec commande `/record-demo` | |
| https://github.com/zhuyansen/awesome-claude-video-skills | Liste (pas des skills) : 180 dépôts vidéo classés et notés | Pour aller plus loin |

## 12. Voix, audio et transcription

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/elevenlabs/skills | Skills officiels ElevenLabs : synthèse vocale, transcription, effets sonores, musique, agents vocaux | 🔑 ElevenLabs |
| https://github.com/techczech/text-to-speech-skill | Synthèse vocale locale : narration, podcasts, dialogues à deux voix, clonage avec consentement | 🖥️ Mac Apple Silicon uniquement |
| https://github.com/zxkane/audio-transcriber | Transcription de réunions et podcasts multi-intervenants (99 langues, distinction des voix) | 🖥️ Python, GPU conseillé |
| https://github.com/SpillwaveSolutions/whisper-transcribe | Transcription Whisper guidée par tes documents (noms propres, jargon) | 🖥️ Whisper |
| https://github.com/jftuga/transcript-critic | Transcription + analyse critique (résumé horodaté, preuves, sophismes) | 🖥️ whisper.cpp |
| https://github.com/claude-world/notebooklm-skill | Piloter NotebookLM : podcasts, vidéos, quiz à partir de tes sources | 🔑 compte Google |

## 13. Images et visuels

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/AntonioCardenas/generate-nanobanana | Images et vidéos avec Google Gemini (Nano Banana), contrôle des coûts avant chaque génération | 🔑 Google AI |
| https://github.com/AgriciDaniel/banana-claude | Génération d'images Gemini avec validation avant chaque appel payant | 🔑 Google AI |
| https://github.com/omkamal/claude-skills | Contient `nano-banana-illustrator` (illustrations via Gemini) | 🔑 Google AI |
| https://github.com/zhuyansen/awesome-ai-image-skills | Liste (pas des skills) : génération et retouche d'images | Pour aller plus loin |

### Skills créés pour toi (dans ce dépôt, `.claude/skills/`)

| Skill | Ce qu'il fait |
|---|---|
| `motion-film-studio` | Porte d'entrée de toute vidéo faite en code : équipe complète (idéation à plusieurs profils → storyboard image par image → production → **deux directeurs artistiques** qui valident chaque étape), niveaux de prompt du cours, boucle critique, et un **moteur testé** (`seek(t)`, ressorts, rendu Playwright + flou de mouvement, grille de tempo, contrôles) |
| `ui-morph-motion` | Boucle d'interface « une forme, jamais de coupe » (bouton → loader → lecteur → curseur → interrupteur → onglets → graphique → ⌘K → toast), d'après ta spec XML |
| `sound-layer` | Méthode « sound layer » : vrais bruitages placés depuis le timing de l'image, mixage, -14 LUFS, contrôle visuel du son, 5 instants à écouter. Le dépôt d'origine `Bodila51/opus-sound-layer` est introuvable publiquement : la méthode est réimplémentée avec des scripts testés |

## 14. Méthode de travail, prompts et qualité

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/ndpvt-web/prompt-improver | `prompt-improver` : transforme une demande floue en prompt clair, précis et argumenté (méthode « aristotélicienne ») | |
| https://github.com/multica-ai/andrej-karpathy-skills | `karpathy-guidelines` : règles contre les erreurs courantes des IA en code (pas de sur-complexité, changements ciblés, hypothèses explicites, critères de réussite vérifiables) | |
| https://github.com/haddock-development/claude-reflect-system | `reflect` : analyse la conversation, repère tes corrections et préférences, propose d'améliorer les skills ; + `python-project-creator` | ⚠️ Son mode automatique (hook de fin de session qui modifie les skills seul) n'est **pas** activé ; usage manuel avec `/reflect` |

## 15. Finance et marchés

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/tradermonty/claude-trading-skills | 74 skills : analyse de marchés actions, screeners, analyse technique et fondamentale, backtests, suivi de portefeuille | ⚠️ Pas des conseils financiers ; certains demandent une clé de données de marché 🔑 |

## 16. Automatisation d'applications

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/ComposioHQ/awesome-claude-skills | 863 skills, dont 831 `<app>-automation` (Jira, Slack, Notion, ServiceNow, HubSpot, Google Workspace…) + quelques skills de documents et d'outils | 🔑 Les skills `*-automation` passent par le service Composio (compte et connexion requis) |

## 17. 3D et Blender

| Dépôt | Ce qu'il apporte | Notes |
|---|---|---|
| https://github.com/EL4CTEO/blender-skills | 28 skills et 45 outils sans interface : modélisation, matériaux, rig, animation, rendu, export vérifié | 🖥️ Blender 5.2 ou 5.3 |
| https://github.com/arjun988/blender-skills | 95 skills de direction artistique : styles (low poly, anime, horreur…), mondes, ambiances, export moteurs de jeu | 🖥️ `meshy-3d` 🔑 |
| https://github.com/elithril/blender-kiln | Skill `kiln` : du texte ou de la photo au modèle 3D propre (GLB, FBX, USDZ, STL), optimisation, animation | 🖥️ serveur MCP `blender` |
| https://github.com/majidmanzarpour/blender-game-skills | `blender-image-to-3d` : images de référence → modèle prêt pour le jeu, étapes contrôlées | 🖥️ |
| https://github.com/mromidev/claude-blender-skills | 3 films réalistes : drone de nuit, forêt, voiture sous la neige | 🖥️ carte graphique conseillée ; sons ElevenLabs 🔑 |
| https://github.com/Prithvi-Web/cinematic-city-blender | `cinematic-blender-shots` : plans photoréalistes, caméra calée sur une vidéo, rendu 4K/8K | 🖥️ très long à calculer |
| https://github.com/kevinbadi/blender-skills | 16 skills de présentation produit : plateau tournant, zoom, studio, export Three.js | ⚠️ aucune licence publiée ; chemins de l'auteur à adapter ; photo → 3D via Meshy 🔑 |
| https://github.com/ahujasid/mcp-for-blender | Serveur MCP `blender` (dans `.mcp.json`) : Claude pilote Blender ouvert | ⚠️ statistiques d'usage désactivées ici (`DISABLE_TELEMETRY`) |
| https://github.com/EL4CTEO/rust-blender-mcp | Serveur MCP `blender-rust` (dans `.mcp.json`) : 21 outils, plus rapide, annulation automatique en cas d'échec | 🖥️ Blender 4.2 ou plus |

Les deux serveurs MCP sont des connecteurs, pas des skills : ils n'agissent que si Blender tourne sur la même
machine que Claude Code, avec leur extension installée. [`install-blender.sh`](install-blender.sh) installe Blender 5.3.1
et les deux extensions (Linux ; réseau : `download.blender.org`).

## 18. Grandes listes pour découvrir d'autres skills

- https://github.com/VoltAgent/awesome-agent-skills — plus de 1 000 skills, dont ceux des équipes officielles
- https://github.com/travisvn/awesome-claude-skills — officiels et communauté séparés (liste, pas de skills à installer)
- https://github.com/BehiSecc/awesome-claude-skills — par catégorie
- https://github.com/karanb192/awesome-claude-skills — 50+ skills vérifiés
- https://github.com/zhuyansen/awesome-claude-design-skills — design, noté côté sécurité
- https://github.com/zhuyansen/awesome-claude-video-skills — vidéo, noté côté sécurité
- https://github.com/frankxai/awesome-motion-design-agent-skills — motion design
- https://github.com/wilwaldon/Claude-Code-Video-Toolkit — vidéo : Remotion, Manim, capture d'écran, ffmpeg
- https://github.com/minicoursegenerator/skills-for-course-creators — formation
- https://awesomeclaude.ai/awesome-claude-skills — annuaire web avec commandes d'installation

---

## Installer tout ça dans un autre environnement

### Option 1 — le script (recommandé)

```bash
git clone -b claude/beautiful-goodall-uqbyi8 https://github.com/omranii96/APPEDU2026.git && cd APPEDU2026
./install-skills.sh --list                                   # voir les 108 dépôts par catégorie
./install-skills.sh ~/.claude/skills methode                 # l'essentiel, chargé en permanence
bash .claude/skills/skill-router/scripts/setup.sh            # bibliothèque complète + index pour skill-router
```

Catégories : `fournis socle compte methode design diagrammes projet itsm data formation motion video voix images finance automatisation blender`.

**Organisation recommandée :**
- `~/.claude/skills` : seulement l'essentiel (catégorie `methode`, plus les skills que tu utilises tous les jours) ;
- `~/.claude/skill-library` : tout le reste (≈ 2 930 skills), rangé par dépôt et **non chargé** par Claude ;
  `skill-router` y cherche les meilleurs à chaque demande et ne lit que ceux-là.

⚠️ Ne mets pas tout dans `~/.claude/skills` : Claude lit la description de chaque skill installé là, et au-delà
de quelques centaines il devient plus lent et se trompe plus souvent.

**Pour que le choix automatique marche dans un autre projet**, copie `.claude/skills/skill-router` dans
`~/.claude/skills/`, `install-skills.sh` dans `~/.claude/`, et ajoute le hook de `.claude/settings.json`
(avec le script `.claude/hooks/skill-router-reminder.sh`) à ton `~/.claude/settings.json`.

### Option 2 — en tant que plugins Claude Code

Les dépôts qui contiennent un catalogue de plugins (`.claude-plugin/marketplace.json`) s'ajoutent ainsi :

```
/plugin marketplace add anthropics/claude-plugins-official
/plugin marketplace add anthropics/knowledge-work-plugins
/plugin marketplace add obra/superpowers
```

Dépôts concernés : anthropics/skills, anthropics/knowledge-work-plugins, anthropics/claude-plugins-official,
obra/superpowers, affaan-m/everything-claude-code, pbakaus/impeccable, Leonxlnx/taste-skill,
nextlevelbuilder/ui-ux-pro-max-skill, greensock/gsap-skills, heygen-com/hyperframes, coreyhaines31/marketingskills,
deanpeters/Product-Manager-Skills, phuryn/pm-skills, product-on-purpose/pm-skills, borghei/Claude-Skills,
alirezarezvani/claude-skills, rampstackco/claude-skills, mohitagw15856/pm-claude-skills, bouob/sysadmin-skills,
Farzizzz/it-sys-eng-skills, grandcamel/JIRA-Assistant-Skills, Jeffallan/claude-skills, multica-ai/andrej-karpathy-skills, jschuller/mcp-server-servicenow,
southleft/skills-for-figma, schudarin/chudarin-design-skills, cathrynlavery/diagram-design,
axtonliu/axton-obsidian-visual-skills, rhuss/cc-slidev, Mosapmohamd/course-training-skills,
DogInfantry/claude-skill-management-consultant-B1, Ranguana/walkthrough-video, danil-lashin/product-walkthrough-video,
deenukhan/story-animator, zxkane/audio-transcriber, AgriciDaniel/banana-claude, AntonioCardenas/generate-nanobanana,
omkamal/claude-skills, ziazon/zizi-skills, Shopify/liquid-skills, kgelster/awesome-ecom-skills.

### Option 3 — sur claude.ai (web / app)

Dans les réglages de claude.ai, section des skills : zippe le dossier d'un skill (celui qui contient `SKILL.md`)
et importe le fichier zip. L'emplacement exact du menu peut changer selon la version de l'application.

### Avant d'utiliser un skill

Ce sont des instructions données à Claude, écrites par des tiers. Lis le `SKILL.md` et les scripts éventuels,
surtout pour ceux qui manipulent des clés d'API, des instances ServiceNow/Jira ou des hooks qui s'exécutent seuls.
