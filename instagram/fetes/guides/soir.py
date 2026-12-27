"""Guide SOIR : textes. Mise en page dans magazine.py. Regles du proprietaire (27/12/2026) : aucun montant, aucune annee, aucun evenement ponctuel, aucun telephone, aucun artiste cite.
Chaque adresse dit pourquoi y aller, avec sa carte et son compte Instagram quand il est identifie. Verifications et sources : SOIR-SOURCES.md"""
Q = {   # recherche Google Maps de chaque lieu
 "jmour": "33.8314,10.7481", "ajim": "Port d'Ajim, Djerba", "port": "Port de Houmt Souk, Djerba", "hsouk": "Houmt Souk centre, Djerba", "erriadh": "Djerbahood, Erriadh, Djerba", "explore": "Djerba Explore, Midoun", "zone": "Zone touristique, Midoun, Djerba", "midoun": "Midoun, Djerba", "mezraya": "Plage Sidi Mehrez, Djerba", "aghir": "Aghir, Djerba", "guellala": "Guellala, Djerba",
 "essofra": "Restaurant Essofra, Houmt Souk, Djerba", "hassine": "Restaurant Dar Hassine, Houmt Souk, Djerba", "baccar": "Restaurant Baccar, Houmt Souk, Djerba", "fatroucha": "Restaurant Fatroucha, Midoun, Djerba",
 "dhiafa": "Dar Dhiafa, Erriadh, Djerba", "fondouk": "El Fondouk, Houmt Souk, Djerba", "azur": "Villa Azur Djerba, Sidi Mehrez", "haroun": "Restaurant Haroun, Houmt Souk, Djerba", "dreams": "Dreams restaurant, Guellala, Djerba", "marin": "Le Petit Marin, Sidi Jmour, Djerba", "hadhria": "Restaurant Lella Hadhria, Djerba", "sealounge": "Plaza Sea Lounge, Djerba Plaza",
 "golf": "Djerba Golf Club, Midoun", "vega": "Vega Bar Festif, Djerba", "casino": "Grand Casino de Djerba", "slim": "Baba Slim Burger, Houmt Souk, Djerba", "kuge": "Le Kugé Pizzeria, Midoun, Djerba", "pappa": "Pappagallo, Houmt Souk, Djerba", "crousty": "Crousty Street Djerba, Bourgo Mall", "number": "Café Restaurant Number One, Midoun, Djerba",
 "gaia": "Gaïa Stylish Coffee & Food, Midoun, Djerba", "diva": "La Diva Coffee Lounge, Midoun, Djerba", "fresco": "Fresco Gelato, Houmt Souk, Djerba", "zig": "ZigZag Djerba, avenue Abdelhamid El Kadhi, Houmt Souk", "finesse": "Pâtisserie Finesse de l'île, Djerba",
 "chich": "Chichkhan, Djerba", "majless": "El Majless, Midoun, Djerba", "plaza": "Djerba Plaza Thalasso & Spa", "tavla": "Jardins de Toumana, Midoun, Djerba", "sunset": "Sunset Beach Bar, Sidi Mehrez, Djerba", "radisson": "Radisson Blu Palace Resort, Djerba", "boho": "Boho Beach Djerba, Aghir", "muja": "Mùja Beach, hôtel Palm Beach, Djerba",
 "taverne": "Taverne Djerba", "moon": "The Moon Club, Djerba", "osiris": "Osiris Club, hôtel Djerba Resort, Djerba", "bolero": "Bolero Djerba, hôtel Ksar Djerba", "agora": "L'Agora Djerba, cinéma", "bourgo": "Bourgo Mall, Djerba", "twin": "Twin Park, Bourgo Mall, Djerba"}
