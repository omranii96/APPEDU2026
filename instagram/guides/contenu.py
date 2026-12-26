"""Textes des guides envoyes a ceux qui commentent ou repondent. Chaque fait vient de v3/donnees/faits-*.json (FA, FB, FC) ou de deux sources concordantes (S).
G(mot, titre a / b, sous-titre, public, photo, pages, pratique, reponse, legende, hashtags, sources)
page = (photo, petit titre, grand titre, [(etiquette, texte), ...])"""
S = {
 "sud": ["https://djerbaauthority.com/fr/articles/tunisia-map", "https://djerba.holiday/blog/tataouine", "https://www.tunisiatourism.org/tataouine-tunisia/", "https://vivreentunisie.fr/voyage/ksar-ghilane", "https://www.tourhq.com/tours/82280/2-day-southern-tunisia-adventure-at-tataouine-ksar-ghilane-and-matmata-from-djerba"],
 "nord": ["https://vivreentunisie.fr/voyage/circuits", "https://thelandlord.tn/2026/11/25/tour-de-tunisie-10-jours-itineraire/", "https://www.3a-rentcar.com/blog/itineraire-tunisie-10-jours.php"],
 "film": ["https://en.wikipedia.org/wiki/Mos_Eisley", "https://fr.wikipedia.org/wiki/Ajim", "https://www.tunisiatourism.org/star-wars-tunisia/", "https://lifeofapassion.com/tunisia-star-wars-locations/"]}
AVIS = "Avant de partir vers le Sud, lis les conseils aux voyageurs de ton pays : certaines zones proches des frontières sont déconseillées."
L = []
def G(mot, titre, sous, public, photo, pages, pratique, reponse, legende, tags, sources): L.append(dict(mot=mot, titre=titre, sous=sous, public=public, photo=photo, pages=pages, pratique=pratique, reponse=reponse.strip(), legende=legende.strip(), tags=tags, sources=sources))

G("SEMAINE", "Une semaine, / à Djerba", "Le programme jour par jour", "Une semaine sur place, tous profils", "371@50,60", [
 ("1329@30,50", "Jours 1 et 2,", "Mer et Houmt Souk", [("Jour 1", "Tu poses tes affaires et tu files à la plage de Sidi Mahrez. Sable, eau peu profonde : parfait pour commencer."), ("Jour 2", "Houmt Souk. À 9 h, la criée au poisson. Ensuite les souks, puis le fort Borj El Kebir, près du port. Le grand marché, c’est lundi et jeudi.")]),
 ("825@45,50", "Jours 3 et 4,", "Les villages", [("Jour 3", "Erriadh le matin : la Ghriba (ouverte de 9 h à midi, fermée le samedi) et les fresques de Djerbahood. L’après-midi, les potiers de Guellala."), ("Jour 4", "Midoun. Marché le vendredi matin, ou Djerba Explore et ses crocodiles (fermé le lundi). Pause au phare de Taguermess.")]),
 ("965@25,50", "Jours 5 et 6,", "En mer, puis à l’ouest", [("Jour 5", "Une sortie en bateau depuis la marina de Houmt Souk, si la mer est calme. Sinon, une balade à cheval au bord de l’eau."), ("Jour 6", "Ajim et son port de pêche, puis la côte ouest vers Sidi Jmour pour le coucher du soleil.")]),
 ("98", "Jour 7,", "Le Sud ou la plage", [("Envie de route", "Tataouine et le village de Chenini, sur le continent. Environ 2 h de route à l’aller : pars tôt."), ("Envie de calme", "Une dernière matinée à la plage et les achats à Houmt Souk : poterie, tissage, épices.")])],
 ["Change l’ordre des jours selon ton arrivée : marchés le lundi, le jeudi et le vendredi, Ghriba fermée le samedi.", "Houmt Souk est à 7 minutes d’Erriadh, 18 de Midoun et 25 de Guellala en voiture.", "Les mosquées en activité se regardent de l’extérieur.", "Urgence médicale : 190 (SAMU)."],
 """Ta semaine à Djerba :
Jour 1 : plage de Sidi Mahrez.
Jour 2 : Houmt Souk. Criée au poisson à 9 h, souks, fort Borj El Kebir.
Jour 3 : Erriadh le matin (Ghriba de 9 h à midi, fermée le samedi, et Djerbahood), Guellala l’après-midi.
Jour 4 : Midoun, avec le marché du vendredi ou Djerba Explore (fermé le lundi).
Jour 5 : sortie en bateau si la mer est calme.
Jour 6 : port d’Ajim, puis coucher de soleil vers Sidi Jmour.
Jour 7 : Tataouine et Chenini (2 h de route) ou dernière plage.
Marché de Houmt Souk : lundi et jeudi. Change l’ordre selon ton jour d’arrivée.""",
 """Que faire à Djerba en une semaine ? On t’a préparé le programme, jour par jour.

Commente SEMAINE et on t’envoie l’itinéraire complet en message.

Dedans : la plage de Sidi Mahrez, Houmt Souk et sa criée, Erriadh et Djerbahood, la Ghriba, les potiers de Guellala, Midoun, Ajim, et une journée possible dans le Sud tunisien. Avec les bons jours de marché et les temps de route.

Quel itinéraire à Djerba en 7 jours ? Par où commencer ? Faut-il une voiture ? Tout est dans le guide.

Garde cette publication, et envoie-la à la personne qui part avec toi.""", "#Djerba #QueFaireADjerba #ItineraireDjerba #VoyageTunisie #VacancesDjerba", ["FA-017", "FA-018", "FA-019", "FA-021", "FA-022", "FA-023", "FA-026", "FA-028", "FA-029", "FA-030", "FA-035", "FB-007", "FB-027"] + S["sud"][:2])

