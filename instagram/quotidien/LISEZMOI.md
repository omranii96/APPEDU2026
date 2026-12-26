# Rubriques du jour

`python3 jour.py --midi`, chaque jour pour 12 h, prépare dans `sortie/` (rien n'est publié) :

1. le carrousel du jour, 1080×1350, 10 images au plus : couverture photo, météo et vols d’aujourd’hui et de demain, pharmacies de cette nuit, avec `legende.txt` ;
2. les adresses et le spot de demain ;
3. une publication du jour, prise parmi celles marquées `"statut": "valide"` dans `donnees/publications.json` (aucune tant que rien n'est validé).

## Publications

On part de quelque chose à dire à un ami, jamais d'une photo à décrire. L'ordre : objectif, idée, faits vérifiés, texte, photo.

- `python3 jour.py --publications toutes` (ou `ajim devine…`) les crée dans `sortie/publications/`, légendes comprises ;
- `python3 redaction.py` les contrôle : objectif, phrases refusées et leurs cousines, clichés, texte qui décrit, excès de questions, accroches et formats répétés, chiffres sans source, photo déjà utilisée ou presque identique, crédit. Une publication qui échoue n'est pas créée ;
- les notes sur 10 sont une auto-évaluation : naturel et chaleur sous 8 bloquent la publication. Elles ne prédisent rien ;
- `donnees/titres.json` : réserve de titres, dont ceux qui exigent une preuve avant usage.

Photos : `photos-libres/`, auteurs et licences dans `CREDITS.csv`, repris dans chaque légende. Une photo ne sert qu'à une publication du lot. Les images tirées de photos CC BY-SA restent sous cette licence.
Audit des anciens textes : `../AUDIT-TEXTES.md`.

Règle : une source officielle, ou deux sources concordantes, sinon la rubrique est sautée. Chaque relevé garde sa preuve dans `donnees/releves/`.

| Rubrique | Source | Contrôle |
|---|---|---|
| Vols | OACA, page publique de l'aéroport de Djerba | officiel ; relevé incomplet, illisible ou identique deux jours de suite refusé |
| Pharmacies | pharmaciedegarde.tn et djerba.com.tn | même numéro sur les deux sites, page du jour, relevé de moins de 24 h |
| Météo | MET Norway (CC BY 4.0) | prévisions complètes exigées |
| Hôtels | Overture Maps et djerba.com.tn | même nom, une seule position, mise à jour de moins de 60 jours |
| Restaurants, visites | Overture Maps, puis « oui » dans `donnees/a-valider.csv` | une seule source libre : votre accord est la seconde |
| Excursions | vos fiches dans `donnees/fiches.json` | vos propres prestations |

`python3 collecte.py adresses` (une fois par mois, demande `pyarrow`) renouvelle le catalogue et garde vos « oui ».
Tests : `python3 test_jour.py`.

Sources écartées après essai : med.tn (bloque les robots), ApothiCare (tableau refusé aux robots, accès à demander à apothicare@cnopt.tn), tunisiaairports.com (reproduction interdite sans accord écrit), Open-Meteo gratuit (usage commercial interdit), serveurs publics OpenStreetMap (connexion refusée depuis cet environnement).
Overture Maps : © Overture Maps Foundation, licences CDLA-Permissive 2.0 et Apache 2.0 selon le lieu ; données filtrées et mises en forme.
`certificats/` : certificat public intermédiaire que le serveur de l'OACA oublie d'envoyer ; il est lui-même vérifié contre l'autorité racine.

## Style du carrousel et des stories
`style.py` : polices, couleurs, logo, plume-virgule et voiles du style validé le 26/12/2026. Les autres rubriques gardent `modeles.py`.