def c(nom, ou, texte, carte, insta="", saison=False): return dict(nom=nom, ou=ou, texte=texte, carte=carte, insta=insta, saison=saison)
def p(cle, photo, a, b, cartes, conseil="", nuit=False, legende="", intro=""): return (photo, a, b, dict(cle=cle, cartes=cartes, conseil=conseil, nuit=nuit, legende=legende, intro=intro))
ENVIES = [
 ("Voir le soleil se coucher", "Sidi Jmour", "couchers"), ("Une promenade", "Houmt Souk ou Erriadh", "promenade"), ("Un dîner tunisien", "Essofra ou Baccar", "tunisien"),
 ("Un dîner à deux", "Dar Dhiafa ou El Fondouk", "adeux"), ("Manger au bord de l’eau", "Lella Hadhria ou Haroun", "mer"), ("Un dîner festif", "Golf Club ou Vega", "festif"),
 ("Un burger, une pizza", "Baba Slim ou Le Kugé", "pouce"), ("Un café et un dessert", "Gaïa ou La Diva", "cafe"), ("Une glace", "Fresco Gelato", "cafe"),
 ("Un thé, décor oriental", "Chichkhan ou El Majless", "the"), ("Un verre en hauteur", "Rooftop Plaza ou La Tavla", "rooftop"), ("Un verre sur la plage", "Sunset ou BluWhite", "plage"),
 ("Une fête sur la plage", "Boho ou Mùja", "plage"), ("Une soirée pub", "Djerba Irish Pub", "bars"), ("Danser", "The Moon ou Osiris", "danser"), ("Un film", "L’Agora", "spectacle"), ("Sortir avec les enfants", "Bourgo Mall", "enfants")]
