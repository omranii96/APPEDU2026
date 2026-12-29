"""Tous les guides, meme forme que ../../guides/contenu.py. Faits releves le 26/12/2026 ; liens dans S.
[[cle]] ou [[cle|texte]] = lien vers la carte. Une page : (photo@x,y, petit titre, grand titre, [(etiquette, texte)], conseil)."""
Y = "https://www.yalladjerba.com/visiter/"; DD = "https://destination-djerba.com/etablissement/"
S = {"quad": Y + "quad-et-buggy-a-djerba", "velo": Y + "djerba-a-velo", "enf": Y + "djerba-avec-des-enfants", "thal": Y + "thalasso-a-djerba", "soir": "https://www.yalladjerba.com/sortir/que-faire-le-soir-a-djerba", "des": Y + "excursion-desert-depuis-djerba", "bru": "https://www.sortiradjerba.com/shop-page/events/reveillon-a-djerba/le-brunch-du-nouvel-an-2027-au-radisson-blu-athenee-palace-djerba/", "hs": Y + "houmt-souk-que-voir-que-faire", "mid": Y + "midoun-que-voir-que-faire", "gue": Y + "guellala-potiers-et-musee", "art": Y + "artisanat-de-djerba", "err": Y + "erriadh-djerbahood", "ras": Y + "ras-rmel-flamants-roses", "pla": Y + "plus-belles-plages-de-djerba", "eau": Y + "activites-nautiques-a-djerba", "une": Y + "djerba-patrimoine-mondial-unesco", "road": Y + "road-trip-monuments-unesco-djerba", "ghr": Y + "la-ghriba",
     "man": "https://www.yalladjerba.com/sortir/que-manger-a-djerba", "mar": "https://www.yalladjerba.com/sortir/souks-et-marches-de-djerba", "fort": "https://www.patrimoinedetunisie.com.tn/monuments/borj-ghazi-mustapha-djerba/apercu/", "tar": "https://djerbaauthority.com/fr/articles/djerba-official-tickets", "mg": "https://www.musee-djerba-guellala.com/page/visite", "exp": "https://www.djerbaexplore.com/en/pratical_info/",
     "ago": "https://www.lagoradjerba.tn/seances", "cam": "https://www.cinematdour.tn/", "fon": DD + "el-fondouk/", "han": DD + "el-hanout/", "har": DD + "haroun/", "fsi": DD + "huilerie-souterraine-fsili/", "tis": DD + "atelier-de-tissage-riadh-ben-taher/", "kit": DD + "global-kite/", "riz": "https://www.latunisienne.fr/riz-de-djerba-rouz-jerbi/", "oaca": "https://www.oaca.nat.tn/web/aeroport-djerba/quitter-l-aeroport",
     "dip": "https://www.diplomatie.gouv.fr/fr/information-par-pays/tunisie/conseils-aux-voyageurs-entree-sejour", "uk": "https://www.gov.uk/foreign-travel-advice/tunisia/entry-requirements", "bac": "https://www.lapresse.tn/2026/04/02/djerba-suspension-des-bacs-en-raison-du-mauvais-temps/", "inm": "https://www.meteo.tn", "rout": "https://www.routard.com/fr/guide/afrique/tunisie/djerba-jerba/hara-sghira/synagogue-de-la-ghriba", "tou": "https://toumana.com/en/events/reveillon-du-31-decembre-a-djerba-cocktail-et-diner-de-gala-jardins-de-toumana",
     "sol": "https://www.webdo.tn/fr/actualite/national/soldes-dhiver-2027-rendez-vous-le-15-janvier-pour-six-semaines-de-reductions/410060/", "sor": "https://www.sortiradjerba.com/", "bou": "https://www.sortiradjerba.com/shop-page/events/culturtrek/bourgo-mall-djerba-rendez-vous-des-artisans/", "taux": "https://www.tunisienumerique.com/taux-de-change-dinar-tunisien-2026-12-18/", "noy": "https://www.lapresse.tn/2026/09/09/protection-civile-chiffres-record-enregistres-cet-ete-tous-les-incendies-maitrises-en-depit-des-difficultes-climatiques/"}
CARTE = {"fort": "Borj Ghazi Mustapha, Houmt Souk, Djerba", "musee": "Musée du patrimoine traditionnel, Houmt Souk, Djerba", "eglise": "Église Saint-Nicolas, Houmt Souk, Djerba", "erriadh": "Djerbahood, Erriadh, Djerba", "ghriba": "33.8139,10.8589", "fadhloun": "33.8247,10.9592", "jmour": "33.8314,10.7481", "guellala": "33.7325,10.8656", "fsili": "Huilerie souterraine Fsili, Midoun, Djerba", "ras": "Ras Rmel, Djerba", "mahrez": "Plage Sidi Mahrez, Djerba", "agora": "L'Agora Djerba, cinéma", "fondouk": "El Fondouk, rue Moncef Bey, Houmt Souk, Djerba",
     "hanout": "Restaurant El Hanout, Houmt Souk, Djerba", "haroun": "Restaurant Haroun, Houmt Souk, Djerba", "village": "Village artisanal, avenue Habib Thameur, Houmt Souk, Djerba", "boucheddakh": "Fondouk Boucheddakh, rue Moncef Bey, Houmt Souk, Djerba", "poterie": "Fondouk Guellala de la Poterie, Guellala, Djerba", "yati": "Mosquée Sidi Yati, Guellala, Djerba", "explore": "Djerba Explore, Midoun", "seguia": "Plage La Seguia, Djerba", "kite": "Global Kite, Sidi Zaid, Djerba", "poissons": "Marché aux poissons, Houmt Souk, Djerba", "midoun": "Marché de Midoun, Djerba", "aeroport": "Aéroport de Djerba-Zarzis", "gare": "Gare routière, Houmt Souk, Djerba", "toumana": "Jardins de Toumana, Djerba"}
DATE = "Prix et horaires relevés fin décembre 2026. Ils peuvent changer : appelle avant de te déplacer."
L = []
def G(mot, titre, sous, photo, pages, fiches, pratique, dm, texte, tags, src): L.append(dict(mot=mot, titre=titre, sous=sous, public="", photo=photo, pages=pages, fiches=fiches.split(), pratique=pratique + [DATE], dm=dm, legende=texte, tags=tags, sources=[S[k] for k in src.split()]))

G("JOURNEE", "Une journée, / à Djerba", "Quoi faire, heure par heure", "WMP-006@50,40", [
 ("WM-079@50,60", "Le matin,", "Houmt Souk à pied", [("9 h", "La criée du marché aux poissons, tous les matins. Sois là avant 10 h."), ("10 h", "Les souks et les fondouks, ces anciennes auberges de marchands autour d’une cour."), ("11 h 15", "Le fort Ghazi Mustapha, face à la mer : 8 dinars. L’hiver, de 9 h 30 à 16 h 30, fermé le vendredi."), ("12 h 30", "Un poisson grillé près du marché ou du port.")], "Tout se fait à pied, dans un rayon d’environ 1,5 km."),
 ("269@50,55", "L’après-midi,", "Erriadh, puis la mer", [("14 h", "Taxi pour Erriadh : 7 minutes, environ 5 dinars."), ("14 h 15", "Les fresques de Djerbahood. C’est gratuit, compte une à deux heures."), ("16 h", "Direction Sidi Jmour, sur la côte ouest, avec son petit port de pêche."), ("Le soir", "Le soleil se couche vers 17 h 15 fin décembre, vers 18 h mi-février.")], "Pour Sidi Jmour, demande au taxi de t’attendre, et mettez-vous d’accord sur le prix avant."),
 ("233@50,60", "Selon le jour,", "Ce qui change", [("Lundi, jeudi", "Grand marché de Houmt Souk le matin : commence par là."), ("Vendredi", "Fort et musée fermés à Houmt Souk. Va plutôt au marché de Midoun, le plus fréquenté de l’île."), ("Samedi", "La synagogue de la Ghriba est fermée. Les fresques, elles, se voient tous les jours."), ("Dimanche", "La Ghriba le matin, de 9 h à midi, puis les fresques à côté.")]),
 ("WM-116@50,60", "Selon tes envies,", "Trois autres idées", [("En famille", "Djerba Explore, à Midoun : crocodiles et musée, de 9 h à 17 h, fermé le lundi. 37 dinars dès 12 ans, 24 dinars de 4 à 12 ans."), ("Artisanat", "Guellala le matin, quand les potiers travaillent, puis son musée."), ("S’il pleut", "Le musée du patrimoine à Houmt Souk, puis une séance au cinéma L’Agora.")]),
 ("WM-165@50,50", "Les adresses,", "Touche pour y aller", [("Le fort", "Au bord de la mer, près du port. [[fort]]"), ("Le musée", "Avenue Habib Thameur, 8 dinars. [[musee]]"), ("Erriadh", "Les fresques partent du centre du village. [[erriadh]]"), ("Sidi Jmour", "Pour le coucher du soleil. [[jmour]]")])],
 "bouger manger", ["Budget de la journée, par personne : 8 dinars pour le fort, 10 à 20 pour un repas, et les taxis à partager.", "Prends des petites pièces et des petits billets : la carte est rare au souk.", "Les fresques sont sur des maisons habitées. On parle doucement et on demande avant de photographier quelqu’un.", "À la Ghriba : tête, épaules et genoux couverts, et un contrôle à l’entrée."],
 "Voilà ta journée à Djerba : la criée vers 9 h à Houmt Souk, les souks, le fort (fermé le vendredi), un poisson grillé, les fresques d’Erriadh l’après-midi, puis le coucher du soleil à Sidi Jmour. Dans le guide : quoi changer selon le jour de ta visite.",
 """Une seule journée à Djerba ? C’est court, mais ça vaut le coup si tu pars dans le bon ordre.

Commente JOURNEE et on t’envoie le programme heure par heure en PDF, en message.

Dedans : la criée de Houmt Souk, le fort, les fresques d’Erriadh, le coucher du soleil sur la côte ouest, et ce qu’il faut changer selon le jour de la semaine.""", "#Djerba #DjerbaEnUnJour #QueFaireADjerba #HoumtSouk #Djerbahood", "hs fort tar err road ghr rout exp ago")

G("HIVER", "Djerba, / en hiver", "Est-ce que ça vaut le coup ?", "k:barques-et-peche-20@50,60", [
 ("WM-125@50,38", "Le temps,", "Mois par mois", [("Décembre", "19° l’après-midi en moyenne. Mer autour de 20° au large."), ("Janvier", "18° l’après-midi, mer à 17°. Prévois un pull et une veste pour le soir."), ("Février", "19° l’après-midi, mer à 16°, la plus froide de l’année."), ("Mars", "21° l’après-midi, mer à 17°. Les journées rallongent.")], "La plage sert surtout à marcher : au bord, l’eau est encore plus fraîche qu’au large."),
 ("P02@50,60", "Quand il fait beau,", "On sort", [("Les flamants", "À Ras Rmel, de décembre à mars. Viens le matin ou en fin d’après-midi, et regarde de loin. [[ras]]"), ("La plage", "Sidi Mahrez, au calme en hiver. [[mahrez]]"), ("Le soleil", "Coucher vers 17 h 15 fin décembre, 17 h 30 mi-janvier, 18 h mi-février. La côte ouest est la mieux placée.")], "Pour Ras Rmel : chaussures fermées, de l’eau, et tu rapportes tes déchets."),
 ("WM-262@50,60", "Vent ou pluie,", "On reste à l’abri", [("Huilerie Fsili", "Un pressoir creusé sous terre, à Midoun. 10 dinars, 7 pour un enfant."), ("Guellala", "Le musée du village, de 8 h à 18 h en hiver."), ("Houmt Souk", "Le musée du patrimoine : 8 dinars, 9 h 30 à 16 h 30, fermé le vendredi."), ("Cinéma", "L’Agora affiche ses séances sur lagoradjerba.tn.")]),
 ("WM-105@50,50", "Trois jours,", "Sans se baigner", [("Jour 1", "Houmt Souk : la criée, les souks, le fort et le musée. Idéal un lundi ou un jeudi, jours de marché."), ("Jour 2", "Guellala : les potiers le matin, le musée, puis la mosquée Sidi Yati au bord de l’eau, à 2 km."), ("Jour 3", "Erriadh : la Ghriba avant midi, les fresques, puis les flamants ou Sidi Jmour au coucher du soleil.")], "La Ghriba est fermée le samedi, le fort et le musée du patrimoine le vendredi."),
 ("D049@50,60", "Au chaud,", "À table", [("Lablabi", "Soupe de pois chiches au cumin et à la harissa, avec du pain. Le plat de l’hiver."), ("Rouz jerbi", "Le riz de l’île, avec légumes verts et viande ou poisson."), ("Thé à la menthe", "Très sucré, 1 à 2 dinars. Tu peux demander moins de sucre."), ("Un repas", "10 à 20 dinars dans un restaurant local.")])],
 "bouger", ["Dans la valise : pull, veste coupe-vent, chaussures fermées, et un maillot si ton hôtel a une piscine chauffée.", "Certains restaurants et hôtels ferment en basse saison : appelle avant.", "Vent fort : le bac d’Ajim peut s’arrêter. On passe alors par la route d’El Kantara.", "Ramadan 2027 : attendu autour du 8 février, date à confirmer. Beaucoup d’horaires changent.", "En hiver, il est la même heure à Djerba et en France."],
 "Djerba en hiver : 18 à 21° l’après-midi, une mer à 16 ou 17° de janvier à mars, et peu de monde. Au programme : les flamants de Ras Rmel, les potiers de Guellala, le fort et les souks de Houmt Souk, et des idées à l’abri quand le vent souffle.",
 """Que faire à Djerba en hiver ? Marcher sur la plage, voir les flamants, et avoir les villages presque pour toi.

Commente HIVER et on t’envoie le guide en PDF, en message.

Dedans : la température de l’air et de la mer mois par mois, trois jours sans baignade, les sorties au soleil, et celles qui restent à l’abri du vent.""", "#DjerbaEnHiver #Djerba #SoleilEnHiver #VoyageTunisie #FlamantsRoses", "ras hs gue mg fsi tar man bac ago")