G("FAMILLE", "La Tunisie, / en famille", "8 jours avec des enfants", "Parents avec enfants", "1224", [
 ("373", "Jours 1 à 3,", "Djerba tranquille", [("Jour 1", "Plage de Sidi Mahrez : sable et eau peu profonde."), ("Jour 2", "Les crocodiles de Djerba Explore, à Midoun. Spectacle de reptiles à 11 h, sauf lundi et mardi. Le parc est fermé le lundi."), ("Jour 3", "Matin plage, après-midi repos. Une seule sortie par jour, c’est assez.")]),
 ("472@50,30", "Jours 4 et 5,", "On touche à tout", [("Jour 4", "Les potiers de Guellala. Regarder est gratuit, compte 1 h 30. Tiens les petits loin des fours."), ("Jour 5", "La criée au poisson de Houmt Souk vers 9 h, puis une balade en calèche au bord de l’eau.")]),
 ("133", "Jours 6 à 8,", "Le Sud, et la plage", [("Jour 6", "Route vers Tataouine, environ 2 h. Visite du village de Chenini, dormir dans le coin."), ("Jour 7", "Matmata et ses maisons creusées dans la terre, puis retour à Djerba."), ("Jour 8", "Plage, valises, et les derniers cadeaux à Houmt Souk.")])],
 ["Billet Djerba Explore : 37 dinars dès 12 ans, 24 dinars de 4 à 12 ans, gratuit avant. Prix relevé en décembre 2026.", "L’été, pas de soleil direct entre 11 h et 16 h, et de l’eau toutes les heures.", "À la plage : drapeau rouge, on ne se baigne pas. Bouées et matelas restent au bord.", "Urgence médicale : 190. Protection civile : 198."],
 """La Tunisie en famille, 8 jours :
Jour 1 : plage de Sidi Mahrez, eau peu profonde.
Jour 2 : crocodiles à Djerba Explore, Midoun (fermé le lundi, spectacle à 11 h sauf lundi et mardi).
Jour 3 : plage et repos.
Jour 4 : potiers de Guellala, gratuit, 1 h 30.
Jour 5 : criée de Houmt Souk vers 9 h, puis calèche.
Jour 6 : Tataouine et Chenini, 2 h de route, nuit sur place.
Jour 7 : Matmata, retour à Djerba.
Jour 8 : plage et cadeaux.
Djerba Explore : 37 dinars dès 12 ans, 24 de 4 à 12 ans, gratuit avant (décembre 2026). L’été, évite le soleil de 11 h à 16 h.""",
 """Où partir en Tunisie avec des enfants ? Voilà 8 jours qui tiennent la route, avec une seule sortie par jour.

Commente FAMILLE et on t’envoie le programme complet en message.

Dedans : les plages où l’eau est peu profonde, les crocodiles de Djerba, l’atelier de poterie, la calèche, et deux jours dans le Sud avec les maisons creusées de Matmata.

Que faire à Djerba avec des enfants ? Quel âge pour quelle sortie ? Combien de route ? On te répond dans le guide.

Tu connais des parents qui cherchent leurs vacances ? Envoie-leur.""", "#DjerbaEnFamille #TunisieEnFamille #VoyageAvecEnfants #Djerba #VacancesEnFamille", ["FA-021", "FA-023", "FA-028", "FA-032", "FA-035", "FA-036", "FA-037", "FA-040", "FA-042", "FA-044", "FB-009", "FB-010"] + S["sud"][:3])

G("SUD", "Trois jours, / dans le Sud", "Au départ de Djerba", "Envie de désert depuis Djerba", "1250", [
 ("99", "Jour 1,", "Tataouine et Chenini", [("La route", "On quitte l’île par la chaussée d’El Kantara. Environ 2 h jusqu’à Tataouine."), ("Sur place", "Chenini, un village accroché à la montagne, à une vingtaine de kilomètres de Tataouine. Puis un ksar, ces anciens greniers à étages."), ("La nuit", "En maison d’hôtes, dans la région.")]),
 ("408", "Jour 2,", "Ksar Ghilane", [("La journée", "Une oasis au bord des dunes, avec une source d’eau chaude. Prends ton maillot."), ("Le soir", "Dunes à pied ou à dos de dromadaire, puis nuit sous tente."), ("L’accès", "Par les pistes, il faut un 4x4 et quelqu’un qui connaît.")]),
 ("357", "Jour 3,", "Matmata, puis retour", [("Le matin", "Environ 2 h de route jusqu’à Matmata et ses maisons creusées autour d’une cour."), ("L’après-midi", "Un arrêt à Tamezret ou à Toujane, deux villages de pierre, puis retour à Djerba.")])],
 ["Le désert n’est pas sur l’île : il est sur le continent, à plusieurs heures de route.", AVIS, "Pars avec de l’eau, un pull pour la nuit et de l’argent liquide.", "Ne quitte jamais la piste seul."],
 """Trois jours dans le Sud depuis Djerba :
Jour 1 : sortie de l’île par El Kantara, environ 2 h jusqu’à Tataouine. Village de Chenini, un ksar, nuit en maison d’hôtes.
Jour 2 : Ksar Ghilane, une oasis au bord des dunes avec une source chaude. Nuit sous tente. Par les pistes, il faut un 4x4 et un guide.
Jour 3 : environ 2 h jusqu’à Matmata et ses maisons creusées, puis Tamezret ou Toujane, et retour à Djerba.
À prendre : maillot, pull pour la nuit, eau, argent liquide.
Avant de partir, lis les conseils aux voyageurs de ton pays : certaines zones proches des frontières sont déconseillées.""",
 """Peut-on voir le désert depuis Djerba ? Oui, mais il n’est pas sur l’île. Il faut prendre la route, et trois jours, c’est le bon rythme.

Commente SUD et on t’envoie l’itinéraire en message.

Dedans : Tataouine, Chenini, l’oasis de Ksar Ghilane, une nuit sous tente, Matmata et les villages de pierre. Avec les temps de route et ce qu’il faut emporter.

Quelle excursion dans le désert depuis Djerba ? Combien de jours ? Faut-il un 4x4 ? Les réponses sont dedans.

Tu partirais avec qui ?""", "#DesertTunisie #KsarGhilane #SudTunisien #ExcursionDjerba #Matmata", S["sud"])

G("WEEKEND", "Deux jours, / à Djerba", "Sans courir", "Court séjour", "1291", [
 ("882", "Jour 1,", "Houmt Souk", [("9 h", "La criée au poisson, au marché. Les vendeurs crient les prix."), ("11 h", "Les souks et les petites places. Grand marché le lundi et le jeudi."), ("Midi", "Choisis ton poisson, fais-le griller à côté. Demande le prix avant."), ("Après-midi", "Le fort Borj El Kebir, puis la plage de Sidi Mahrez, à 9 km.")]),
 ("1405", "Jour 2,", "Erriadh, puis Guellala", [("9 h", "La Ghriba, ouverte de 9 h à midi, fermée le samedi."), ("10 h 30", "Djerbahood : les fresques sont dans la rue, la balade est libre."), ("Après-midi", "Les potiers de Guellala. Compte 1 h 30, l’achat est facultatif."), ("Le soir", "Coucher de soleil sur la côte ouest.")])],
 ["Si ton deuxième jour est un samedi, échange les deux jours.", "S’il pleut : le musée de Djerba Explore, à Midoun, de 9 h à 17 h, fermé le lundi.", "Houmt Souk - Erriadh : 7 minutes. Houmt Souk - Guellala : environ 25 minutes.", "À la Ghriba : tête, épaules et genoux couverts."],
 """Deux jours à Djerba :
Jour 1, Houmt Souk. 9 h : la criée au poisson. 11 h : les souks (grand marché lundi et jeudi). Midi : ton poisson grillé à côté du marché. Après-midi : fort Borj El Kebir, puis plage de Sidi Mahrez, à 9 km.
Jour 2, les villages. 9 h : la Ghriba à Erriadh (9 h à midi, fermée le samedi, tenue couvrante). 10 h 30 : les fresques de Djerbahood. Après-midi : les potiers de Guellala, puis coucher de soleil sur la côte ouest.
Ton jour 2 tombe un samedi ? Échange les deux jours.
S’il pleut : musée de Djerba Explore à Midoun, fermé le lundi.""",
 """Que faire à Djerba en deux jours ? Tout ne rentre pas, alors on a choisi.

Commente WEEKEND et on t’envoie le programme heure par heure en message.

Dedans : Houmt Souk et sa criée, la plage de Sidi Mahrez, la Ghriba, Djerbahood à Erriadh, les potiers de Guellala, et un plan si la pluie s’invite.

Un week-end à Djerba, c’est suffisant ? Par quoi commencer ? Quel jour pour le marché ? On te dit tout.

Garde-la pour le jour où tu trouves un billet.""", "#WeekendDjerba #Djerba #DjerbaEn2Jours #Djerbahood #HoumtSouk", ["FA-018", "FA-019", "FA-021", "FA-023", "FA-024", "FA-025", "FA-026", "FA-027", "FA-029", "FA-030", "FA-032", "FA-035", "FB-028"])

