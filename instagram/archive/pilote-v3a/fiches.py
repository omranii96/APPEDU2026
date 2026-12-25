"""Fiches du pilote ecrites a la main ; construire.py y ajoute carrousels et sources pour produire pilote.json."""
DR = "Publié sur votre compte. À confirmer : c'est vous qui l'avez filmé ou photographié ?"
R = [  # id, titre, famille, public, concept, plans (videos du compte), son, script, legende, pourquoi, a savoir
("R01", "Plus que trois jours", "Cinematic Island", "diaspora", "VD-128", "042", "à ajouter dans Instagram",
 "0-2 s : la main devant le hublot, le compte à rebours. 2-6 s : la mer, d'un coup.", "Trois dodos. Tu as déjà fait ta valise, avoue.\n\nTu arrives quel jour, toi ?",
 "Votre record absolu, 8 356 « j'aime », parlait d'attendre le départ. Ici, même émotion, avec vos images.", "Une femme est assise au loin : son accord, ou on coupe à 4 s."),
("R02", "Juste le bruit de la mer", "Cinematic Island", "tout le monde", "VD-005", "031", "son d'origine, gardé",
 "Un seul plan de 12 s : la vague arrive, repart, et on tourne doucement la tête. Aucun texte, aucune musique.", "Mets le son.",
 "Le seul Reel qui donne envie de le repasser en boucle au bureau.", "Le spectre du son montre des vagues, sans musique. Je ne peux pas l'écouter : vérifiez qu'on n'entend pas de voix."),
("R03", "Dès que tu vois ça", "Travel Diary", "diaspora", "VD-125", "060", "à ajouter dans Instagram",
 "La route qui descend au port d'Ajim, l'eau, le bac, les voitures qui embarquent.", "Le bac d'Ajim. Tu coupes le moteur, tu descends, et tu envoies « on arrive » à toute la famille.",
 "Personne d'autre que les gens d'ici ne reconnaît ce moment. C'est fait pour être envoyé à un cousin.", "Coupé juste avant que la plaque de la voiture ne devienne lisible."),
("R04", "Ton premier matin ici", "Cinematic Island", "première visite", "VD-003", "077", "à ajouter dans Instagram",
 "Les pieds encore à l'ombre, puis la plage, puis l'eau.", "Aghir, de bonne heure. Le café peut attendre, l'eau non.",
 "On vit le réveil à la place de celui qui regarde.", "Filmé en septembre 2020."),
("R05", "À cheval, dans l'eau", "Travel Diary", "amis, couples", "VD-051", "058", "à ajouter dans Instagram",
 "Vu de la selle, du début à la fin. Le cheval avance, l'eau monte.", "Sidi Jmour, vu d'en haut du cheval.\n\nTu montes ou tu as peur qu'il s'assoie dedans ?",
 "Votre vidéo la plus aimée d'avril 2022 (542). On garde le meilleur et on enlève l'habillage.", "Ne pas promettre la balade sans une adresse qui la propose encore."),
("R06", "Il manque juste toi", "Cinematic Island", "à deux, entre amis", "VD-053", "018", "à ajouter dans Instagram",
 "Le bateau avance, l'eau change de couleur, la phrase arrive à la moitié.", "Il reste une place à l'avant. Envoie ça à la personne qui dit toujours « l'année prochaine ».",
 "Une vraie raison de l'envoyer à quelqu'un, sans « tag 3 amis ».", ""),
("R07", "Sept couchers de soleil", "Cinematic Island", "tout le monde", "VD-222", "064 · 066 · 088 · 079 · 076 · 059 · 054", "à ajouter dans Instagram",
 "Sept endroits, sept ciels, deux secondes chacun, numérotés.", "Le 3 ou le 7 ?\n\nMoi j'hésite encore.",
 "On regarde jusqu'au bout pour choisir, et on répond avec un chiffre.", "« Moi » : la légende est signée par vous, changez-la si votre choix est fait."),
("R08", "Le bureau peut attendre", "Cinematic Island", "ceux qui travaillent", "hors référentiel", "083 · 089 · 094 · 092 · 085", "à ajouter dans Instagram",
 "L'eau de tout près, cinq plans, de plus en plus large.", "Réunion à 14 h. Caméra coupée, évidemment.",
 "Une blague que tout le monde a déjà pensée.", ""),
("R09", "Pas les Maldives", "Cinematic Island", "voyageurs français", "VD-022", "080", "à ajouter dans Instagram",
 "La phrase d'entrée, puis la plage qui la prouve.", "On nous la fait à chaque photo.\n\nPas de décalage horaire, pas de douze heures d'avion. Juste Djerba.",
 "Votre phrase de 2020 a eu le meilleur taux de commentaires du compte. Elle revient, mieux montée.", ""),
("R10", "Le port, quand ça se calme", "Travel Diary", "habitants", "VD-146", "052", "à ajouter dans Instagram",
 "Les filets, les bouées, le soleil derrière les barques. Lent.", "Houmt Souk, au port. Les filets sont rangés, enfin presque.",
 "L'île qui travaille, pas seulement celle des transats.", "Un pêcheur est de dos dans la vidéo d'origine ; il n'apparaît pas de face."),
("R11", "Tu voulais juste poser ta serviette", "Humans of Djerba", "familles", "hors référentiel", "082", "à ajouter dans Instagram",
 "Un dromadaire et un cheval passent au bord de l'eau. « Eux aussi. »", "Ils étaient là avant toi, techniquement.",
 "De l'humour sorti d'une vraie scène, sans mème emprunté.", ""),
("R12", "Le seul programme : aucun programme", "Luxury Editorial", "couples, amis", "VD-088", "084 · 078", "à ajouter dans Instagram",
 "L'ombre, la plage, le parasol. Rien ne se passe, c'est le sujet.", "10 h : la plage.\n13 h : la plage, mais on a mangé.\n17 h : tu as deviné.",
 "La légende fait la blague, l'image fait le repos.", "Des baigneurs sont visibles de loin.")]