G("GOURMAND", "Que manger, / à Djerba", "Les plats à goûter, et leur prix", "253@50,50", [
 ("D046@50,60", "Les plats,", "De l’île", [("Rouz jerbi", "Le riz de Djerba : légumes verts, herbes, et viande ou poisson, cuits ensemble à la vapeur."), ("Le poisson", "Du jour, grillé, avec une salade et du citron."), ("Poisson séché", "Il donne du goût aux plats. Tu en verras au marché."), ("Les herbes", "Blettes sauvages et yazoul, un cousin de l’ail, dans beaucoup de recettes.")], "Au restaurant, demande le plat du jour : c’est souvent le plus frais."),
 ("259@50,55", "Dans la rue,", "Quatre classiques", [("La brik", "Une feuille très fine, frite, avec un œuf dedans. Environ 1 à 2 dinars."), ("Le fricassé", "Petit pain frit : thon, œuf dur, pomme de terre, olives et harissa."), ("Le kafteji", "Poivrons, tomates, courgettes, pommes de terre et œufs, hachés ensemble."), ("Le lablabi", "Soupe de pois chiches bien relevée, avec du pain. Surtout l’hiver.")], "Tu ne manges pas piquant ? Dis « bla harissa », sans harissa."),
 ("181@50,60", "Le poisson,", "Du marché à l’assiette", [("Vers 9 h", "La criée de Houmt Souk : les vendeurs annoncent le poisson lot par lot. C’est gratuit et ouvert à tous. [[poissons]]"), ("Pour acheter", "Demande le prix au kilo avant la pesée."), ("Pour manger", "Des restaurants à côté peuvent le griller. Demande le prix de la cuisson et des salades avant de t’asseoir.")], "Le lundi et le jeudi, le grand marché de Houmt Souk est juste à côté."),
 ("WM-394@50,55", "Où s’asseoir,", "Trois tables à Houmt Souk", [("El Fondouk", "Rue Moncef Bey, dans un ancien fondouk avec patio. Du petit déjeuner au dîner. [[fondouk]]"), ("El Hanout", "Cuisine tunisienne, dans le centre. [[hanout]]"), ("Haroun", "Au port de pêche, spécialités tunisiennes. [[haroun]]")], "À savoir|Appelle avant d’y aller : les horaires et la carte changent selon la saison."),
 ("WM-481@50,50", "La recette,", "Rouz jerbi pour quatre", [("Il te faut", "250 g de riz, 200 g de dinde, 3 carottes, 50 g de pois chiches cuits, persil, 5 gousses d’ail, laurier."), ("Le goût", "Tomate concentrée, harissa, tabel-karouia, huile d’olive, sel, poivre."), ("Prépare", "Trempe le riz 30 min. Coupe tout petit et mélange avec le riz égoutté."), ("Cuis", "1 h à la vapeur, à couvert, en remuant tous les quarts d’heure.")], "À savoir|Sur la photo : un couscous djerbien, l’autre grand plat de l’île.")],
 "jours bouger", ["Prix courants : café ou thé 1 à 3 dinars, repas local 10 à 20 dinars. Le poisson coûte plus cher.", "On déjeune de midi à 14 h, on dîne vers 20 h.", "Allergie ? Fais-la écrire en arabe et montre-la en cuisine. Thon, œuf et piment sont partout.", "Pourboire : libre, environ 10 % si tu es content.", "Le vin et la bière sont servis dans les hôtels et certains restaurants seulement."],
 "Que manger à Djerba : le rouz jerbi, le poisson de la criée, la brik à l’œuf, le fricassé et, l’hiver, le lablabi. Compte 1 à 2 dinars pour une brik et 10 à 20 dinars pour un repas local. Dans le guide : trois tables à Houmt Souk et la recette du riz.",
 """Tu connais le rouz jerbi ? C’est le riz de Djerba, et on t’a mis la recette dans le guide.

Commente GOURMAND et on t’envoie le guide en PDF, en message.

Dedans : les plats de l’île, ce qui se mange dans la rue et à quel prix, comment acheter ton poisson à la criée, trois tables à Houmt Souk avec leur plan d’accès, et la recette pour quatre.""", "#QueMangerADjerba #CuisineTunisienne #Djerba #RouzJerbi #HoumtSouk", "man mar hs fon han har riz")

G("PATRIMOINE", "Le patrimoine, / de Djerba", "Quoi voir en deux jours", "WM-363@50,50", [
 ("227@50,60", "Avant de partir,", "Quatre mots à connaître", [("UNESCO", "Djerba est inscrite depuis 2023 pour la façon dont ses habitants ont occupé l’île : 7 zones et 24 monuments."), ("Menzel", "Le domaine d’une famille : là où elle vit et là où elle travaille."), ("Houch", "La maison elle-même, fermée vers l’extérieur, autour d’une cour."), ("Fondouk", "L’ancienne auberge des marchands. Il en reste plusieurs à Houmt Souk.")]),
 ("WM-243@50,60", "Jour 1,", "Houmt Souk, à pied", [("9 h", "L’église Saint-Nicolas, construite en 1890 pour les pêcheurs d’éponges grecs. Gratuit, de 9 h à 16 h."), ("10 h", "Le fort Ghazi Mustapha, bâti en 1425. 8 dinars, 9 h 30 à 16 h 30 l’hiver."), ("Midi", "Les fondouks et les passages voûtés du centre."), ("14 h", "Le musée du patrimoine traditionnel : 8 dinars, une à deux heures.")], "Pas un vendredi : le fort et le musée sont fermés."),
 ("WM-225@50,50", "Jour 2,", "Le matin en voiture", [("9 h", "La Ghriba, à Erriadh. Ouverte de 9 h à midi, fermée le samedi. Faïences bleues, tenue couvrante, contrôle à l’entrée."), ("10 h 45", "La mosquée Fadhloun, près de Midoun, du XIVe siècle. 5 dinars, de 8 h à midi l’hiver, fermée le vendredi. La salle de prière ne se visite pas."), ("Midi", "Déjeuner à Midoun, à quelques minutes.")], "Le bon jour : du dimanche au jeudi. Tu trouves les deux ouvertes."),
 ("WM-143@50,60", "Jour 2,", "L’après-midi", [("13 h 30", "Sedouikech et sa mosquée souterraine : deux dômes blancs au milieu des oliviers."), ("15 h", "Sidi Yati, au bord de l’eau, à 2 km de Guellala. Elle ne sert plus au culte, l’entrée est libre."), ("16 h 30", "Sidi Jmour, sur la côte ouest. On la regarde de dehors, puis on attend le coucher du soleil.")], "Compte 15 à 25 minutes de route entre deux étapes."),
 ("WM-221@50,55", "Sous terre,", "Les huileries", [("Pourquoi", "Creuser gardait la fraîcheur, et les olives tombaient directement du champ dans le pressoir."), ("Fsili", "À Midoun : la meule de pierre et les presses. 10 dinars, 7 pour un enfant. [[fsili]]"), ("Guellala", "Une huilerie restaurée au Fondouk de la Poterie, entrée libre. [[poterie]]")]),
 ("WM-434@50,55", "Les adresses,", "Touche pour y aller", [("Jour 1", "[[eglise|L’église Saint-Nicolas]], [[fort|le fort]] et [[musee|le musée du patrimoine]]"), ("Le matin", "Jour 2 : [[ghriba|la Ghriba]] et [[fadhloun|Fadhloun]]"), ("L’après-midi", "Jour 2 : [[yati|Sidi Yati]] et [[jmour|Sidi Jmour]]"), ("En plus", "[[fsili|L’huilerie Fsili]] et [[poterie|celle de Guellala]]")], "Touche un nom souligné : la carte s’ouvre.")],
 "bouger", ["Pour le deuxième jour, prends une voiture ou un taxi à la journée. Fixe le prix avant de partir.", "Les mosquées où l’on prie se regardent de l’extérieur.", "Beaucoup de menzels sont habités : on reste sur le chemin, ou on demande.", "Dans tous les lieux de culte : épaules et genoux couverts."],
 "Voilà le patrimoine de Djerba en deux jours. Jour 1 à pied à Houmt Souk : l’église Saint-Nicolas, le fort de 1425, le musée. Jour 2 en voiture : la Ghriba, Fadhloun, Sedouikech, Sidi Yati et Sidi Jmour. Évite le vendredi et le samedi.",
 """Pourquoi Djerba est inscrite au patrimoine mondial ? Pas pour un monument : pour la façon dont on vivait sur l’île.

Commente PATRIMOINE et on t’envoie le guide en PDF, en message.

Dedans : deux jours de visite dans le bon ordre, les heures d’ouverture, les prix, les huileries sous terre, et la carte de chaque lieu.""", "#Djerba #PatrimoineMondial #UNESCO #PatrimoineTunisien #VisiterDjerba", "une road hs fort tar mid ghr rout gue fsi")

G("MER", "La mer, / à Djerba", "Quelle plage choisir ?", "k:plages-16@50,60", [
 ("088@50,60", "Choisis ta plage,", "Côte par côte", [("Sidi Mahrez", "Nord-est. Sable et eau peu profonde, services à côté. [[mahrez]]"), ("La Seguia", "Est, vers Aghir. Loin des grands hôtels. [[seguia]]"), ("Sidi Jmour", "Ouest. On y vient pour le coucher du soleil. [[jmour]]"), ("Souk el Guebli", "Sud. La plage du kitesurf, moins faite pour nager.")], "À savoir|Toute plage est publique, même devant un hôtel. Le transat : compris si tu dors à l’hôtel, payant sinon."),
 ("WM-024@50,78", "Se baigner,", "Mois par mois", [("Mai et juin", "Mer à 20 puis 24°. Les plages sont encore calmes."), ("Juillet, août", "27 à 29°, et 34° dans l’air. Évite le sable entre 11 h et 16 h."), ("Septembre", "28° : la meilleure période avec octobre, à 27°."), ("Nov. à avril", "De 24° en novembre à 16° en février. On marche plus qu’on ne nage.")], "À savoir|Températures moyennes au large. Au bord, l’eau est plus chaude l’été et plus fraîche l’hiver."),
 ("WM-078@50,45", "Sur l’eau,", "Kitesurf et paddle", [("Kitesurf", "Les écoles sont près d’Aghir et sur la route touristique. Une lagune est plus facile pour débuter. Demande un moniteur certifié IKO."), ("Paddle, kayak", "Par mer calme, avec un gilet. Demande d’abord le sens du vent."), ("Plongée", "Baptême dès 10 ans, 12 m au maximum (règles PADI).")], "Une école|Global Kite, à Sidi Zaid."),
 ("D101@50,88", "En bateau,", "Vers Ras Rmel", [("Le départ", "Au port de Houmt Souk. La sortie dure une bonne partie de la journée, avec baignade et repas."), ("À demander", "Le prix, la durée, le repas, les boissons, et un gilet pour chacun."), ("Les flamants", "On les voit surtout de décembre à mars. Choisis un bateau qui reste loin d’eux et sans musique.")], "S’il y a du vent, accepte le report. Demande avant de payer si tu es remboursé."),
 ("WM-199@50,55", "La sécurité,", "Avant d’entrer dans l’eau", [("Surveillance", "Choisis une plage avec un poste de secours. En 2026, 46 % des noyades ont eu lieu hors surveillance."), ("Drapeaux", "Rouge : on ne se baigne pas. Orange : grande prudence. Vert : baignade possible."), ("Le vent", "S’il souffle vers le large, ni bouée, ni matelas, ni paddle."), ("Ras Rmel", "Quatre noyades à l’été 2026 : ne te baigne pas hors surveillance.")], "En cas d’urgence|198 pour la Protection civile, 190 pour le SAMU.")],
 "bouger", ["Avec des enfants : un adulte reste à portée de bras, même quand l’eau arrive aux genoux.", "Sport nautique : vérifie que ton assurance le couvre.", "Après une plongée, pas d’avion tout de suite. Le centre te dit combien d’heures attendre.", "La marée se voit à Djerba : une lagune peut se vider dans la journée.", "Météo et mer du jour : meteo.tn"],
 "La mer à Djerba : Sidi Mahrez pour le sable et l’eau peu profonde, la Seguia pour le calme, Sidi Jmour pour le coucher du soleil. L’eau est la plus agréable de juin à octobre. Regarde les drapeaux, et choisis une plage surveillée. Urgence : 198.",
 """Quelle plage choisir à Djerba ? Ça dépend de ce que tu cherches, et du vent.

Commente MER et on t’envoie le guide en PDF, en message.

Dedans : les plages côte par côte, la température de l’eau mois par mois, le kitesurf, les sorties en bateau, et les règles simples pour se baigner tranquille.""", "#PlageDjerba #Djerba #SidiMahrez #KitesurfDjerba #VacancesTunisie", "pla eau ras kit noy inm")