G("ECLIPSE", "L’éclipse, / le 2 août 2027", "Le guide pour la voir à Djerba", "Éclipse totale de 2027", "1111", [
 ("463", "L’heure,", "Lundi 2 août 2027", [("8 h 56", "La Lune commence à passer devant le Soleil, à Houmt Souk."), ("10 h 09", "Il fait nuit. Le Soleil est entièrement caché."), ("10 h 14", "Le jour revient."), ("11 h 32", "C’est fini. La nuit aura duré entre 4 min 33 et 4 min 51 selon l’endroit de l’île.")]),
 ("1454@40,50", "Ta matinée,", "Où te mettre", [("Le lieu", "Une plage ou un terrain dégagé vers l’est : le matin, le Soleil est de ce côté."), ("L’heure", "Installe-toi avant 8 h 30, avec de l’ombre et de l’eau. En août, il fait déjà chaud."), ("La route", "Dors sur l’île la veille. Le bac d’Ajim peut demander jusqu’à trois heures d’attente en haute saison.")])],
 ["Lunettes d’éclipse ISO 12312-2 pendant toutes les phases partielles. Des lunettes de soleil ne protègent pas.", "Tu les enlèves seulement quand le Soleil est entièrement caché, et tu les remets dès qu’il revient.", "Achète tes lunettes avant de partir.", "Réserve tôt : le 2 août tombe en pleine saison."],
 """L’éclipse totale du 2 août 2027 à Djerba (heures de Houmt Souk) :
8 h 56 : ça commence.
10 h 09 : il fait nuit.
10 h 14 : le jour revient.
11 h 32 : c’est fini.
La nuit dure entre 4 min 33 et 4 min 51 selon l’endroit de l’île.
Lunettes d’éclipse ISO 12312-2 obligatoires pendant les phases partielles. Tu les enlèves seulement quand le Soleil est entièrement caché. Des lunettes de soleil ne protègent pas.
Place-toi vers l’est, avant 8 h 30, avec de l’ombre et de l’eau. Dors sur l’île la veille : le bac peut demander jusqu’à trois heures d’attente en été.""",
 """À quelle heure est l’éclipse du 2 août 2027 à Djerba ? À 10 h 09, il fera nuit en plein matin.

Commente ECLIPSE et on t’envoie le guide en message.

Dedans : les horaires exacts à Houmt Souk, la durée, où te placer sur l’île, quelles lunettes choisir et quand les enlever.

Où voir l’éclipse totale en Tunisie ? Combien de temps dure-t-elle ? Est-ce dangereux pour les yeux ? Les réponses sont dans le guide.

Tu seras où, le 2 août ?""", "#Eclipse2027 #EclipseTotale #Djerba #EclipseTunisie #2Aout2027", ["FC-001", "FC-002", "FC-003", "FA-013", "FA-040"])

G("BUDGET", "Djerba, / à petit prix", "Combien prévoir par jour", "Petit budget", "461", [
 ("1119", "Par jour,", "Et par personne", [("Serré", "42 à 85 dinars, soit 13 à 25 €."), ("Tranquille", "93 à 165 dinars, soit 28 à 49 €."), ("Hôtel", "189 à 334 dinars, soit 57 à 100 €."), ("Le calcul", "Chambre partagée à deux, repas et petits trajets. Hors vol et hors sorties.")]),
 ("1367", "À table,", "Les prix trouvés", [("Sur le pouce", "Un casse-croûte au thon ou une brik à l’œuf : environ 1 à 2 dinars."), ("Un vrai repas", "Dans un restaurant local : environ 8 à 18 dinars."), ("Un café", "Environ 1,5 à 3 dinars.")]),
 ("1292", "Gratuit,", "Ou presque", [("Sans billet", "Les fresques de Djerbahood, les potiers de Guellala, la criée de Houmt Souk, les plages."), ("Le bus", "Aéroport - Houmt Souk : 1 dinar, cinq départs annoncés par jour."), ("Le taxi", "Au compteur. Houmt Souk - Erriadh : environ 5 dinars, de jour.")])],
 ["Prix relevés en décembre 2026 : ils peuvent changer, demande avant.", "Le taxi coûte 50 % de plus entre 21 h et 5 h.", "Change peu à la fois et garde le reçu de la banque : il est interdit de sortir des dinars du pays.", "Le 18 décembre 2026, 1 € valait environ 3,33 dinars."],
 """Djerba à petit prix (relevé en décembre 2026) :
Par jour et par personne, hors vol et sorties, chambre à deux :
Serré : 42 à 85 dinars (13 à 25 €).
Tranquille : 93 à 165 dinars (28 à 49 €).
Hôtel : 189 à 334 dinars (57 à 100 €).
Manger : casse-croûte ou brik 1 à 2 dinars, repas local 8 à 18, café 1,5 à 3.
Gratuit : Djerbahood, les potiers de Guellala, la criée, les plages.
Bouger : bus de l’aéroport 1 dinar, taxi au compteur, environ 5 dinars de Houmt Souk à Erriadh. Plus 50 % entre 21 h et 5 h.
Garde le reçu de la banque pour rechanger tes dinars.""",
 """Combien coûte un séjour à Djerba ? On a relevé les prix et fait le calcul, par jour et par personne.

Commente BUDGET et on t’envoie le détail en message.

Dedans : trois budgets selon ta façon de voyager, le prix d’un repas, d’un café, d’un taxi, et ce qui est gratuit sur l’île.

Djerba, est-ce cher ? Combien d’argent prévoir pour une semaine en Tunisie ? Faut-il changer avant de partir ? On te répond.

Garde ce guide pour le moment où tu réserves.""", "#BudgetVoyage #Djerba #PrixTunisie #VoyagePasCher #VacancesTunisie", ["FA-001", "FA-005", "FA-020", "FA-023", "FA-029", "FA-032", "FB-034", "FB-035", "FB-037", "FB-043", "FB-044", "FB-048"])

