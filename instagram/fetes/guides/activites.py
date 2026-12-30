"""Guide ACTIVITES : textes. Durees, ages et deroules lus sur les fiches publiques de l'agence et du catalogue local ; voir ACTIVITES-SOURCES.md. Aucun montant, aucune annee, aucune autre marque."""
Q = {"marina": "Marina de Houmt Souk, Djerba", "mahrez": "Plage Sidi Mehrez, Djerba", "aghir": "Plage d'Aghir, Djerba", "explore": "Djerba Explore Park, Midoun", "midoun": "Midoun, Djerba", "erriadh": "Djerbahood, Erriadh, Djerba", "guellala": "Guellala, Djerba", "musee": "Musée de Guellala, Djerba",
 "jmour": "33.8314,10.7481", "hsouk": "Houmt Souk centre, Djerba", "marche": "Marché central, Houmt Souk, Djerba", "kite": "École de kitesurf, Djerba", "galops": "Les Galops du Sud, Sidi Jmour, Djerba", "adada": "Ranch Adada, Aghir, Djerba", "bourgo": "Bourgo Mall, Djerba", "arena": "Bourgo Arena, Djerba",
 "ghriba": "Synagogue de la Ghriba, Erriadh, Djerba", "fsili": "Huilerie souterraine Fsili, Midoun, Djerba", "agora": "L'Agora Djerba, cinéma", "fort": "Borj El Kebir, Houmt Souk, Djerba", "chaussee": "Chaussée romaine, El Kantara, Djerba"}
def f(cle, photo, a, b, puces, lignes, conseil="", cartes=(), nuit=False, legende=""): return (photo, a, b, dict(cle=cle, modele="fiche", puces=puces, lignes=lignes, conseil=conseil, cartes=cartes, nuit=nuit, legende=legende))
def c(nom, ou, texte, carte="", insta="", saison=False): return dict(nom=nom, ou=ou, texte=texte, carte=carte, insta=insta, saison=saison)
def r(d, a, s, q): return [("Durée", d), ("Âge", a), ("Quand", s), ("Départ", q)]
ENVIES = [("Danser sur un bateau", "Le bateau pirate", "pirate"), ("Chercher les dauphins", "Une sortie en mer", "dauphins"), ("Avoir la plage pour nous", "Le sable de Hessi Jerbi", "sable"), ("Voir le soleil se coucher", "Le catamaran", "catamaran"), ("Aller vite", "Le jet-ski", "jet"),
 ("Voir l’île d’en haut", "Le parachute", "parachute"), ("Apprendre un sport", "Le kitesurf", "kite"), ("Être au calme sur l’eau", "Le paddle", "paddle"), ("Monter à cheval", "Aghir ou Sidi Jmour", "cheval"), ("Faire comme les caravanes", "Le dromadaire", "dromadaire"),
 ("Se promener sans marcher", "La calèche", "caleche"), ("Rouler sur les pistes", "Le quad ou le buggy", "quad"), ("Fabriquer quelque chose", "Un potier de Guellala", "poterie"), ("Manger ton propre poisson", "Le marché et la grillade", "marche"), ("Apprendre une recette", "Un cours de cuisine", "ateliers"),
 ("Tout voir en un jour", "Le tour de l’île", "tour"), ("Faire quelque chose à l’abri", "Le plan B", "pluie")]