G("ARTISAN", "Les artisans, / de Djerba", "Où les voir travailler", "WM-326@50,50", [
 ("WM-116@50,60", "La poterie,", "À Guellala", [("Le village", "Au sud de l’île, à environ 25 minutes de Houmt Souk. Les ateliers sont autour du rond-point à la grande jarre."), ("À voir", "Le tour, les fours et la terre cuite sans vernis, la spécialité du village."), ("L’heure", "Viens le matin. Beaucoup d’ateliers ferment aux heures chaudes."), ("Le prix", "Regarder est gratuit, et tu n’es pas obligé d’acheter.")]),
 ("WMP-001@50,50", "Le tissage,", "Un métier d’hommes", [("Le métier", "À Djerba, ce sont surtout les hommes qui tissent."), ("Le beskri", "L’étoffe que les femmes portent aux mariages, avec des fils de soie, d’or ou d’argent."), ("Où le voir", "L’atelier de Riadh Ben Taher, au village artisanal de Houmt Souk. [[village]]")], "Appelle avant : les ateliers n’ont pas d’horaires fixes."),
 ("WM-104@50,55", "La vannerie,", "Palmier et jonc", [("Le palmier", "Ses fibres deviennent paniers, luminaires et chapeaux à large bord."), ("Le jonc", "Coupé, séché au soleil, puis tissé en nattes."), ("Où aller", "Le Fondouk Boucheddakh, rue Moncef Bey, à Houmt Souk. [[boucheddakh]]")]),
 ("WM-115@50,60", "Une journée,", "D’un atelier à l’autre", [("9 h 30", "Guellala : les potiers, puis l’huilerie restaurée du Fondouk de la Poterie, entrée libre."), ("11 h 30", "Le musée du village, sur la colline. Compte une heure et demie, et 7 à 10 dinars."), ("14 h 30", "Houmt Souk : le village artisanal, avenue Habib Thameur, puis la vannerie rue Moncef Bey."), ("16 h", "Un thé dans un fondouk.")], "Évite le vendredi si tu veux ajouter le musée du patrimoine de Houmt Souk."),
 ("WM-105@50,50", "À toi,", "Essaie et rapporte", [("Au tour", "Poterie Mjahed Faouzi, à Guellala : initiation à 20 dinars l’heure, adultes et enfants. Réserve avant."), ("Ta pièce", "Elle doit sécher puis cuire plusieurs jours : tu ne repars pas avec le soir même."), ("Acheter", "Compare deux ou trois ateliers, et achète à celui qui fabrique."), ("Le retour", "Demande un emballage solide, et garde la poterie en cabine si elle y rentre.")]),
 ("WM-321@50,45", "Les adresses,", "Touche pour y aller", [("Guellala", "Fondouk de la Poterie, route de la Steg. [[poterie]]"), ("Musée", "8 h à 18 h l’hiver, 8 h à 20 h l’été. [[guellala]]"), ("Houmt Souk", "Village artisanal, avenue Habib Thameur. [[village]]"), ("Vannerie", "Fondouk Boucheddakh, rue Moncef Bey. [[boucheddakh]]")])],
 "bouger", ["Demande avant de photographier un artisan. Un achat, même petit, fait toujours plaisir.", "Le prix se discute, avec le sourire. Prévois des petits billets.", "Plat pour cuisiner ? Demande s’il va sur le feu et s’il est fait pour les aliments.", "Un colis lourd : pèse ta valise avant l’aéroport."],
 "Les artisans de Djerba : les potiers de Guellala le matin, le tissage et la vannerie à Houmt Souk l’après-midi. Regarder est gratuit. Pour essayer le tour, compte 20 dinars l’heure, sur réservation. Dans le guide : les adresses, avec la carte.",
 """Tu veux rapporter autre chose qu’un aimant ? Va voir ceux qui fabriquent.

Commente ARTISAN et on t’envoie le guide en PDF, en message.

Dedans : les potiers de Guellala, le tissage, la vannerie, une journée d’un atelier à l’autre, où essayer le tour, et comment bien acheter.""", "#Guellala #ArtisanatTunisien #Djerba #PoterieTunisienne #FaitMain", "art gue tis hs mg tar")

G("MARCHE", "Les marchés, / de Djerba", "Quel jour, quel village ?", "k:souks-et-marches-08@50,60", [
 ("111@50,60", "Du lundi,", "Au jeudi", [("Lundi", "Houmt Souk, le grand marché du centre."), ("Mardi", "Sedouikech, petit marché de village, à confirmer sur place."), ("Mercredi", "Pas de grand marché. Va voir la criée de Houmt Souk."), ("Jeudi", "Houmt Souk le matin. À Midoun, les étals s’installent dès l’après-midi.")], "Arrive vers 8 h. À 11 h 30, c’est presque fini."),
 ("WM-122@50,92", "Du vendredi,", "Au dimanche", [("Vendredi", "Midoun, le marché le plus fréquenté de l’île. Fruits, épices, vêtements et vannerie."), ("Samedi", "El May, à 10 minutes de Houmt Souk, à confirmer sur place."), ("Dimanche", "Erriadh et Ajim, à confirmer sur place. À Erriadh, tu peux enchaîner avec la Ghriba et les fresques.")], "Demande la veille à ton hôtel : un jour férié peut déplacer le marché."),
 ("WM-023@50,60", "Tous les matins,", "La criée de Houmt Souk", [("L’heure", "Vers 9 h ou 10 h, selon la pêche de la nuit."), ("Le spectacle", "Le vendeur, assis en hauteur, annonce chaque lot. Les acheteurs montent les prix d’un geste."), ("Ta place", "Reste sur le côté et laisse passer ceux qui travaillent. Le sol est mouillé. [[poissons]]")], "Tu veux acheter ? Demande le prix au kilo avant la pesée."),
 ("253@50,60", "Dans ton panier,", "Quoi rapporter", [("Épices", "Tabel, cumin, curcuma. Demande des petits sachets fermés."), ("Harissa", "En tube ou en bocal, dans la valise en soute."), ("Vannerie", "Paniers et chapeaux de palmier : légers et faciles à emporter."), ("Poterie", "Va à Guellala, directement chez celui qui la fabrique.")], "Évite les copies de marques : à la douane française, tu risques une amende."),
 ("098@50,50", "Discuter le prix,", "Sans se fâcher", [("Avant", "Regarde deux ou trois étals, et fixe ton prix."), ("Demande", "« Bkaddech ? » veut dire « combien ? »."), ("Réponds", "« Ghali barcha » : c’est très cher. Avec le sourire, toujours."), ("Fin", "Si tu dis oui, tu achètes. Sinon, « la, chokran » : non merci.")], "Fruits, légumes et poisson : le prix au kilo se discute peu.")],
 "manger bouger", ["Du liquide et des petits billets : la carte ne passe presque jamais.", "Sac fermé et devant toi dans la foule.", "Pour une photo, montre ton appareil et attends le oui.", "Mardi, samedi et dimanche : ces marchés viennent d’une seule source. Demande la veille."],
 "Les marchés de Djerba : Houmt Souk le lundi et le jeudi matin, Midoun le vendredi matin, et la criée au poisson tous les matins vers 9 h à Houmt Souk. Arrive vers 8 h, avec du liquide. Dans le guide : quoi rapporter et quoi dire pour discuter le prix.",
 """Quel jour est le marché à Djerba ? Ça dépend du village.

Commente MARCHE et on t’envoie le guide en PDF, en message.

Dedans : un marché pour chaque jour, l’heure où il faut arriver, la criée de Houmt Souk, quoi rapporter, et trois phrases pour discuter le prix.""", "#MarcheDjerba #HoumtSouk #Midoun #Djerba #SoukTunisie", "mar hs mid")

G("PRATIQUE", "Djerba pratique, / à garder", "Ce qu’il faut savoir avant de partir", "k:lagune-et-ras-rmel-10@50,50", [
 ("WM-327@50,60", "En cas d’urgence,", "Les bons numéros", [("190", "SAMU, pour un malaise ou un accident."), ("197", "Police."), ("198", "Protection civile : pompiers, et secours en mer."), ("Au téléphone", "Dis où tu es : la ville, la plage ou l’hôtel le plus proche.")], "Pour une pharmacie de nuit, demande à ton hôtel : la liste de garde change."),
 ("P05@50,60", "Arriver,", "De l’aéroport à l’hôtel", [("Papiers", "Français : passeport valable au moins 3 mois après l’arrivée. La carte d’identité ne suffit plus."), ("Taxi", "9 km jusqu’à Houmt Souk, 15 à 20 minutes. Au départ de l’aéroport, le compteur affiche 4,500 dinars."), ("Bus", "Vers Houmt Souk à 7 h 30, 8 h 30, 12 h 40, 17 h 40 et 18 h 40. 1 dinar."), ("Bagages", "1 dinar par bagage de plus de 10 kg en taxi.")]),
 ("119@50,60", "L’argent,", "Ce qu’il faut savoir", [("Le change", "1 euro vaut environ 3,3 dinars en décembre 2026."), ("Interdit", "On n’entre pas et on ne sort pas avec des dinars."), ("Au retour", "Garde le reçu de la banque pour rechanger tes dinars. Un ticket de distributeur ne suffit pas."), ("Sur place", "Café 1 à 3 dinars, repas local 10 à 20. Garde du liquide.")]),
 ("WM-484@50,50", "Quitter l’île,", "Bac ou route", [("Le bac", "D’Ajim à Jorf, avec ou sans voiture. La traversée dure une dizaine de minutes."), ("L’attente", "De 30 minutes à 3 heures en voiture l’été."), ("Le vent", "S’il est trop fort, le bac s’arrête."), ("La route", "Par El Kantara, vers Zarzis. C’est le plan B quand le bac s’arrête.")]),
 ("WM-037@50,55", "Chaque jour,", "Les petites choses", [("Météo", "meteo.tn, le site officiel, avec les alertes de vent."), ("Prises", "Comme en France, pas besoin d’adaptateur."), ("L’heure", "La même qu’en France l’hiver. Une heure de moins l’été."), ("Ramadan", "Attendu autour du 8 février 2027, à confirmer. Horaires réduits, repas après le coucher du soleil.")]),
 ("086@50,62", "Sous la main,", "Liens et cartes", [("L’aéroport", "[[aeroport]]"), ("Les louages", "Taxis collectifs vers le continent, à la gare routière de Houmt Souk. [[gare]]"), ("Conseils", "Avant de partir, lis la page Tunisie du site officiel de ton pays."), ("Une question", "Écris-nous sur Instagram, @visitedjerba.")])],
 "bouger", ["Photographie ton passeport et garde la copie sur ton téléphone.", "Un enfant mineur qui vit en France et part sans ses parents a besoin d’une autorisation de sortie signée.", "Note l’adresse et le numéro de ton logement, même sans réseau : c’est utile pour le taxi.", "Franco-Tunisiens : les règles d’entrée peuvent être différentes. Vérifie avec le consulat."],
 "Les infos à garder pour Djerba : SAMU 190, police 197, protection civile 198. Passeport obligatoire pour les Français. Taxi de l’aéroport : 15 à 20 minutes jusqu’à Houmt Souk. On ne sort pas de dinars du pays. Vent fort : le bac s’arrête, passe par El Kantara.",
 """Les infos pratiques de Djerba, réunies dans un seul guide à garder sur ton téléphone.

Commente PRATIQUE et on t’envoie le guide en PDF, en message.

Dedans : les numéros d’urgence, le trajet depuis l’aéroport, l’argent, le bac, la météo, et les papiers à vérifier avant de partir.""", "#Djerba #VoyageTunisie #PreparerSonVoyage #DjerbaPratique #ConseilsVoyage", "dip oaca taux uk bac inm hs")