G("COUPLE", "Quatre jours, / à deux", "Djerba en amoureux", "Couples", "420@25,50", [
 ("1293@30,50", "Jours 1 et 2,", "Prendre son temps", [("Jour 1", "Houmt Souk sans plan : les arcades, un café sur une place, un dîner de poisson."), ("Jour 2", "Erriadh le matin, avec la Ghriba (fermée le samedi) et les fresques. Puis une longue pause à l’ombre.")]),
 ("1203", "Jours 3 et 4,", "La mer pour vous", [("Jour 3", "Une balade à cheval d’une heure au bord de l’eau. Pas besoin d’avoir déjà monté."), ("Le soir", "Côte ouest, vers Sidi Jmour, pour le coucher du soleil."), ("Jour 4", "Une sortie en bateau si la mer est calme, ou un atelier de poterie à Guellala.")])],
 ["Dormez en maison d’hôtes à Houmt Souk ou à Erriadh : tout se fait à pied le soir.", "De juin à septembre, la mer est entre 24 et 29°. En avril et en mai, il fait 24 à 27° et il y a plus de place.", "Demandez le prix de la balade et sa durée avant de monter.", "Emportez une veste : il y a souvent du vent le soir."],
 """Quatre jours à deux, à Djerba :
Jour 1 : Houmt Souk sans plan. Les arcades, un café sur une place, du poisson le soir.
Jour 2 : Erriadh. La Ghriba le matin (9 h à midi, fermée le samedi), puis les fresques de Djerbahood.
Jour 3 : une heure à cheval au bord de l’eau, sans expérience. Le soir, coucher de soleil vers Sidi Jmour, sur la côte ouest.
Jour 4 : sortie en bateau si la mer est calme, ou les potiers de Guellala.
Pour dormir : une maison d’hôtes à Houmt Souk ou à Erriadh, pour tout faire à pied le soir.
La bonne période : avril et mai pour le calme, juin à septembre pour la baignade.""",
 """Où partir à deux au soleil, sans programme de fou ? Quatre jours à Djerba, et du temps pour vous.

Commente COUPLE et on t’envoie le programme en message.

Dedans : Houmt Souk le soir, Erriadh et ses fresques, une balade à cheval au bord de l’eau, le meilleur côté de l’île pour le coucher du soleil.

Que faire à Djerba en amoureux ? Quand partir ? Où dormir ? C’est dans le guide.

Envoie-la à la personne concernée. Sans rien écrire.""", "#DjerbaEnAmoureux #WeekendAmoureux #Djerba #VoyageEnCouple #TunisieVoyage", ["FA-025", "FA-029", "FA-030", "FA-032", "FA-044", "FB-007", "FB-029", "FB-030"])

G("TUNISIE", "Dix jours, / du nord au sud", "De Tunis à Djerba", "Premier grand tour de la Tunisie", "977", [
 ("281", "Jours 1 à 3,", "Tunis, El Jem", [("Jour 1", "La médina de Tunis, à pied."), ("Jour 2", "Carthage le matin, Sidi Bou Saïd l’après-midi."), ("Jour 3", "Route vers le sud : l’amphithéâtre d’El Jem, puis la nuit à Kairouan, à un peu plus d’une heure.")]),
 ("402", "Jours 4 à 6,", "Kairouan, Tozeur", [("Jour 4", "Kairouan le matin. L’après-midi, la plus longue route du voyage, jusqu’à Tozeur."), ("Jour 5", "Les oasis de montagne : Chebika, Tamerza, Midès."), ("Jour 6", "Le Chott el-Jérid, puis Douz, aux portes du désert. Entre 1 h 30 et 2 h de route.")]),
 ("357", "Jours 7 et 8,", "Matmata, Djerba", [("Jour 7", "Tamezret et Matmata, avec ses maisons creusées. Dors sur place."), ("Jour 8", "Descente par Toujane, puis Djerba. Fin de journée à la plage.")]),
 ("1005@55,50", "Jours 9 et 10,", "L’île", [("Jour 9", "Houmt Souk, Erriadh et les potiers de Guellala."), ("Jour 10", "Plage de Sidi Mahrez, puis l’avion à Djerba. Tu n’as pas à remonter à Tunis.")])],
 ["Arrive à Tunis et repars de Djerba : tu évites de refaire toute la route.", "Une voiture normale suffit pour cet itinéraire. Le 4x4, c’est pour les pistes, au sud de Douz.", "Évite de rouler de nuit.", AVIS],
 """La Tunisie en 10 jours, de Tunis à Djerba :
1 : médina de Tunis.
2 : Carthage et Sidi Bou Saïd.
3 : El Jem, nuit à Kairouan.
4 : Kairouan, puis longue route vers Tozeur.
5 : oasis de Chebika, Tamerza et Midès.
6 : Chott el-Jérid, puis Douz (1 h 30 à 2 h).
7 : Tamezret et Matmata, nuit sur place.
8 : Toujane, puis Djerba.
9 : Houmt Souk, Erriadh, Guellala.
10 : plage et avion à Djerba.
Arrive à Tunis, repars de Djerba : tu évites de remonter. Une voiture normale suffit sur cet itinéraire. Évite de rouler de nuit, et lis les conseils aux voyageurs de ton pays avant de partir.""",
 """Quel itinéraire en Tunisie en 10 jours ? Du nord au sud, sans jamais revenir en arrière.

Commente TUNISIE et on t’envoie le circuit complet en message.

Dedans : Tunis, Carthage, Sidi Bou Saïd, El Jem, Kairouan, Tozeur, les oasis de montagne, le Chott el-Jérid, Matmata et Djerba pour finir les pieds dans l’eau.

Faut-il une voiture pour visiter la Tunisie ? Un 4x4 ? Où atterrir et d’où repartir ? Tout est expliqué.

Combien d’étapes connais-tu déjà ?""", "#CircuitTunisie #RoadTripTunisie #VoyageTunisie #ItineraireTunisie #Djerba", S["nord"] + S["sud"][:1] + ["FA-021", "FA-028"])

G("PREMIER", "Ta première fois, / à Djerba", "Ce qu’il faut savoir avant", "Premier voyage", "957", [
 ("882", "À l’arrivée,", "De l’aéroport au lit", [("Papiers", "Pour les Français : passeport valable au moins 3 mois à l’arrivée. La carte d’identité ne suffit plus."), ("Le trajet", "Houmt Souk est à 9 km, 15 à 20 minutes en taxi. Demande le compteur."), ("L’argent", "Change un peu à l’aéroport et garde le reçu.")]),
 ("67@60,50", "Se repérer,", "Quatre noms à retenir", [("Houmt Souk", "La grande ville, au nord : souks, port, fort."), ("Midoun", "À l’est, près des grandes plages et des hôtels."), ("Erriadh", "Au centre : la Ghriba et les fresques de Djerbahood."), ("Guellala", "Au sud : les potiers.")]),
 ("63", "Sur place,", "Les bons réflexes", [("Les photos", "Demande avant de photographier quelqu’un."), ("Les mosquées", "Celles en activité se regardent de l’extérieur, sauf exception."), ("La tenue", "À la plage, comme chez toi. Dans les villages, épaules et genoux couverts, c’est apprécié.")])],
 ["Marchés : Houmt Souk le lundi et le jeudi, Midoun le vendredi matin.", "Prises électriques : les mêmes qu’en France.", "Taxi : 50 % de plus entre 21 h et 5 h.", "Numéros utiles : SAMU 190, police 197, protection civile 198."],
 """Première fois à Djerba, l’essentiel :
Papiers : pour les Français, passeport valable au moins 3 mois à l’arrivée.
Aéroport : Houmt Souk est à 9 km, 15 à 20 minutes en taxi au compteur. Plus 50 % entre 21 h et 5 h.
Se repérer : Houmt Souk au nord (souks, port), Midoun à l’est (plages, hôtels), Erriadh au centre (Ghriba, Djerbahood), Guellala au sud (potiers).
Marchés : lundi et jeudi à Houmt Souk, vendredi matin à Midoun.
Prises : les mêmes qu’en France.
Mosquées en activité : de l’extérieur. Photos de personnes : demande avant.
Urgences : SAMU 190, police 197, protection civile 198.""",
 """Première fois à Djerba ? Voilà ce qu’on aurait aimé te dire avant ton vol.

Commente PREMIER et on t’envoie le guide du premier voyage en message.

Dedans : les papiers, le trajet depuis l’aéroport, les quatre villages à connaître, les jours de marché, les bons réflexes et les numéros utiles.

Faut-il un passeport pour la Tunisie ? Comment aller de l’aéroport de Djerba à Houmt Souk ? Où loger ? On répond à tout ça.

Tu pars bientôt ? Dis-nous quel mois.""", "#Djerba #PremierVoyage #ConseilsVoyage #VisiterDjerba #TunisieVoyage", ["FA-005", "FA-015", "FA-016", "FA-021", "FA-022", "FA-042", "FB-027", "FB-044", "FB-046", "FB-047"])

