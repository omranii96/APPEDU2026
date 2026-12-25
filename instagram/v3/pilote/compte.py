"""Ce qu'on sait des images du compte. Auteur : déclaration du propriétaire. Lieu : seulement s'il est écrit dans la légende d'origine ou sur la vidéo."""
AUTEUR = "Déclaration du propriétaire du compte, le 25 décembre 2026 : « toutes à moi »."
# La légende d'origine crédite quelqu'un d'autre, ou le fichier est une capture d'écran : la déclaration générale ne suffit pas.
AUTRE = {"P-090": "signature AmineMouelhii © sur la photo", "P-038": "légende d'origine : photo de anis.btk", "P-163": "capture d'écran Instagram", "P-012": "capture d'écran Instagram"}
CREDIT = r"📸|📷|cr[ée]dit|repost|captured by|صورة"
LIEU = {"V-042": "Djerba", "V-091": "Maya Beach, Djerba", "V-060": "Bac de Djerba", "V-077": "Aghir", "V-058": "Sidi Jmour", "V-018": "Djerba", "V-079": "Djerba", "V-076": "Djerba", "V-059": "Djerba", "V-064": "Djerba",
        "V-054": "Mosquée Sidi Yati, Guellala", "V-055": "Djerba", "V-080": "Djerba", "V-052": "Houmt Souk", "V-082": "Djerba", "V-061": "Djerba Explore", "P-155": "Erriadh, Djerbahood", "P-122": "Guellala", "P-171": "Djerba",
        "P-145": "Guellala", "P-156": "Dar Ammar, Djerba", "P-268": "Djerba", "P-088": "Djerba", "P-092": "Djerba", "P-240": "Djerba", "P-206": "Djerba", "P-096": "Djerba", "P-222": "Djerba", "P-134": "Sidi Jmour", "P-146": "Mezraya, Midoun"}
# Planche « lieux-a-confirmer », reponse du proprietaire le 25 decembre 2026 : toutes prises a Djerba.
CONFIRMES = "V-031 V-088 V-066 P-095 P-109 P-111 P-233 P-086 P-197 P-199 P-196 P-243 P-107 P-007 P-173 P-203 P-094 P-098".split()