G("AGENDA", "Djerba, / du 27 décembre au 15 janvier", "Quoi faire pendant les fêtes", "112@50,55", [
 ("187@50,50", "Avant le 31,", "Sorties et cinéma", [("Lundi 28", "Marché de Houmt Souk le matin. Dernier jour du Rendez-vous des artisans, Bourgo Mall, à Midoun."), ("Lundi 28", "Jumanji en français, 15 h, au cinéma L’Agora."), ("Mardi 29", "Avengers: Doomsday, 15 h, L’Agora."), ("Mercredi 30", "Dune : Troisième partie, 15 h, L’Agora.")], "Regarde les places restantes sur lagoradjerba.tn avant de partir."),
 ("WM-052@50,55", "Le 31 au soir,", "Où réveillonner", [("Houmt Souk", "El Fondouk, à partir de 21 h."), ("Avec concert", "Radisson Blu Palace, dîner à 20 h, concert à 22 h 30. Grand Casino, à 20 h."), ("Dîner de gala", "Jardins de Toumana, cocktail à 19 h 30. Hôtel Sidi Mansour, à 19 h 30. Hôtel Castille, vers 19 h.")], "Appelle pour le prix et les places. Dar El Bhar est complet."),
 ("WM-195@50,55", "Le 1er janvier,", "On prend son temps", [("Le matin", "Une marche à Sidi Mahrez. L’eau est fraîche, la plage est calme. [[mahrez]]"), ("Midoun", "Vendredi est le jour du marché. Avec le jour férié, demande la veille s’il a lieu."), ("À éviter", "Le fort et le musée de Houmt Souk : fermés le vendredi."), ("Le soir", "Hadoota à L’Agora, 20 h.")], "Le soleil se couche vers 17 h 20. Va à l’ouest de l’île."),
 ("WM-057@50,60", "En janvier,", "Du 2 au 15", [("Jusqu’au 3", "Sahbek Rajel 3, plusieurs séances par jour à L’Agora."), ("Du 7 au 10", "Mamsoos, à 20 h, L’Agora."), ("Jusqu’au 10", "Le Cinématdour, cinéma dans un camion, à côté de Bourgo Mall."), ("Vendredi 15", "Début des soldes d’hiver en Tunisie, pour six semaines.")]),
 ("P04@50,60", "Chaque semaine,", "Les rendez-vous", [("Lundi, jeudi", "Marché de Houmt Souk, le matin."), ("Vendredi", "Marché de Midoun, le matin."), ("Tous les jours", "La criée au poisson, vers 9 h, à Houmt Souk."), ("En hiver", "Les flamants à Ras Rmel, le matin ou en fin d’après-midi. [[ras]]")])],
 "vent bouger", ["Pour une soirée : réserve par téléphone et demande ce qui est compris.", "Le 31, réserve ton taxi de retour avant le dîner. De 21 h à 5 h, il coûte 50 % de plus.", "Avant une sortie en mer ou une longue route, regarde la météo sur meteo.tn."],
 "Djerba pendant les fêtes : le marché de Houmt Souk lundi et jeudi, le cinéma L’Agora presque tous les jours, et plusieurs dîners le 31. Le 1er janvier, le fort et le musée sont fermés : va marcher à Sidi Mahrez. Appelle avant pour les places et les prix.",
 """Tu es à Djerba pour les fêtes ? On a noté ce qui se passe, jour par jour.

Commente AGENDA et on t’envoie le programme en PDF, en message.

Dedans : les séances de cinéma, les dîners du 31, une idée pour le 1er janvier, et les marchés de la semaine.""", "#Djerba #NouvelAn2027 #SortirADjerba #AgendaDjerba #VacancesDeNoel", "ago cam bou tou sor sol inm mar")

G("SEMAINE", "Une semaine, / à Djerba", "7 jours, le programme complet", "257@50,55", [
 ("WM-152@50,60", "Jours 1 et 2,", "La mer, puis la ville", [("Jour 1", "Plage de Sidi Mahrez : sable et eau peu profonde. Premier dîner à Houmt Souk."), ("Jour 2", "Houmt Souk : la criée à 9 h, les souks, puis le fort. 8 dinars, fermé le vendredi.")], "Le grand marché de Houmt Souk a lieu le lundi et le jeudi matin."),
 ("269@50,55", "Jours 3 et 4,", "Les villages", [("Jour 3", "Erriadh le matin : la Ghriba avant midi, puis les fresques. L’après-midi, les potiers de Guellala."), ("Jour 4", "Midoun : le marché si c’est vendredi, l’huilerie sous terre les autres jours. Puis la plage.")], "La Ghriba est fermée le samedi. L’huilerie Fsili est fermée le lundi."),
 ("WM-073@50,60", "Jours 5 et 6,", "En mer, puis à l’ouest", [("Jour 5", "Sortie en bateau vers Ras Rmel si la mer est calme. Sinon, une balade à cheval."), ("Jour 6", "Ajim et son port de pêche, puis le coucher du soleil à Sidi Jmour. [[jmour]]")], "Demande au taxi de t’attendre à Sidi Jmour, et fixe le prix avant de partir."),
 ("WM-484@50,50", "Jour 7,", "Le Sud ou la plage", [("Envie de route", "Chenini et Tataouine : 5 à 6 h de route dans la journée, sans les arrêts. Pas de juin à août."), ("Envie de calme", "Une dernière matinée à la plage, et les achats à Houmt Souk.")], "Avant le Sud, regarde la carte officielle de ton pays. Pars tôt et rentre avant la nuit."),
 ("233@50,60", "Tu arrives,", "Par quoi commencer", [("Un samedi", "Dimanche : la Ghriba et les fresques. Lundi : le marché de Houmt Souk."), ("Un dimanche", "Lundi : Houmt Souk. Mardi : Erriadh et Guellala."), ("Un mercredi", "Jeudi : Houmt Souk. Vendredi : le marché de Midoun.")], "Garde le bateau pour le jour où il y a le moins de vent.")],
 "bouger vent", ["Houmt Souk est à 7 minutes d’Erriadh, 18 de Midoun et 25 de Guellala en voiture.", "Bateau, cheval ou quad : demande la durée, le prix et ce qui est compris avant de payer.", "À la Ghriba : tête, épaules et genoux couverts.", "Urgence médicale : 190. Protection civile : 198."],
 "Ta semaine à Djerba : plage et dîner à Houmt Souk, la criée et le fort, Erriadh et Guellala, Midoun, une sortie en bateau, Ajim et le coucher du soleil à Sidi Jmour. Le dernier jour : le Sud (pas de juin à août) ou la plage. Ghriba fermée le samedi, fort fermé le vendredi.",
 """Tu as 7 jours à Djerba et tu ne sais pas par quoi commencer ? Voilà le programme complet.

Commente SEMAINE et on t’envoie le guide en PDF, en message.

Dedans : quoi faire chaque jour, les jours de marché, ce qui est fermé, et par quoi commencer selon ton jour d’arrivée.""", "#Djerba #SemaineADjerba #QueFaireADjerba #VacancesTunisie #VoyageTunisie", "hs fort tar err ghr rout fsi ras road des")

G("BUDGET", "Djerba, / à petits prix", "Dès 13 € par jour, hors vol et sorties", "171@50,60", [
 ("WM-394@50,60", "Par jour,", "Et par personne", [("Serré", "42 à 85 dinars, soit 13 à 25 €."), ("Tranquille", "93 à 165 dinars, soit 28 à 49 €."), ("Hôtel", "189 à 334 dinars, soit 57 à 100 €.")], "Le calcul|Chambre à deux, repas et petits trajets. Hors vol et sorties. Estimation de décembre 2026."),
 ("259@50,50", "À table,", "Combien ça coûte", [("Un café", "1 à 3 dinars."), ("Une brik", "À l’œuf : environ 1 à 2 dinars."), ("Un repas", "Restaurant local : environ 10 à 20 dinars."), ("Le poisson", "Tu le choisis au marché de Houmt Souk et tu le fais griller à côté. Demande le prix du kilo avant.")]),
 ("052@50,45", "Gratuit,", "Ou presque", [("Les fresques", "Djerbahood, à Erriadh : 0 dinar. [[erriadh]]"), ("Les plages", "Le bord de mer est public. À ton hôtel, le transat est compris."), ("Les potiers", "Les regarder travailler à Guellala : 0 dinar. [[guellala]]"), ("Le bus", "De l’aéroport à Houmt Souk : 1 dinar.")]),
 ("WM-243@50,50", "Avec 100 dinars,", "Une journée entière", [("Le matin", "Un café et le fort de Houmt Souk : 11 dinars."), ("À midi", "Un repas : 20 dinars."), ("L’après-midi", "Taxi pour Erriadh et retour : 10 dinars. Les fresques sont gratuites."), ("Le soir", "Un repas : 20 dinars. Total : 61 dinars.")], "Il te reste 39 dinars pour le taxi du soir, ou un cadeau au souk."),
 ("111@50,55", "À éviter,", "Ce qui coûte cher", [("Taxi le soir", "De 21 h à 5 h, il coûte 50 % de plus."), ("Trop changer", "Change peu à la fois : on ne sort pas de dinars du pays."), ("Sans prix", "Bateau, quad, calèche : demande le prix avant de monter.")], "À plusieurs, partage le taxi : le compteur est le même.")],
 "bouger jours", ["1 euro vaut environ 3,3 dinars en décembre 2026.", "La taxe de séjour se paie en plus, par nuit et par personne dès 12 ans : 4 dinars en maison d’hôtes, 8 en 3 étoiles, 12 en 4 ou 5 étoiles.", "Garde du liquide : la carte est rare au souk."],
 "Djerba à petits prix, par jour et par personne, chambre à deux, hors vol et sorties : 42 à 85 dinars en serré, 93 à 165 en tranquille, 189 à 334 à l’hôtel. Et une journée entière à Houmt Souk et Erriadh pour 61 dinars, repas compris.",
 """Combien coûte vraiment une journée à Djerba ? On a relevé les prix : dès 13 € par jour et par personne, chambre à deux, hors vol et sorties.

Commente BUDGET et on t’envoie le guide en PDF, en message.

Dedans : trois budgets, le prix d’un repas et d’un taxi, ce qui est gratuit, et une journée entière avec moins de 100 dinars.""", "#Djerba #DjerbaPasCher #BudgetVoyage #VoyagePasCher #VacancesTunisie", "man tar oaca taux pla gue err")

G("ENFANTS", "Djerba, / en famille", "Quoi faire selon leur âge", "WM-153@50,45", [
 ("262@50,50", "À faire,", "Quatre idées", [("La plage", "Sidi Mahrez : sable et eau peu profonde. [[mahrez]]"), ("Les crocodiles", "Djerba Explore, à Midoun, de 9 h à 17 h, fermé le lundi. [[explore]]"), ("La poterie", "Une heure de tour à Guellala, dès 20 dinars. Les pièces sèchent plusieurs jours."), ("L’huilerie", "Fsili, creusée sous terre, à Midoun.")], "À savoir|Fin décembre 2026, le parc annonce que le spectacle de reptiles et le repas des crocodiles sont suspendus."),
 ("WM-302@50,60", "Selon l’âge,", "Ce qui leur va", [("0 à 3 ans", "La plage le matin, la sieste à midi. Prends un porte-bébé : les trottoirs sont rares."), ("4 à 7 ans", "Les crocodiles, les fresques d’Erriadh, un tour de potier."), ("8 à 12 ans", "Le fort et ses remparts, l’huilerie, le vélo en hiver."), ("Ados", "Kitesurf ou paddle. Quad : 16 ou 18 ans pour conduire, selon le loueur.")]),
 ("184@50,55", "Quatre jours,", "Une sortie par jour", [("Jour 1", "Plage de Sidi Mahrez."), ("Jour 2", "Djerba Explore, dès 9 h."), ("Jour 3", "Guellala : les potiers le matin, puis le musée du village."), ("Jour 4", "Houmt Souk : la criée à 9 h, puis le fort.")], "L’après-midi, repos ou plage. Le fort est fermé le vendredi."),
 ("P06@50,60", "Le prix,", "Pour deux adultes et deux enfants", [("0 dinar", "La plage, les fresques, regarder les potiers."), ("34 dinars", "L’huilerie Fsili : 10 par adulte, 7 par enfant."), ("122 dinars", "Djerba Explore : 37 dès 12 ans, 24 de 4 à 12 ans, gratuit avant 4 ans.")], "Le calcul|Avec deux enfants de 4 à 11 ans. Prix relevés fin décembre 2026."),
 ("WM-221@50,50", "Pluie ou vent,", "On fait quoi ?", [("L’huilerie", "On est à l’abri. Fermée le lundi. [[fsili]]"), ("Guellala", "Le musée du village et ses scènes de mariage avec des mannequins."), ("Le cinéma", "L’Agora passe aussi des films en français. Séances sur lagoradjerba.tn.")], "Appelle avant de prendre la route : les horaires changent en hiver.")],
 "bouger jours", ["À la plage, un adulte reste tout près, même en eau peu profonde. Drapeau rouge : personne à l’eau.", "L’été, pas de soleil entre 11 h et 16 h, et de l’eau toutes les heures.", "Siège auto : demande-le au loueur et vérifie-le avant de partir.", "Couches et lait se trouvent en supermarché et en pharmacie. Les petits pots sont plus rares.", "Urgence médicale : 190. Protection civile : 198."],
 "Djerba avec des enfants : la plage de Sidi Mahrez, les crocodiles de Djerba Explore (fermé le lundi), les potiers de Guellala, l’huilerie sous terre et le fort de Houmt Souk. Une sortie par jour, c’est assez. Pour deux adultes et deux enfants de 4 à 11 ans, Djerba Explore coûte 122 dinars.",
 """« On fait quoi demain ? » Si tes enfants te posent la question à Djerba, on a les réponses.

Commente ENFANTS et on t’envoie le guide en PDF, en message.

Dedans : quoi faire selon l’âge, quatre jours déjà organisés, le prix pour une famille de quatre, et les idées quand il pleut.""", "#Djerba #DjerbaEnFamille #VoyageEnFamille #VacancesAvecEnfants #VacancesTunisie", "enf exp fsi art mg fort tar quad ago")

