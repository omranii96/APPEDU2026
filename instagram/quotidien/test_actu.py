"""Tests : story d'actualite, calendrier des fetes et stories a partager. python3 -m unittest test_actu"""
import copy, csv, json, re, string, tempfile, unittest
from datetime import date
from pathlib import Path
from unittest import mock
import actu as A, jeux as G
J = date(2026, 12, 27); ICI = Path(__file__).resolve().parent
S = [dict(nom="a", url="https://www.webdo.tn/x", dit="x"), dict(nom="b", url="https://www.mosaiquefm.net/y", dit="x")]
BON = dict(type="evenement", titre="Une expo, / à Houmt Souk", fort="Gratuit", lignes=["Des photos anciennes de l’île."], quand="Jusqu’au 30 décembre", ou="Houmt Souk", sources=S, releve_le="2026-12-27", fin="2026-12-30")
F = list(csv.DictReader((ICI / "donnees/fetes.csv").read_text("utf-8").splitlines(), delimiter=";")); L = G.lire(); plat = A.plat
class Actu(unittest.TestCase):
    def non(s, raison, **k):
        with s.assertRaisesRegex(A.Refus, raison): A.controle({**copy.deepcopy(BON), **k}, J)
    def test_bon(s): A.controle(BON, J); A.controle({**BON, "releve_le": "2026-12-26"}, J)
    def test_sources(s):
        s.non("source absente", sources=[]); s.non("source absente", sources=None); s.non("deux sources", sources=S[:1]); s.non("source absente", sources=[dict(nom="a", url="webdo", dit="x"), S[1]]); s.non("source absente", sources=[dict(nom="a", url=S[0]["url"]), S[1]])
        for u in ("https://webdo.tn/autre", "https://www.facebook.com/p", "https://fr.allafrica.com/p"): s.non("deux sources", sources=[S[0], {**S[1], "url": u}])
        A.controle({**BON, "sources": [dict(nom="o", url="https://www.artisanat.nat.tn/x", dit="x")]}, J); s.non("deux sources", sources=[dict(nom="faux", url="https://gov.tn.exemple.com/", dit="x")])
    def test_perime(s):
        for r in ("2026-12-25", "2026-12-28", "", None): s.non("releve", releve_le=r)
        s.non("passe", fin="2026-12-26"); s.non("fin", fin=None); s.non("jour meme", type="soiree")
    def test_sujets(s):
        for t, m in (("Le président visite l’île.", "politique"), ("Un accident sur la route.", "accident"), ("Trois blessés à Midoun.", "accident"), ("Le port serait fermé.", "rumeur"), ("Réveillon à l’hôtel.", "marque"), ("Nouvelle ligne Transavia.", "marque"), ("Suis @autrecompte ce soir.", "autre compte"), ("Infos sur www.site.tn ici.", "autre compte")): s.non(m, lignes=[t])
        s.non("politique", titre="Élections, / à Djerba"); A.controle({**BON, "lignes": ["Les partisans du thé sont servis à Djerba."]}, J)
    def test_forme(s):
        s.non("titre", titre="Une expo"); s.non("lignes", lignes=["a" * 96]); s.non("lignes", lignes=[]); s.non("type", type="pub"); s.non("ou absent", ou=""); s.non("quand absent", quand=" "); s.non("fort", fort=""); s.non("fort", fort="a" * 15)
    def test_refus_efface_l_image(s):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(A.subprocess, "run") as r, mock.patch("builtins.print"):
            d = Path(t); im = d / f"{J}-stories/actu.jpg"; im.parent.mkdir(); im.write_text("vieux"); s.assertEqual(A.main(J, d), 1); s.assertFalse(im.exists())
            f = d / f"{J}-actu.json"; f.write_text("{"); s.assertEqual(A.main(J, d), 1); f.write_text(json.dumps(BON)); s.assertEqual(A.main(J, d), 0); s.assertEqual(r.call_count, 1)
            (d / "2026-12-24-actu.json").write_text(json.dumps(BON)); s.assertEqual(A.main(J, d), 1)
    def test_aucune_source_sur_l_image(s): h = A.dessin(BON); s.assertNotIn("webdo", h); s.assertNotIn("mosaique", h); s.assertIn("Houmt Souk", h)
