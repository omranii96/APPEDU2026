"""Guide FAMILLE : textes, sur la base du texte fourni par le proprietaire (27/12/2026). Mise en page dans magazine.py. Memes regles que soir.py : aucun montant, aucune annee, aucun evenement ponctuel.
Deux telephones, donnes par le proprietaire : la Ferme de Lotos et Valera Farm, a appeler avant de venir. Sources : FAMILLE-SOURCES.md"""
Q = {
 "explore": "Djerba Explore Park, Midoun", "lotos": "La Ferme de Lotos, Temlel, Djerba", "valera": "Valera Farm, Oued Zbib, Ajim, Djerba", "twin": "Twin Park, Bourgo Mall, Djerba", "jump": "Jump Zone, Djerba Mall, Midoun", "bahbah": "Bah-Bah, Houmt Souk, Djerba", "pirate": "Aqua Park Le Pirate, Midoun, Djerba",
 "agora": "L'Agora Djerba, cinéma", "arena": "Bourgo Arena, Djerba", "bourgo": "Bourgo Mall, Djerba", "erriadh": "Djerbahood, Erriadh, Djerba", "guellala": "Guellala, Djerba", "musee": "Musée de Guellala, Djerba", "mjahed": "Poterie Mjahed Faouzi, Guellala, Djerba", "port": "Port de Houmt Souk, Djerba",
 "hsouk": "Houmt Souk centre, Djerba", "marche": "Marché central, Houmt Souk, Djerba", "fort": "Borj El Kebir, Houmt Souk, Djerba", "benayed": "Ksar Ben Ayed, Djerba", "fsili": "Huilerie souterraine Fsili, Midoun, Djerba", "jmour": "33.8314,10.7481",
 "mahrez": "Plage Sidi Mehrez, Djerba", "yati": "Plage Sidi Yati, Djerba", "seguia": "Plage de la Séguia, Djerba", "aghir": "Plage d'Aghir, Djerba", "midoun": "Midoun, Djerba",
 "adada": "Ranch Adada, Aghir, Djerba", "galops": "Les Galops du Sud, Sidi Jmour, Djerba", "kite": "École de kitesurf, Djerba",
 "essofra": "Restaurant Essofra, Houmt Souk, Djerba", "fondouk": "El Fondouk, Houmt Souk, Djerba", "slim": "Baba Slim Burger, Houmt Souk, Djerba", "gaia": "Gaïa Stylish Coffee & Food, Midoun, Djerba", "pappa": "Pappagallo, Houmt Souk, Djerba",
 "fresco": "Fresco Gelato, Houmt Souk, Djerba", "zig": "ZigZag Djerba, avenue Abdelhamid El Kadhi, Houmt Souk", "finesse": "Pâtisserie Finesse de l'île, Djerba",
 "ibero": "Iberostar Waves Mehari Djerba", "clubmed": "Club Med Djerba La Douce", "aqua": "Djerba Aqua Resort", "fiesta": "Fiesta Beach Djerba", "plaza": "Djerba Plaza Thalasso & Spa"}
def c(nom, ou, texte, carte="", insta="", saison=False): return dict(nom=nom, ou=ou, texte=texte, carte=carte, insta=insta, saison=saison)
def p(cle, photo, a, b, cartes, conseil="", nuit=False, legende=""): return (photo, a, b, dict(cle=cle, cartes=cartes, conseil=conseil, nuit=nuit, legende=legende))
ENVIES = [
 ("Voir des crocodiles", "Djerba Explore", "explore"), ("Voir des animaux", "Lotos ou Valera Farm", "fermes"), ("Sauter, courir", "Twin Park ou Jump Zone", "jeux"), ("Monter sur un manège", "Bah-Bah, à Houmt Souk", "jeux"), ("Faire des toboggans", "Aqua Park Le Pirate", "mer"),
 ("Regarder un film", "L’Agora", "jeux"), ("Faire du sport", "Bourgo Arena", "jeux"), ("Fabriquer un bol", "Un potier de Guellala", "guellala"), ("Une chasse au trésor", "Djerbahood ou Houmt Souk", "chasse"),
 ("Jouer aux pirates", "Le bateau pour Ras Rmel", "mer"), ("Chercher les dauphins", "Une sortie en mer", "mer"), ("Monter à cheval", "Aghir ou Sidi Jmour", "balades"), ("Aller à la plage", "Sidi Mehrez ou Aghir", "plages"),
 ("Manger un burger", "Baba Slim ou Chicky’s", "manger"), ("Manger une glace", "Fresco, à Houmt Souk", "manger"), ("Sortir après le dîner", "Houmt Souk ou Midoun", "soir"), ("Gagner un diplôme", "Le passeport", "passeport"), ("Rester à l’abri de la pluie", "Bourgo Mall", "pluie"), ("Se mettre au frais", "L’huilerie sous terre", "chaud")]