G("ACTIVITES", "20 activités, / à Djerba", "Laquelle tu fais en premier ?", "234@50,5", [
 ("WM-078@50,50", "Sur l’eau,", "De 1 à 4", [("1. Kitesurf", "Avec une école, à Sidi Zaid."), ("2. Paddle", "Par vent faible, près du bord, avec un gilet."), ("3. Bateau", "Vers Ras Rmel, au départ du port de Houmt Souk."), ("4. Plongée", "Avec un club. Demande les diplômes et le certificat médical exigé.")]),
 ("D174@50,72", "En balade,", "De 5 à 8", [("5. Cheval", "Une heure au bord de l’eau suffit pour commencer."), ("6. Quad", "1 h 30 à 3 h avec un guide. Pour conduire : 16 ou 18 ans, selon le loueur."), ("7. Vélo", "L’île est plate. Circuits guidés à partir d’environ 40 dinars."), ("8. Dromadaire", "Sur la plage. Choisis un animal qui a l’air en bonne santé, et demande le prix avant.")]),
 ("WM-116@50,60", "Les métiers,", "De 9 à 12", [("9. Poterie", "Une heure de tour à Guellala : 20 dinars dans un atelier."), ("10. Tissage", "L’atelier Riadh Ben Taher."), ("11. Huilerie", "Fsili, sous terre : 10 dinars, 7 par enfant. [[fsili]]"), ("12. La criée", "Le poisson aux enchères, vers 9 h, à Houmt Souk. Gratuit.")]),
 ("N826@50,60", "À visiter,", "De 13 à 16", [("13. Djerbahood", "Les fresques d’Erriadh. Gratuit. [[erriadh]]"), ("14. La Ghriba", "La synagogue, de 9 h à midi, fermée le samedi."), ("15. Le fort", "À Houmt Souk : 8 dinars, fermé le vendredi. [[fort]]"), ("16. Djerba Explore", "Crocodiles et musée : 37 dinars, 24 de 4 à 12 ans. Fermé le lundi.")]),
 ("WM-195@50,60", "Au calme,", "De 17 à 20", [("17. Thalasso", "Des soins à l’unité, même sans dormir à l’hôtel. Réserve avant."), ("18. Flamants", "À Ras Rmel, de décembre à mars. On regarde de loin. [[ras]]"), ("19. Le marché", "Midoun le vendredi, Houmt Souk le lundi et le jeudi."), ("20. Le soir", "Le coucher du soleil à Sidi Jmour. [[jmour]]")])],
 "jours bouger", ["Avant de payer : la durée, le prix, l’assurance et ce qui se passe si le temps change.", "Quad : casque sur la tête et chaussures fermées. Vérifie que ton assurance voyage le couvre.", "Demande un parcours de quad qui évite Ras Rmel : les oiseaux y passent l’hiver.", "Vent vers le large : ni paddle, ni bouée."],
 "20 activités à Djerba : sur l’eau (kitesurf, paddle, bateau, plongée), en balade (cheval, quad, vélo, dromadaire), avec les artisans (poterie, tissage, huilerie, criée), en visite (Djerbahood, la Ghriba, le fort, Djerba Explore) et au calme (thalasso, flamants, marchés, coucher du soleil).",
 """Tu crois qu’à Djerba il n’y a que la plage ? On a compté 20 activités.

Commente ACTIVITES et on t’envoie la liste en PDF, en message.

Dedans : les sorties en mer, les balades, les ateliers, les visites, avec les prix qu’on a pu vérifier et les jours de fermeture.""", "#Djerba #ActivitesDjerba #QueFaireADjerba #SortirADjerba #VacancesTunisie", "quad velo eau kit art tis fsi err rout tar exp thal ras mar soir")

G("SORTIES", "Ce week-end, / à Djerba", "Du 1er au 3 janvier 2027", "P01@50,60", [
 ("WM-052@50,60", "Vendredi 1er,", "On démarre doucement", [("11 h", "Brunch du Nouvel An au Radisson Blu Athénée Palace, sur réservation."), ("Après-midi", "Une marche à Sidi Mahrez. [[mahrez]]"), ("17 h 20", "Le coucher du soleil, côté ouest, à Sidi Jmour. [[jmour]]"), ("20 h", "Hadoota au cinéma L’Agora, sous-titré en anglais.")], "Le fort et le musée de Houmt Souk sont fermés le vendredi."),
 ("WM-165@50,50", "Samedi 2,", "En ville", [("9 h", "La criée au poisson de Houmt Souk. [[poissons]]"), ("10 h 30", "Le fort, 8 dinars, puis les souks. [[fort]]"), ("Après-midi", "Les fresques d’Erriadh, gratuites. [[erriadh]]"), ("Le soir", "Sahbek Rajel 3, à 20 h à L’Agora, en version originale.")], "La Ghriba est fermée le samedi : garde-la pour dimanche."),
 ("WM-321@50,50", "Dimanche 3,", "Dans les villages", [("9 h", "La Ghriba, avant midi. Tête, épaules et genoux couverts. [[ghriba]]"), ("Midi", "On déjeune à Erriadh ou à Houmt Souk."), ("Après-midi", "Guellala : les potiers et le musée du village, jusqu’à 18 h. [[guellala]]")], "Dernier jour affiché de Sahbek Rajel 3 au cinéma L’Agora."),
 ("P02@50,60", "Selon tes envies,", "Trois autres idées", [("En famille", "Djerba Explore, à Midoun, de 9 h à 17 h. [[explore]]"), ("À deux", "Un thé à Houmt Souk, puis le coucher du soleil à l’ouest."), ("Gratuit", "Les flamants de Ras Rmel, le matin, de loin. [[ras]]")], "Prends une veste : en janvier, il fait frais dès que le soleil se couche.")],
 "vent bouger", ["Le 1er janvier est férié : appelle avant de te déplacer.", "Regarde les places restantes sur lagoradjerba.tn.", "Regarde le vent sur meteo.tn, surtout pour Ras Rmel.", "De 21 h à 5 h, le taxi coûte 50 % de plus."],
 "Ce week-end à Djerba. Vendredi : brunch sur réservation ou marche à Sidi Mahrez, et cinéma le soir. Samedi : la criée, le fort et les fresques d’Erriadh. Dimanche : la Ghriba avant midi, puis Guellala. Le 1er janvier est férié : appelle avant de te déplacer.",
 """Tu es à Djerba du 1er au 3 janvier ? Voilà quoi faire, jour par jour.

Commente SORTIES et on t’envoie le programme en PDF, en message.

Dedans : un brunch, des séances de cinéma, ce qui est ouvert ou fermé, et des idées en famille, à deux ou sans rien dépenser.""", "#Djerba #SortirADjerba #WeekendADjerba #AgendaDjerba #QueFaireADjerba", "bru ago fort tar err rout mg exp ras soir inm")

# Quatre guides du 27/12/2026, tires des questions les plus posees par les voyageurs (transport d'abord). Sources lues le 27/12/2026.
YP = "https://www.yalladjerba.com/preparer/"
S |= {"dep": YP + "se-deplacer-a-djerba", "transf": YP + "transfert-aeroport-djerba", "arg": YP + "argent-a-djerba", "sante": YP + "sante-et-numeros-utiles-djerba", "dorm": YP + "ou-dormir-a-djerba", "hotf": "https://www.yalladjerba.com/preparer/hotels-pour-les-familles", "quand": YP + "quand-partir-a-djerba", "bud": "https://www.yalladjerba.com/preparer/budget-sejour-a-djerba", "loue": YP + "louer-une-voiture-a-djerba",
      "dips": "https://www.diplomatie.gouv.fr/fr/information-par-pays/tunisie/conseils-aux-voyageurs-securite", "dipu": "https://www.diplomatie.gouv.fr/fr/information-par-pays/tunisie/conseils-aux-voyageurs-informations-utiles", "ram": "https://www.lapresse.tn/2026/02/11/ramadan-en-tunisie-ce-que-les-touristes-doivent-savoir-pour-profiter-du-pays/", "ramd": "https://www.lapresse.tn/2026/09/07/ramadan-2027-voici-les-dates-prevues-du-mois-sacre-et-de-laid-el-fitr/", "uksec": "https://www.gov.uk/foreign-travel-advice/tunisia/safety-and-security", "mus": "https://www.patrimoinedetunisie.com.tn/fr/musees/musee-du-patrimoine-traditionnel-de-djerba/apercu/"}

G("FAQ", "Djerba, / 24 réponses", "Les questions les plus posées", "k:djerbahood-08@50,60", [
 ("191@50,60", "Se déplacer,", "Taxi ou voiture", [("Sans voiture ?", "Oui, si tu dors à Houmt Souk ou près des hôtels. Isolé dans un village, loue-en une."), ("Le taxi ?", "Au compteur : 0,900 dinar au départ, puis environ 0,58 par km."), ("Uber, Bolt ?", "Non, aucun des deux ne roule à Djerba."), ("Louer ?", "Dès 90 dinars par jour, plus l’essence. Deux ou trois jours peuvent suffire.")], "Demande toujours que le compteur soit allumé. S’il est « en panne », prends le taxi suivant."),
 ("P05@50,60", "Arriver,", "Les papiers et le trajet", [("Quel papier ?", "Français : le passeport. La carte d’identité ne suffit plus."), ("Un visa ?", "Non, pour les Français jusqu’à trois mois."), ("Vers Midoun ?", "Environ 24 km, 18 dinars de jour, 28 de 21 h à 5 h."), ("Siège bébé ?", "Presque jamais en taxi. Demande-le en réservant un transfert.")], "Le prix d’un taxi vaut pour la voiture, pas par personne."),
 ("240@50,55", "L’argent,", "Dinars, carte, budget", [("Quelle carte ?", "Visa et Mastercard passent dans les hôtels. Au souk et en taxi : du liquide."), ("Retirer ?", "Les frais sur place tournent autour de 10 à 12 dinars. Retire moins souvent."), ("Un repas ?", "10 à 20 dinars dans un restaurant local."), ("Une semaine ?", "À deux, sur place, sans voiture : environ 190 à 290 €. Hors vol, chambre et excursions.")]),
 ("088@50,60", "La plage,", "Où et quand", [("La plus connue ?", "Sidi Mahrez, au nord-est : sable et eau peu profonde."), ("Plage d’hôtel ?", "Le sable est public. Le transat est payant seulement si tu ne dors pas à l’hôtel."), ("Quand nager ?", "De juin à octobre. En mars, la mer est à 17°."), ("Avec enfants ?", "Une plage surveillée. Demande laquelle à ton hôtel, l’été.")], "Drapeau rouge : on ne se baigne pas. Urgence en mer : 198."),
 ("WM-243@50,60", "Sur place,", "Quoi faire", [("Combien ?", "Trois jours pour voir l’île, une semaine avec la mer et le Sud."), ("S’il pleut ?", "L’huilerie sous terre, le musée de Guellala ou le cinéma."), ("Le désert ?", "En un jour, c’est beaucoup de route. Dors une nuit là-bas."), ("Le soir ?", "Un dîner vers 20 h à Houmt Souk, puis un thé sur une place.")]),
 ("WM-327@50,60", "Santé,", "Et tranquillité", [("L’eau ?", "Bois-la en bouteille, capsule fermée. Évite celle du robinet."), ("Un vaccin ?", "Aucun n’est obligatoire. Vois ton médecin pour les rappels."), ("Seule ?", "Reste dans les endroits fréquentés et évite les plages vides la nuit."), ("Les arnaques ?", "Demande le prix avant : taxi, bateau, calèche, quad.")], "Avant de partir, lis la page Tunisie du site officiel de ton pays.")],
 "jours", ["Numéros à garder : SAMU 190, police 197, protection civile 198.", "En voiture, la vitesse est limitée à 70 km/h sur l’île, et on évite de rouler la nuit hors des grands axes.", "Garde le reçu du bureau de change : il est demandé pour rechanger tes dinars."],
 "Djerba en 24 réponses : taxi au compteur (environ 0,58 dinar par km), pas d’Uber ni de Bolt, passeport obligatoire pour les Français, baignade de juin à octobre, trois jours pour voir l’île. Dans le guide : l’argent, la plage, la pluie, le désert et la santé.",
 """Peut-on visiter Djerba sans voiture ? Combien coûte un taxi ? Quand se baigner ? On a répondu aux 24 questions qui reviennent le plus.

Commente FAQ et on t’envoie le guide en PDF, en message.

Dedans : taxi et location, papiers et aéroport, budget, plages, sorties, santé et eau du robinet. Des réponses courtes, avec les prix.

Il manque ta question ? Écris-la en commentaire.""", "#Djerba #VoyageDjerba #ConseilsVoyage #TaxiDjerba #VacancesTunisie", "dep transf arg sante pla quand bud loue dip dips dipu fsi mg ago")