G("TAXI", "Djerba, / sans voiture", "Bus, taxi, et une journée type", "Sans permis ou sans voiture", "360", [
 ("837", "À l’aéroport,", "Rejoindre la ville", [("Le bus", "1 dinar. Départs annoncés vers Houmt Souk : 7 h 30, 8 h 30, 12 h 40, 17 h 40 et 18 h 40. Vérifie sur place."), ("Le taxi", "15 à 20 minutes jusqu’à Houmt Souk. Un bagage de plus de 10 kg : 1 dinar en plus.")]),
 ("366", "En taxi,", "Au compteur", [("Erriadh", "7 minutes, environ 5 dinars depuis Houmt Souk."), ("Midoun", "18 minutes, environ 11 dinars."), ("Guellala", "25 minutes, 13 à 15 dinars."), ("La nuit", "De 21 h à 5 h, c’est 50 % de plus.")]),
 ("1003", "Ta journée,", "Avec trois taxis", [("Matin", "Houmt Souk - Erriadh : la Ghriba, puis Djerbahood à pied."), ("Midi", "Erriadh - Midoun : déjeuner et tour en ville."), ("Le soir", "Midoun - Houmt Souk. Il y a aussi un bus sur ce trajet, cinq fois par jour.")])],
 ["Prix calculés au compteur, de jour, en décembre 2026.", "Demande le numéro du chauffeur : c’est plus simple pour le retour.", "À Houmt Souk, les taxis attendent place Sidi-Brahim et avenue Bourguiba.", "Pour sortir de l’île : les louages partent de la gare routière de Houmt Souk."],
 """Djerba sans voiture (décembre 2026) :
Aéroport - Houmt Souk : bus à 1 dinar, départs annoncés à 7 h 30, 8 h 30, 12 h 40, 17 h 40 et 18 h 40. En taxi, 15 à 20 minutes.
Depuis Houmt Souk, au compteur et de jour :
Erriadh : 7 min, environ 5 dinars.
Midoun : 18 min, environ 11 dinars. Bus cinq fois par jour.
Guellala : 25 min, 13 à 15 dinars.
De 21 h à 5 h : plus 50 %. Bagage de plus de 10 kg : 1 dinar.
Les taxis attendent place Sidi-Brahim et avenue Bourguiba. Demande le numéro du chauffeur pour le retour.
Pour sortir de l’île : louages à la gare routière.""",
 """Peut-on visiter Djerba sans voiture ? Oui. Voilà comment, avec les temps et les prix au compteur.

Commente TAXI et on t’envoie le guide en message.

Dedans : le bus de l’aéroport, le prix d’un taxi vers Erriadh, Midoun et Guellala, le tarif de nuit, et une journée complète avec trois taxis.

Combien coûte un taxi à Djerba ? Y a-t-il des bus ? Faut-il louer une voiture ? Réponses dans le guide.

Tu as déjà fait l’île sans voiture ? Raconte.""", "#DjerbaSansVoiture #TaxiDjerba #Djerba #TransportTunisie #ConseilsVoyage", ["FA-001", "FA-005", "FA-006", "FA-010", "FA-012", "FA-016", "FA-017", "FA-018", "FA-019", "FA-020"])

G("PLUIE", "Il pleut, / on fait quoi ?", "Djerba par mauvais temps", "Pluie ou grand vent", "358", [
 ("1172", "S’il pleut,", "À l’abri", [("Musée", "Djerba Explore, à Midoun : 13 salles et plus de 1 000 pièces. De 9 h à 17 h, fermé le lundi."), ("Ateliers", "Les potiers de Guellala travaillent en partie sous terre, donc au sec."), ("Musée 2", "Celui de Guellala, 1 h 30 à 2 h de visite. Annoncé ouvert de 8 h à 18 h.")]),
 ("361", "S’il y a du vent,", "Côté souk", [("Marcher", "Les ruelles de Houmt Souk : le vent y passe beaucoup moins qu’à la plage."), ("Manger", "Le marché au poisson, puis un restaurant à côté pour le faire griller."), ("Regarder", "Une plage de loin, sans se baigner si le drapeau est rouge.")])],
 ["Le bac d’Ajim s’arrête quand le vent est trop fort. On passe alors par la chaussée d’El Kantara.", "Vent qui part vers le large : laisse bouées, matelas et paddles sur le sable.", "Notre story météo est en ligne chaque jour.", "Garde une demi-journée libre dans ton programme : c’est elle qui te sauvera."],
 """Djerba quand il pleut ou qu’il y a du vent :
Musée de Djerba Explore, à Midoun : 13 salles, de 9 h à 17 h, fermé le lundi.
Potiers de Guellala : les ateliers sont en partie sous terre. Regarder est gratuit.
Musée de Guellala : 1 h 30 à 2 h, annoncé ouvert de 8 h à 18 h.
Souks de Houmt Souk : les ruelles protègent du vent.
Midi : ton poisson choisi au marché, grillé à côté.
À éviter : la baignade si le drapeau est rouge, les bouées quand le vent part vers le large, et le bac d’Ajim, qui s’arrête par grand vent. On passe alors par El Kantara.""",
 """Que faire à Djerba quand il pleut ? Il y a de quoi remplir la journée, au sec.

Commente PLUIE et on t’envoie le plan B en message.

Dedans : les musées et leurs jours de fermeture, les ateliers à l’abri, le bon quartier quand le vent souffle, et ce qu’il vaut mieux éviter ce jour-là.

Y a-t-il des musées à Djerba ? Le bac d’Ajim roule-t-il par grand vent ? On te répond.

Garde-la : on est toujours content de l’avoir le jour venu.""", "#Djerba #QueFaireADjerba #MuseeDjerba #Guellala #DjerbaHiver", ["FA-014", "FA-025", "FA-031", "FA-032", "FA-033", "FA-034", "FA-035", "FA-038", "FB-009", "FB-010"])

