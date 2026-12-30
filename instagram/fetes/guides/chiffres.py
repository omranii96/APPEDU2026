"""Chiffres montres sur les publications des guides. Regle : un chiffre = la longueur d'une liste de vrais noms, et chaque nom doit se lire dans le PDF envoye. Jamais arrondi, jamais estime.
CH[mot] = (phrase de couverture, [(etiquette, [noms])]) ; {0}, {1}... dans la phrase = les nombres, dans l'ordre."""
import re, subprocess, unicodedata
CH = {
 "FAMILLE": ("{0} endroits où les emmener", [
  ("endroits où les emmener", ["Djerba Explore", "La Ferme de Lotos", "Valera Farm", "Twin Park", "Bah-Bah", "Jump Zone", "Bourgo Arena", "L’Agora", "Djerbahood", "Mjahed Faouzi", "Le café du musée", "Sidi Mehrez", "La Séguia", "Sidi Yati", "Aghir", "Aqua Park Le Pirate", "Ranch Adada", "Galops du Sud", "L’huilerie Fsili", "Sidi Jmour"]),
  ("activités, avec l’âge pour chacune", ["Bateau pirate", "Dauphins", "Dromadaire", "Calèche", "Poterie", "Kayak à deux", "Poney", "Cheval", "Calligraphie", "Cuisine", "Bouée tractée", "Baptême de plongée", "Kitesurf", "Quad, jet-ski"]),
  ("parcs et aires de jeux", ["Twin Park", "Bah-Bah", "Jump Zone", "Aqua Park Le Pirate", "Djerba Explore"]),
  ("adresses où ils vont bien manger", ["Baba Slim Burger", "Good Times", "Chicky’s", "Essofra", "Fresco", "Finesse", "Gaïa"]),
  ("hôtels avec des jeux ou un club", ["Club Med La Douce", "Iberostar Waves Mehari", "Djerba Aqua Resort", "Fiesta Beach", "Djerba Plaza"]),
  ("chasses au trésor prêtes à jouer", ["Une porte bleue", "Une porte à clous"])]),
 "ACTIVITES": ("{0} activités, dont {1} en mer, avec l’âge et la durée", [
  ("activités, une page pour choisir", ["Bateau pirate", "Dauphins", "Hessi Jerbi", "Catamaran", "Jet-ski", "Bouée tractée", "Parachute", "Kitesurf", "Paddle, kayak", "Plongée", "Cheval", "Dromadaire", "Calèche", "Quad, buggy", "Poterie", "Calligraphie", "Cuisine"]),
  ("à faire en mer ou sur la lagune", ["Bateau pirate", "Dauphins", "Hessi Jerbi", "Catamaran", "Jet-ski", "Bouée tractée", "Parachute", "Kitesurf", "Paddle, kayak", "Plongée"]),
  ("idées s’il pleut ou s’il y a du vent", ["Descendre dans une huilerie", "Jouer au padel", "Voir un film", "Mettre les mains dans la terre"]),
  ("questions à poser avant de payer", ["Combien de temps sur place ?", "Qu’est-ce qui est compris ?", "On est combien ?", "Et s’il y a du vent ?", "C’est bon pour nous ?", "Quelle assurance ?"]),
  ("jours déjà organisés", [f"Jour {k}" for k in range(1, 8)])]),
 "SOIR": ("{1} tables, {2} cafés, {3} bars et {4} endroits où danser", [
  ("endroits pour le coucher du soleil", ["Sidi Jmour", "Le port d’Ajim", "Le port de Houmt Souk"]),
  ("tables pour bien dîner", ["Essofra", "Dar Hassine", "Baccar", "Fatroucha", "Dar Dhiafa", "El Fondouk", "Villa Azur", "Haroun", "Dreams", "Plaza Sea Lounge"]),
  ("adresses pour un café ou une glace", ["Gaïa", "La Diva", "Fresco Gelato", "Finesse de l’île", "Chichkhan", "El Majless", "La Doukkana"]),
  ("bars, rooftops et plages en fête", ["Rooftop Plaza", "La Tavla", "Le Corail", "Sunset Beach", "BluWhite", "Boho Beach", "Mùja Beach", "Djerba Irish Pub", "La Taverne", "Flamingo Lounge"]),
  ("endroits où danser", ["The Moon", "Osiris", "Boléro", "L’Écume"])]),
 "ADOS": ("{0} activités, {2} défis photo, {3} adresses pour manger", [
  ("activités, avec l’âge pour chacune", ["Kitesurf", "Plongée", "Bouée tractée", "Paddle", "Jet-ski", "Quad, buggy", "Cheval", "Padel, foot", "Cuisine", "Calligraphie"]),
  ("décors de la Guerre des étoiles", ["L’hôtel Sidi Driss", "Ksar Hadada", "Ajim, sans quitter l’île"]),
  ("photos à réussir à Djerbahood", ["Une fresque avec quelqu’un devant", "La même, sans personne", "Une photo prise du sol", "Un détail plus petit que ta main", "Trois couleurs, pas une de plus", "Une ombre", "Une porte et son dessin", "Celle que tu publierais"]),
  ("adresses où manger sans toi", ["Baba Slim Burger", "Good Times", "Chicky’s", "Gaïa", "Fresco Gelato"]),
  ("idées pour le soir", ["Un film", "La place de Djerba Explore", "Houmt Souk après le dîner", "Le soleil à Sidi Jmour"])]),
 "BEBE": ("{0} plages, {1} petites sorties, et la valise à cocher", [
  ("plages simples avec un bébé", ["Sidi Mehrez", "La Séguia", "Aghir"]),
  ("petites sorties, sans se presser", ["Djerba Explore", "Une place de Houmt Souk", "Le Bourgo Mall", "La calèche"]),
  ("endroits où bien dormir", ["Club Med La Douce", "Djerba Plaza", "Une maison avec une cour"]),
  ("choses qu’on évite, pour l’instant", ["Le bateau pirate", "Le désert dans la journée", "Quad, buggy, jet-ski", "Les ruelles à midi, l’été"]),
  ("choses à cocher dans la valise", ["Pièce d’identité à son nom", "Carnet de santé", "Siège auto", "Porte-bébé", "Lait pour trois jours", "Thermomètre et sérum", "Tente ou parasol anti-UV", "Son doudou, et son double"])])}
def _n(x): return re.sub(r"[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFKD", x.lower().replace("œ", "oe")) if not unicodedata.combining(c)))
def lire(mot, pdf):
    """(phrase, [(nombre, etiquette)]) ; arret si un nom manque dans le PDF ou s'il est compte deux fois."""
    ph, L = CH[mot]; T = _n(subprocess.run(["pdftotext", "-q", str(pdf), "-"], capture_output=True, text=True, check=True).stdout); R = []
    for e, noms in L:
        assert len(set(map(_n, noms))) == len(noms), (mot, e, "compte deux fois"); m = [x for x in noms if _n(x) not in T]
        assert not m, (mot, e, "absent du PDF", m); R.append((len(noms), e))
    return ph.format(*[n for n, _ in R]), R