G("SAISON", "Quand partir, / à Djerba", "L’année, mois par mois", "WM-024@50,60", [
 ("P02@50,60", "L’hiver,", "Janvier à mars", [("Janvier", "18° l’après-midi, mer à 17°. Peu de monde. Une veste pour le soir."), ("Février", "19°, mer à 16°, la plus froide de l’année. Le Ramadan est attendu vers le 8 en 2027."), ("Mars", "21°, mer à 17°. Bien pour marcher et pour le vélo.")], "De décembre à mars, on voit des flamants à Ras Rmel. Regarde-les de loin."),
 ("269@50,55", "Le printemps,", "Avril à juin", [("Avril", "24° l’après-midi. Parfait pour les villages. La mer reste fraîche."), ("Mai", "27°, mer à 20°. Les premiers bains, si tu n’es pas frileux."), ("Juin", "31°, mer à 24°. On se baigne, et il y a moins de monde qu’en août.")]),
 ("WM-152@50,60", "L’été,", "Juillet à septembre", [("Juillet, août", "34°, mer de 27 à 29°. Le plus chaud, le plus cher et le plus fréquenté."), ("Dans la journée", "Les visites tôt le matin, l’ombre de 11 h à 16 h."), ("Septembre", "32°, mer à 28°. Le calme revient après la rentrée.")], "De juin à août, pas de désert : il y fait bien plus chaud qu’à Djerba."),
 ("WM-195@50,60", "L’automne,", "Octobre à décembre", [("Octobre", "28°, mer à 27°. Le mois qui permet presque tout : bain, visites et Sud."), ("Novembre", "23°, mer à 24°. Encore quelques bains, et la récolte des olives."), ("Décembre", "19°, mer à 20°. Doux au soleil, frais dès le soir.")], "Il pleut surtout d’octobre à décembre, rarement longtemps."),
 ("D101@50,80", "Selon ton envie,", "Le bon mois", [("Nager", "Juin, septembre et octobre : mer chaude, moins de monde."), ("Visiter", "Avril, mai, octobre et novembre."), ("Le désert", "D’octobre à avril. Prends un pull pour la nuit."), ("Petit budget", "L’hiver, hors vacances scolaires : vols et chambres sont souvent moins chers.")])],
 "vent jours", ["Températures moyennes de l’après-midi à Djerba, et de la mer au large. Une année n’est pas l’autre.", "Le vent change tout : 24° avec du vent, ça paraît frais. Emporte un coupe-vent.", "Avec des enfants petits : mai, juin, septembre et octobre sont plus faciles que juillet et août."],
 "Quand partir à Djerba : juin, septembre et octobre pour la mer, avril, mai et octobre pour les visites, d’octobre à avril pour le désert, l’hiver pour le calme et les flamants. Dans le guide : la température de l’air et de la mer, mois par mois.",
 """Quel est le meilleur mois pour partir à Djerba ? Ça dépend : tu veux nager, visiter ou voir le désert ?

Commente SAISON et on t’envoie le guide en PDF, en message.

Dedans : la météo de Djerba mois par mois, la température de la mer en février, en avril, en août et en octobre, et le bon mois selon ton envie.

Et toi, tu pars quel mois ?""", "#QuandPartirADjerba #MeteoDjerba #Djerba #VoyageTunisie #VacancesAuSoleil", "quand inm ras ramd dips")

G("DORMIR", "Où dormir, / à Djerba", "Choisis d’abord le coin de l’île", "WM-327@30,60", [
 ("WM-057@50,55", "Choisis ton coin,", "Trois façons de vivre l’île", [("Près des plages", "De Sidi Mahrez à Aghir : les grands hôtels, la mer et tout sur place."), ("Houmt Souk", "Le port, les souks, les cafés et les restaurants à pied. Pour nager, tu prends un taxi."), ("Un village", "Erriadh, par exemple : le calme, les vieilles maisons à cour. Une voiture aide beaucoup.")], "Regarde l’adresse sur une carte : « zone touristique » peut être loin de la plage."),
 ("227@50,60", "Hôtel, maison,", "Ou location ?", [("L’hôtel", "Simple avec des enfants ou pour un court séjour. On sort moins."), ("Maison d’hôtes", "Quelques chambres, souvent dans une maison à cour. Demande si le dîner est servi."), ("La location", "De la place et une cuisine. Il faut faire les courses et pouvoir se déplacer.")]),
 ("P06@50,60", "Tout compris,", "Bon plan ou pas ?", [("Oui, si", "Tu veux rester à la plage, ou si tes enfants grignotent toute la journée."), ("Non, si", "Tu visites chaque jour : tu paies des repas que tu ne prends pas."), ("Entre les deux", "La demi-pension laisse le déjeuner libre pour goûter la cuisine de l’île.")], "Demande si les boissons et les goûters sont compris, et à quelles heures."),
 ("240@50,55", "En plus du prix,", "La taxe de séjour", [("4 dinars", "Maison d’hôtes, location ou hôtel 2 étoiles."), ("8 dinars", "Hôtel 3 étoiles."), ("12 dinars", "Hôtel 4 ou 5 étoiles."), ("Un exemple", "Deux adultes, sept nuits en 4 étoiles : 168 dinars, environ 50 €.")], "Comment ça marche|Par nuit et par personne dès 12 ans, dix nuits au plus. Tarif des visiteurs étrangers."),
 ("WM-046@50,55", "Avant de payer,", "Pose ces questions", [("Ouvert ?", "L’hiver, des hôtels ferment ou réduisent leurs services. Demande ce qui marche à tes dates."), ("Chauffée ?", "La piscine, et la chambre aussi, de novembre à avril."), ("Les enfants ?", "Âge et heures du club, chambre familiale, lit bébé."), ("Annuler ?", "Jusqu’à quand, et combien ça coûte.")], "Pose tes questions par écrit et garde les réponses."),
 ("P05@50,60", "Le trajet,", "Depuis l’aéroport", [("Houmt Souk", "9 km. Environ 10 dinars en taxi, de jour."), ("Sidi Mahrez", "25 km. Environ 19 dinars."), ("Midoun", "24 km. Environ 18 dinars."), ("La nuit", "De 21 h à 5 h, c’est 50 % de plus.")], "Le calcul|Au compteur, sans les bagages ni l’attente. Prix par voiture.")],
 "bouger", ["Une seule adresse suffit pour une semaine : l’île se traverse en moins d’une heure.", "Le camping sauvage est interdit en Tunisie : prévois un logement.", "Un chauffage à gaz dans une location ? Demande quand il a été vérifié, et aère."],
 "Où dormir à Djerba : près de Sidi Mahrez pour la plage, à Houmt Souk pour tout faire à pied, à Erriadh pour le calme. Pense à la taxe de séjour : 4, 8 ou 12 dinars par nuit et par personne dès 12 ans. Dans le guide : les questions à poser avant de payer.",
 """Où dormir à Djerba : Midoun, Houmt Souk ou Erriadh ? Choisis d’abord le coin de l’île, ensuite l’hôtel.

Commente DORMIR et on t’envoie le guide en PDF, en message.

Dedans : trois coins de l’île, hôtel, maison d’hôtes ou location, tout compris ou pas, la taxe de séjour, le taxi depuis l’aéroport, et les questions à poser avant de payer.""", "#OuDormirADjerba #HotelDjerba #MaisonDHotes #Djerba #VacancesTunisie", "dorm hotf bud transf dipu")

G("RAMADAN", "Djerba, / pendant le Ramadan", "Ce qui change quand tu visites", "WM-105@50,50", [
 ("WM-165@50,50", "Les dates,", "En 2027", [("Le début", "Attendu le lundi 8 février. L’annonce officielle se fait juste avant, avec la lune."), ("La fin", "Attendue autour du 9 ou du 10 mars, avec la fête de l’Aïd."), ("Le coucher", "Le soleil se couche vers 17 h 50 au début du mois, vers 18 h 20 à la fin.")], "Un départ prévu à ces dates ? Tu peux venir, le séjour a juste un autre rythme."),
 ("WMP-001@50,50", "En journée,", "Un autre rythme", [("Dans la rue", "Les villages sont plus calmes, et beaucoup de gens ne mangent pas et ne boivent pas jusqu’au soir."), ("Manger", "Beaucoup de cafés et de restaurants ferment le jour. Les hôtels servent en général comme d’habitude."), ("Toi", "Tu n’as pas à jeûner. Mange, bois et fume à l’abri des regards.")], "Prends de l’eau et un encas dans ton sac, et fais ta pause dans un coin tranquille."),
 ("WM-079@50,60", "Les visites,", "Plutôt le matin", [("Le fort", "À Houmt Souk : de 9 h à 17 h pendant le Ramadan, fermé le vendredi."), ("Le musée", "Le musée du patrimoine : mêmes heures, même jour de fermeture."), ("Les ateliers", "Viens le matin. L’après-midi, certains ferment plus tôt."), ("La nature", "La plage et les flamants de Ras Rmel ne changent pas d’horaire.")], "Appelle la veille : chaque lieu choisit ses horaires."),
 ("WM-481@50,50", "Le soir,", "L’île se réveille", [("Au coucher", "La rupture du jeûne : souvent des dattes et de l’eau, puis une soupe et la brik."), ("Pour dîner", "Réserve une table après le coucher du soleil, et arrive un peu en avance."), ("Ensuite", "Les cafés rouvrent, on se promène, on mange des gâteaux.")], "On t’invite à partager le repas ? Apporte des dattes ou des gâteaux."),
 ("111@50,55", "Côté pratique,", "Ce qu’il faut prévoir", [("Le taxi", "Évite de partir juste avant le coucher du soleil : tout le monde rentre."), ("L’alcool", "Il n’est plus vendu en magasin. Des hôtels et quelques lieux en servent encore."), ("La tenue", "Dans les villages, épaules et genoux couverts."), ("L’Aïd", "Beaucoup de commerces ferment. Fais tes achats avant.")])],
 "bouger", ["Pour dire bonjour ce mois-là : « Ramadan mabrouk ».", "Un peu de patience en fin d’après-midi : la journée a été longue pour ceux qui jeûnent.", "Avec des enfants : ils peuvent manger normalement. Choisis un hôtel qui sert le midi.", "Une excursion ? Demande avant si le déjeuner est prévu, et où."],
 "Djerba pendant le Ramadan (attendu du 8 février au 9 ou 10 mars 2027) : le jour est calme, beaucoup de restaurants sont fermés, mais les hôtels servent en général. Visite le matin, dîne après le coucher du soleil. Dans le guide : horaires, tenue et taxis.",
 """Tu pars à Djerba pendant le Ramadan ? Bonne nouvelle : tu peux visiter, il suffit de s’organiser.

Commente RAMADAN et on t’envoie le guide en PDF, en message.

Dedans : les dates attendues en 2027, où manger en journée, les horaires du fort et du musée, ce qui se passe le soir, et les gestes simples pour respecter ceux qui jeûnent.""", "#RamadanTunisie #Djerba #VoyagerPendantLeRamadan #ConseilsVoyage #VoyageTunisie", "ramd ram uksec fort mus dipu")

G("TROISJOURS", "Trois jours, / à Djerba", "Le programme, sans perdre de temps", "l:ttg-fort-barque@50,60", [
 ("l:ttg-barques@50,60", "Jour 1,", "Houmt Souk et la mer", [("9 h", "La criée au marché aux poissons, puis les souks et les fondouks. [[poissons]]"), ("11 h", "Le fort, face à la mer : 8 dinars, fermé le vendredi. [[fort]]"), ("Midi", "Un poisson grillé près du marché. Demande le prix avant."), ("Après-midi", "La plage de Sidi Mahrez : sable et eau peu profonde. [[mahrez]]")], "Tu arrives un lundi ou un jeudi ? C’est le grand marché de Houmt Souk."),
 ("l:hood-fresque-rue@50,60", "Jour 2,", "Erriadh, Guellala, l’ouest", [("9 h", "La Ghriba, avant midi. Fermée le samedi. [[ghriba]]"), ("10 h 30", "Les fresques de Djerbahood, à pied et gratuites. [[erriadh]]"), ("Après-midi", "Les potiers de Guellala, puis le musée du village. [[guellala]]"), ("Le soir", "Le coucher du soleil à Sidi Jmour. [[jmour]]")], "Prends une voiture ou un taxi à la journée, et fixe le prix avant de partir."),
 ("l:holiday-catamaran@50,60", "Jour 3,", "Au choix", [("La mer", "Une sortie en bateau si le vent est faible, ou une heure à cheval au bord de l’eau."), ("Midoun", "Le marché le vendredi matin. Les autres jours : l’huilerie sous terre, fermée le lundi. [[fsili]]"), ("Le calme", "Une dernière matinée à la plage, puis les achats à Houmt Souk.")], "Le Sud en une journée, c’est 5 à 6 h de route. Avec trois jours, reste sur l’île."),
 ("233@50,60", "Ton jour d’arrivée,", "Change l’ordre", [("Un jeudi", "Vendredi : Midoun et la plage. Samedi : Houmt Souk. Dimanche : Erriadh et Guellala."), ("Un vendredi", "Samedi : Houmt Souk. Dimanche : Erriadh et Guellala. Lundi : la mer."), ("Un dimanche", "Lundi : Houmt Souk. Mardi : Erriadh et Guellala. Mercredi : au choix.")], "Garde le bateau pour le jour où il y a le moins de vent."),
 ("P05@50,60", "Où dormir,", "Pour tout voir", [("Houmt Souk", "Tu fais le premier jour à pied, et les restaurants sont à côté."), ("Côté plages", "De Sidi Mahrez à Aghir, pour nager dès le matin. Les villages se font en taxi."), ("Une voiture ?", "Pour le jour 2, elle aide. Pour les autres jours, le taxi suffit.")])],
 "bouger manger", ["Houmt Souk est à 7 minutes d’Erriadh, 18 de Midoun et 25 de Guellala en voiture.", "Garde des petits billets : la carte est rare au souk.", "À la Ghriba : tête, épaules et genoux couverts, et un contrôle à l’entrée.", "Urgence médicale : 190. Protection civile : 198."],
 "Voilà tes trois jours à Djerba. Jour 1 : la criée, le fort et la plage de Sidi Mahrez. Jour 2 : la Ghriba avant midi, les fresques d’Erriadh, les potiers de Guellala et le coucher du soleil à Sidi Jmour. Jour 3 : la mer ou Midoun. Dans le guide : l’ordre à changer selon ton jour d’arrivée.",
 """Que faire à Djerba en 3 jours ? Trois jours suffisent pour voir l’île, si tu pars dans le bon ordre.

Commente TROISJOURS et on t’envoie le programme en PDF, en message.

Dedans : Houmt Souk et sa criée, la plage de Sidi Mahrez, la Ghriba, les fresques de Djerbahood, les potiers de Guellala, le coucher du soleil à Sidi Jmour, et l’ordre à changer selon ton jour d’arrivée.

Avec ou sans voiture ? Où dormir pour un court séjour ? Les réponses sont dans le guide.

Tu pars avec qui ?""", "#Djerba #QueFaireADjerba #ItineraireDjerba #WeekendDjerba #VoyageTunisie", "hs fort err ghr gue pla fsi")