P = [
("P01", "Les chapeaux", "Luxury Editorial", "habitués", "hors référentiel", "095", "Ils ont suspendu des chapeaux de paille au plafond. Depuis, tout le monde mange la tête en l'air.", "Votre photo la plus aimée (972). Recadrée pour retirer une marque de bière à droite.", "Terrasse à identifier : on ajoute son nom si vous le voulez."),
("P02", "Les flamants de Guellala", "Pure Photography", "nature", "VD-018", "VDM-P011", "Celui de droite a rangé sa tête. On fait pareil le dimanche.\n\nPhoto : Skander Zarrad, CC BY-SA 4.0, recadrée.", "Photo nette, située à Guellala par ses coordonnées, droits clairs. Remplace l'ancienne photo du compte, trop retouchée.", "Photo de 2023 : ne pas laisser croire qu'elle est du jour."),
("P03", "La piste", "Pure Photography", "tous", "hors référentiel", "109", "À droite, c'est écrit en arabe. À gauche, c'est ouvert. Tu passes par où ?", "Un ciel gris, une maison blanche, un chemin. L'hiver ici, sans filtre bleu.", "Vérifier ce que dit le panneau avant de publier la légende."),
("P04", "Houmt Souk, 11 h", "Humans of Djerba", "habitants, diaspora", "VD-146", "111", "Il connaît la rue par cœur. Toi, tu t'arrêtes tous les trois mètres.", "Un homme, son ombre, la rue du souk. Pas un décor vide : quelqu'un qui y vit.", "De dos, non reconnaissable. Rue et heure à confirmer."),
("P05", "Lella Hadhria", "Pure Photography", "tous", "VD-178", "VDM-P010", "Lella Hadhria, quand il n'y a plus personne. Tu amènes qui ici ?\n\nPhoto : Eyakaddour, CC BY-SA 4.0, recadrée.", "Un vrai lieu nommé, une lumière calme, droits clairs. Remplace la roue, jolie mais sans lieu.", "Photo de 2018 : vérifier que l'endroit ressemble encore à ça."),
("P06", "Marée basse", "Pure Photography", "familles", "hors référentiel", "VDM-P005", "Marée basse. Tu marches, tu marches, et l'eau est toujours aux chevilles.\n\nPhoto : Eyakaddour, CC BY-SA 4.0, recadrée.", "Des gens, de l'espace, une sensation que ceux d'ici connaissent. Remplace le borj, trop gris.", "Plage exacte non précisée par l'auteur : on ne la nomme pas.")]
Q = [
("Q02", "Vous choisissez le prochain sujet", "This or That", "communauté", "hors référentiel", "Story en deux écrans : la question, puis le résultat réel le lendemain et la date du sujet choisi.", "On filme quoi la semaine prochaine : le marché, ou le potier ?", "Le vote sert vraiment : il décide de la fiche T2 ou T3 à tourner."),
("Q03", "Une minute avec quelqu'un d'ici", "Humans of Djerba", "habitants", "VD-225", "Fiche de tournage T5.", "", "Aucune phrase écrite d'avance : on publiera ses mots à elle ou à lui.")]
G = [("G01", "Le craquant de la brik", "Food & Lifestyle", "tout le monde", "VD-035", "Fiche de tournage T1.", "Monte le son.", "La première à filmer : une cuisine, un téléphone, dix minutes."),
     ("G03", "Du marché à l'assiette", "Food & Lifestyle", "gourmands", "VD-031", "Fiche de tournage T4.", "On a suivi un poisson. Un seul. Du marché à la table.", "Une vraie histoire du début à la fin.")]

