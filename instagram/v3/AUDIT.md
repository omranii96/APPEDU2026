# Audit avant la V3, 25 décembre 2026

Deux colonnes à ne pas mélanger : ce qui a été mesuré, et ce qu'on en déduit.

## Le compte @visitedjerba
**Mesuré** (98 vidéos et 270 photos lues par l'API officielle)

| Année | Vidéos | « J'aime », médiane | Photos | « J'aime », médiane |
|---|---|---|---|---|
| 2020 | 22 | 190 | 121 | 109 |
| 2021 | 9 | 296 | 69 | 336 |
| 2022 | 36 | 264 | 36 | 239 |
| 2023 | 2 | 154 | 1 | 34 |
| 2024 | 5 | 240 | 1 | 83 |
| 2025 | 6 | 148 | 2 | 16 |
| 2026 | 17 | **9** | 0 | aucune |

- Record : 8 356 « j'aime », « On compte les jours », 5 mars 2026.
- Le même jour et le lendemain, une rafale de publications : la plupart sont restées sous 10.
- Meilleure photo : la terrasse aux chapeaux, 972 en juin 2021.
- Meilleur taux de commentaires : « ici c'est Djerba, pas les Maldives ».
- Portée, vues, partages, enregistrements, durée de visionnage : **refusés par Instagram** (permission `instagram_manage_insights` absente). Notés inconnus, jamais zéro.

**Hypothèses** (à tester, pas des certitudes)
- Attendre le voyage et rentrer au pays touchent plus que le paysage seul.
- Publier en rafale abîme chaque publication.
- Une bonne partie des 25 557 abonnés ne voit plus le compte ; il faut les faire revenir avant d'augmenter le volume.

## Ce que j'avais produit avant
**Mesuré** : 14 carrousels sur les mêmes 58 photos ; 50 modèles qui utilisent des encadrés ; un calendrier plein d'un même lot de formules ; des « Reels » qui étaient des photos zoomées.
**Décision** : rien n'est supprimé. L'ancien calendrier et les anciens Reels sont dans `archive/avant-v3/`. Ils ne servent plus.
**Gardé** : la charte tirée du logo, la collecte de midi (météo, vols, pharmacies), qui n'envoie que des publications validées.

## Le pack V3 reçu
**Mesuré**
- 728 lignes de publications, 2 193 de Stories, aucune date en double.
- **37 phrases génériques** seulement derrière les 728 « angles ».
- Une seule et même condition sur les 2 193 Stories.
- 30 briefs, aucun média.
- Aucune mention de l'éclipse totale du 2 août 2027.

Ce que j'ai changé, et pourquoi : [DECISIONS.md](DECISIONS.md).

## Les images disponibles
**Mesuré** : 98 vidéos du compte, compressées par Instagram, dont aucune ne montre un marché, un potier, une cuisine, un kite ou un habitant qui parle. 63 photos du compte assez grandes et sans crédit visible à quelqu'un d'autre. La Médiathèque 01 : 17 photos libres, 19 empreintes sur 19 conformes à son registre.
**Conséquence** : gastronomie, artisans et portraits demandent un tournage. Dix fiches sont prêtes dans [pilote/tournage.md](pilote/tournage.md). Aucune image artificielle ne les remplace.

## Limites de cet audit
- Je vois les images, je n'entends pas le son.
- Les prix et horaires viennent d'extraits de recherche : la plupart des sites refusent l'accès depuis cet environnement. Les pages sont à ouvrir avant publication.
- Je ne sais pas qui a pris les photos et vidéos du compte. Tant que vous ne l'avez pas dit, elles restent bloquées.