G("ZERO", "Djerba, / pour zéro dinar", "12 choses à faire sans payer", "l:hood-fresque-village@50,60", [
 ("l:hood-fresque-lotus@50,60", "Dans les villages,", "De 1 à 3", [("1. Djerbahood", "Les fresques d’Erriadh, dans la rue, à toute heure. Compte une à deux heures. [[erriadh]]"), ("2. Les potiers", "À Guellala, regarder est gratuit et tu n’es pas obligé d’acheter. Viens le matin. [[guellala]]"), ("3. L’huilerie", "Celle du Fondouk de la Poterie, à Guellala : entrée libre. [[poterie]]")], "Les fresques sont sur des maisons habitées : on parle doucement."),
 ("l:ttg-barques@50,60", "À Houmt Souk,", "De 4 à 7", [("4. La criée", "Vers 9 h, tous les matins, au marché aux poissons. [[poissons]]"), ("5. Les souks", "Les ruelles couvertes et les fondouks, ces anciennes auberges de marchands."), ("6. L’église", "Saint-Nicolas, bâtie en 1890 pour les pêcheurs d’éponges grecs. [[eglise]]"), ("7. Le port", "Les barques et les filets, à deux pas du fort.")], "Le lundi et le jeudi matin, c’est aussi le grand marché."),
 ("l:toumana-parasol-mer@50,60", "Au bord de l’eau,", "De 8 à 10", [("8. La plage", "Le bord de mer est public, même devant un hôtel. [[mahrez]]"), ("9. Sidi Yati", "Une petite mosquée au bord de l’eau, à 2 km de Guellala. Entrée libre. [[yati]]"), ("10. Le soleil", "Il se couche côté ouest, à Sidi Jmour. [[jmour]]")], "À savoir|Le transat : compris si tu dors à l’hôtel, payant sinon. Ta serviette, elle, ne coûte rien."),
 ("WM-021@50,55", "Au calme,", "11 et 12", [("11. Flamants", "À Ras Rmel, surtout de décembre à mars. On les regarde de loin. [[ras]]"), ("12. Marchés", "Midoun le vendredi matin, Houmt Souk le lundi et le jeudi matin. Regarder ne coûte rien. [[midoun]]")], "Le premier dimanche du mois, les musées et sites publics sont gratuits pour les Tunisiens et les résidents."),
 ("l:hood-fresque-ronde@50,50", "Une journée,", "Sans rien payer", [("9 h", "La criée, puis les souks de Houmt Souk."), ("11 h", "L’église Saint-Nicolas et le port."), ("14 h", "Les fresques d’Erriadh."), ("Le soir", "Le coucher du soleil sur la côte ouest.")], "Il reste le repas, de 10 à 20 dinars, et les trajets. Houmt Souk vers Erriadh : environ 5 dinars.")],
 "bouger jours", ["Mets des chaussures confortables : tout se fait à pied, sauf les trajets entre villages.", "Prends de l’eau et un chapeau, même au printemps.", "Demande avant de photographier quelqu’un.", "On te propose une visite « gratuite » ? Demande si un pourboire est attendu."],
 "Voilà 12 choses gratuites à Djerba : les fresques d’Erriadh, les potiers de Guellala, la criée et les souks de Houmt Souk, l’église Saint-Nicolas, la plage, Sidi Yati, le coucher du soleil à Sidi Jmour, les flamants l’hiver et les marchés. Le guide donne aussi une journée complète.",
 """Que faire à Djerba gratuitement ? On en a compté douze, et la journée est déjà remplie.

Commente ZERO et on t’envoie la liste en PDF, en message.

Dedans : les fresques de Djerbahood, les potiers de Guellala, la criée de Houmt Souk, les plages, une mosquée au bord de l’eau, les flamants l’hiver, les jours de marché, et une journée complète sans rien payer.

Tu voyages avec un petit budget ? Garde cette publication.

Et toi, c’est quoi ton endroit gratuit préféré ?""", "#Djerba #DjerbaGratuit #QueFaireADjerba #PetitBudget #Djerbahood", "err gue hs ras pla mar")

G("HOUMTSOUK", "Houmt Souk, / en une matinée", "La balade, étape par étape", "k:houmt-souk-11@50,50", [
 ("l:ttg-barques@50,60", "De 9 h à 10 h 30,", "La criée et les souks", [("9 h", "Le marché aux poissons. Le vendeur, assis en hauteur, annonce chaque lot. [[poissons]]"), ("9 h 45", "Les souks : les ruelles couvertes, les bijoux, les épices et les tissus."), ("10 h 15", "Les fondouks, ces anciennes auberges de marchands autour d’une cour.")], "Tout se fait à pied, dans un rayon d’environ 1,5 km."),
 ("l:ttg-fort-barque@50,60", "De 10 h 30 à midi,", "L’église, puis le fort", [("10 h 30", "L’église Saint-Nicolas, bâtie en 1890 pour les pêcheurs d’éponges grecs. Gratuit. [[eglise]]"), ("11 h", "Le fort Ghazi Mustapha, face à la mer. 8 dinars. L’hiver, de 9 h 30 à 16 h 30. [[fort]]"), ("Midi", "Le port de pêche, juste à côté.")], "Le fort et le musée sont fermés le vendredi."),
 ("259@50,50", "À midi,", "On mange où ?", [("Le poisson", "Tu le choisis au marché et tu le fais griller à côté. Demande le prix de la cuisson avant."), ("En patio", "El Fondouk, rue Moncef Bey. [[fondouk]]"), ("Au centre", "El Hanout, cuisine tunisienne. [[hanout]]"), ("Au port", "Haroun, spécialités tunisiennes. [[haroun]]")], "Un repas dans un restaurant local : 10 à 20 dinars. Le poisson coûte plus cher."),
 ("WM-327@50,60", "L’après-midi,", "Si tu as le temps", [("Le musée", "Le musée du patrimoine : 8 dinars, une à deux heures. [[musee]]"), ("Les artisans", "Le village artisanal, avenue Habib Thameur, pour le tissage. [[village]]"), ("Les paniers", "Le Fondouk Boucheddakh, rue Moncef Bey. [[boucheddakh]]"), ("Le soir", "Un film à L’Agora. Séances sur lagoradjerba.tn.")]),
 ("l:holiday-bracelets@50,50", "Le bon jour,", "Pour venir", [("Lundi, jeudi", "Le grand marché : plus de monde et plus d’ambiance. Arrive vers 8 h."), ("Vendredi", "Fort et musée fermés. Va plutôt à Midoun."), ("Les autres jours", "La criée et les souks, au calme.")], "Au souk, regarde deux ou trois étals avant de dire un prix. Et garde le sourire.")],
 "bouger manger", ["Prends des petites pièces et des petits billets : la carte est rare au souk.", "Le sol de la criée est mouillé : chaussures fermées.", "Les mosquées où l’on prie se regardent de l’extérieur.", "Demande avant de photographier un commerçant."],
 "Voilà ta matinée à Houmt Souk : la criée vers 9 h, les souks et les fondouks, l’église Saint-Nicolas, le fort (8 dinars, fermé le vendredi), le port, puis un poisson grillé. Dans le guide : les cartes, trois tables et quoi faire l’après-midi.",
 """Que faire à Houmt Souk ? Une matinée suffit, si tu commences par le poisson.

Commente HOUMTSOUK et on t’envoie la balade étape par étape en PDF, en message.

Dedans : l’heure de la criée, les souks, les fondouks, l’église des pêcheurs d’éponges, le fort face à la mer, où déjeuner, et le meilleur jour pour venir.

Quel jour est le marché de Houmt Souk ? Où manger du poisson grillé à Djerba ? C’est dans le guide.

Tu commencerais par le souk ou par le port ?""", "#HoumtSouk #Djerba #QueFaireADjerba #SoukDjerba #VoyageTunisie", "hs fort tar mar fon han har ago")

G("MIDOUN", "Que faire, / à Midoun", "Le marché, et tout ce qu’il y a autour", "240@50,55", [
 ("119@50,60", "Le marché,", "C’est le vendredi", [("Le jour", "Le vendredi matin. C’est le plus fréquenté de l’île. [[midoun]]"), ("La veille", "Les étals s’installent dès le jeudi après-midi."), ("À trouver", "Fruits, épices, vêtements, ustensiles et vannerie."), ("L’heure", "Arrive vers 8 h. À 11 h 30, c’est presque fini.")], "Après le marché, prends un thé sur la place, à l’ombre des grands arbres."),
 ("l:ddjerba-huilerie@50,55", "À visiter,", "Trois lieux", [("L’huilerie", "Fsili, creusée sous terre : 10 dinars, 7 pour un enfant. Fermée le lundi. [[fsili]]"), ("Fadhloun", "Une mosquée fortifiée du XIVe siècle : 5 dinars, le matin, fermée le vendredi. [[fadhloun]]"), ("Le parc", "Djerba Explore : crocodiles et musée, de 9 h à 17 h, fermé le lundi. [[explore]]")], "Le vendredi : le marché. Pour Fadhloun : un autre matin."),
 ("l:holiday-crocodiles@50,60", "Une journée,", "Avec les enfants", [("9 h", "Djerba Explore. 37 dinars dès 12 ans, 24 de 4 à 12 ans, gratuit avant."), ("Midi", "Un repas simple dans le centre : 10 à 20 dinars."), ("14 h", "L’huilerie, bien au frais sous la terre."), ("16 h", "La plage de Sidi Mahrez. [[mahrez]]")], "Pas un lundi : le parc et l’huilerie sont fermés."),
 ("l:toumana-paillote@50,60", "Tout près,", "La mer", [("Sidi Mahrez", "Au nord-est. Sable et eau peu profonde, avec des services à côté. [[mahrez]]"), ("La Seguia", "À l’est, vers Aghir, plus loin des grands hôtels. [[seguia]]"), ("Le transat", "Compris si tu dors à l’hôtel. Payant si tu viens d’ailleurs.")], "Toute plage est publique, même devant un hôtel."),
 ("WM-198@50,55", "Y aller,", "Et y dormir", [("Houmt Souk", "18 minutes. Environ 11 dinars en taxi, de jour. Cinq bus par jour environ."), ("L’aéroport", "24 km. Environ 18 dinars en taxi, de jour."), ("Dormir", "Dans une maison d’hôtes au calme, ou dans un hôtel de la côte, à quelques minutes.")])],
 "manger vent", ["Le marché est plus petit en hiver.", "À Fadhloun : épaules et genoux couverts. La salle de prière ne se visite pas.", "Au marché, fixe ton prix avant de discuter, et si tu dis oui, tu achètes.", "Pendant le Ramadan, les horaires changent : vérifie la veille."],
 "Voilà Midoun : le marché le vendredi matin, l’huilerie Fsili sous la terre (fermée le lundi), la mosquée Fadhloun le matin sauf vendredi, Djerba Explore et ses crocodiles (fermé le lundi), et la plage de Sidi Mahrez à côté. Dans le guide : les cartes et une journée avec des enfants.",
 """Que faire à Midoun ? Beaucoup passent sans s’arrêter. Un vendredi matin, tu comprends vite qu’ils ont tort.

Commente MIDOUN et on t’envoie le guide en PDF, en message.

Dedans : le marché le plus fréquenté de l’île, une huilerie creusée sous terre, une mosquée fortifiée du XIVe siècle, les crocodiles de Djerba Explore, les plages à côté, les prix et les jours de fermeture.

Quel jour est le marché de Midoun ? Comment y aller depuis Houmt Souk ? On te répond dedans.

Tu viens pour le marché ou pour la plage ?""", "#Midoun #Djerba #QueFaireADjerba #MarcheMidoun #DjerbaMidoun", "mid mar exp fsi pla")