PAGES = [
 ("", "Ça part d’où ?", "La carte des activités", dict(cle="carte", modele="carte", zones=[
  ("Houmt Souk", 235, 42, "marina", "Bateau pirate, marché", "o"), ("Sidi Mehrez", 414, 42, "mahrez", "Jet-ski, parachute", "n"), ("Djerba Explore", 521, 150, "explore", "Crocodiles, musée", "e"), ("Midoun", 455, 205, "midoun", "Marché, buggy", "s"), ("Aghir", 505, 283, "aghir", "Mer et chevaux", "e"),
  ("Erriadh", 235, 157, "erriadh", "Fresques, cuisine", "s"), ("Guellala", 247, 345, "guellala", "Atelier de poterie", "s"), ("Sidi Jmour", 46, 134, "jmour", "Cheval le soir", "e")])),
 ("", "Durée, âge, saison :", "Tout sur une page", dict(cle="tout", modele="tableau", tete=["Activité", "Durée", "Dès quel âge", "Quand"], rangs=[
  ["Bateau pirate", "6 à 7 h", "Tous les âges", "Mer calme", "pirate"], ["Dauphins", "2 h environ", "Tous les âges", "Le matin", "dauphins"], ["Hessi Jerbi", "6 h", "Tous les âges", "Beaux jours", "sable"], ["Catamaran", "2 h", "3 ans environ", "En saison", "catamaran"], ["Jet-ski", "15 à 90 min", "Adulte seul", "Mars à octobre", "jet"], ["Bouée tractée", "15 min", "8 ans environ", "Beaux jours", "jet"],
  ["Parachute", "15 min", "À demander", "Peu de vent", "parachute"], ["Kitesurf", "Une journée", "12 ans", "Avec du vent", "kite"], ["Paddle, kayak", "1 h 30 à 2 h", "À demander", "Peu de vent", "paddle"], ["Plongée", "2 à 3 h", "8 à 10 ans", "Mer calme", "paddle"], ["Cheval", "1 h 30", "6 ans environ", "Matin ou soir", "cheval"], ["Dromadaire", "1 h à 1 h 30", "Tous les âges", "Fin de journée", "dromadaire"],
  ["Calèche", "2 h", "Tous les âges", "Fin de journée", "caleche"], ["Quad, buggy", "1 h 30 à 3 h", "Adulte seul", "Matin ou soir", "quad"], ["Poterie", "2 à 3 h", "Tous les âges", "Toute l’année", "poterie"], ["Calligraphie", "2 h", "7 ans environ", "Toute l’année", "ateliers"], ["Cuisine", "5 h", "7 ans environ", "Toute l’année", "ateliers"]],
  conseil="« Adulte seul »|C’est lui qui conduit, les jeunes montent derrière. Chaque équipe a ses règles : donne les âges avant.")),
 f("pirate", "k:bateau-pirate-05@50,60", "Le bateau pirate,", "Jusqu’à Ras Rmel", r("6 à 7 h", "Dès tout petit", "Mer calme", "Houmt Souk"), [
  ("À bord", "De la musique, des danses et un spectacle de pirates pendant la traversée, qui dure environ 1 h 30. Personne ne reste assis longtemps."),
  ("Sur le sable", "Une langue de sable blanc, une eau peu profonde, et le déjeuner prévu sur place."), ("Pour toi si", "Tu viens en famille ou entre amis, et que le bruit ne te gêne pas. Pour du calme, prends plutôt un petit bateau.")],
  "Les flamants viennent surtout hors saison chaude. S’il n’y en a pas ce jour-là, il reste la baignade.", [("Carte", "marina")]),
 f("dauphins", "k:dauphins-03@50,50", "Les dauphins,", "On les cherche au large", r("2 h environ", "Tous les âges", "Le matin", "Côte est"), [
  ("Le principe", "Un petit bateau, un capitaine qui connaît le coin, et tout le monde regarde l’eau. Celui qui crie le premier a gagné."), ("Tu en verras ?", "Souvent, mais pas toujours : ils sont sauvages. Méfie-toi de celui qui te le promet."), ("Ce que tu fais aussi", "Une pause baignade au large, quand la mer le permet.")],
  "On les regarde sans les toucher ni sauter dans l’eau à côté d’eux. Et on ne leur donne rien à manger."),
 f("sable", "l:holiday-bateau-lagon@50,60", "Hessi Jerbi,", "Du sable blanc et rien d’autre", r("6 h", "Tous les âges", "Aux beaux jours", "Au sud de l’île"), [
  ("Le chemin", "Environ une heure de route depuis les hôtels, puis une courte traversée en petit bateau."), ("Sur place", "Du sable blanc et une eau peu profonde, sans vagues. Le déjeuner se prend sous une grande cabane."), ("La version rapide", "En vedette, trois heures avec un arrêt à Borj El Kastil, un vieux fort au bout de l’île qu’on rejoint par la mer.")],
  "Il n’y a pas de boutique. Prends de l’eau, un chapeau et une serviette."),
 f("catamaran", "k:catamaran-01@50,66", "Le catamaran,", "Au coucher du soleil", r("2 h", "3 ans environ", "En saison", "Côte est"), [
  ("Le déroulé", "On part un peu avant la fin du jour, on s’arrête pour nager, puis on rentre pendant que le soleil descend."), ("Pourquoi lui", "Il bouge moins qu’un petit bateau, et on peut s’allonger sur les filets à l’avant."), ("Pour toi si", "Tu viens à deux, ou pour un anniversaire entre amis. On peut aussi le prendre rien que pour ton groupe.")],
  "Il fait frais au retour : un pull, même l’été.", nuit=True),
 ("k:jet-ski-02@50,60", "Jet-ski et bouée,", "Pour ceux qui aiment aller vite", dict(cle="jet", nuit=False, legende="", conseil="Il faut savoir nager. Le gilet est fourni et obligatoire : serre-le bien.", cartes=[
  c("Le jet-ski, pour essayer", "Sidi Mehrez ou Aghir, 15 à 30 minutes", "Tu conduis dans une zone délimitée, avec un moniteur. Pas besoin de permis, mais il faut être adulte. Les plus jeunes montent derrière.", "mahrez"),
  c("La randonnée en jet-ski", "1 h 30 au large", "On suit le guide vers la pleine mer. On y croise parfois des dauphins. De mars à octobre."),
  c("La bouée tractée", "15 minutes", "Vous êtes plusieurs dessus et vous finissez souvent à l’eau. Dès 8 ans environ, et le pilote ralentit pour les enfants.", "aghir")])),
 f("parachute", "k:parachute-ascensionnel-10@50,40", "Le parachute,", "Derrière un bateau", r("15 min", "À demander", "Peu de vent", "Sidi Mehrez"), [
  ("Comment ça marche", "Tu décolles du bateau et tu y reviens. On ne court pas, on ne saute pas : on s’assoit et ça monte doucement."), ("Seul ou pas", "On peut voler à deux ou à trois. Pratique quand l’un de vous hésite."), ("L’astuce", "Ne passe pas en premier. Tu profites du bateau pendant que les autres volent.")],
  "Donne le poids et l’âge de chacun en réservant. S’il y a trop de vent, ça se reporte.", [("Carte", "mahrez")]),
 f("kite", "k:kitesurf-06@50,40", "Le kitesurf,", "Une bonne île pour débuter", r("Une journée", "12 ans environ", "Avec du vent", "La lagune"), [
  ("Pourquoi ici", "Dans la lagune, l’eau est plate et on a pied partout. Quand tu tombes, tu te relèves."), ("Le premier jour", "On apprend à tenir l’aile sur le sable, puis on se laisse tirer dans l’eau. Tu ne feras pas encore de grands sauts."), ("Tu veux continuer", "Prévois plusieurs jours : c’est là que ça devient vraiment drôle.")],
  "Demande un moniteur diplômé, et si le matériel et l’assurance sont compris.", [("Carte", "kite")]),
 ("k:paddle-02@50,48", "Paddle, kayak", "Et première plongée", dict(cle="paddle", nuit=True, legende="", conseil="Pour la plongée, garde au moins 18 heures avant de reprendre l’avion.", cartes=[
  c("Le paddle", "La lagune, 1 h 30 à 2 h", "L’eau est plate, donc on tient vite debout. Vas-y tôt le matin ou en fin de journée, quand il y a moins de vent."),
  c("Le kayak à deux", "Avec un enfant", "Il s’assoit devant, tu rames derrière. Au bout de dix minutes, il voudra la pagaie."),
  c("Le baptême de plongée", "Avec un moniteur, à faible profondeur", "Dès 8 à 10 ans environ, si l’enfant est à l’aise dans l’eau. Choisis un club certifié PADI ou CMAS.")])),
 f("cheval", "k:cheval-et-caleche-06@50,52", "À cheval,", "Jusque dans la mer", r("1 h 30", "6 ans environ", "Matin ou soir", "Aghir ou Sidi Jmour"), [
  ("La balade", "Des pistes de sable, des oliviers, puis la plage. Quand la mer est calme, les chevaux entrent dans l’eau."), ("Tu n’es jamais monté", "Dis-le. On te donne un cheval calme, un casque, et le groupe reste au pas."), ("Tu montes déjà", "Dis-le aussi, pour partir avec un groupe de ton niveau.")],
  "Un pantalon long et des chaussures fermées. Le maillot, c’est pour après.", [("Aghir", "adada"), ("Sidi Jmour", "galops")]),
 f("dromadaire", "k:dromadaires-17@50,40", "À dromadaire,", "Au bord de l’eau", r("1 h à 1 h 30", "Tous les âges", "Fin de journée", "Sidi Mehrez"), [
  ("Le moment qui surprend", "Quand il se lève. Tiens-toi bien et penche-toi en arrière : après, c’est tranquille."), ("Avec un petit", "Il monte avec un adulte."), ("Tu hésites avec le cheval", "Il existe une balade avec les deux : dromadaire à l’aller, cheval au retour.")],
  "Regarde comment les bêtes sont traitées : de l’ombre, de l’eau, pas de plaies. Si ça ne te plaît pas, pars.", [("Carte", "mahrez")]),
 f("caleche", "k:cheval-et-caleche-11@50,50", "La calèche,", "Pour voir la campagne", r("2 h", "Tous les âges", "Fin de journée", "À ton hôtel"), [
  ("Ce que tu vois", "Des oliviers, des maisons blanches et la lagune. Le cocher connaît tout le monde sur la route."), ("Pour toi si", "Tu voyages avec tes parents, un bébé, ou quelqu’un qui marche peu."), ("Pour changer", "Demande un passage au marché de Midoun.")],
  "L’été, évite le milieu de journée. Pour toi, et surtout pour le cheval."),
 f("quad", "k:quad-et-buggy-03@50,55", "Quad ou buggy,", "Sur les pistes", r("1 h 30 à 3 h", "Adulte au volant", "Matin ou soir", "Côte est"), [
  ("Le trajet", "Des oliviers, des palmiers, des troupeaux de moutons, puis la mer. Tu verras l’île qu’on ne voit pas depuis la route."), ("Quad ou buggy", "Dans le buggy, on est assis côte à côte et ça bouge moins. Bien pour se parler, et pour changer de conducteur."), ("Quel parcours", "Demande une piste loin de Ras Rmel : l’hiver, les oiseaux s’y reposent.")],
  "Pas si tu es enceinte ou si tu as mal au dos. Et demande la règle pour le permis."),
 f("poterie", "k:poterie-de-guellala-18@50,40", "La poterie,", "Avec un potier de Guellala", r("2 à 3 h", "Tous les âges", "Toute l’année", "Guellala"), [
  ("Ce que tu fais", "Le potier prépare la terre et te montre le geste. Puis c’est toi. Le premier bol est toujours un peu tordu, garde-le."), ("Après", "Le musée de Guellala est en haut du village, avec un café et une vue sur l’île."), ("Ta pièce", "Elle doit sécher et cuire. Demande quand tu peux la récupérer.")],
  "Fais-le au début du séjour, pas la veille du départ.", [("Village", "guellala"), ("Musée", "musee")], nuit=True),
 f("marche", "k:souks-et-marches-10@50,45", "Le marché,", "Puis ton poisson grillé", r("2 h", "Tous les âges", "Le matin", "Houmt Souk"), [
  ("La criée", "Les poissons se vendent aux enchères, attachés en bouquets. Ça va vite, et c’est l’endroit le plus vivant de la ville."), ("Tu choisis", "Un ou deux poissons, puis on te les grille au charbon dans un restaurant à côté, avec une salade tunisienne."), ("En chemin", "Les épices, les fruits, et la place des potiers.")],
  "Vas-y vers 9 h ou 10 h. Demande avant de photographier un vendeur.", [("Carte", "marche")], legende="La criée de Houmt Souk"),
 ("k:djerba-explore-13@60,40", "Tu repars avec", "Quelque chose que tu as fait", dict(cle="ateliers", nuit=False, legende="", conseil="Pour le henné, refuse le « henné noir » : il peut brûler la peau. Le vrai est brun.", cartes=[
  c("La cuisine", "5 heures, dès 7 ans environ", "Une heure au marché, trois heures en cuisine dans une maison d’Erriadh : le couscous, la brik, puis on mange tout. Préviens si tu as une allergie.", "erriadh"),
  c("La calligraphie", "2 heures, dès 7 ans environ", "Un calligraphe taille un roseau, prépare l’encre et t’aide à écrire ton prénom. Tu gardes la feuille.", "hsouk"),
  c("Le tissage", "3 heures", "Tu passes derrière le métier. Tu comprendras pourquoi un tapis demande des semaines."),
  c("Le henné", "Une heure ou moins", "Un dessin sur la main, qui reste une à deux semaines. Compte le temps de séchage.")])),
 f("tour", "k:djerbahood-08@50,55", "Le tour de l’île,", "Si tu n’as qu’une journée", r("Une demi ou une journée", "Tous les âges", "Toute l’année", "À ton hôtel"), [
  ("En une demi-journée", "La chaussée romaine, Guellala, la Ghriba, Djerbahood et Houmt Souk. C’est rapide."), ("En une journée", "Les mêmes, avec le musée, le marché et Djerba Explore. On a le temps de s’arrêter."), ("Le mieux", "Fais-le au début du séjour. Tu sauras ensuite où tu veux revenir.")],
  "La Ghriba est une synagogue : pièce d’identité, épaules et genoux couverts.", [("Djerbahood", "erriadh"), ("Ghriba", "ghriba")]),
 f("explore", "k:djerba-explore-10@50,50", "Djerba Explore,", "Des crocodiles et un musée", r("3 h ou plus", "Tous les âges", "Sauf le lundi", "Midoun"), [
  ("Les crocodiles", "Des centaines, presque immobiles. Puis il y en a un qui bouge, et tout le monde recule."), ("Le musée Lalla Hadria", "Des bijoux, des costumes, des céramiques. Bien plus riche que ce qu’on imagine en venant pour les crocodiles."), ("La maison djerbienne", "On y voit comment une famille vivait ici autrefois, avec son huilerie et son métier à tisser.")],
  "Le nourrissage n’a pas lieu tous les jours. Appelle si tu viens pour ça.", [("Carte", "explore")]),
 ("k:huileries-souterraines-05@50,55", "Vent, pluie, chaleur :", "Le plan B", dict(cle="pluie", nuit=True, legende="Une huilerie sous la terre", conseil="Si ta sortie en mer est annulée, demande une autre date avant un remboursement.", cartes=[
  c("Descendre dans une huilerie", "Midoun", "On pressait les olives sous la terre. L’été, il y fait plus frais que dehors.", "fsili"),
  c("Jouer au padel", "Bourgo Arena", "Des terrains couverts et climatisés. Réserve ton heure.", "arena", "bourgo_arena_djerba"),
  c("Voir un film", "L’Agora, au Bourgo Mall", "Regarde le programme et la langue : [[site:lagoradjerba.tn]].", "agora"),
  c("Mettre les mains dans la terre", "Guellala", "Demande un atelier couvert, le vent ne changera rien.", "guellala")])),
 ("", "Il te reste", "Une demi-journée ?", dict(cle="demi", modele="programmes", progs=[
  ("Le matin, à Houmt Souk", ["9 h : la criée au marché", "11 h : le fort et le port", "13 h : ton poisson grillé"]), ("L’après-midi, au sud", ["15 h : l’atelier de poterie", "17 h : le musée et sa vue", "18 h : un thé sur la terrasse"]),
  ("En fin de journée, à l’ouest", ["La côte jusqu’à Sidi Jmour", "La balade à cheval", "Le coucher du soleil"])], conseil="Le fort est fermé le vendredi. L’hiver, avance tout d’une heure : la nuit tombe tôt.")),
 ("k:lagune-et-ras-rmel-05@50,50", "Avant de réserver,", "6 questions à poser", dict(cle="questions", modele="reponses", nuit=False, lignes=[
  ("Combien de temps sur place ?", "Une sortie de 6 heures, c’est parfois 3 heures de route et de bateau."), ("Qu’est-ce qui est compris ?", "Le trajet depuis l’hôtel, le repas, les boissons, le matériel. Fais-le écrire."),
  ("On est combien ?", "Six sur un bateau ou soixante, ce n’est pas la même journée."), ("Et s’il y a du vent ?", "Demande si on reporte ou si on rembourse."),
  ("C’est bon pour nous ?", "Âge, taille, mal de dos, grossesse : dis tout avant."), ("Quelle assurance ?", "Vérifie que la tienne couvre le quad, le jet-ski et la plongée.")])),
 ("", "Ta semaine,", "Sans courir partout", dict(cle="semaine", modele="reponses", nuit=True, lignes=[
  ("Jour 1", "La plage. Regarde le vent des jours suivants."), ("Jour 2", "Le tour de l’île, pour te repérer."), ("Jour 3", "Le jour le plus calme : c’est là que tu places la mer."), ("Jour 4", "La poterie le matin, rien l’après-midi."),
  ("Jour 5", "Le quad ou le cheval, en fin de journée."), ("Jour 6", "Le marché, le poisson grillé, puis un atelier à Houmt Souk."), ("Jour 7", "Tu refais ce que tu as préféré.")]))]
ENV = dict(contact=("Alors, tu fais", "Laquelle en premier ?", "Dis-nous ce que tu as essayé et ce que tu as aimé. Une info a changé ? Dis-le-nous aussi.", ["Djerba, en famille", "Ce soir, on fait quoi ?", "Trois jours à Djerba", "Djerba avec tes ados", "Djerba avec un bébé", "Tout Djerba, dans un seul guide"]), envies_titre=("Aujourd’hui,", "Tu as envie de quoi ?"))
CHAPITRES = [("", "17 activités,", "Avec durée et âge"), ("", "En mer,", "Pirates et dauphins"), ("", "Jet-ski, parachute,", "Et kitesurf"), ("", "Cheval, dromadaire,", "Et calèche"), ("", "Poterie, cuisine,", "Et calligraphie"), ("", "Vent ou pluie,", "Le plan B"), ("", "Avant de réserver,", "6 questions à poser"), ("", "Une semaine,", "Déjà organisée")]
