"""Guide ADOS : textes. Suite de FAMILLE. Memes regles, memes sources (FAMILLE-SOURCES.md, ACTIVITES-SOURCES.md)."""
from importlib.util import spec_from_file_location as s, module_from_spec as m
from pathlib import Path
_ = s("famille", Path(__file__).with_name("famille.py")); F = m(_); _.loader.exec_module(F); c, p = F.c, F.p
Q = F.Q | {"mahrez": "Plage Sidi Mehrez, Djerba", "matmata": "Hôtel Sidi Driss, Matmata", "hadada": "Ksar Hadada, Tataouine", "ajim": "Ajim, Djerba", "douz": "Douz, Tunisie"}
ENVIES = [("Apprendre le kitesurf", "Dès 12 ans environ", "eau"), ("Finir à l’eau", "La bouée tractée", "eau"), ("Jouer au padel", "Bourgo Arena", "terre"), ("Galoper sur la plage", "Aghir ou Sidi Jmour", "terre"), ("Faire de belles photos", "Le défi Djerbahood", "defi"), ("Voir des décors de cinéma", "Matmata et Ajim", "sud"),
 ("Dormir dans le désert", "Une nuit sous la tente", "sud"), ("Manger un burger", "Baba Slim ou Chicky’s", "manger"), ("Sortir le soir", "Midoun ou Houmt Souk", "soir"), ("Cuisiner, écrire, modeler", "Les ateliers", "mains"), ("Ne rien décider", "Trois journées prêtes", "jours")]
