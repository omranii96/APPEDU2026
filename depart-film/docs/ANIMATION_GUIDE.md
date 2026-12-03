# Guide de style et d'animation — « Le Fil d'Or »

Tout plan, tout sous-chapitre et toute retouche suivent ce guide. En cas de doute : la marque d'abord,
puis la lisibilité, puis le mouvement, puis le goût.

## 1. Palette (tokens `PAL` dans `lib/world.js`)
| Token | Hex | Usage |
|---|---|---|
| `limestone` | `#F3EBDD` | fond « studio » des dioramas, papier |
| `sand` | `#E7CFA4` | sol du Sud, dunes en lumière |
| `sandDeep` | `#C99A5E` | dunes à l'ombre, sol chaud |
| `terracotta` | `#C4623A` | toits, poterie de Guellala, accents chauds |
| `gold` | `#E9B44C` | **le fil** (unique couleur d'accent) |
| `goldHot` | `#FFD98A` | cœur lumineux du fil, reflets |
| `turquoise` | `#3CC4C0` | eaux peu profondes de Djerba, piscine |
| `ocean` | `#0E4C6B` | Méditerranée profonde |
| `night` | `#0B2233` | textes sur clair, ombres d'interface |
| `olive` | `#7D8C4B` | oliveraies, palmes |
| `white` | `#FBF8F2` | architecture blanche |
| `blueDoor` | `#1F6FA8` | portes et volets (bleu de Djerba/Sidi Bou Saïd) |

Règles : le **seul** accent est l'or du fil. Le bleu des portes et le turquoise sont des couleurs de
lieu, jamais d'interface. Pas de noir pur : les ombres sont `#3A2A1C` à 18-30 % (ombre chaude).

## 2. Typographie
- **Affichage** : Instrument Serif (romain + italique), 92-128 px, interlignage 0,98, approche -1 %.
  Le mot-clé de chaque phrase passe en *italique or*.
- **Interface** : Inter 500/600, 30-40 px, chiffres tabulaires.
- **Signature** : Fraunces 600 (provisoire, en attendant le logo officiel).
- Taille minimale à l'écran : 30 px (lisible à 360 px de large).
- Entrée du texte : mot par mot, montée de 60 % de la hauteur de ligne sous un masque, ressort
  `snappy`, décalage 70 ms ; le fil souligne la phrase en se dessinant. Sortie : montée + masque,
  jamais un simple fondu.

## 3. Zones sûres (1080 × 1920)
- Interdit au texte et au logo : y < 250 (en-tête des réseaux), y > 1480 (légende, boutons),
  x > 930 (colonne d'actions à droite). Marge gauche 84 px.
- Bande titre : y 300-640. Bande secondaire (appel à l'action) : y 1180-1460.

## 4. Mouvement (`lib/motion.js`)
| Préréglage | (k, d) | Pour |
|---|---|---|
| `snappy` | 320, 30 | interface, mots, épingle qui se pose, bord avant du fil |
| `default` | 170, 26 | cartes, caméra, conteneurs |
| `heavy` | 90, 22 | monuments qui montent, logo, objets 3D |
| `playful` | 220, 14 | tampons, petits personnages, palmiers qui éclosent |

- Aucune valeur ne « glisse » linéairement sauf le défilement du décor (vitesse constante = route).
- Caméra : un seul mouvement continu par chapitre ; plongées motivées par un objet (écran, portière,
  objectif, passeport).
- Décalages : 40-80 ms entre éléments d'un même groupe ; jamais tout en même temps.
- Flou de mouvement : sous-échantillonnage ×2 au rendu (60 i/s).
- Bruit : `Motion.rng(graine)` uniquement.

## 5. Lumière et matière
- Soleil chaud en haut à gauche (azimut 135°, hauteur 40°) : faces éclairées + ombres projetées au sol.
- Ombre de contact sous chaque objet ; ombres portées à 22 % de `#3A2A1C`.
- Verre (cartes) : fond blanc 55 %, bord intérieur 1,5 px blanc 70 %, ombre douce 40 px, pas de lueur.
- Le fil : 3 passes (halo 26 px or 18 %, corps 8 px or, cœur 2,5 px `goldHot`) + une perle lumineuse à
  sa tête.

## 6. Personnes
Silhouettes stylisées, sans traits de visage, proportions élégantes (8 têtes), carnations et tenues
variées, souvent à contre-jour. Gestes simples et vrais : montrer du doigt, se pencher, rire (épaules),
tenir la main d'un enfant. Aucune expression exagérée.

## 7. Géographie
Contour de la Tunisie : Natural Earth 10 m (domaine public), Djerba et Kerkennah incluses. Lieux du
circuit, du nord au sud : Djerba (hôtels, Houmt Souk, Guellala), chaussée d'El Kantara, Matmata,
Tataouine / Ksar Ouled Soltane, Douz, Ksar Ghilane. Repères de la carte : Tunis, Sousse, El Jem, Sfax,
Gabès, Tozeur, Douz, Tataouine, Djerba.