ALT = {"P01": "Des dizaines de chapeaux de paille suspendus au plafond d'une terrasse, au coucher du soleil, face à la mer.", "P02": "Des flamants roses debout dans l'eau peu profonde, l'un regarde au loin, l'autre a la tête repliée.", "P03": "Une maison blanche au toit pointu et à la porte turquoise, au bord d'une piste de sable, sous un ciel gris.", "P04": "Un homme de dos, en vêtement marron et chapeau, marche dans la rue du souk. Son ombre s'étire sur les pavés.", "P05": "Trois palmiers au bord d'une lagune calme, au crépuscule.", "P06": "Marée basse : des gens marchent au loin dans une eau très peu profonde, sous un ciel bleu."}
POURQUOI = {"C01": "Le premier réflexe de quelqu'un qui réserve : combien de temps, dans quel ordre, et quel jour éviter.", "C03": "Une question que tout le monde pose, avec les vrais horaires au lieu de « facile ».", "C05": "On corrige une idée fausse, sans faire la leçon.", "C06": "Le calcul est montré : on peut le refaire.", "G02": "Une recette complète à cuisiner, pas une photo de plat.", "Q01": "La seule publication qu'on montre à ses grands-parents."}
C = [dict(id="C07", titre="Le 2 août 2027, il fera nuit à 10 h du matin", famille="Island Guide", public="tout le monde", concept="hors référentiel", n=5, illustration=True, photos=[],
  legende="Un lundi d'août, en pleine matinée, le ciel va s'éteindre pendant plus de quatre minutes. Une éclipse totale, et Djerba est en plein sur son passage.\n\nTu viens cet été-là ? Vise le début du mois.\n\nLunettes d'éclipse obligatoires, tout le temps sauf pendant la nuit complète. Les enfants aussi.",
  promesse="Le plus gros sujet de 2027 sur l'île, oublié par le pack de ChatGPT. À publier dès janvier, quand les gens réservent.", slides=[{"titre": "Le 2 août 2027, il fera nuit à 10 h du matin.", "claims": ["FC-001"]}, {"titre": "Le programme du matin", "claims": ["FC-001"]}, {"titre": "4 min 30", "claims": ["FC-002"]}, {"titre": "Tes yeux, tu en as deux.", "claims": ["FC-003"]}, {"titre": "Ce qu'on ferait à ta place"}]),
 dict(id="C08", titre="On vient quand ?", famille="Island Guide", public="première visite, familles", concept="VD-228", n=7, photos=["094", "/V/077.jpg", "/V/084.jpg", "/V/080.jpg", "188"], legende="Le secret, c'est octobre : la mer est plus chaude qu'en juin et la plage est à toi.\n\nMais si tu n'as que les vacances scolaires, regarde le tableau, il y a quelque chose pour tout le monde.\n\nTempératures : NOAA, moyennes de ces dernières années. Le jour J, c'est le ciel qui décide.",
  promesse="La question la plus posée avant de réserver, avec seize ans de vraies mesures.", slides=[{"titre": "On vient quand ?"}, {"titre": "En octobre, la mer est plus chaude qu'en juin.", "claims": ["FC-004", "FC-005"]}, {"titre": "Mai et juin", "claims": ["FC-004", "FC-005"]}, {"titre": "Juillet et août", "claims": ["FC-004", "FC-005"]}, {"titre": "Septembre et octobre", "claims": ["FC-004", "FC-005"]}, {"titre": "De novembre à mars", "claims": ["FC-004", "FC-005"]}, {"titre": "Le tableau à garder", "claims": ["FC-004", "FC-005"]}])]