PAGES = [
 ("", "Où aller,", "La carte des sorties", dict(cle="carte", modele="carte", zones=[
  ("Houmt Souk", 235, 42, "hsouk", "Tables et cafés", "o"), ("Sidi Mehrez", 414, 42, "mezraya", "Bars de plage", "n"), ("Zone touristique", 521, 150, "zone", "Rooftops et clubs", "e"),
  ("Bourgo Mall", 428, 134, "bourgo", "Cinéma et jeux", "s"), ("Midoun", 455, 205, "midoun", "Pizzas et cafés", "s"), ("Aghir", 505, 283, "aghir", "Beach club", "e"),
  ("Erriadh", 235, 157, "erriadh", "Fresques, dîner", "s"), ("Guellala", 247, 345, "guellala", "Table et mer", "s"), ("Sidi Jmour", 46, 134, "jmour", "Coucher de soleil", "e")])),
 p("couchers", "l:ddjerba-coucher-crique@70,60", "Le coucher du soleil,", "Côté ouest", [
  c("Sidi Jmour", "Côte ouest", "Le meilleur choix si tu n’en fais qu’un : ici, le soleil se couche vraiment dans la mer. Une petite mosquée blanche, des rochers, presque aucune construction.", "jmour"),
  c("Le port d’Ajim", "Sud-ouest", "Tu regardes les barques et les pêcheurs pendant que la lumière baisse. Bon choix si tu reviens du bac ou d’une journée dans le Sud.", "ajim"),
  c("Le port de Houmt Souk", "Nord", "Pas besoin de voiture si tu dors en ville. Tu marches sur le port au milieu des bateaux, puis tu vas dîner à deux pas.", "port")],
  "La zone des hôtels regarde l’est : là-bas, la mer, c’est pour le lever du soleil."),
 ("", "Le coucher du soleil,", "À vivre autrement", dict(cle="autrement", modele="mosaique", tuiles=[
  ("l:holiday-cavaliere-coucher@50,60", "À cheval", "Au pas sur le sable, à Sidi Jmour. Possible si tu n’es jamais monté : dis ton niveau avant."),
  ("l:holiday-catamaran-coucher@50,60", "En catamaran, en saison", "Le soleil descend et tu le regardes depuis le pont, au milieu de la mer. Prends un pull."),
  ("258@50,70", "En quad", "Des pistes entre les palmiers, puis une pause face au ciel orange. Le plus amusant entre amis."),
  ("l:holiday-bateau-coucher@50,45", "En bateau", "Une balade en mer sur un grand bateau en bois. Facile avec des enfants.")], conseil="On t’aide à réserver|Écris-nous sur [[ig:visitedjerba]] avec ta date et ton hôtel. Les sorties dépendent du vent.")),
 p("promenade", "204@50,2", "On marche un peu,", "Sans programme", [
  c("Houmt Souk", "La vieille ville", "C’est là que les Djerbiens sortent le soir. Tu passes sous les arcades, tu choisis une place, tu commandes un thé et tu regardes les gens passer.", "hsouk"),
  c("Erriadh", "Le village de Djerbahood", "Des fresques à chaque coin de rue, et le calme qui revient en fin de journée. Viens avant la nuit pour bien les voir, puis reste pour un thé.", "erriadh"),
  c("Djerba Explore", "Route touristique de Midoun", "Un village piéton avec des boutiques et des cafés, facile avec une poussette. Le village reste ouvert le soir, mais pas le musée ni les crocodiles. Fermé le lundi.", "explore")],
  "Les boutiques ferment avant les cafés. Commence par la promenade, dîne ensuite.", nuit=True),
 p("tunisien", "l:ontt-riz@50,55", "Un vrai dîner tunisien,", "Comme à la maison", [
  c("Essofra", "Houmt Souk", "Une petite adresse de famille, avec une cuisine qui ressemble à celle de la maison. Brik, couscous, méchoui. Pas d’alcool.", "essofra"),
  c("Dar Hassine", "Houmt Souk", "Une maison ancienne en bleu et blanc. On y va pour le couscous et le poisson grillé, et pour l’accueil de Hassine, qui donne de bons conseils sur l’île.", "hassine"),
  c("Baccar", "Houmt Souk", "Ouvert en 1957, tenu par la quatrième génération. L’adresse à choisir si tu veux goûter plusieurs plats tunisiens sans te tromper.", "baccar"),
  c("Fatroucha", "Midoun", "La brik bien croustillante et les seiches à l’ail. Pratique si ton hôtel est côté Midoun et que tu ne veux pas traverser l’île.", "fatroucha")],
  "À goûter une fois|Le rouz jerbi, le riz de Djerba cuit à la vapeur avec des herbes et de la viande."),
 p("adeux", "l:daroomi-table-nuit@50,70", "Une soirée à deux,", "Dans un beau décor", [
  c("Dar Dhiafa", "Erriadh", "Des patios, des coupoles et des murs blancs. Tu dînes dehors ou près de la piscine, loin du bruit, puis tu marches dans le village des fresques.", "dhiafa", "dar_dhiafa"),
  c("El Fondouk", "Houmt Souk", "Une auberge de marchands du 17e siècle. Tu dînes dans le patio, sous la verrière, ou dans une petite loge à l’étage, rien que pour vous.", "fondouk", "elfondoukdjerba"),
  c("Villa Azur", "Sidi Mehrez", "Une terrasse face à la mer, du poisson et des fruits de mer. Bien pour un anniversaire de couple sans aller jusqu’à Houmt Souk.", "azur", "hotelvillaazur")],
  "Dis que c’est pour une occasion, et demande la table la plus calme.", nuit=True),
 p("mer", "l:dreams-plage@50,60", "Une table,", "Au bord de l’eau", [
  c("Lella Hadhria", "À la plage", "Du poisson, des fruits de mer et des plats tunisiens, les pieds presque dans le sable.", "hadhria"),
  c("Haroun", "Port de Houmt Souk", "Ouvert depuis 1971. Le soir, demande une table sur le bateau : c’est pour ça qu’on y va. Pêche du jour, poulpe, langouste.", "haroun"),
  c("Dreams", "Guellala", "Poisson du jour et recettes d’ici, servis dans la vaisselle en argile du village. Tu vois la mer et le golfe de Boughrara.", "dreams", "reves.guellala"),
  c("Le Petit Marin", "Sidi Jmour", "Des tables en bois à quelques mètres de l’eau et du poisson grillé. Arrive avant le coucher du soleil.", "marin"),
  c("Plaza Sea Lounge", "Djerba Plaza", "Fruits de mer et cuisine d’ici, sur la plage de l’hôtel. L’ambiance reste calme.", "sealounge", "djerbaplaza", True)],
  "Hors saison, demande si la cuisine sert le soir avant de prendre la route.", legende="La plage de Dreams, à Guellala"),
 p("festif", "l:daroomi-buffet@50,45", "Un dîner,", "Et la soirée continue", [
  c("Djerba Golf Club", "Midoun", "Tu pensais qu’on y venait seulement pour jouer ? Le soir, le club-house devient un restaurant avec vue sur le parcours, des cocktails et des groupes en live. Viens au coucher du soleil, reste pour la musique.", "golf", "djerbagolfclub"),
  c("Vega", "Zone touristique", "Manger, boire un verre et danser sans changer d’endroit. Tapas et plats méditerranéens en terrasse, puis DJ ou live, avec des tubes français et arabes.", "vega", "vegadjerba"),
  c("Le Grand Casino", "Zone touristique", "Tu peux venir sans jouer. Dîner élégant au restaurant El Ferida, puis le Primavera Lounge. L’été, la fête passe au bord de la piscine.", "casino")],
  "Viens tôt pour manger au calme, plus tard si tu veux surtout l’ambiance.", nuit=True),
 p("pouce", "", "Vite et bon,", "Burgers, pizzas, poulet", [
  c("Baba Slim Burger", "Corniche de Houmt Souk", "Le pain est fait sur place, les steaks aussi. Si tu veux un seul burger pendant ton séjour, commence par là.", "slim", "babaslim619"),
  c("Le Kugé", "Midoun, route du Phare", "Des pizzas napolitaines au feu de bois et des panuozzi, de gros sandwichs en pâte à pizza.", "kuge"),
  c("Pappagallo", "Houmt Souk et Midoun", "La table italienne la plus connue de l’île. Des portions généreuses et de vrais produits italiens, bien quand chacun veut un plat différent.", "pappa", "il_pappagallo_houmt_souk"),
  c("Crousty Street", "Bourgo Mall", "Du poulet croustillant, bien chaud, juste avant ou après le cinéma.", "crousty", "croustystreetdjerba"),
  c("Number One", "Midoun", "Du poulet mariné et grillé, rapide et sans chichi, pour les jours où tu as juste faim.", "number")], nuit=True),
 p("cafe", "194@50,72", "Un café, un dessert,", "Et pas d’alcool", [
  c("Gaïa", "Midoun, rond-point Rendez-vous", "Tu viens pour un café et tu repars après un tiramisu ou un burger. Moderne, animé, et les Djerbiens y vont aussi.", "gaia", "gaia_stylish_fd"),
  c("La Diva", "Midoun, face à Djerba Explore", "Un salon sans alcool, chic et familial. Le bon choix pour un dessert tranquille ou un anniversaire à trois générations.", "diva", "diva.coffee.lounge.restaurant"),
  c("Fresco Gelato", "Houmt Souk et Midoun", "Des glaces faites maison, pas trop sucrées, et des yaourts glacés. Goûte le parfum mojito.", "fresco"),
  c("ZigZag", "Houmt Souk", "La gaufre à bulles garnie de glace, les crêpes et les milk-shakes. Les enfants vont adorer.", "zig"),
  c("Finesse de l’île", "Midoun", "Un chef passé par le Cordon Bleu : gâteaux tunisiens, macarons, glaces à l’italienne. Prends une boîte pour l’hôtel.", "finesse")]),
 p("the", "242@50,62", "Thé, chicha,", "Et on s’installe", [
  c("Chichkhan", "À côté du Bourgo Mall", "Des lanternes, des boiseries, des coins différents où s’asseoir. Thé à la menthe, café turc, chicha, et parfois de la musique orientale en live. On y va aussi en famille.", "chich"),
  c("El Majless", "Midoun, rond-point Meninx", "Un décor oriental, le thé, la chicha, et certains soirs un DJ. Choisis-le si tu veux du monde autour de toi.", "majless"),
  c("La Doukkana", "Djerba Plaza", "Le café maure de l’hôtel : thé à la menthe, café turc et petits gâteaux d’ici.", "plaza", "djerbaplaza", True),
  c("El Fondouk", "Houmt Souk", "Pour un thé et une pâtisserie sous la verrière, même si tu ne dînes pas là.", "fondouk", "elfondoukdjerba")]),
 p("rooftop", "l:toumana-piscine@50,60", "Plus haut,", "Rooftops et lounges", [
  c("Rooftop Plaza", "Djerba Plaza, dernier étage", "D’un côté la palmeraie, au loin la mer. Des cocktails, une petite carte, un salon à l’intérieur s’il y a du vent. Pour toi si tu veux t’habiller un peu.", "plaza", "djerbaplaza", True),
  c("La Tavla", "Jardins de Toumana, Midoun", "Un toit-terrasse ouvert à tous, même si tu dors ailleurs. Vue sur les jardins et la mer, tapas, cocktails et soirées en musique en saison.", "tavla", "jardindetoumana"),
  c("Le Corail", "Djerba Plaza", "Le plan pour les soirs de vent ou d’hiver : lumière douce, cocktails et musique, à l’intérieur.", "plaza", "djerbaplaza")],
  "Arrive une heure avant le coucher du soleil : c’est là que les bonnes tables partent.", legende="Les Jardins de Toumana, le soir"),
 p("plage", "095@50,62", "Les pieds dans le sable,", "Du verre à la fête", [
  c("Sunset Beach", "Plage de Sidi Mehrez", "Le plus décontracté : une bière, une pizza, un billard face à la mer. Et les grands matchs sur écran.", "sunset", "sunsetdjerba", True),
  c("BluWhite", "Plage du Radisson Blu", "Un décor moderne, plus calme, plus chic. Pour un cocktail à deux et quelque chose à grignoter.", "radisson", saison=True),
  c("Boho Beach", "Aghir", "Une déco bohème, la plage l’après-midi, puis un concert ou un DJ le soir.", "boho", "boho_beach_djerba", True),
  c("Mùja Beach", "Hôtel Palm Beach", "Celui qui fait le plus la fête : les DJ commencent dès l’après-midi. Pour un groupe d’amis.", "muja", saison=True)],
  "Ces plages vivent surtout l’été. Regarde leur story du jour avant de partir.", nuit=True),
 p("bars", "", "Un verre,", "Entre pub et tapas", [
  c("Djerba Irish Pub", "Radisson Blu", "Du bois, une ambiance de pub et les matchs à l’écran. Tu peux venir seul : au comptoir, on parle vite avec quelqu’un.", "radisson"),
  c("La Taverne", "Zone touristique", "Des tapas à partager, puis la musique monte peu à peu : karaoké, chanteurs, soirées jazz ou soul. Le bon choix quand la moitié du groupe a faim et l’autre veut sortir.", "taverne", "latavernedjerba"),
  c("Flamingo Lounge", "Radisson Blu", "Le bar lounge de l’hôtel, pour s’asseoir et parler. Il passe aussi les grands matchs. À ne pas confondre avec l’hôtel Flamingo Beach.", "radisson")],
  "À savoir|L’alcool est autorisé dès 18 ans, dans les bars, hôtels et restaurants qui en servent. Dans la rue et sur la plage publique, non."),
 p("danser", "l:osiris@50,42", "On danse,", "Jusqu’à tard", [
  c("The Moon", "Zone touristique, Midoun", "Le club pour danser vraiment : tubes, house et sons orientaux, avec une grosse installation lumière.", "moon"),
  c("Osiris", "Hôtel Djerba Resort", "Un coin lounge pour parler et une piste pour danser. L’été, tout se passe en terrasse, à l’air libre.", "osiris", "osirisclubdjerba"),
  c("Boléro", "Hôtel Ksar Djerba", "Un cabaret : tu dînes ou tu prends un verre devant des chanteurs et des musiciens tunisiens. Le choix à faire si tu ne connais que les tubes de l’hôtel.", "bolero"),
  c("L’Écume", "Djerba Plaza", "La discothèque de l’hôtel, avec des soirées à thème. Pratique si tu dors à côté.", "plaza", "djerbaplaza", True)],
  "Avant minuit, c’est souvent vide. Demande si c’est ouvert ce soir, et la tenue : évite short et tongs.", nuit=True, legende="Osiris Club"),
 p("spectacle", "l:daroomi-danse@50,55", "Un film,", "Ou un spectacle", [
  c("L’Agora", "Ouled Amor", "Le cinéma du Bourgo Mall. Des films tunisiens et internationaux, et des festivals dans l’année. Vérifie la langue de la séance sur [[site:lagoradjerba.tn]].", "agora"),
  c("Une soirée djerbienne", "Hôtels et restaurants", "Tambours, gasba, danseurs en habit blanc : si ton hôtel ou ton restaurant annonce une soirée folklorique, vas-y une fois. Demande à la réception quel soir.", ""),
  c("Un spectacle en plein air", "Midoun et Houmt Souk", "L’été, les amphithéâtres accueillent des concerts et des humoristes, souvent en tunisien, parfois en français.", "")],
  "On publie les soirées de la semaine en story sur [[ig:visitedjerba]]."),
 p("enfants", "l:explore-place@50,60", "Avec les enfants,", "Tout le monde est content", [
  c("Twin Park", "Bourgo Mall", "Cabanes, trampolines, piscine à balles et jeux vidéo. Vas-y avant le dîner, ça ferme tôt. Prends des chaussettes.", "twin"),
  c("Bourgo Mall", "Ouled Amor", "Jeux, burgers et cinéma au même endroit, à l’abri. Notre premier choix quand il pleut ou qu’il y a du vent.", "bourgo", "bourgomall"),
  c("Djerba Explore", "Route touristique de Midoun", "Une grande place sans voitures : ils courent, toi tu bois ton café assis. Fermé le lundi.", "explore"),
  c("Une glace à Houmt Souk", "Fresco ou ZigZag", "Une gaufre à bulles, puis un tour de la vieille ville. Simple, et ils s’en souviennent.", "zig")],
  "L’été, ici, les enfants se couchent tard : tu ne seras pas les seuls dehors.", legende="La place de Djerba Explore"),
 ("", "Ta soirée,", "Déjà prête", dict(cle="prog1", modele="programmes", progs=[
  ("En amoureux", ["Sidi Jmour pour le coucher du soleil", "Dîner à Dar Dhiafa", "Un tour dans les rues de Djerbahood", "Un dernier verre à La Tavla"]),
  ("Entre amis", ["Un verre à Sunset Beach", "Dîner au Golf Club ou à Vega", "The Moon ou Osiris, selon ce qui est ouvert"]),
  ("Avec les enfants", ["Twin Park avant le dîner", "Burger ou poulet au Bourgo Mall", "Un film à L’Agora, ou une glace"])], conseil="Quand tu changes de coin, garde le même taxi pour la soirée, avec le prix fixé avant de partir.")),
 ("", "Trois autres soirées,", "Déjà prêtes", dict(cle="prog2", modele="programmes", progs=[
  ("Sans alcool", ["Une promenade à Midoun ou à Houmt Souk", "Dîner chez Essofra", "Un dessert à La Diva ou à Gaïa", "Un thé au Chichkhan"]),
  ("Comme un Djerbien", ["Les ruelles de Houmt Souk en fin de journée", "Le patio d’El Fondouk", "Poisson grillé chez Dar Hassine ou au port", "Un thé dehors, sur une place"]),
  ("Il pleut, il y a du vent", ["Un film à L’Agora", "Dîner au Bourgo Mall", "Un thé au chaud, au Chichkhan juste à côté"])], conseil="Tu hésites|Dis-nous avec qui tu viens et où tu dors : [[ig:visitedjerba]].")),
 ("", "Un cas précis,", "On te répond", dict(cle="etsi", modele="reponses", lignes=[
  ("En solo", "Un café sur une place de Houmt Souk, puis l’Irish Pub si tu veux parler."), ("Voir un match", "Irish Pub, Sunset Beach, La Taverne ou le Golf Club."), ("Un anniversaire", "La Diva en famille, une loge d’El Fondouk en petit groupe, Vega pour faire la fête."),
  ("Un EVJF", "Mùja ou Boho l’été, puis Osiris. Hors saison, dîner à La Taverne puis The Moon."), ("Très tard", "La zone touristique : les clubs et le Grand Casino."),
  ("C’est le ramadan", "Presque tout ouvre après le coucher du soleil. Les cafés sont pleins tard, la plupart des bars ferment."), ("Avec mes parents", "Haroun, puis un thé au Chichkhan. On y est bien assis.")])),
 ("", "Avant de sortir,", "Cinq choses à savoir", dict(cle="pratique", modele="reponses", nuit=True, lignes=[
  ("L’heure", "On dîne vers 20 h, plus tard l’été. Les bars se remplissent après 22 h, les clubs après minuit."), ("Le taxi", "Demande le compteur, ou fixe le prix avant de monter. Pour rentrer tard, garde le contact du chauffeur ou demande au restaurant d’en appeler un."),
  ("La saison", "Hors été, des plages, des rooftops et des clubs ferment ou ouvrent moins souvent. L’hiver, compte sur Houmt Souk et les bars d’hôtel. Regarde leur story du jour, ou contacte-nous."), ("La tenue", "Une veste, même au printemps : au bord de l’eau, il fait vite frais. Chaussures fermées pour les clubs."),
  ("En sécurité", "Si tu bois, tu ne conduis pas. La nuit, évite les plages désertes.")]))]
ENV = dict(contact=("Une table,", "Une sortie ?", "On t’aide à réserver. Écris-nous ta date, ton hôtel et combien vous êtes.", ["Djerba, en famille", "Toutes les activités à Djerba", "Trois jours à Djerba", "Djerba en hiver", "Où dormir à Djerba", "Tout Djerba, dans un seul guide"]))
CHAPITRES = [("", "Coucher du soleil,", "Et promenades"), ("", "Dîner,", "Tunisien, à deux, au bord de l’eau"), ("", "Vite et bon,", "Burgers, pizzas, glaces"), ("", "Cafés,", "Thé et chicha"), ("", "Rooftops,", "Bars et plages"), ("", "Clubs,", "Cabaret et cinéma"), ("", "Avec les enfants,", "Et sans alcool"), ("", "Six soirées,", "Déjà prêtes")]