PAGES = [
 ("", "Ils ont le droit", "Dès quel âge ?", dict(cle="ages", modele="tableau", cols="1.2fr 1fr 1.5fr", tete=["Activité", "Âge", "Bon à savoir"], rangs=[["Kitesurf", "12 ans", "Avec ton accord", "eau"], ["Plongée", "8 à 10 ans", "À l’aise dans l’eau"], ["Bouée tractée", "8 ans", "Avec un adulte", "eau"], ["Paddle", "À demander", "Il faut savoir nager", "eau"], ["Jet-ski", "Passager", "Seul un adulte conduit", "eau"], ["Quad, buggy", "Passager", "Un adulte conduit", "terre"], ["Cheval", "6 ans", "Dis son vrai niveau", "terre"], ["Padel, foot", "Tous", "Réserve le terrain", "terre"], ["Cuisine", "7 ans", "Compter 5 heures", "mains"], ["Calligraphie", "7 ans", "2 heures", "mains"]],
  conseil="Demande avant de leur en parler|Un « non » à l’arrivée, devant tout le monde, ça gâche la journée.")),
 p("eau", "k:kitesurf-13@50,50", "Sur l’eau,", "Ils vont tomber et rire", [
  c("Le kitesurf", "La lagune", "On a pied partout, donc on tombe et on recommence. Une journée pour essayer, plusieurs pour vraiment glisser.", "kite"),
  c("La bouée tractée", "Sidi Mehrez ou Aghir", "Quinze minutes, plusieurs dessus, et le pilote va plus vite si tout le monde est d’accord.", "mahrez"),
  c("Le jet-ski, derrière toi", "Sidi Mehrez ou Aghir", "Ils montent en passagers. Et ils te diront que tu ne vas pas assez vite.", "aghir"),
  c("Le paddle à plusieurs", "La lagune", "Sans vent, le matin. Le premier qui tombe paie le goûter.")], "Gilet pour tous, même pour celui qui nage très bien."),
 p("terre", "k:cheval-et-caleche-14@50,50", "Sur terre,", "Ça bouge aussi", [
  c("Le padel ou le foot", "Bourgo Arena", "À l’intérieur, au frais, jusqu’au soir. Pas de partenaire ? Demande à l’accueil si des joueurs cherchent quelqu’un.", "arena", "bourgo_arena_djerba"),
  c("Le cheval sur la plage", "Aghir ou Sidi Jmour", "Pour un ado qui monte déjà, demande un groupe de son niveau. Sinon, il va s’ennuyer au pas.", "adada"),
  c("Le buggy à deux", "Sur les pistes", "Tu conduis, il est à côté. C’est peut-être la meilleure discussion des vacances."),
  c("Les trampolines", "Twin Park, au Bourgo Mall", "Même à 14 ans. Ça ferme à 20 h.", "twin")], "Chaussures fermées pour tout, sauf la plage."),
 ("k:djerbahood-05@50,40", "Le défi photo", "De Djerbahood", dict(cle="defi", modele="chasse", intro="Une heure, un téléphone chacun. Le soir, on vote.", liste=["Une fresque avec quelqu’un devant", "La même, sans personne", "Une photo prise du sol", "Un détail plus petit que ta main", "Trois couleurs, pas une de plus", "Une ombre", "Une porte et son dessin", "Celle que tu publierais"], carte="erriadh", conseil="Avant de publier|Note le nom de l’artiste, souvent écrit au bas du mur. Et demande toujours à une personne avant de la prendre.")),
 p("sud", "k:matmata-10@50,45", "Les décors", "De La Guerre des étoiles", [
  c("L’hôtel Sidi Driss", "Matmata", "La maison de Luke, creusée dans la terre. Ils la reconnaîtront avant toi. Faisable dans la journée, avec de la route.", "matmata"),
  c("Ksar Hadada", "Près de Tataouine", "D’anciens greniers à étages, utilisés pour le tournage de l’épisode I. On monte, on descend, on se perd.", "hadada"),
  c("Ajim, sans quitter l’île", "Djerba", "Des façades de la ville ont servi pour Mos Eisley. Il n’y a pas de panneau partout : cherche les photos avant de partir.", "ajim"),
  c("Une nuit sous la tente", "Douz ou Ksar Ghilane", "Le feu, le pain cuit dans le sable, et presque pas de réseau.", "douz")], "Demande combien d’heures de route il y a. Et charge les téléphones avant.", legende="Matmata"),
 p("mains", "k:table-djerbienne-02@50,55", "Un atelier,", "Mais pas une leçon", [
  c("Cuisiner puis manger", "Erriadh, 5 heures", "Le marché, le couscous, la brik à plier. Un ado qui a faim fait un très bon élève.", "erriadh"),
  c("Écrire son prénom en arabe", "Houmt Souk, 2 heures", "Avec un roseau et de l’encre. Il repart avec sa feuille, et une jolie photo de profil.", "hsouk"),
  c("Tourner un bol", "Guellala, 2 à 3 heures", "C’est plus dur que dans les vidéos. Fais-le au début du séjour, la pièce doit sécher.", "guellala")], "Laisse-le choisir l’atelier. Imposé, ça ne marche pas."),
 p("manger", "k:midoun-01@50,55", "Ils mangent où ?", "Et si possible sans toi", [
  c("Baba Slim Burger", "Corniche de Houmt Souk", "Le pain et les steaks sont faits sur place.", "slim", "babaslim619"),
  c("Good Times et Chicky’s", "Bourgo Mall", "Pizza ou poulet, à côté du cinéma et des terrains.", "bourgo", "bourgomall"),
  c("Gaïa", "Midoun", "Tiramisu, burgers, et des jeunes d’ici. Prends une table un peu plus loin.", "gaia", "gaia_stylish_fd"),
  c("Fresco Gelato", "Houmt Souk", "Une glace maison, à manger en marchant.", "fresco")], "Une heure et un point de rendez-vous, et tu les laisses tranquilles.", legende="Le centre de Midoun"),
 p("soir", "k:bateau-pirate-06@50,60", "Le soir,", "Ils veulent sortir", [
  c("Un film", "L’Agora, au Bourgo Mall", "Regarde la langue avant : [[site:lagoradjerba.tn]].", "agora"),
  c("La place de Djerba Explore", "Midoun", "Pas de voitures, des terrasses, et ils peuvent faire un tour seuls. Ça ferme à 22 h.", "explore"),
  c("Houmt Souk après le dîner", "La vieille ville", "L’été, tout le monde est dehors tard. Une glace, un tour, et on se retrouve à l’heure dite.", "hsouk"),
  c("Le soleil à Sidi Jmour", "Côte ouest", "Des rochers, de la musique pas trop fort, un pique-nique. Celui-là, ils en reparleront.", "jmour")], "Fixe l’heure du taxi de retour avant de partir, pas à minuit.", nuit=True),
 ("", "Trois journées,", "Déjà prêtes", dict(cle="jours", modele="programmes", progs=[("Celle qui bouge", ["Kitesurf ou bouée le matin", "Une sieste, si, si", "Padel à 18 h, puis burger"]), ("Celle des photos", ["Djerbahood avant 11 h", "Un déjeuner à Houmt Souk", "Le soleil à Sidi Jmour"]), ("Celle dont ils parleront", ["Départ tôt pour Matmata", "L’hôtel Sidi Driss", "Retour en fin de journée"])], conseil="Un matin sur deux, laisse-les dormir. Tu seras plus tranquille, et eux aussi.")),
 ("", "Entre vous,", "On se met d’accord", dict(cle="accord", modele="reponses", nuit=True, lignes=[
  ("Le réseau", "Une carte SIM locale ou une eSIM le premier jour. Le wifi de l’hôtel ne suffira pas."), ("Les sorties sans toi", "Un lieu, une heure, un téléphone chargé. Et ton numéro écrit sur un papier."), ("La plage", "On ne nage jamais seul, même bon nageur."),
  ("Les scooters", "Non. Même « juste pour essayer »."), ("L’argent de poche", "Donne-le le matin, en dinars. Il apprendra vite à négocier au souk."), ("Le programme", "Il choisit une journée, tu choisis la suivante.")]))]
ENV = dict(contact=("Ton ado", "A aimé quoi ?", "Dis-nous son âge et ce qu’il a préféré : ça aidera d’autres parents. Une info a changé ? Dis-le-nous aussi.", ["Djerba, en famille", "Toutes les activités à Djerba", "Ce soir, on fait quoi ?", "Djerba avec un bébé", "Trois jours à Djerba"]), envies_titre=("Prends le téléphone,", "Et choisis"))
CHAPITRES = [("", "Dès quel âge,", "Activité par activité"), ("", "Kitesurf, bouée,", "Et paddle"), ("", "Padel, cheval,", "Et buggy"), ("", "Un défi photo,", "À Djerbahood"), ("", "Les décors,", "De La Guerre des étoiles"), ("", "Où manger,", "Et où sortir"), ("", "Trois journées,", "Déjà prêtes")]