G("PHOTO", "Dix photos, / à faire à Djerba", "Le lieu et le bon moment", "Photo et Instagram", "857@70,50", [
 ("810@72,50", "Le matin,", "Lumière douce", [("1", "Les barques et les filets, au port d’Ajim."), ("2", "La criée de Houmt Souk, vers 9 h. Demande avant de photographier."), ("3", "Les fresques de Djerbahood, avant qu’il y ait du monde."), ("4", "Les arches bleues de la Ghriba, de 9 h à midi, sauf le samedi.")]),
 ("358", "En journée,", "Les détails", [("5", "Les jarres et les ateliers de Guellala."), ("6", "Les épices et les paniers du souk de Houmt Souk."), ("7", "Les portes bleues d’Erriadh.")]),
 ("460@45,50", "Le soir,", "Dernière heure", [("8", "Le fort Borj El Kebir et les bateaux devant."), ("9", "Une mosquée blanche au coucher du soleil, de l’extérieur."), ("10", "La côte ouest, vers Sidi Jmour : le soleil se couche côté mer.")])],
 ["Visages : demande toujours avant, et accepte un non.", "Le midi, la lumière est dure : garde ce moment pour les ruelles et les ateliers.", "Beaucoup de maisons sont habitées : reste sur le chemin.", "Mentionne @visitedjerba sur tes photos, on partage les plus belles."],
 """Dix photos à faire à Djerba :
Le matin : 1. les barques du port d’Ajim. 2. la criée de Houmt Souk vers 9 h. 3. les fresques de Djerbahood. 4. les arches bleues de la Ghriba (9 h à midi, fermée le samedi).
En journée : 5. les jarres de Guellala. 6. les épices et les paniers du souk. 7. les portes bleues d’Erriadh.
Le soir : 8. le fort Borj El Kebir et ses bateaux. 9. une mosquée blanche, de l’extérieur. 10. le coucher de soleil sur la côte ouest, vers Sidi Jmour.
Demande avant de photographier quelqu’un. Et mentionne-nous : on partage les plus belles.""",
 """Où faire les plus belles photos à Djerba ? Dix lieux, avec le bon moment pour chacun.

Commente PHOTO et on t’envoie la liste en message.

Dedans : le port d’Ajim, Djerbahood, la Ghriba, les ateliers de Guellala, le souk, et le meilleur côté de l’île pour le coucher du soleil.

Où sont les fresques de Djerba ? Où voir le coucher du soleil ? Quelle heure pour éviter le monde ? C’est dedans.

Et toi, ta plus belle photo de l’île, elle est où ?""", "#PhotoDjerba #Djerbahood #SpotPhoto #Djerba #CoucherDeSoleil", ["FA-023", "FA-026", "FA-029", "FA-030", "FA-031", "FB-007", "FB-027"])

G("FILM", "Star Wars, / en vrai", "Les lieux de tournage", "Fans de Star Wars", "1492", [
 ("201", "À Djerba,", "Le village d’Ajim", [("La cantina", "L’extérieur a été filmé à Ajim, en 1976. L’intérieur, lui, a été tourné en studio près de Londres."), ("La maison d’Obi-Wan", "À la sortie d’Ajim, au bord de l’eau."), ("Attention", "Ces bâtiments sont en mauvais état : on regarde de l’extérieur.")]),
 ("117", "À Matmata,", "La maison de Luke", [("Le lieu", "L’hôtel Sidi Driss, une maison creusée dans la terre. C’est l’intérieur de la ferme de Luke."), ("Visiter", "On peut le voir dans la journée ou y dormir. Demande le prix d’entrée sur place."), ("La route", "C’est sur le continent : prévois la journée depuis Djerba.")]),
 ("513", "Près de Tozeur,", "Mos Espa", [("Le lieu", "Les décors construits dans le désert, à Ong Jemel."), ("L’état", "Le vent et le sable les abîment d’année en année."), ("La route", "Trop loin pour une journée depuis Djerba. Dors à Tozeur.")])],
 ["Ajim est à environ 25 minutes de Houmt Souk en bus.", "Combine Ajim avec le coucher de soleil sur la côte ouest.", "Pour Mos Espa, passe par quelqu’un qui connaît la piste.", AVIS],
 """Star Wars en Tunisie, les vrais lieux :
À Djerba, dans le village d’Ajim : l’extérieur de la cantina, filmé en 1976. L’intérieur a été tourné en studio près de Londres. La maison d’Obi-Wan est à la sortie du village, au bord de l’eau. Les bâtiments sont abîmés, on regarde de dehors.
À Matmata : l’hôtel Sidi Driss, l’intérieur de la ferme de Luke. On peut le visiter ou y dormir. Prévois la journée depuis Djerba.
Près de Tozeur, à Ong Jemel : les décors de Mos Espa, dans le désert. Trop loin pour une journée : dors à Tozeur.
Ajim est à environ 25 minutes de Houmt Souk.""",
 """Où a été tourné Star Wars en Tunisie ? Une partie, c’est ici, à Djerba.

Commente FILM et on t’envoie la liste des lieux en message.

Dedans : la cantina et la maison d’Obi-Wan à Ajim, la maison de Luke à Matmata, les décors de Mos Espa près de Tozeur. Ce qu’il en reste, et comment y aller.

Peut-on visiter les décors de Star Wars ? Lesquels sont à Djerba ? Combien de temps prévoir ? On te dit tout.

Envoie-la au plus grand fan que tu connais.""", "#StarWarsTunisie #Tatooine #Djerba #LieuxDeTournage #Matmata", S["film"] + ["FA-011"])

G("AMIS", "Cinq jours, / entre amis", "Djerba, version groupe", "Groupes d’amis", "273@30,50", [
 ("346", "Jours 1 et 2,", "On se lance", [("Jour 1", "Plage de Sidi Mahrez, et le premier dîner ensemble à Houmt Souk."), ("Jour 2", "Sortie en bateau depuis la marina si la mer est calme. Regarde la météo la veille.")]),
 ("328@60,50", "Jours 3 et 4,", "Ça bouge", [("Jour 3", "Quad ou buggy sur les pistes. Casque obligatoire pour tout le monde, même pour rire."), ("Jour 4", "Erriadh : Djerbahood à pied, chacun choisit sa fresque. Le soir, soleil couchant sur la côte ouest.")]),
 ("531", "Jour 5,", "Au choix", [("Le Sud", "Tataouine et Chenini, environ 2 h de route à l’aller. Pour voir de grandes dunes, prévois une nuit de plus."), ("La plage", "Et le marché, pour ramener quelque chose à ceux qui ne sont pas venus.")])],
 ["Une maison à plusieurs revient souvent moins cher que des chambres séparées : compare.", "Une cagnotte commune en dinars évite les comptes tous les soirs.", "Pour le quad et le bateau, demande si l’assurance est comprise.", "Taxi : 50 % de plus après 21 h."],
 """Cinq jours entre amis à Djerba :
Jour 1 : plage de Sidi Mahrez, dîner à Houmt Souk.
Jour 2 : sortie en bateau si la mer est calme.
Jour 3 : quad ou buggy sur les pistes, casque pour tout le monde.
Jour 4 : les fresques de Djerbahood à pied, puis coucher de soleil sur la côte ouest.
Jour 5 : Tataouine et Chenini (environ 2 h de route à l’aller), ou plage et marché.
Pour voir de grandes dunes, prévois une nuit de plus : le désert est sur le continent.
Les astuces : comparez une maison à plusieurs et des chambres, faites une cagnotte en dinars, et demandez si l’assurance est comprise pour le quad et le bateau.""",
 """Où partir entre amis au soleil ? Cinq jours à Djerba, et personne ne s’ennuie.

Commente AMIS et on t’envoie le programme en message.

Dedans : la sortie en bateau, le quad, Djerbahood, le coucher de soleil, une journée dans le Sud, et les astuces pour ne pas passer ses soirées à faire les comptes.

Que faire à Djerba entre amis ? Quelles activités choisir ? Combien de jours prévoir ? C’est dans le guide.

Mets-la dans le groupe. Oui, celui où on dit toujours « il faut qu’on parte ».""", "#VoyageEntreAmis #Djerba #QuadDjerba #ActivitesDjerba #VacancesEntreAmis", ["FA-005", "FA-028", "FA-029", "FB-007"] + S["sud"][:2])

