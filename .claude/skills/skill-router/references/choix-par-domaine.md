# Choix recommandés par type de demande

Point de départ pour skill-router. Tous les noms ci-dessous existent (vérifiés le 02/12/2026).
« actif » = appelable avec l'outil Skill ; « biblio » = lire `~/.claude/skill-library/<dépôt>/<skill>/SKILL.md`
(le chemin exact est donné par `find_skills.py`). Toujours compléter par une recherche : de meilleurs
skills peuvent exister pour un cas précis.

## Sommaire
1. Documents, présentations, tableurs
2. Direction de projet, PMO, comités
3. Conduite du changement, accompagnement, ateliers
4. ITSM / ESM
5. Formation et pédagogie
6. UX et recherche utilisateur
7. Web design, UI, design system
8. Diagrammes et processus
9. Analyse de données et tableaux de bord
10. Motion design et animation
11. Vidéo et démos produit
12. Voix, audio, transcription
13. Images et visuels
14. Marketing, rédaction, SEO
15. Produit (PRD, user stories, roadmap)
16. Méthode, prompts, qualité, code
17. Finance et marchés
18. Automatisation d'applications
19. 3D et Blender

---

## 1. Documents, présentations, tableurs
| Demande | Principal | Appui |
|---|---|---|
| Présentation PowerPoint | `anthropic-skills:pptx` (actif) | `pptx-slide-auditor` (biblio), `impeccable` pour la finition |
| Présentation web / HTML interactive | `interactive-html-presentation` (biblio) | `frontend-slides` (biblio), `impeccable` |
| Document Word | `anthropic-skills:docx` (actif) | `zizi-skills:plain-language` |
| Document à partager et commenter | `anthropic-skills:docs` (actif) | — |
| Tableur Excel | `anthropic-skills:xlsx` (actif) | `zizi-skills:data-analytics` |
| PDF (lire, remplir, fusionner) | `anthropic-skills:pdf` (actif) | — |
| Recherche documentée multi-sources | `anthropic-skills:deep-research` (actif) | — |

## 2. Direction de projet, PMO, comités
| Demande | Principal | Appui |
|---|---|---|
| Santé de portefeuille, statut RAG, RACI, rapport de direction | `senior-pm` (biblio, borghei) | `anthropic-skills:pptx` ou `anthropic-skills:docx` |
| Rapport d'avancement / statut projet | `project-status-report` (biblio) | `status-report` (biblio), `zizi-skills:status-update` |
| Analyse de risques | `risk-assessment` (biblio) | `senior-pm` |
| Planifier un projet ou un chantier | `zizi-skills:planning` (actif) | `writing-plans` (biblio, superpowers) |
| Suivi Jira / Trello / GitHub | `zizi-skills:project-manager` (actif) | `atlassian-mcp` (biblio) |
| Agilité, Scrum, coaching d'équipe | `agile-coach` (biblio) | `sprint-planning` (biblio) |
| Partie prenantes | `stakeholder-mapping` (biblio) | `senior-pm` |
| Revue critique d'un plan | `zizi-skills:adversarial-review` (actif) | — |

## 3. Conduite du changement, accompagnement, ateliers
| Demande | Principal | Appui |
|---|---|---|
| Plan de conduite du changement (ADKAR, résistances, adoption) | `change-management` (biblio, tflynn05) | `stakeholder-mapping` |
| Animer un atelier | `workshop-facilitation` (biblio) | `brainstorming` (biblio) |
| Consultant en management | `management-consultant` — chercher « consultant » | — |
| Idée floue à clarifier | `zizi-skills:idea-refine` (actif) | `brainstorming` |
| Écrire pour non-techniciens | `zizi-skills:plain-language` (actif) | — |

## 4. ITSM / ESM
| Demande | Principal | Appui |
|---|---|---|
| Incident / incident majeur | `incident` (biblio, bouob) | `major-incident` (biblio, Happy), `comms` (biblio, bouob) |
| Problème, cause racine, KEDB | `problem` (biblio, bouob) | `itil` |
| Changement, CAB | `change-request` (biblio, bouob) | `itil`, `change-management` (Happy) |
| Référentiel ITIL | `itil` (biblio, bouob) | — |
| ServiceNow (ITSM, CSM, HRSD, catalogue) | `servicenow-itsm` (biblio) | skills du dépôt Happy-Technologies (chercher « servicenow ») |
| Jira Service Management, SLA, files | `jsm-service-desk` (biblio) | `sla-analysis` (biblio) |
| Communication d'incident aux parties prenantes | `comms` (biblio, bouob) | `zizi-skills:plain-language` |

## 5. Formation et pédagogie
| Demande | Principal | Appui |
|---|---|---|
| Programme / plan de formation | `curriculum-designer` (biblio) | `course-outline` (biblio) |
| Formation complète (besoins → supports → guide formateur) | `course-training-skills` (biblio) | `activity-designer` (biblio) |
| Support de formation en présentation | `anthropic-skills:pptx` | `interactive-html-presentation` |
| Tutoriel pas à pas | `tutorial-design` (biblio) | — |

