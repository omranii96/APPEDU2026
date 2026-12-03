# Animation guide — DEPART « The Line »

## Palette (une seule couleur d'accent : le safran)
- Safran (accent, LA ligne) `#F2A93B` ; tête de ligne `#FFD58A`
- Chaux (Djerba) `#F4EFE6` · Indigo nuit `#10152B` · Bleu de porte `#1F5FA6`
- Turquoise lagune `#33B6B0` · Méditerranée `#1C7EA8` · Sable `#E7C08A` / `#D9A45E` · Terre cuite `#C1582F`
- Olive `#7A8443` · Rose flamant `#F08FA0` (seulement les flamants)

## Typo
- Émotion : **Instrument Serif** (romain + italique), grandes tailles, interlignage serré.
- Logistique : **Inter** 500/600, petites capitales espacées (+12 % d'approche).
- Logo : **Fraunces** 600, contour tracé par la ligne puis rempli. Placeholder, à remplacer par le vrai logo.

## Mouvement
- Tout est fonction pure de t. Ressorts `Motion.spring` : vif (320,30) UI · défaut (170,26) cartes/caméra ·
  lourd (90,22) portes, grand texte · joueur (220,14) coupoles, jarres, tuiles.
- La ligne : 14 px à l'échelle 1, bouts ronds, tête lumineuse (halo radial), jamais interrompue à l'écran.
- Texte : entre par masque (lignes qui montent derrière une fente), jamais en fondu seul.
- Grain film 4 % sur tout, vignette douce. Pas de cadre, pas d'étiquette dans les coins.
- Zone sûre réseaux sociaux : texte entre y = 260 et y = 1500.