G("SOLO", "Djerba, / en solo", "Quatre jours à ton rythme", "Voyage seul ou seule", "286", [
 ("465", "Jours 1 et 2,", "Trouver ses repères", [("Jour 1", "Dors à Houmt Souk : tout est à pied. Souks l’après-midi, dîner tôt sur une place."), ("Jour 2", "La criée vers 9 h, le fort Borj El Kebir, puis un café et un livre.")]),
 ("1172", "Jours 3 et 4,", "Les villages", [("Jour 3", "Taxi jusqu’à Erriadh, 7 minutes. La Ghriba le matin, sauf le samedi, puis les fresques."), ("Jour 4", "Guellala : les potiers, qui expliquent volontiers leur geste, puis le musée.")])],
 ["Partage ton programme de la journée avec un proche.", "Baigne-toi là où il y a du monde et des surveillants : 46 % des noyades de l’été 2026 ont eu lieu sans surveillance.", "Prends le numéro d’un chauffeur de taxi pour le retour.", "Numéros utiles : police 197, SAMU 190, protection civile 198."],
 """Djerba en solo, 4 jours :
Jour 1 : dors à Houmt Souk, tout se fait à pied. Souks l’après-midi, dîner sur une place.
Jour 2 : la criée vers 9 h, le fort Borj El Kebir, puis un café et un livre.
Jour 3 : Erriadh, à 7 minutes en taxi. La Ghriba le matin (fermée le samedi), puis les fresques de Djerbahood.
Jour 4 : Guellala, les potiers et le musée.
Les réflexes : donne ton programme à un proche, garde le numéro d’un chauffeur de taxi, baigne-toi sur une plage surveillée.
Numéros : police 197, SAMU 190, protection civile 198.""",
 """Partir seul ou seule à Djerba, ça se passe comment ? Quatre jours simples, avec tout à portée.

Commente SOLO et on t’envoie le programme en message.

Dedans : où dormir pour tout faire à pied, quoi voir chaque jour, comment te déplacer, et les réflexes à garder quand on voyage sans personne.

Djerba, c’est bien pour un voyage en solo ? Peut-on se passer de voiture ? Quels numéros garder ? Tout est dedans.

Tu es déjà parti sans personne ? Raconte-nous.""", "#VoyageSolo #Djerba #VoyagerSeul #VoyagerSeule #TunisieVoyage", ["FA-018", "FA-023", "FA-026", "FA-029", "FA-030", "FA-032", "FA-033", "FA-042", "FB-011"])

G("CALME", "Djerba, / tout doux", "Cinq jours sans se presser", "Seniors, rythme calme", "307", [
 ("897", "Jours 1 et 2,", "On s’installe", [("Jour 1", "Repos et promenade sur la plage de Sidi Mahrez, en fin de journée."), ("Jour 2", "Houmt Souk le matin, quand il fait frais. Un café à l’ombre, retour pour la sieste.")]),
 ("1172", "Jours 3 et 4,", "Une visite par jour", [("Jour 3", "La Ghriba à Erriadh, de 9 h à midi, fermée le samedi. Puis Djerbahood, à plat et à petits pas."), ("Jour 4", "Le musée de Guellala, 1 h 30 à 2 h, et un atelier de potier.")]),
 ("285", "Jour 5,", "Au bord de l’eau", [("Matin", "Une promenade en calèche."), ("Après-midi", "Les achats, ou rien du tout. Rien du tout, c’est très bien.")])],
 ["Le meilleur moment : avril, mai et octobre, avec 24 à 28° en journée.", "Pour la Ghriba : tête, épaules et genoux couverts.", "Garde ton ordonnance et tes médicaments dans le bagage à main.", "Pharmacies de nuit : regarde notre story du soir. Urgence : 190."],
 """Djerba sans se presser, 5 jours :
Jour 1 : repos, promenade à Sidi Mahrez en fin de journée.
Jour 2 : Houmt Souk le matin, café à l’ombre, sieste.
Jour 3 : la Ghriba à Erriadh (9 h à midi, fermée le samedi), puis les fresques de Djerbahood, à plat.
Jour 4 : le musée de Guellala, 1 h 30 à 2 h, et un potier.
Jour 5 : promenade en calèche, achats ou repos.
Le meilleur moment : avril, mai et octobre, 24 à 28° en journée.
Garde tes médicaments et ton ordonnance dans le bagage à main. Pharmacies de nuit : notre story chaque jour vers 18 h. Urgence : 190.""",
 """Une seule visite par jour, de l’ombre et la mer à côté : Djerba se fait aussi comme ça.

Commente CALME et on t’envoie le programme en message.

Dedans : cinq jours sans courir, les visites à faire le matin, la bonne saison, et quoi garder dans le bagage à main.

Quand partir à Djerba quand on n’aime pas la chaleur ? Que faire sans trop marcher ? Où trouver une pharmacie de nuit ? On répond.

Tu penses à tes parents ? Envoie-la-leur.""", "#Djerba #VoyageSenior #VacancesAuCalme #SejourDjerba #TunisieDouce", ["FA-023", "FA-028", "FA-029", "FA-030", "FA-033", "FA-034", "FA-042", "FB-028", "FB-029"])