## 6. UX et recherche utilisateur
| Demande | Principal | Appui |
|---|---|---|
| Guide d'entretien, test utilisateur, synthèse | `user-research` (biblio, Anthropic) | `ux-researcher-designer` (biblio) |
| Parcours utilisateur, personas | `ux-researcher-designer` (biblio) | `user-journey-mapping` (biblio) |
| Audit UX d'une interface | `vectorlab-ux-skills:ux-audit` (actif) | `audit-suite:audit-as-ux-eng` (actif) |
| Organisation des contenus, navigation | `zizi-skills:information-architecture` (actif) | — |
| Textes d'interface, boutons, erreurs | `vectorlab-ux-skills:verbs`, `vectorlab-ux-skills:errors` (actifs) | — |

## 7. Web design, UI, design system
| Demande | Principal | Appui |
|---|---|---|
| Créer / refondre une interface ou un site | `impeccable` (actif) | `design-taste-frontend` (actif), `ui-ux-pro-max` (biblio) |
| Interface d'application / tableau de bord | `interface-design` (actif) | `dashboard-designer` (biblio), `impeccable` |
| Maquette sur canevas, présentation visuelle | `superdesign:superdesign` (actif) | — |
| Choix couleurs, typo, hiérarchie | `zizi-skills:design-guide` (actif) | `vectorlab-ux-skills:typography`, `vectorlab-ux-skills:colour-palette` |
| Accessibilité | `fixing-accessibility` (actif) | `audit-suite:audit-as-a11y-eng` |
| Métadonnées, SEO technique, partage | `fixing-metadata` (actif) | — |
| Finition, détails qui font pro | `emil-design-eng` (actif) | `audit-suite:make-interfaces-feel-better` |
| Projet Tailwind | `baseline-ui` (actif) | — |
| Design system dans Figma | chercher « figma design system » (southleft, edenspiekermann) | — |

## 8. Diagrammes et processus
| Demande | Principal | Appui |
|---|---|---|
| Schéma d'architecture modifiable (draw.io) | `drawio-skill` (biblio) | — |
| Processus BPMN 2.0 | `bpmn` (biblio, jjmargolis) | `bpmn-light` pour un croquis |
| Diagramme éditorial HTML/SVG | `diagram-design` (biblio, cathrynlavery) | — |
| Mermaid | `mermaid-diagramming` (biblio) | — |
| Tableau blanc / Excalidraw | `excalidraw` (biblio) | — |

## 9. Analyse de données et tableaux de bord
| Demande | Principal | Appui |
|---|---|---|
| Analyser un CSV / Excel, rapport HTML | `data-analysis-pro` (biblio) | `zizi-skills:data-analytics` |
| Livrables Power BI (DAX, Power Query) | `powerbi-analyst` (biblio) | — |
| Choisir KPI et graphiques | `zizi-skills:data-analytics` (actif) | `dashboard-designer` (biblio), `kpi-dashboard` (biblio) |