PAGES = [
 ("", "On va où ?", "La carte des sorties", dict(cle="carte", modele="carte", zones=[
  ("Houmt Souk", 235, 42, "hsouk", "Fort, port, glaces", "o"), ("Sidi Mehrez", 414, 42, "mahrez", "Grande plage", "n"), ("Djerba Explore", 521, 150, "explore", "Crocodiles", "e"),
  ("Bourgo Mall", 428, 134, "bourgo", "Jeux, sport, cinéma", "s"), ("Midoun", 455, 205, "midoun", "Trampolines, goûter", "s"), ("Aghir", 505, 283, "aghir", "Plage et chevaux", "e"),
  ("Erriadh", 235, 157, "erriadh", "Chasse au trésor", "s"), ("Guellala", 247, 345, "guellala", "Potiers et musée", "s"), ("Sidi Jmour", 46, 134, "jmour", "Coucher de soleil", "e")])),
 ("", "À partir de quel âge ?", "La réponse, activité par activité", dict(cle="ages", modele="tableau", cols="1.2fr 1fr 1.5fr", tete=["Activité", "Âge", "Bon à savoir"], rangs=[
  ["Bateau pirate", "Tous", "Bruyant pour un bébé", "mer"], ["Dauphins", "Tous", "Gilet enfant à demander", "mer"], ["Dromadaire", "Tous", "Les petits avec un adulte", "balades"], ["Calèche", "Tous", "Tout le monde est assis", "balades"], ["Poterie", "Tous", "Donne leur âge à l’atelier", "guellala"], ["Kayak à deux", "Avec un adulte", "Dans la lagune, eau plate"],
  ["Poney", "4 ans", "Casque fourni", "balades"], ["Cheval", "6 ans", "Au pas, avec un guide", "balades"], ["Calligraphie", "7 ans", "Il écrit son prénom", "mains"], ["Cuisine", "7 ans", "Compter 5 heures", "mains"], ["Bouée tractée", "8 ans", "Avec un adulte"], ["Baptême de plongée", "8 à 10 ans", "À l’aise dans l’eau"], ["Kitesurf", "12 ans", "Avec l’accord des parents", "ados"], ["Quad, jet-ski", "Passager", "Seul un adulte conduit"]],
  conseil="À confirmer|Ces âges changent d’une équipe à l’autre. Donne l’âge et la taille avant d’en parler aux enfants.")),
 p("bebe", "088@50,70", "Avec un bébé,", "De 0 à 2 ans", [
  c("Le matin, la plage", "Avant 10 h", "Une demi-heure les pieds dans l’eau suffit. Prends une plage devant ton hôtel : tu rentres vite pour la sieste.", "mahrez"),
  c("Une petite place de Houmt Souk", "En fin de matinée", "Un jus à l’ombre, un tour devant les boutiques, et tu repars quand il en a assez.", "hsouk"),
  c("Le Bourgo Mall", "L’après-midi", "Du frais, un sol plat et de la place pour la poussette. Dehors, les trottoirs sont rares et étroits : le porte-bébé est plus pratique.", "bourgo", "bourgomall")],
  "Garde bébé à l’ombre, jamais au soleil direct. Et demande à l’hôtel une photo du lit bébé."),
 p("trois", "l:hood-fresque-couleurs@50,50", "De 3 à 5 ans,", "Ils veulent tout toucher", [
  c("La Zone Famille de Twin Park", "Bourgo Mall", "Des cabanes, une piscine à balles, un labyrinthe et un petit toboggan. Toi, tu as un café juste à côté.", "twin"),
  c("Les tortues et les crocodiles", "Djerba Explore", "Ils peuvent les voir de près, et courir sur la grande place du village après.", "explore"),
  c("Les couleurs de Djerbahood", "Erriadh", "Demande-lui de trouver une porte bleue, un animal et un rond. À chaque trouvaille, il choisit la rue suivante.", "erriadh")],
  "Une seule sortie par jour, le matin. L’après-midi, la piscine leur suffit."),
 p("six", "k:poterie-de-guellala-18@50,45", "De 6 à 9 ans,", "Ils veulent faire eux-mêmes", [
  c("Faire un bol", "Guellala", "On met les mains dans l’argile et on essaie le tour. Vas-y au début du séjour : la pièce doit sécher et cuire plusieurs jours.", "guellala"),
  c("Le bateau pirate", "Port de Houmt Souk", "De la musique, des jeux, une baignade et un déjeuner sur le sable. Pour eux, c’est souvent la journée des vacances.", "port"),
  c("Le fort de Houmt Souk", "Face à la mer", "Un pont-levis, des couloirs et des remparts où ils peuvent marcher. Une heure, pas plus. Fermé le vendredi.", "fort")],
  "Pour les trampolines et les toboggans, demande la taille minimum avant de leur en parler.", nuit=True),
 p("dix", "253@50,55", "De 10 à 12 ans,", "Donne-leur une mission", [
  c("Chefs d’un matin", "Houmt Souk", "Le fort, le port, le marché central : ils choisissent l’ordre et l’endroit de la pause. Au marché, chacun achète une chose à goûter.", "marche"),
  c("Le jeu de piste de Ksar Ben Ayed", "Un palais du 18e siècle", "Une famille djerbienne restaure la maison de ses ancêtres. La visite se réserve : demande le jeu de piste pour les enfants.", "benayed"),
  c("Un cours de cuisine", "Chez une famille", "On prépare un couscous avec un adulte, puis on mange ensemble. Ils refont la recette à la maison. Écris-nous, on t’aide à trouver.")],
  "Le jeu du soir|Chacun envoie un message vocal de 30 secondes aux grands-parents pour raconter sa journée."),
 p("ados", "220@50,14", "Avec des ados,", "Laisse-les choisir", [
  c("Le kitesurf", "La lagune", "Une lagune sans vagues où on a pied partout : c’est un bon endroit pour débuter. Demande l’âge minimum à l’école.", "kite"),
  c("Un padel ou un foot", "Bourgo Arena", "Des terrains couverts et climatisés, ouverts jusqu’au soir. Le cinéma et les burgers sont dans le même centre.", "arena", "bourgo_arena_djerba"),
  c("Un concours photo", "Djerbahood", "Trois photos chacun : un détail, une fresque entière, un endroit où revenir. Le soir, vous votez. On demande avant de photographier les gens.", "erriadh"),
  c("Un goûter entre eux", "Gaïa, à Midoun", "Tiramisu, burgers, et des Djerbiens de leur âge. Installe-toi à une autre table, ils apprécieront.", "gaia", "gaia_stylish_fd")]),
 ("k:djerba-explore-04@50,40", "Deux enfants,", "Deux âges", dict(cle="rythmes", modele="reponses", lignes=[
  ("Un petit de 4 ans et une grande de 12 ans", "À Djerbahood, le petit cherche les animaux sur les murs, la grande fait les photos. Une seule promenade pour les deux."),
  ("L’un veut jouer, l’autre veut un film", "Au Bourgo Mall, un parent va à Twin Park, l’autre au cinéma. Rendez-vous au goûter."),
  ("Tu es seul avec eux", "Djerba Explore ou l’atelier de poterie : tout le monde fait la même chose, au même endroit."),
  ("Le petit fait encore la sieste", "Une sortie le matin tous ensemble. L’après-midi, un parent reste, l’autre emmène le grand au padel ou à cheval."),
  ("Ils se disputent le programme", "Chacun décide d’une journée. Et le dernier jour, on refait la sortie préférée.")])),
 p("explore", "k:djerba-explore-05@50,55", "Djerba Explore,", "Et ses crocodiles", [
  c("Le parc aux crocodiles", "Des centaines, au bord de l’eau", "Tu leur demandes combien ils en comptent ? Ils abandonnent vite. Il y a aussi des tortues et des iguanes.", "explore"),
  c("La maison djerbienne", "Djerba Heritage", "Une maison d’autrefois, une huilerie, un métier à tisser. Les enfants voient comment on vivait ici sans frigo ni robinet."),
  c("Le musée Lalla Hadria", "Pour les plus grands", "Des bijoux, des costumes, des céramiques. Garde-le pour la fin, s’ils ont encore envie.")],
  "Fermé le lundi. Visites de 9 h à 17 h. Le nourrissage n’a pas toujours lieu : ne le promets pas.", legende="Djerba Explore, à Midoun"),
 ("", "Quatre animaux", "À chercher sur l’île", dict(cle="animaux", modele="mosaique", tuiles=[
  ("k:djerba-explore-06@50,60", "La tortue", "À Djerba Explore, à l’ombre des palmiers. Qui a la plus grande carapace ?"), ("k:djerba-explore-12@50,50", "Le varan", "Un gros lézard, sur les rochers du même parc. Il ne bouge presque pas."),
  ("k:dauphins-04@50,50", "Le dauphin", "Au large, le matin. On ouvre l’œil, on ne promet rien."), ("k:dromadaires-13@50,60", "Le dromadaire", "Sur la plage. Une bosse ou deux ? À eux de compter.")], conseil="Le jeu|Chacun choisit un animal le matin. Le premier qui voit le sien choisit le goûter.")),
 p("fermes", "251@50,60", "Deux fermes,", "Que peu de gens connaissent", [
  c("La Ferme de Lotos", "Temlel, route de Tezdaïne", "Des animaux, des oiseaux, de vieux objets, et une collection de voitures et de motos anciennes. Les enfants regardent les animaux, et toi les moteurs. Appelle avant de venir : +216 23 221 206.", "lotos"),
  c("Valera Farm", "Oued Zbib, près d’Ajim", "Une ferme en permaculture, c’est-à-dire cultivée en suivant la nature. Bien pour un enfant qui demande d’où vient ce qu’il mange. Demande si vous pouvez visiter et ce qu’ils pourront faire : +216 29 846 856.", "valera", "valera_farm")],
  "Attends leur réponse avant d’en parler aux enfants. Sinon, il reste Djerba Explore."),
 p("jeux", "l:arena-padel@50,50", "Parcs de jeux,", "Trampolines et manèges", [
  c("Twin Park", "Bourgo Mall", "Une grande aire de jeux couverte : trampolines, piscine à balles, labyrinthe et jeux vidéo. Vas-y avant le dîner.", "twin"),
  c("Bah-Bah", "Houmt Souk", "Un petit parc pour les plus jeunes : des manèges, des petites voitures et des trampolines. Vas-y plutôt en fin de journée.", "bahbah"),
  c("Jump Zone", "Djerba Mall, à Midoun", "Le grand parc de trampolines, pour ceux qui veulent sauter pendant une heure. Chaussettes obligatoires.", "jump"),
  c("Bourgo Arena", "À côté du Bourgo Mall", "Foot, padel, basket, à l’intérieur et au frais. Réserve ton terrain.", "arena", "bourgo_arena_djerba"),
  c("L’Agora", "Le cinéma du Bourgo Mall", "Regarde la langue du film avant de les emmener : [[site:lagoradjerba.tn]].", "agora")],
  "Les horaires changent souvent : vérifie avant de partir.", nuit=True, legende="Bourgo Arena"),
 ("l:hood-fresque-phare@50,45", "La chasse au trésor", "De Djerbahood", dict(cle="chasse", modele="chasse", intro="Tu donnes le téléphone aux enfants. Ils ont une heure pour tout photographier.",
  liste=["Une porte bleue", "Un animal peint", "Un visage géant", "Une fresque autour d’une fenêtre", "Une fleur", "Un personnage inventé", "Un dessin qui fait rire", "Ta fresque préférée"], carte="erriadh",
  conseil="Pour finir|Chacun montre ses photos et on vote. Celui qui gagne choisit le goûter.")),
 ("k:houmt-souk-04@50,50", "La chasse au trésor", "De Houmt Souk", dict(cle="chasse2", modele="chasse", intro="Dans les petites rues, chacun son tour est le guide.",
  liste=["Une porte à clous", "Une enseigne en arabe", "Un panier tressé", "Une arcade blanche", "Un tapis suspendu", "Une barque bleue", "Un chat qui dort", "L’odeur des épices"], carte="hsouk", conseil="Pour gagner|Trouve une chose que les autres n’ont pas vue. Et on ne photographie pas les gens sans demander.")),
 p("guellala", "k:poterie-de-guellala-20@50,55", "Un matin,", "Chez les potiers de Guellala", [
  c("L’atelier", "Pour les mains", "Un potier prépare l’argile, montre le geste, puis c’est leur tour. Chez Mjahed Faouzi, les enfants sont acceptés. Réserve avant.", "mjahed"),
  c("Le musée", "Tout en haut du village", "Des scènes de mariage, de pêche et de cuisine, avec des personnages en costume. Chacun choisit un objet et invente à quoi il sert, puis on lit la réponse.", "musee"),
  c("Le café du musée", "En terrasse", "Une terrasse avec vue. Une bonne pause avant de repartir.", "musee")],
  "Demande quand la pièce sera prête. Si c’est après ton départ, garde une photo d’eux avec leur bol."),
 p("mains", "k:djerba-explore-13@60,40", "Leur souvenir,", "Ils le fabriquent", [
  c("Écrire son prénom en arabe", "Houmt Souk, dès 7 ans environ", "Le calligraphe taille un roseau, prépare l’encre, et l’enfant repart avec sa feuille. Deux heures au calme, à l’ombre.", "hsouk"),
  c("Cuisiner un couscous", "Erriadh, dès 7 ans environ", "On achète les légumes au marché, on cuisine, on mange. Il pliera sa première brik. Préviens pour les allergies.", "erriadh"),
  c("Le henné", "Un petit dessin sur la main", "Demande du henné naturel, brun. Refuse le « henné noir » : il peut brûler la peau.")],
  "Réserve deux ou trois jours avant, et donne l’âge des enfants."),
 p("plages", "k:plages-16@50,60", "Quelle plage", "Avec des enfants ?", [
  c("Sidi Mehrez", "Nord-est", "La plus simple : large, en pente douce, avec des parasols à louer et de quoi manger.", "mahrez"),
  c("La Séguia et Sidi Yati", "Côte est", "Le même sable, un peu plus tranquille par endroits. Bien pour les châteaux et les longues marches.", "seguia"),
  c("Aghir", "Sud-est", "Une eau claire et peu profonde, et moins de monde. Peu de services : emporte l’eau et le parasol.", "aghir")],
  "Un adulte surveille, sans téléphone. Quand il s’arrête, il le dit à l’autre."),
 p("mer", "l:holiday-bateau-pirate@50,45", "Pirates, dauphins", "Et toboggans", [
  c("Le bateau pirate", "Vers Ras Rmel", "Six à sept heures avec les trajets, la baignade et le déjeuner. C’est joyeux et bruyant. Si ton enfant n’aime pas le bruit, prends un petit bateau.", "port"),
  c("La sortie dauphins", "En petit bateau", "On les cherche au large, le matin de préférence. On n’en voit pas à chaque fois : préviens les enfants.", "port"),
  c("Aqua Park Le Pirate", "Zone touristique", "Des toboggans, une piscine à vagues et un bateau pirate dans l’eau. On peut y aller sans dormir à l’hôtel voisin.", "pirate", saison=True)],
  "Avant de réserver|Ombre, toilettes, gilets à leur taille : demande. Et fais préciser ce qui est compris.", nuit=True),
 ("", "Chevaux, dromadaires,", "Et flamants", dict(cle="balades", modele="mosaique", tuiles=[
  ("l:holiday-cavaliers-coucher@50,60", "À cheval", "Ranch Adada à Aghir, ou les Galops du Sud à Sidi Jmour. On peut débuter."),
  ("k:dromadaires-14@50,60", "À dromadaire", "Au pas, au bord de l’eau. Les plus petits montent avec un adulte."),
  ("D292@50,60", "En calèche", "Tout le monde est assis, même grand-père. Demande un trajet court."),
  ("039@50,50", "Voir les flamants", "L’hiver, vers Ras Rmel. On regarde de loin, avec des jumelles.")], conseil="Pour un premier cheval|Il existe une initiation avec poney dès 4 ans, casque fourni. Écris-nous : [[ig:visitedjerba]].")),
 p("manger", "k:table-djerbienne-02@50,60", "On mange où ?", "Chacun son plat", [
  c("Baba Slim Burger", "Corniche de Houmt Souk", "Le pain et les steaks sont faits sur place. Même les parents en reprennent.", "slim", "babaslim619"),
  c("Good Times et Chicky’s", "Bourgo Mall", "Pizza pour l’un, poulet croustillant pour l’autre, et les jeux à côté.", "bourgo", "bourgomall"),
  c("Essofra", "Houmt Souk", "Pour leur faire goûter le couscous et la brik dans une petite adresse de famille.", "essofra"),
  c("Fresco ou Finesse", "Pour le goûter", "Des glaces maison chez Fresco, et une boîte de gâteaux de Finesse pour la plage.", "fresco")],
  "Dis « sans harissa » en commandant. En tunisien : « mouch harr », pas piquant."),
 p("dormir", "179@50,60", "On dort où", "Avec des enfants ?", [
  c("Club Med La Douce", "Avec un bébé", "Des clubs dès 4 mois. Les plus grands ont aussi le leur.", "clubmed"),
  c("Iberostar Waves Mehari", "De 4 à 12 ans", "Un club par âge, le Star Camp, une piscine enfants avec jeux d’eau, et une piscine intérieure l’hiver.", "ibero"),
  c("Djerba Aqua Resort", "Pour les toboggans", "Une piscine à toboggans, et Le Pirate juste à côté. L’été seulement.", "aqua"),
  c("Fiesta Beach", "Directement sur la plage", "Un toboggan, une piscine intérieure et des chambres familiales.", "fiesta"),
  c("Djerba Plaza", "Plus calme", "Un club enfants, des lits bébé, et la thalasso pour les parents.", "plaza", "djerbaplaza")],
  "Demande une chambre loin de la scène, et si la porte entre deux chambres est garantie."),
 p("pluie", "k:table-djerbienne-07@50,40", "Il pleut,", "On fait quoi ?", [
  c("Tout au même endroit", "Bourgo Mall", "Twin Park, un déjeuner et un film à L’Agora. Tu gares la voiture une seule fois.", "bourgo", "bourgomall"),
  c("Une heure de trampoline", "Jump Zone, à Midoun", "Pour ceux qui tournent en rond depuis le petit-déjeuner.", "jump"),
  c("Un atelier de poterie", "Guellala", "Demande un atelier couvert. Le musée est dans le même village.", "guellala"),
  c("Le musée Lalla Hadria", "Djerba Explore", "Il est couvert. S’il s’arrête de pleuvoir, les crocodiles sont juste à côté.", "explore"),
  c("Un goûter qui dure", "Gaïa, à Midoun", "Un chocolat chaud, un jeu de cartes, et l’après-midi passe.", "gaia", "gaia_stylish_fd")],
  "La pluie s’arrête souvent vite ici. Regarde le ciel avant d’annuler ta journée.", nuit=True),
 p("chaud", "k:plages-17@50,14", "Il fait trop chaud,", "On va où ?", [
  c("Tôt le matin", "Avant 11 h", "La plage, le marché ou Djerbahood. Après, les rues n’ont presque plus d’ombre.", "erriadh"),
  c("À l’heure du déjeuner", "Au frais", "L’huilerie Fsili est creusée sous la terre : il y fait plus frais, et les enfants aiment descendre. Fermée le lundi.", "fsili"),
  c("L’après-midi", "Climatisation ou sieste", "Le cinéma, un terrain couvert à Bourgo Arena, ou simplement la chambre.", "arena", "bourgo_arena_djerba"),
  c("Après 17 h", "On ressort", "La plage est plus agréable, puis une glace à Houmt Souk quand la ville se réveille.", "hsouk")],
  "Fais-les boire souvent, même sans soif. S’il devient mou ou a mal à la tête : à l’ombre, au frais, et appelle un médecin."),
 p("desert", "l:depart-dromadaires@50,60", "Le désert,", "Avec des enfants ?", [
  c("Avant 6 ans", "Attends un peu", "Il y a beaucoup de route. Une balade à dromadaire sur la plage leur plaira autant."),
  c("Dès 6 ans", "Matmata", "Des maisons creusées dans la terre, comme dans La Guerre des étoiles. C’est le plus facile à faire dans la journée."),
  c("Avec des grands", "Douz ou Ksar Ghilane", "Les dunes et une nuit sous la tente. Dors sur place : l’aller-retour dans la journée est trop long.")],
  "Demande le programme écrit : heures de route, pauses, et un siège auto pour chaque enfant.", nuit=True),
 ("k:plages-15@50,60", "Une semaine,", "À leur rythme", dict(cle="semaine", modele="reponses", lignes=[
  ("Jour 1 : on pose les valises", "La plage devant l’hôtel. Chacun choisit une envie page 2."), ("Jour 2 : Guellala", "L’atelier de poterie et le musée. La pièce a le temps de sécher."),
  ("Jour 3 : Djerba Explore", "Les crocodiles le matin, la piscine l’après-midi. Pas un lundi."), ("Jour 4 : la ville", "Le fort et le marché, puis la chasse au trésor à Djerbahood. Une glace pour finir."),
  ("Jour 5 : la mer", "Le bateau pirate, si le vent est d’accord. Rien d’autre ce jour-là."), ("Jour 6 : une ferme ou les jeux", "Lotos ou Valera si elles t’ont répondu. Sinon, Twin Park et un film."),
  ("Jour 7 : on recommence", "La sortie préférée des enfants. Puis les poteries à récupérer."), ("Seulement trois jours ?", "Garde le jour 3, le jour 4 et une journée de plage.")])),
 p("soir", "204@50,2", "Après le dîner,", "On sort encore ?", [
  c("Une glace à Houmt Souk", "Fresco", "Un tour dans la vieille ville, une glace, et on rentre. L’été, les petits Djerbiens sont dehors tard aussi.", "fresco"),
  c("La place de Djerba Explore", "Midoun", "Pas de voitures : ils courent, tu bois ton café. Le village ferme à 22 h.", "explore"),
  c("Le coucher du soleil", "Sidi Jmour", "Des rochers, de l’eau peu profonde et le soleil qui descend dans la mer. Prends un pique-nique et un pull.", "jmour"),
  c("Un film à L’Agora", "Bourgo Mall", "Burger d’abord, film ensuite.", "agora")],
  "Fais appeler ton taxi de retour avant la fin du dîner.", nuit=True),
 ("k:djerbahood-03@50,45", "Le passeport", "Du petit explorateur", dict(cle="passeport", modele="chasse", intro="À cocher pendant les vacances. Huit cases, et il gagne son diplôme.",
  liste=["J’ai vu un crocodile", "J’ai trouvé un animal peint", "J’ai rencontré un potier", "J’ai goûté un plat tunisien", "J’ai dit trois mots en tunisien", "J’ai vu un bateau de pêche", "J’ai regardé le soleil se coucher", "J’ai fabriqué mon souvenir"], carte="", conseil="Trois mots|« Aslema » pour bonjour, « aychek » pour merci, « bislema » pour au revoir.")),
 ("k:couchers-de-soleil-10@50,50", "Diplôme", "De petit explorateur", dict(cle="diplome", modele="diplome", texte="A rempli les huit missions de son passeport et connaît maintenant Djerba mieux que ses parents.", bas="Fais une capture d’écran, écris son prénom dessus et envoie-la à ses grands-parents.")),
 ("k:aeroport-08@50,55", "Avant de partir,", "À garder sous la main", dict(cle="pratique", modele="reponses", nuit=True, lignes=[
  ("Le siège auto", "Les taxis n’en ont pas, en général. Apporte le tien, ou demande-le par écrit à ton chauffeur ou au loueur."), ("Le sac du matin", "De l’eau, un chapeau, de la crème solaire, un change, des chaussettes pour les trampolines."),
  ("La pharmacie", "Il y en a une de garde la nuit. Demande à la réception laquelle, et appelle avant d’y aller."), ("Les urgences", "SAMU : 190. Police : 197. Pompiers : 198."),
  ("Une photo utile", "L’entrée de ton hôtel, avec son nom. Si tu te perds, tu la montres au taxi."), ("Une allergie", "Fais-la écrire en arabe et montre-la en cuisine. On peut t’aider : écris-nous.")]))]
ENV = dict(contact=("Vos enfants", "Ont aimé quoi ?", "Dis-nous leur âge et leur endroit préféré : ça aidera d’autres parents. Une info a changé ? Dis-le-nous aussi.", ["Ce soir, on fait quoi ?", "Toutes les activités à Djerba", "Djerba avec un bébé", "Djerba avec tes ados", "Trois jours à Djerba", "Tout Djerba, dans un seul guide"]),
 envies_titre=("Aujourd’hui,", "Ils ont envie de quoi ?"))
CHAPITRES = [("", "De 0 à 17 ans,", "Quoi faire à chaque âge"), ("", "Crocodiles, fermes,", "Et chevaux"), ("", "Parcs de jeux, manèges,", "Et cinéma"), ("", "Deux chasses au trésor,", "Et un diplôme"), ("", "Les plages,", "Et le bateau pirate"), ("", "Où manger,", "Et où dormir"), ("", "Pluie ou chaleur,", "Les solutions"), ("", "Une semaine,", "Déjà organisée")]
