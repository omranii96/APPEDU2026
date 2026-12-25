# Registre de sources — à qualifier dans le moteur, pas à activer automatiquement
État des vérifications documentaires : 25 décembre 2026. Vérifier conditions en vigueur et autorisation d'usage exact avant activation. Chaque lien est une piste documentaire, pas une autorisation générale ni une photographie approuvée. Le budget marginal doit rester à 0 €.

| Source | Usage | Conditions / règle |
|---|---|---|
| Rushs locaux propriétaires | Premier choix | Fichier original, droits, audio, personnes, sites et géographie ; aucune dépense nouvelle |
| Contributions volontaires | Priorité réelle pour renouveler la vidéo | Autorisation écrite spécifique, preuve qui détient les droits, plateformes, modifications, usage promotionnel, période ; aucune sollicitation automatique |
| [Wikimedia Commons Djerba](https://commons.wikimedia.org/wiki/Category:Djerba) | Photos et quelques vidéos locales | Licence à l'unité, preuve, crédits, droits tiers, ShareAlike : adaptation compatible ou refuser ; [réutilisation](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia) |
| [API MediaWiki](https://www.mediawiki.org/wiki/API:Imageinfo/en) | Découvrir par catégories et métadonnées | categorymembers puis imageinfo/videoinfo, extmetadata, nom auteur, sha1, URL originale ; User-Agent explicite/cache/maxlag, [étiquette](https://www.mediawiki.org/wiki/API:Etiquette/fr) |
| [Pexels](https://www.pexels.com/api/documentation/) | Plans complémentaires, pas de fausse géographie | 200 req/h, 20 000/mois par défaut ; vidéo /v1/videos ; [conditions](https://help.pexels.com/hc/en-us/articles/900005880463-What-are-the-Terms-and-Conditions), crédits/URL selon API |
| [Pixabay](https://pixabay.com/api/docs/) | Compléments | 100 requêtes/60s par défaut, cache 24h, pas de hotlink permanent ni téléchargement massif ; [licence](https://pixabay.com/service/license-summary/) |
| [Unsplash](https://unsplash.com/documentation) | Photographie | 50 req/h Demo, crédit, hotlink previews, download_location ; [licence](https://unsplash.com/license), ne pas constituer un concurrent ni redistribuer standalone |
| [Openverse](https://docs.openverse.org/terms_of_service) | Découverte seulement | La licence et le fichier doivent être revérifiés à l'origine. Si usage commercial/lourd payant : OFF |
| [Mixkit](https://mixkit.co/license/) | Recherche manuelle vidéo complémentaire | Licence Free vs Restricted ; Restricted non commerciale, aucune collecte automatique non autorisée |
| [Coverr](https://coverr.co/license) | Manuel, éventuel plan complémentaire | Demo 50/h avec crédit, [API](https://coverr.co/developers) annonce usage de développement : désactivée pour production si autorisation/gratuité incertaine |
| [Flickr](https://www.flickr.com/services/api/) | Découverte | Usage API commercial nécessite accord ; OFF sans accord compatible 0 € |
| YouTube, Instagram, Facebook, TikTok, Vimeo, Google Images, hôtels, offices, blogs | Découverte d'auteurs et faits | Pas de download/repost ni scraping ; récupérer fichier directement du titulaire avec permission. [Conditions API YouTube](https://developers.google.com/youtube/terms/api-services-terms-of-service) |
| Gallica / archives | Documentaire/histoire | [Réutilisation Gallica](https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica) commerciale généralement payante ; pas de réutilisation sans autorisation compatible 0 €. Domaine public vérifié dans pays pertinents. |
| Sources payantes Adobe Stock, Artgrid, Pond5 etc. | Inspiration/repérage uniquement | OFF en production ; aucun abonnement, essai ou crédit |

## Recherche locale
Explorer [littoral](https://commons.wikimedia.org/wiki/Category:Coasts_of_Djerba), [vues aériennes](https://commons.wikimedia.org/wiki/Category:Aerial_photographs_of_Djerba), [histoire](https://commons.wikimedia.org/wiki/Category:History_of_Djerba) et [Wiki Loves Earth Tunisie 2026](https://commons.wikimedia.org/wiki/Category:Quality_images_from_Wiki_Loves_Earth_2026_in_Tunisia), filtres géographiques, auteur, fichier et métadonnées. Requêtes multilingues : Djerba / Jerba / جربة, Houmt Souk / حومة السوق, Ajim / أجيم, Guellala / قلالة, Erriadh / الرياض, Midoun / ميدون, Aghir / أغير, Ras R'mal, Djerba beach aerial, local fishing/market, weaving/pottery, vrai rouz jerbi, reportage, vrai son de vagues. Le nom dans le titre seul n'est pas une preuve de lieu ; corroborer avec GPS, géographie, auteur ou documentation.

### Médias candidats (licences repérées, non téléchargés, pas approuvés)
| Fichier | Indice de licence / rôle |
|---|---|
| [Port Ajim Djerba 74](https://commons.wikimedia.org/wiki/File:Port_Ajim_Djerba_74.jpg) | CC0, 2025, 8160×6144, GPS : observation port/chronologie |
| [Dyerba 1992 13](https://commons.wikimedia.org/wiki/File:Dyerba_1992_13.jpg) | CC BY-SA 4.0 ; archive bac à vérifier, titre/année, comparer au lieu exact actuel |
| [Zarba, pêche artisanale](https://commons.wikimedia.org/wiki/File:Zarba,_artisanal_fishing_technique_in_Djerba_(Tunisia)-1.jpg) | CC BY-SA 4.0 ; geste de pêche, droits tiers |
| [Flamants de Guellala](https://commons.wikimedia.org/wiki/File:Un_groupe_de_flamants_roses_à_Guellala_-_Djerba.jpg) | CC BY-SA 4.0 ; nature, ne pas annoncer la présence aujourd'hui |
| [Sunset Ras R'mal](https://commons.wikimedia.org/wiki/File:Sunset_over_Ras_R%27mal,_Djerba.jpg) | CC BY-SA 4.0 ; lumière, localisation à confirmer |
| [Couscous djerbien](https://commons.wikimedia.org/wiki/File:Couscous_djerbien.JPG) | CC BY-SA 3.0 ; plat, contextualiser et vérifier l'image réelle |
| [Musée Guellala Gellala V1.webm](https://commons.wikimedia.org/wiki/File:Gellala_V1.webm) | CC BY-SA 3.0, vrai clip 4m33 1080p ; audio, personnes et œuvres à vérifier ; pas d'usage dérivé si SA incompatible |
| [Guellala djerba](https://commons.wikimedia.org/wiki/File:Guellala_djerba.jpg) | CC BY-SA 4.0, candidat |
| [Houmt Souk vue du ciel](https://commons.wikimedia.org/wiki/File:Houmet_Souk_-_Djerba_vu_de_ciel.jpg) | CC BY-SA 4.0, 2007 ; archive, ne pas prétendre récent |
| [Djerbahood](https://commons.wikimedia.org/wiki/Category:Djerbahood) | La licence de photo ne règle pas les droits de la fresque. Pas de visuel promotionnel dominant sans droit spécifique ; [loi tunisienne OMPI](https://www.wipo.int/wipolex/fr/legislation/details/21148). |

## Données pratiques et actualités
- [UNESCO](https://whc.unesco.org/fr/list/1640/) : inscription du bien en série, ne pas assimiler n'importe quel lieu de l'île au périmètre classé.
- [OpenStreetMap](https://www.openstreetmap.org/copyright) ODbL : attribution/cartes locales, pas téléchargement massif des tuiles. Utiliser données locales autorisées, pas scraping Google Maps ; vérifier POI et ouverture à la source. Limiter requêtes Overpass.
- [MET Norway](https://api.met.no/doc/TermsOfService) : conditions d'utilisation et attribution, cache, User-Agent identifiable, gratuit compatible commercial sous conditions. [Open-Meteo](https://open-meteo.com/en/terms) public gratuit non commercial, OFF par défaut pour une marque promotionnelle. Météo observée/prévue et timestamp séparés, sans conseil de sécurité non vérifié.
- [ApothiCare/CNOPT](https://www.apothicare.tn/) : pharmacies de garde, vérification date/période ; API gratuite autorisée non démontrée. Manuel ou autorisation explicite. Si inconnu/expiré ne pas afficher. En urgence renvoyer vers source officielle, ne pas fournir d'information médicale.
- [OACA départs Djerba](https://www.oaca.nat.tn/web/aeroport-djerba/departure) : vérifier à la source, pas de présomption API ni collecte automatisée. Compagnies et aéroport pour horaires commerciaux, annonces et vols annulés ; ne pas confondre ADS-B réel/programmation commerciale. OpenSky pas automatiquement utilisable en production, accord selon usage.
- Prix des vols/hôtels/restaurants/activités : site officiel/preuve datée, pas de garantie, pas de contournement ou détournement des plateformes marchandes.
- Marchés, horaires et agenda : municipalités, organisateurs, offices et commerces eux-mêmes ; vérifier tout droit de republication et date.
- Conversion monétaire : source officielle (Banque centrale de Tunisie ou taux documenté) et heure.
- Culture/archives : institutions, auteurs, publications sourcées et personnes locales consentantes.

## Registre obligatoire avant import final
asset_id ; source ; URL page + URL fichier ; auteur ; crédit exact ; type de licence et version/URL ; copie de preuve ; date de vérif/capture ; usage promotionnel ; droit adaptation ; droits œuvre/personnes/lieu/audio ; lieu + GPS + preuve ; résolution/orientation/durée ; hash SHA256/pHash/vidéo ; série ; score visuel ; historique ; état ; raison blocage. Validation positive explicite requise, aucune valeur manquante transformée en permission.

Chaque connecteur doit laisser `enabled=false` avant revue licence/quota/coût et vérification pratique avec une requête de test sans dépense. Les sources dynamiques reçoivent `verified_at` et `valid_until` ; TTL selon source et risque : météo/vols/urgence au moment de publier, agenda selon date, prix exacts datés. Cache expiré ne signifie pas info encore vraie. Aucun système ne doit inventer en cas de panne ou de quota.
