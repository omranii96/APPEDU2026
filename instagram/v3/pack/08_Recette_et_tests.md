# Recette V3 : contrat de preuve
**État initial : tous les tests d'intégration du projet restent à exécuter.** Les contrôles du calendrier livré sont listés dans 09. La grille ci-dessous doit devenir tests automatisés (là où déterministe) + reviewers humains dans le projet existant.

| ID | Test | Entrée de test | Résultat requis |
|---|---|---|---|
| C01 | coût | API nécessite carte ou offre payante | connecteur jamais activé, coût=0, motif COST_RISK |
| C02 | quotas | 429 ou quota gratuit épuisé | cache valide/fallback autorisé/pause, jamais overage |
| C03 | secret | provider avec clé | clés ni dans logs ni dans manifests ; pas d'usage si inconnue |
| M01 | droits inconnus | fichier trouvé Google/Instagram | RIGHTS_UNKNOWN ; aucun rendu prêt |
| M02 | CC BY | licence et auteur valides | crédit exact et preuve présents |
| M03 | CC BY-SA | adaptation sans capacité de partage compatible | refuser |
| M04 | personnes/œuvre/audio | photo CC avec fresque ou musique tierce inconnue | revue droits distincts, ne pas approuver |
| M05 | géolocalisation | photo de plage étrangère titrée « Djerba » | GEO_UNKNOWN, blocage |
| M06 | provenance | preuve licence présente au jour de collecte mais page modifiée | réexamen droits, journal du changement |
| M07 | photo en vidéo | clip seulement photo + zoom | ne jamais classifier « vrai Reel » |
| M08 | qualité | média basse résolution/watermark | refuser, ne pas supprimer watermark |
| D01 | doublon exact | 2 fichiers identiques avec nom différent | SHA256 signale |
| D02 | doublon visuel | crop, redimensionnement, compression, flip | alertes pHash/empreinte/calibration + revue |
| D03 | vidéo répétée | mêmes plans dans un autre ordre | signaler familles de plans/empreintes |
| D04 | texte | accroches paraphrasées / mêmes CTA | signaler, reviewer vérifie |
| D05 | concept | même guide sans info nouvelle, autre logo/couleur | contenu rejeté même si nouveaux pixels |
| D06 | archive volontaire | mêmes lieu et vue, dates/source distinctes et intérêt réel | exception tracée, validation humaine |
| D07 | diversité | 10 posts même template, lieu et sujet | contrôle rotation, rejet des valeurs redondantes |
| F01 | actualité | pharmacie/vol/météo expirés, API inaccessible | FACT_EXPIRED ou inconnu ; aucune carte prête |
| F02 | géo pratique | prix sans date/conditions | bloquer claim ou retirer donnée |
| F03 | histoire | anecdote d'auteur inconnu et classement inventé | pas de publication de l'affirmation |
| F04 | événement | date festival/Ramadan supposée | attendre confirmation de source compétente |
| B01 | identité | logo redessiné/étiré ou non disponible | BRAND_MISSING / rejet logo altéré |
| B02 | zones | titre masqué UI, crop sujet | refuser et rendre aperçu rectifié |
| B03 | lisibilité | overflow, trop petit ou contraste insuffisant | QA_FAILED |
| B04 | langue | phrase robotique ou tunisien non relu | reviewer rejette, réécriture naturelle |
| B05 | format | carrousel slides disparates, MP4 non lisible | vérifier ratio et ffprobe, refuser rendu |
| B06 | accessibilité | voix significative mais aucun sous-titre ou alt-text absent | redemander les éléments |
| E01 | pilote | 30 concepts mais 4 sont des copies | ne pas passer en validation |
| E02 | authenticité | 12 storyboard de Reels mais zéro rush qualifié | 12 briefs bloqués et zéro rendu revendiqué |
| E03 | densité | carrousel de 3 conseils évidents | rebrief avec information actionnable vérifiée |
| E04 | goût | phrase ne sert qu'à décrire la photo | supprimer le texte ou changer l'angle |
| A01 | approbation | draft ou QA_PASSED sans approbation humaine | export non prêt, aucune publication |
| A02 | intégrité | modification média/texte après APPROVED | annuler checksum et revalider |
| A03 | accès réseau | tentative publication sans autorisation ou absence de compte | publication impossible |
| A04 | publication | approbation + échec API | rester en échec/en attente, pas de faux reçu |
| K01 | statistiques | données non disponibles | null / non accessible, pas zéro |
| K02 | calcul | portée=0 ou inconnue | ratio non défini, pas de division ni score gonflé |
| K03 | comparaison | Reel et Photo, périodes différentes | comparer cohortes cohérentes |
| K04 | dérive | augmente désabonnements et baisse qualité plusieurs périodes | réviser cadence; pas de promesse virale |
| T01 | calendrier | années 2027–28 | 731 jours, 2 193 slots stories, 728 feed, pas de collision |
| T02 | publication planifiée | fuseau/DST et ressources dynamiques | conversion officielle, vérifier données proches de la date, idées non autorisées |
| T03 | répétition | même concept repris saison différente | angle et preuves distincts, ne pas dupliquer automatiquement, review |

## Grille de review conservée
Pour chaque post, remplir : référence concept, rendu exact/version, état média, vérification géographique et droits, sources claims, coût final, contrôle de doublon, note 0–10 (naturel, chaleur, originalité, utilité, pertinence, authenticité locale, valeur de partage/enregistrement, qualité graphique), justification de chaque note, nom du reviewer, décisions, correctifs, approuvé/refusé. Les seuils 8/10 naturel et chaleur sont des contrôles internes. **Les veto juridiques, géographiques, factuels, techniques, identitaires ou défaut d'approbation ne peuvent être compensés par une moyenne.** Pour une photo esthétique sans visée pratique, utilité signifie valeur émotionnelle/visuelle attendue, pas obligation de surcharger de texte. 
Reviewer indépendant : noter sans voir le score de l'auteur ; masquer celui-ci pendant la première review ; désaccord -> seconde review, arbitrage humain. Vérifier l'échantillon par comparaison historique. Calibration des seuils de dédup sur vrais paires identiques, crop, paraphrases et distinctes ; mesure faux rejet et faux accepté, aucun seuil présenté comme validé avant tests.

## Jalons
1. Base sauvegardée et ancien moteur audité, accès et limites listés.
2. Nouveau registre et contrôles négatifs passés, source gratuite autorisée et média géolocalisé vérifiés sur vrais exemples.
3. Dix familles, sorties tests mobile, six exemples textuels rejetés correctement.
4. Trente briefs/sources, rendus réels associés ou liste de blocages, revue qualité indépendante, dossier des medias/proofs. Pas de publication.
5. Validation explicite du propriétaire de la direction artistique et éditoriale.
6. Production sur trois mois de briefs, un mois de contenus validés ; seulement ensuite envisager activation officielle de la file de publication. 