class Fetes(unittest.TestCase):
    def test_colonnes(s):
        for r in F: date.fromisoformat(r["date"]); s.assertIn(r["pays"], ("TN", "FR", "autre")); s.assertIn(r["statut"], ("confirmé", "à vérifier", "selon la lune")); s.assertTrue(r["nom"] and r["sources"], r)
    def test_lune(s):
        for r in F: s.assertEqual(r["regle"] == "calendrier lunaire", r["statut"] == "selon la lune", r)
        s.assertEqual(sum(r["statut"] == "selon la lune" for r in F), 5)
    def test_dates_mobiles(s):
        """Paques se recalcule, et les fetes qui en dependent aussi."""
        a = 2027 % 19; b, c = divmod(2027, 100); d, e = divmod(b, 4); g = (8 * b + 13) // 25; h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451; mo, j = divmod(h + l - 7 * m + 114, 31); p = date(2027, mo, j + 1).toordinal()
        D = {(r["nom"], r["pays"]): date.fromisoformat(r["date"]) for r in F if r["date"][:4] == "2027"}
        for n, k in (("Pâques", 0), ("Lundi de Pâques", 1), ("Ascension", 39), ("Lundi de Pentecôte", 50)): s.assertEqual(D[n, "FR"].toordinal() - p, k, n)
        for n, m, w in (("Fête des grands-mères", 3, 1), ("Fête des pères", 6, 3), ("Fête des grands-pères", 10, 1)): x = D[n, "FR"]; s.assertEqual((x.month, x.weekday(), (x.day + 6) // 7), (m, 6, w))
        s.assertEqual((D["Fête des mères", "FR"].weekday(), D["Fête nationale de l'arbre", "TN"].weekday()), (6, 6))
    def test_accord_avec_les_fetes_officielles(s):
        """Le meme jour ferie fixe ne peut pas avoir deux dates dans deux fichiers."""
        T = {r["date"] for r in F if r["type"] == "férié" and r["statut"] == "confirmé"}
        for r in csv.DictReader((ICI.parent / "fetes/dates-2027.csv").read_text("utf-8").splitlines(), delimiter=";"):
            if r["certitude"] == "fixe" and "férié" in r["nom"]: s.assertIn(r["date"], T, r["nom"])
class Partage(unittest.TestCase):
    def test_prenoms_confirmes(s):
        C = {r["date"][5:]: plat(r["nom"]).split(", ") for r in F if r["type"] == "prénom" and r["statut"] == "confirmé"}
        for x in L:
            if x["type"] == "nom": s.assertIn(plat(x["mots"][0].split(" / ")[1]), C.get(x["id"][5:10], []), x["id"])
    def test_info(s):
        """Les infos ecrites d'avance passent les memes controles de sujet et de forme que l'actualite du jour."""
        for x in L:
            if x["type"] == "info": A.texte_sur(G.fiche(x["medias"], x["mots"]))
    def test_mots_des_guides(s):
        M = {g["mot"] for g in json.loads((ICI.parent / "guides/guides.json").read_text("utf-8"))}; s.assertEqual({x["mots"][1] for x in L if x["type"] == "mot"} - M, set())
    def test_listes_completes(s):
        T = [[p.split(" = ")[0] for p in x["mots"][1].split("; ")] for x in L if x["type"] == "liste"]; s.assertTrue(T)
        for t in T: s.assertIn("".join("".join(t).split()), (string.ascii_uppercase, "JanvierFévrierMarsAvrilMaiJuinJuilletAoûtSeptembreOctobreNovembreDécembre", string.digits))
    def test_lettre_des_prenoms(s):
        for x in L:
            if x["type"] == "prenoms": l = re.search(r"\b(?:En|Un|en) ([A-Z])\b", x["mots"][0])[1].lower(); s.assertEqual({plat(n)[0] for n in x["mots"][1].split(", ")}, {l}, x["id"])
    def test_six_mots(s):
        for x in L:
            if x["type"] in ("carte", "prenoms"): s.assertLessEqual(len(re.findall(r"[\w’-]*\w", x["mots"][0])), 6, x["id"])
    def test_jamais_deux_votes_de_suite(s):
        O = sorted((x for x in L if x["id"] > "2026-12-28"), key=lambda x: x["id"]); V = ("duo", "quiz", "quiz1")
        for a, b in zip(O, O[1:]): s.assertFalse(a["type"] in V and b["type"] in V, (a["id"], b["id"]))
if __name__ == "__main__": unittest.main()