## 10. Motion design et animation
| Demande | Principal | Appui |
|---|---|---|
| **Toute vidéo / animation faite en code** (showreel, lancement, produit, clip, histoire) | `motion-film-studio` (actif-projet : équipe + 2 DA + moteur testé) | `motion-director` (direction), `director-gate-check` (portes), `sound-layer` (son) |
| Boucle d'états d'UI « une forme, jamais de coupe » | `ui-morph-motion` (actif-projet) | `motion-film-studio` (moteur), `sound-layer` |
| Son, bruitages, synchro d'une vidéo en code | `sound-layer` (actif-projet) | `sfx-picker` (actif, sons réels), `audio-mastering-mixer` |
| Projet motion complet (direction artistique) | `motion-director` (actif) | `brand-intake` (actif, une fois par marque), `motion-studio` |
| Pipeline vidéo complet alternatif (HyperFrames, musique d'abord) | `video-director` (biblio, A3-Media) | `video-review`, `video-sound` (biblio) |
| Style premium Apple (prompt complet) | `apple-premium-motion` (biblio) | `apple-motion` |
| Exemple de projet Remotion sur la grille de tempo | `opus-in-motion-reference` (biblio) | — |
| Animations d'interface web | `design-motion-principles` (actif) | `animate` (actif), `emil-design-eng` |
| GSAP | `gsap-core` (actif) | `gsap-timeline`, `gsap-scrolltrigger`, `gsap-react` (actifs) |
| Lottie | `text-to-lottie` (actif) | `motion-design` (actif) |
| Critique d'animations existantes | `/emil-roast` (commande) | `design-motion-principles` (mode audit) |
| Saccades, performance d'animation | `fixing-motion-performance` (actif) | — |

## 11. Vidéo et démos produit
| Demande | Principal | Appui |
|---|---|---|
| Démo commentée d'une application web | `walkthrough-video` (biblio, Ranguana) | `product-walkthrough-video` (biblio), `text-to-speech` |
| Vidéo de lancement produit | `launch-video` (actif) | `motion-director` |
| Explicatif documentaire | `vox-explainer` (actif) | — |
| Récap rapide et rythmé style keynote (Remotion) | `apple-motion` (biblio) | `motion-director`, `audio-mastering-mixer` |
| Vidéo HTML/GSAP rendue en MP4 | `hyperframes` (biblio, HeyGen) | `gsap-core` |
| Vidéo en React (Remotion) | `remotion` (biblio) — chercher « remotion » | — |
| Export vertical (formats courts) | `reel-export` (actif) | `safe-zone-qa` (actif) |
| Relire une vidéo rendue | `video-review-loop` (actif) | — |

## 12. Voix, audio, transcription
| Demande | Principal | Appui |
|---|---|---|
| Voix off / synthèse vocale (ElevenLabs) | `text-to-speech` (biblio, elevenlabs) | — |
| Synthèse vocale locale (Mac) | `text-to-speech` (biblio, techczech) | — |
| Transcription | `whisper-transcribe` (biblio) | `audio-transcribe` (biblio, multi-intervenants) |
| Mixage, niveaux audio | `audio-mastering-mixer` (actif) | `sfx-picker` (actif) |

## 13. Images et visuels
| Demande | Principal | Appui |
|---|---|---|
| Illustrations, logos, visuels | `zizi-skills:design-assets` (actif) | `brandkit` (actif) |
| Génération Gemini / Nano Banana | chercher « nano banana » | — |
| Affiche, visuel statique | `canvas-design` (biblio) | — |

## 14. Marketing, rédaction, SEO
| Demande | Principal | Appui |
|---|---|---|
| Textes de page, accroches | `copywriting` (biblio, coreyhaines31) | `zizi-skills:marketing` |
| Optimiser une landing page | `page-cro` (biblio) | `impeccable` |
| Audit SEO | `seo-audit` (biblio) | `fixing-metadata` |

## 15. Produit (PRD, user stories, roadmap)
| Demande | Principal | Appui |
|---|---|---|
| PRD | `prd-development` (biblio, deanpeters) | — |
| User stories | `user-story` (biblio) | — |
| Roadmap | `roadmap-planning` (biblio) | — |

## 16. Méthode, prompts, qualité, code
| Demande | Principal | Appui |
|---|---|---|
| Améliorer un prompt | `prompt-improver` (actif) | — |
| Écrire ou relire du code | `karpathy-guidelines` (actif) | `zizi-skills:code-quality` |
| Retenir les corrections de l'utilisateur | `reflect` (actif, via /reflect) | — |
| Créer un nouveau skill | `anthropic-skills:skill-creator` (actif) | — |
| Brainstorming structuré | `brainstorming` (biblio, superpowers) | — |
| Passation de session | `zizi-skills:handoff` (actif) | — |

## 17. Finance et marchés
Chercher dans le dépôt `tradermonty/claude-trading-skills` (catégorie finance) : analyse de marché,
screeners, backtests. Ce ne sont pas des conseils financiers ; le rappeler à l'utilisateur.

## 18. Automatisation d'applications
Le dépôt `ComposioHQ/awesome-claude-skills` contient ~830 skills `<app>-automation` (Jira, Slack,
Notion, ServiceNow, HubSpot…). Ils ne fonctionnent qu'avec le service Composio connecté : vérifier
avant de les choisir.

## 19. 3D et Blender
Tous en biblio. Vérifier d'abord que Blender est là (`blender --version`, ou outils MCP `blender` / `blender-rust`) :
s'il manque, lancer `bash install-blender.sh` à la racine du dépôt (~1 min), qui installe aussi les extensions des
deux serveurs MCP. Sans carte graphique, garder des rendus Cycles petits et courts.

| Demande | Principal | Appui |
|---|---|---|
| Objet 3D depuis un texte ou une photo, optimiser ou convertir un GLB | `kiln` (elithril) | `blender-asset-qa` (EL4CTEO) |
| Modèle de jeu depuis des images de référence | `blender-image-to-3d` (majidmanzarpour) | `blender-game-optimization` (EL4CTEO) |
| Tâche technique précise (UV, bake, rig, nodes, rendu, export) | `blender-core` puis le skill `blender-*` désigné (EL4CTEO) | — |
| Style, ambiance, monde (low poly, anime, horreur…) | `blender-director` (arjun988) | skill de style désigné (arjun988) |
| Vidéo produit (plateau tournant, zoom, grue) | `turntable`, `slow-zoom`, `crane-shot` (kevinbadi) | `blender-lighting-lookdev`, `blender-camera-framing` (EL4CTEO) |
| Plan photoréaliste, caméra calée sur une vidéo | `cinematic-blender-shots` (Prithvi-Web) | `blender-rendering` (EL4CTEO) |
| Court film réaliste avec histoire et son | `blender-film`, `blender-car-film`, `blender-forest` (mromidev) | `sound-layer` (actif-projet) |
| Produit 3D interactif sur un site | `blender-threejs-export` (kevinbadi) | `kiln` (allègement du GLB) |

`meshy-3d`, `image-to-3d` et `multi-image-to-3d` envoient les images à Meshy (clé payante) : demander avant.