G("FLAMANTS", "Les flamants roses, / de Djerba", "Où et quand les voir", "P02@50,50", [
 ("l:ddjerba-coucher-crique@60,50", "Quand venir,", "La bonne période", [("Les mois", "Surtout de décembre à mars. L’été, il y en a peu, ou pas du tout."), ("L’heure", "Le matin ou en fin d’après-midi : la lumière est douce et il y a moins de monde."), ("Pas promis", "Ce sont des oiseaux sauvages. Certains jours, ils sont ailleurs.")], "Garde-toi un deuxième jour possible, sans vent."),
 ("l:holiday-lagon-drone@50,45", "Où aller,", "Ras Rmel", [("Le lieu", "Une longue langue de sable au nord de l’île, avec des lagunes. [[ras]]"), ("Son surnom", "« L’île aux flamants ». En vrai, c’est une presqu’île."), ("À pied", "Le sable est long et il n’y a pas d’ombre. Prends de l’eau et des chaussures fermées."), ("En bateau", "Départ du port de Houmt Souk, surtout à la belle saison.")], "Beaucoup de bateaux partent d’avril à octobre, quand il y a moins de flamants."),
 ("l:holiday-flamants-pont@50,60", "Sans les déranger,", "Le bon geste", [("La distance", "S’ils lèvent tous la tête ou marchent vite, tu es trop près. Recule."), ("Le bruit", "On parle bas, sans musique et sans drone."), ("Le chien", "En laisse, ou à la maison."), ("L’envol", "Ne les fais jamais voler pour une photo : ils perdent des forces.")], "Des jumelles valent mieux que dix pas de plus."),
 ("WM-195@50,60", "La photo,", "Même de loin", [("Le zoom", "Avec un téléphone, prends-les en groupe, avec la mer autour."), ("Le soleil", "Garde-le dans ton dos : le rose ressort mieux."), ("Le détail", "Attends un reflet dans l’eau calme. Le matin, c’est plus facile.")], "Photographie d’abord, puis range ton téléphone cinq minutes."),
 ("052@50,45", "Le savais-tu,", "Pour les enfants", [("Le rose", "Il vient de leur nourriture, comme les petites crevettes. Les jeunes sont gris."), ("La patte", "Ils se reposent souvent sur une seule."), ("Le bec", "Ils mangent la tête à l’envers et filtrent l’eau avec le bec.")], "Joue à les compter : le premier qui se trompe paie le goûter.")],
 "bouger vent", ["Pas de baignade hors surveillance à Ras Rmel : quatre noyades à l’été 2026.", "Rapporte tes déchets, même un mouchoir.", "Vent fort : reporte la sortie, surtout en bateau.", "Bateau : demande la durée, le prix, et s’il reste loin des oiseaux."],
 "Voilà où voir les flamants roses à Djerba : à Ras Rmel, au nord de l’île, surtout de décembre à mars, le matin ou en fin d’après-midi. Ils sont sauvages, donc jamais garantis. Reste loin, sans musique ni drone, et prends des jumelles si tu en as.",
 """Où voir les flamants roses à Djerba ? En ce moment, c’est la bonne saison.

Commente FLAMANTS et on t’envoie le guide en PDF, en message.

Dedans : le lieu, les bons mois, la bonne heure, comment les photographier sans les déranger, et de quoi répondre aux enfants qui demandent pourquoi ils sont roses.

Est-ce qu’on les voit toute l’année ? Faut-il prendre un bateau ? On te répond dans le guide.

Tu en as déjà vu en vrai ?""", "#FlamantsRoses #Djerba #RasRmel #NatureTunisie #QueFaireADjerba", "ras eau noy")

# Le guide complet : les meilleures pages des autres guides, rangees par chapitre. Une correction dans un guide passe ici toute seule.
CH = [("Préparer,", "Quand, où dormir, combien", "SAISON4 PRATIQUE1 PRATIQUE2 DORMIR0 BUDGET0"), ("Une journée,", "Ou une semaine", "JOURNEE0 JOURNEE1 SEMAINE0 SEMAINE1 SEMAINE2 SEMAINE3"), ("Les villages,", "Houmt Souk, Erriadh, Midoun, Guellala", "HOUMTSOUK0 HOUMTSOUK1 ZERO0 MIDOUN0 MIDOUN1 ARTISAN0"),
      ("La mer,", "Les plages et la sécurité", "MER0 MER1 MER4 FLAMANTS1"), ("Les activités,", "Vingt idées", "ACTIVITES0 ACTIVITES1 ACTIVITES2 ACTIVITES3 ACTIVITES4 ENFANTS1"), ("À table,", "Quoi goûter et où", "GOURMAND0 GOURMAND1 GOURMAND2 GOURMAND3"), ("Sur place,", "Transports, jours et urgences", "PRATIQUE3 PRATIQUE0")]
def complet():
    import re; X = {g["mot"]: g for g in L}; P = []; C = []
    for a, b, l in CH: C.append((len(P) + 3, a, b)); P += [X[m]["pages"][int(i)] for m, i in re.findall(r"([A-Z]+)(\d)", l)]
    G("VOYAGE", "Tout Djerba, / dans un seul guide", "Préparer, visiter, manger, bouger", "l:depart-ruelle-bleue@50,70", P, "bouger jours vent",
     ["Touche un nom souligné : la carte s’ouvre.", "Tu pars bientôt ? Garde ce PDF sur ton téléphone, il s’ouvre sans réseau.", "En 2027, le Ramadan est attendu vers le 8 février. Beaucoup d’horaires changent pendant un mois.", "Urgence médicale : 190. Police : 197. Protection civile : 198."],
     "Voilà le guide complet de Djerba : quand partir, où dormir, le budget, une journée ou une semaine jour par jour, Houmt Souk, Erriadh, Midoun, Guellala, les plages, 20 activités, les plats à goûter, les taxis et les numéros utiles. Garde-le sur ton téléphone, il s’ouvre sans réseau.",
     """Tu prépares un voyage à Djerba ? On a tout mis dans un seul guide, gratuit.

Commente VOYAGE et on t’envoie le PDF, en message.

Dedans : quand partir à Djerba, où dormir, quel budget, le programme d’une journée et d’une semaine, Houmt Souk, Djerbahood, Midoun, Guellala, les plages, 20 activités, quoi manger, les prix des taxis, les jours de marché et les numéros utiles.

Que faire à Djerba ? Combien de jours ? Faut-il une voiture ? Tu n’auras plus à chercher partout.

Garde cette publication, et envoie-la à la personne qui part avec toi.""".replace("le PDF, en message", "tout en PDF, en message"), "#Djerba #GuideDjerba #QueFaireADjerba #VoyageTunisie #VacancesDjerba", "hs err mid gue pla man dip oaca")
    L[-1] |= dict(gros=True, chapitres=C)
complet()

# Le soir : lieux verifies le 27/12/2026. Sunset, La Tavla, Muja, Bolero et Vega : ouverts, confirme par le proprietaire. Flamingo : bar du Radisson Blu, nom confirme par le proprietaire.
S |= {"bars": "https://toumana.com/bars-djerba", "cas": "https://www.sortiradjerba.com/shop-page/events/aux-rythmes-de-la-nuit/le-reveillon-de-la-saint-sylvestre-2027-au-grand-casino-djerba/", "moo": "https://www.sortiradjerba.com/shop-page/events/aux-rythmes-de-la-nuit/le-reveillon-de-la-saint-sylvestre-2027-a-the-moon-club-djerba/", "gyg": "https://www.getyourguide.com/djerba-l302/nightlife-bars-tc109/"}
from importlib.util import spec_from_file_location as _s, module_from_spec as _m   # SOIR : textes dans soir.py, mise en page dans magazine.py
from pathlib import Path as _P
_f = _s("soir", _P(__file__).with_name("soir.py")); _v = _m(_f); _f.loader.exec_module(_v)
G("SOIR", "Ce soir, / on fait quoi ?", "Dîner, boire un verre, danser ou marcher", "l:toumana@50,80", _v.PAGES, "", [],
 "Sortir le soir à Djerba : 24 pages, plus de 40 adresses, chacune avec sa carte. Choisis ton envie page 2, puis touche le numéro. Hors saison, regarde la story du lieu avant de partir.",
 """Ce soir, tu as envie de quoi ? Un coucher de soleil, un dîner à deux, un thé, un verre en hauteur ou une piste de danse ?

Commente SOIR et on t’envoie le guide en PDF, en message.

Dedans : plus de 40 adresses à Djerba avec, pour chacune, la raison d’y aller et sa carte. Et six soirées déjà prêtes, en amoureux, entre amis, avec les enfants ou sans alcool.""", "#Djerba #DjerbaLeSoir #SortirADjerba #HoumtSouk #QueFaireADjerba", "soir bars")
L[-1] |= dict(magazine=True, gros=True, chapitres=_v.CHAPITRES, Q=_v.Q, envies=_v.ENVIES, **_v.ENV)
_f = _s("famille", _P(__file__).with_name("famille.py")); _v = _m(_f); _f.loader.exec_module(_v)   # FAMILLE : meme mise en page
G("FAMILLE", "Djerba, / en famille", "Quoi faire à chaque âge, où manger, où sortir", "k:bateau-pirate-07@50,60", _v.PAGES, "", [],
 "Djerba avec tes enfants : quoi faire à chaque âge, où manger, où dormir, et une semaine déjà organisée. Choisis leur envie page 2, puis touche le numéro. Les fermes et les ateliers se réservent avant.",
 """Tu viens à Djerba avec tes enfants ? Garde ça !

Commente FAMILLE et on t’envoie le guide en PDF, en message.

Dedans : des idées pour chaque âge, du bébé à l’ado, les crocodiles, les fermes, une chasse au trésor prête à jouer, où manger et où dormir, un passeport et un diplôme à gagner, et une semaine déjà organisée.

Tu connais des parents qui partent bientôt ? Envoie-leur.""", "#Djerba #DjerbaEnFamille #VacancesEnFamille #VoyageAvecEnfants #QueFaireADjerba", "enf exp art")
L[-1] |= dict(magazine=True, gros=True, chapitres=_v.CHAPITRES, Q=_v.Q, envies=_v.ENVIES, **_v.ENV)
def _guide(f, *a): global _v; _s_ = _s(f, _P(__file__).with_name(f + ".py")); _v = _m(_s_); _s_.loader.exec_module(_v); G(a[0], a[1], a[2], a[3], _v.PAGES, "", [], *a[4:]); L[-1].update(magazine=True, gros=True, chapitres=_v.CHAPITRES, Q=_v.Q, envies=_v.ENVIES, **_v.ENV)
L[:] = [g for g in L if g["mot"] != "ACTIVITES"]   # l'ancien ne sert plus qu'aux pages du guide VOYAGE
_guide("activites", "ACTIVITES", "Qu’est-ce qu’on fait, / à Djerba ?", "17 activités, avec durée, âge et saison", "k:cheval-et-caleche-15@38,60",
 "Les activités à Djerba : combien de temps ça dure, dès quel âge, et quand y aller. Choisis ton envie page 2, puis touche le numéro. Dis-nous laquelle te tente, on t’aide à réserver.",
 """Tu crois qu’à Djerba on ne fait que bronzer ?

Commente ACTIVITES et on t’envoie le guide en PDF, en message.

Dedans : 17 activités, en mer, à cheval, chez un potier ou en cuisine. Pour chacune, la durée, l’âge, la saison et notre conseil. Plus un plan B quand le vent se lève, et les 6 questions à poser avant de réserver.

Tu commencerais par laquelle ?""", "#Djerba #ActivitesDjerba #QueFaireADjerba #SortirADjerba #VacancesTunisie", "exp art fsi")
_guide("ados", "ADOS", "Djerba, / avec tes ados", "Ils ont déjà dit qu’ils allaient s’ennuyer ?", "k:kitesurf-12@45,50",
 "Djerba avec tes ados : quoi faire dès quel âge, un défi photo, où manger, où sortir et trois journées prêtes. Donne-leur le téléphone page 2 : c’est eux qui choisissent.",
 """« On va s’ennuyer. » Ils l’ont déjà dit, non ?

Commente ADOS et on t’envoie le guide en PDF, en message.

Dedans : le kitesurf, la bouée, le padel, les décors de La Guerre des étoiles, un défi photo à Djerbahood, les endroits où manger entre eux, et trois journées déjà prêtes.

Envoie-le à ton ado et laisse-le choisir.""", "#Djerba #DjerbaEnFamille #VacancesAvecAdos #QueFaireADjerba #VoyageEnFamille", "exp art")
_guide("bebe", "BEBE", "Djerba, / avec un bébé", "La plage, les siestes, les trajets, la valise", "l:toumana-paillote@50,60",
 "Djerba avec un bébé : une journée type, les plages faciles, les sorties courtes, où dormir, quoi demander à l’hôtel et la valise à cocher. En cas de fièvre ou de doute, appelle un médecin.",
 """Tu viens à Djerba avec un bébé ? On t’aide à tout préparer.

Commente BEBE et on t’envoie le guide en PDF, en message.

Dedans : une journée organisée autour des siestes, les plages les plus simples, les sorties qu’on peut arrêter quand on veut, les questions à poser à l’hôtel, et la valise à cocher.

Tu connais de jeunes parents qui n’osent pas partir ? Envoie-leur.""", "#Djerba #DjerbaAvecBebe #VoyagerAvecBebe #VacancesEnFamille #JeunesParents", "exp art")