G("SPORT", "Djerba, / ça bouge", "Une activité par jour", "Sportifs", "955", [
 ("950", "Sur l’eau,", "Jours 1 à 3", [("Jour 1", "Un premier cours de kitesurf, ou une reprise avec un moniteur."), ("Jour 2", "Paddle tôt le matin, quand le vent est faible. Reste à moins de 300 m du bord."), ("Jour 3", "On continue, ou on laisse les bras se reposer avec une sortie en bateau.")]),
 ("274", "Sur terre,", "Jours 4 et 5", [("Jour 4", "Une balade à cheval, en bord de mer. Une heure suffit pour commencer."), ("Jour 5", "Quad ou buggy sur les pistes, casque sur la tête. Ou l’île à vélo, tôt le matin.")])],
 ["Regarde le vent la veille : à l’est de l’île, il vient surtout de la mer de mars à octobre, et de l’ouest en hiver.", "Quand le vent part vers le large, on ne sort pas en paddle.", "Drapeau rouge : personne à l’eau. Protection civile : 198.", "Demande le diplôme du moniteur, l’assurance et le prix avant de commencer."],
 """Djerba pour ceux qui bougent, 5 jours :
Jour 1 : cours de kitesurf avec un moniteur.
Jour 2 : paddle tôt le matin, quand le vent est faible, à moins de 300 m du bord.
Jour 3 : kitesurf encore, ou une sortie en bateau.
Jour 4 : balade à cheval en bord de mer.
Jour 5 : quad ou buggy avec un casque, ou l’île à vélo tôt le matin.
Le vent : à l’est de l’île, il vient surtout de la mer de mars à octobre, plutôt de l’ouest en hiver. S’il part vers le large, pas de paddle.
Avant de payer : demande le diplôme du moniteur, l’assurance et le prix. Drapeau rouge : pas de baignade. Protection civile : 198.""",
 """Quelles activités faire à Djerba ? Kitesurf, paddle, cheval, quad : une par jour, et on dort bien.

Commente SPORT et on t’envoie le programme en message.

Dedans : cinq jours d’activités, comment lire le vent avant de sortir, et les trois questions à poser au moniteur.

Peut-on faire du kitesurf à Djerba quand on débute ? Quelle activité quand il y a du vent ? Faut-il un permis pour le paddle ? On t’explique l’essentiel.

Tu commences par laquelle ?""", "#KitesurfDjerba #ActivitesDjerba #Djerba #PaddleDjerba #VoyageSportif", ["FA-044", "FB-001", "FB-002", "FB-008", "FB-009", "FB-010", "FB-012"])

G("RETOUR", "Retour, / au pays", "Ce qu’il te reste à faire", "Tunisiens de l’étranger", "1233", [
 ("904@60,50", "Entre deux visites,", "Trois matins", [("Lundi ou jeudi", "Le marché de Houmt Souk avec les anciens. Laisse-les négocier."), ("Vendredi", "Midoun, le matin."), ("Un autre jour", "La criée au poisson vers 9 h, puis tout le monde à table.")]),
 ("1339", "Avec les enfants,", "Leur montrer", [("Un menzel", "Le domaine familial, avec ses murs et ses oliviers. Plusieurs menzels forment une houma."), ("Le tissage", "Demande à voir une pièce ancienne de la famille, et son histoire."), ("La poterie", "Guellala, pour les voir mettre les mains dans la terre.")]),
 ("935", "À noter,", "Avant de repartir", [("La recette", "Le rouz jerbi : riz, viande et légumes mélangés crus, puis cuits ensemble à la vapeur. Demande celle de ta famille."), ("Les voix", "Enregistre tes grands-parents qui racontent leur île. Dix minutes suffisent.")])],
 ["Djerba est au patrimoine mondial de l’UNESCO depuis le 18 septembre 2023 : sept zones et 24 monuments.", "L’été, le bac d’Ajim peut demander jusqu’à trois heures d’attente. L’autre route passe par El Kantara.", "Entre 11 h et 16 h, l’été, on reste à l’ombre.", "Le 2 août 2027 : éclipse totale, à 10 h 09 à Houmt Souk."],
 """Retour au pays, les choses à faire cette fois :
1. Le marché de Houmt Souk avec les anciens, lundi ou jeudi. Midoun, c’est vendredi matin.
2. La criée au poisson vers 9 h, puis tout le monde à table.
3. Montrer un menzel aux enfants, et leur dire ce qu’est une houma.
4. Les emmener chez un potier de Guellala.
5. Noter la recette du rouz jerbi de ta famille.
6. Enregistrer dix minutes de tes grands-parents qui racontent leur île.
L’été, le bac d’Ajim peut demander jusqu’à trois heures d’attente : l’autre route passe par El Kantara. Et le 2 août 2027, éclipse totale à 10 h 09.""",
 """Tu rentres au pays et tu fais chaque année la même chose ? La famille, la plage, la famille.

Commente RETOUR et on t’envoie notre liste en message.

Dedans : les marchés avec les anciens, ce qu’il faut montrer aux enfants, la recette à noter avant de repartir, et la route pour éviter l’attente du bac.

Que faire à Djerba en famille quand on connaît déjà ? Comment transmettre l’île aux enfants nés ailleurs ? On a quelques idées.

Tu rentres quand ? Dis-le en commentaire, on saura qui on croise.""", "#Djerba #TunisiensDeLEtranger #RetourAuBled #Jerbi #DjerbaMonIle", ["FA-013", "FA-014", "FA-021", "FA-022", "FA-023", "FA-040", "FB-014", "FB-015", "FB-017", "FB-051", "FC-001"])

G("VALISE", "Ta valise, / pour Djerba", "Quoi prendre, mois par mois", "Préparatifs", "1321", [
 ("420@25,50", "Selon le mois,", "L’air et la mer", [("Janvier, février", "18 à 19° l’après-midi, mer à 16 ou 17°. Pull et veste."), ("Mars à mai", "21 à 27°, mer de 17 à 20°. Couches légères, foulard pour le vent."), ("Juin à septembre", "31 à 34°, mer de 24 à 29°. Chapeau et crème solaire."), ("Octobre à décembre", "28° puis 19°, mer de 27 à 20°. Maillot et pull, les deux.")]),
 ("1119", "Papiers,", "Et argent", [("Passeport", "Pour les Français : obligatoire, valable au moins 3 mois à l’arrivée."), ("Espèces", "Déclare tes devises à l’entrée. Garde le reçu de la banque pour rechanger."), ("Dinars", "Il est interdit d’en sortir du pays : change peu à la fois.")])],
 ["Prises : les mêmes qu’en France, pas besoin d’adaptateur.", "Pour les lieux de culte : de quoi couvrir tête, épaules et genoux.", "Médicaments et ordonnance dans le bagage à main.", "De bonnes chaussures : on marche sur du sable et des pavés."],
 """Ta valise pour Djerba, mois par mois (température l’après-midi, puis mer) :
Janvier, février : 18 à 19°, mer 16 à 17°. Pull et veste.
Mars à mai : 21 à 27°, mer 17 à 20°. Couches légères et foulard.
Juin à septembre : 31 à 34°, mer 24 à 29°. Chapeau et crème.
Octobre à décembre : 28 puis 19°, mer 27 à 20°. Maillot et pull.
Toujours : de quoi couvrir tête, épaules et genoux, médicaments dans le bagage à main. Prises : comme en France.
Papiers, pour les Français : passeport valable au moins 3 mois à l’arrivée.
Argent : déclare tes devises, garde le reçu de la banque, ne sors pas de dinars.""",
 """Quoi mettre dans sa valise pour Djerba ? Ça dépend du mois, alors on a fait la liste pour chacun.

Commente VALISE et on t’envoie le guide en message.

Dedans : la température de l’air et de la mer, mois par mois, les papiers à vérifier, les règles sur l’argent et ce qu’on oublie toujours.

Quel temps fait-il à Djerba en février ? Peut-on se baigner en octobre ? Faut-il un adaptateur ? Les réponses sont dedans.

Tu pars quel mois ?""", "#ValiseVacances #Djerba #MeteoDjerba #PreparerSonVoyage #VoyageTunisie", ["FB-028", "FB-029", "FB-030", "FB-044", "FB-045", "FB-046", "FB-047"])
