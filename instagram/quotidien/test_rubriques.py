"""python3 test_rubriques.py : les stories a heure fixe. Sans reseau."""
import json, re, unittest
from datetime import date, datetime, timedelta, timezone
from unittest.mock import patch
import collecte as C, rubriques as S, sources as Q, utile as U
J = date(2026, 12, 30)
def a(h=8, m=0, j=J): return datetime(j.year, j.month, j.day, h, m, tzinfo=Q.TUNIS)
def v(n, h0=9, st=""): return [dict(heure=f"{h0 + i // 6:02}:{i % 6 * 10:02}", ville=f"V{i}Z", compagnie="c", vol=f"TU{i}", statut=st) for i in range(n)]
def oaca(n, apt="TUNIS", k=0, **x): return [dict(commentaire="", aeroport=apt, direction="LYON", heure=f"{i // 5:02}:{i % 5 * 10:02}", compagnie="TUNISAIR", numVol=f"TU{i + k}") | x for i in range(n)]
class SansMascotte(unittest.TestCase):
    def test_nulle_part(s):
        """Proprietaire, 30/12/2026 : « retire la mascotte de partout j'aime pas ! »"""
        from pathlib import Path
        R = Path(__file__).resolve().parents[1]; s.assertEqual([str(f) for f in R.rglob("*.py") if "node_modules" not in f.parts and not f.name.startswith(("test_", "decouper", "vivant")) and re.search(r"(?i)[\"/]mascotte|mascotte\(", f.read_text("utf-8"))], [])
class T(unittest.TestCase):
    def meteo(self, **x):
        d = dict(meteo=dict(ciel="soleil", max=17, moments=[], infos=[("Vent", "20 km/h, nord")]), ailleurs={"Tunis": ("pluie", 11), "Tozeur": ("soleil", 12), "Douz": ("soleil", 13)}, uv=(3, "Modéré", "Moderate"), mer=dict(etat="Agitée", vagues=1.5, avis=[])); d.update(x); return S.r_meteo(a(), d)
    def test_meteo(self):
        h = self.meteo(); [self.assertIn(x, h) for x in (">17°<", ">Tunis<", ">11°<", ">Tozeur<", ">Douz<", "Mer agitée", "Sea: moderate", "1,5 m", "20 km/h", "UV modéré", "Moderate", "Sunset", "Weather today", ">30</b>", ">Mercredi</b>", "décembre 2026", "Wednesday, December 30")]
        self.assertIn(str(S.F.du_jour("meteo", J)), h); d = dict(ciel="pluie", max=9, moments=[], infos=[("Vent", "20 km/h, nord")]); self.assertIn(str(S.F.du_jour("gris", J)), self.meteo(meteo=d))   # pas de ciel bleu un jour de pluie
    def test_meteo_donnee_absente(self):
        d = dict(meteo=dict(ciel="soleil", max=17, moments=[], infos=[("Vent", "20 km/h, nord")]), ailleurs={}); h = S.r_meteo(a(), d); self.assertNotIn("UV", re.sub("(?s)<style.*?</style>|src=.*?>|base64[^\"']*", "", h)); self.assertNotIn(">Mer<", h)
    def test_demain(self):
        d = dict(meteo=dict(ciel="soleil", max=19, moments=[], infos=[("Vent", "10 km/h, sud")]), ailleurs={}); h = S.r_meteo(a(20), d, 1); [self.assertIn(x, h) for x in (">31</b>", ">Jeudi</b>", "décembre 2026", "Thursday, December 31")]; self.assertIn("Tomorrow", h); self.assertNotIn("Weather today", h)
        with patch.object(S, "d_meteo", return_value=d) as m: S.R["meteo-demain"](a(20)); self.assertEqual(m.call_args[0][1], date(2026, 12, 31))   # les donnees de demain, pas d'aujourd'hui
    def test_semaine(self):
        L = [(J + timedelta(days=k), "pluie" if k == 3 else "soleil", 14 + k) for k in range(7)]; h = S.r_semaine(a(9), L); [self.assertIn(f">{14 + k}°<", h) for k in range(7)]; self.assertEqual(h.count(">Some rain<"), 1); self.assertIn(">Saturday<", h)
        for F in (L[:6], [(x + timedelta(days=1), c, t) for x, c, t in L]):
            with self.assertRaises(Q.Absente): S.r_semaine(a(9), F)
    def test_uv(self):
        def b(V): return json.dumps(dict(properties=dict(timeseries=[dict(time=(datetime(2026, 12, 30, 6, tzinfo=timezone.utc) + timedelta(hours=i)).isoformat().replace("+00:00", "Z"), data=dict(instant=dict(details=dict(ultraviolet_index_clear_sky=x)))) for i, x in enumerate(V)])))
        self.assertEqual(S.uv(J, b([0, 1, 5.6, 4, 2, 0])), (6, "Fort", "High")); self.assertEqual(S.uv(J, b([0, 1, 11, 4, 2, 0]))[1], "Extrême")
        with self.assertRaises(Q.Absente): S.uv(J, b([1, 2]))
    def test_vols_aucun_perdu(self):
        for n in (3, 28, 29, 73):
            h = S.tableau(v(n), v(n, st="Annulé"), 960); self.assertTrue(all(h.count(f">V{i}Z<") == 2 for i in range(n)), n); self.assertEqual(h.count(">Annulé<"), n)
        with self.assertRaises(Q.Absente): S.tableau(v(100), v(3), 960)
    def test_vols_retard(self):
        L = v(40); L[0]["statut"] = "Prévu 09:35"; self.assertIn(">+35<", S.tableau(L, [], 960)); L = v(3); L[0].update(heure="23:50", statut="Prévu 00:40"); self.assertIn("→ 00:40", S.tableau(L, [], 960))
    def test_vols_tunis(self):
        def appel(L): return patch.object(C, "appel", side_effect=[L, oaca(30, k=500)])
        with patch.object(C, "maintenant", return_value=a()), patch.object(C, "preuve") as p:
            L = oaca(30); L[3]["commentaire"] = "Cargo"; L[4]["compagnie"] = "EXPRESS AIR CARGO"
            with appel(L): self.assertEqual(len(C.vols(J, "arrivees", "TUNIS")["vols"]), 28)
            self.assertEqual(p.call_args[0][1], "vols-tunis-arrivees")   # ne remplace pas la preuve de Djerba
            for faux in (oaca(30, "DJERBA"), oaca(5)):
                with appel(faux), self.assertRaises(Q.Absente): C.vols(J, "arrivees", "TUNIS")
    def pharma(self, garde): return patch.object(C, "pharmacies", return_value=dict(liste=[dict(nom="Pharmacie X", zone="Midoun", adresse="Rue", tel="75 000 000", garde=garde)]))
    def test_pharmacies(self):
        with self.pharma("nuit"): self.assertIn("75 000 000", S.R["pharmacies"](a(19)))
        dim = a(j=date(2027, 1, 3))
        with self.pharma("jour"): self.assertIn("Open today", S.r_garde(dim)); self.assertIn("75 000 000", S.r_garde(a(j=date(2027, 3, 20))))
        for g, n in (("jour", a()), ("nuit", dim)):
            with self.pharma(g), self.assertRaises(Q.Absente): S.r_garde(n)
    def test_pharmacies_par_ville(self):
        """Regroupees par ville, avec le nombre : aucune ne se perd."""
        P = [dict(nom=f"Pharmacie Essai{i}", zone=z, adresse="Rue", tel=f"75 000 00{i}", garde="nuit") for i, z in enumerate(["Ajim", "Midoun", "Houmt Souk", "Midoun", "Midoun", "Erriadh", "Mellita", "El May"])]
        with patch.object(S.C, "pharmacies", return_value=dict(liste=P)): h = S.R["pharmacies"](a(19))
        for p in P: self.assertEqual((h.count(p["tel"]), h.count(p["nom"].split()[1])), (1, 1))
        self.assertEqual(h.count(">Midoun</b>"), 1); self.assertRegex(h, r">Midoun</b><span[^>]*>3<"); self.assertRegex(h, r">Ajim</b><span[^>]*>1<"); self.assertLess(h.index("Midoun"), h.index("Ajim"))
    def test_drapeaux(self):
        """Un drapeau faux serait pire que pas de drapeau : ville inconnue, rien."""
        for v, c in (("Paris Orly", "fr"), ("Tripoli", "ly"), ("Alger", "dz"), ("Genève", "ch"), ("Dakar / Conakry", "sn")): self.assertEqual(S.H_.pays(v).stem, c)
        self.assertIsNone(S.H_.pays("Ville inconnue")); [self.assertTrue((S.H_.PAYS / f"{c}.svg").exists(), c) for c in S.H_.VILLES]
    def test_reveillon(self):
        """Les 18 soirees tiennent, chacune une fois."""
        L = [r for r in U.agenda(date(2026, 12, 31), date(2026, 12, 31)) if r["titre"].startswith("Réveillon")]
        with patch.object(U, "cinema", return_value=[]): h = S.r_cesoir(datetime(2026, 12, 31, 13, 28, tzinfo=S.Q.TUNIS))
        self.assertGreaterEqual(len(L), 18)
        for x in ("Djerba Resort", "Club Palm Azur", "The Moon Club"): self.assertEqual(h.count(f">{x}</b>"), 1)
    def test_ce_soir(self):
        cine = [dict(heure=h, titre="Film", lieu="L’Agora") for h in ("15:00", "18:00", "21:30")]; ag = [dict(jour=J, heure="20:00", titre="Concert", lieu="Houmt Souk"), dict(jour=J, heure="20:00", titre="Bivouac", lieu="Sabria"), dict(jour=J, heure="soir", titre="Dîner", lieu="Midoun")]
        with patch.object(U, "cinema", return_value=cine), patch.object(U, "agenda", return_value=ag):
            h = S.r_cesoir(a(17, 28)); self.assertIn("18 h<br>21 h 30", h); self.assertNotIn("15 h", h); self.assertIn("Concert", h); self.assertNotIn("Bivouac", h); self.assertIn(">Ce soir</b>", h)
        with patch.object(U, "cinema", side_effect=Q.Absente("x")), patch.object(U, "agenda", return_value=[]), self.assertRaises(Q.Absente): S.r_cesoir(a(17))
    def test_fini_avant_le_soir(self):
        """Un brunch de 11 h a 15 h n'est pas une sortie du soir ; une fete qui finit plus tard reste."""
        ag = [dict(jour=J, heure="11:00-15:00", titre="Brunch", lieu="Midoun"), dict(jour=J, heure="15:00-22:00", titre="Fête", lieu="Midoun")]
        with patch.object(U, "cinema", return_value=[]), patch.object(U, "agenda", return_value=ag): h = S.r_cesoir(a(16, 28))
        self.assertNotIn("Brunch", h); self.assertIn("Fête", h)
    def test_week_end(self):
        jeu = date(2027, 1, 7); vu = []
        def ag(x, y): vu.append((x, y)); return [dict(jour=x, heure="", titre=t, lieu="Midoun") for t in ("Un", "Deux")]
        with patch.object(U, "cinema", return_value=[]), patch.object(U, "agenda", ag): self.assertIn("Fri", S.r_weekend(a(18, j=jeu)))
        self.assertEqual(vu, [(date(2027, 1, 8), date(2027, 1, 10))])
    def test_alerte(self):
        o = dict(niveau="Orange", quoi="Vent violent", fin=a(20))
        with patch.object(U, "vigilance", return_value=o), patch.object(U, "mer", side_effect=Q.Absente("x")): h = S.r_alerte(a()); self.assertIn("Orange weather warning", h); self.assertIn("Vent violent · Wind", h); self.assertEqual(S.nom("alerte", a()), "utile-alerte-orange")
        with patch.object(U, "vigilance", return_value=None), self.assertRaises(Q.Absente): S.r_alerte(a())
    def test_traductions(self): self.assertEqual(set(S.MER_EN), set(U.MER_RANG)); self.assertEqual(set(S.CIEL_EN), set(S.M.MOTS))
class Fonds(unittest.TestCase):
    def test_jamais_un_aplat(s):
        """Proprietaire, 29/12/2026 : « evite les modeles ou c'est meme couleur en arriere plan »."""
        import fonds as F
        E = {l.split()[1] for l in (F.ICI / "fonds.sha256").read_text().splitlines()}
        for r, L in F.P.items(): s.assertGreaterEqual(len(set(L)), 3, r); [s.assertIn(n + ".jpg", E) for n in L]; s.assertNotEqual(F.P[r][0], F.P[r][1])
        s.assertFalse([n for r in F.P if r != "vols-tunis" for n in F.P[r] if n.startswith(("tunis", "carthage"))])   # jamais un autre lieu montre comme Djerba
        s.assertEqual(len({F.du_jour("meteo", J + S.timedelta(days=k)) for k in range(4)}), 4); s.assertIn(str(F.du_jour("devises", J)), S.gabarit("a", "b", J, "", rub="devises"))
    def test_secours(s):
        import fonds as F
        with patch.object(F, "CACHE", F.ICI / "absent"), patch.object(F.subprocess, "run", side_effect=OSError): s.assertEqual(F.prendre("couchers-de-soleil-12"), F.SECOURS); s.assertTrue(F.SECOURS.exists())
class Devises(unittest.TestCase):
    T = [dict(code=c, drapeau="eu", nom="Euro", en="Euro", unite=u, achat=3.265, vente=3.357, jour=S.date(2026, 12, 29), banques=9) for c, u in (("EUR", 1), ("JPY", 1000))]
    def test_devises(s):
        n = S.datetime(2026, 12, 29, 9, 0, tzinfo=S.Q.TUNIS); h = S.r_devises(n, s.T, ("hausse", S.date(2026, 12, 28)))
        for x in ("Achat", "Vente", "3,265", "3,357", "1 000 JPY", "depuis lundi", "since Monday"): s.assertIn(x, h)
        h = S.r_devises(n, s.T, None); s.assertNotIn("depuis", h); s.assertNotIn("dinartunisien", h)
        s.assertIn("1 632 dinars", S.r_euros(n, s.T))
class UneStoryParSujet(unittest.TestCase):
    def test_tunis(s):
        """Lisible : une image. Trop de vols : arrivees et departs, deux stories au plus, aucun vol perdu."""
        import unittest.mock as mk
        V = lambda k: [dict(heure=f"{8 + i // 6:02}:{i % 6 * 10:02}", ville=f"Ville{i}", vol=f"TU{i}", statut="") for i in range(k)]
        for k, deux in ((20, False), (75, True)):
            with mk.patch.object(S.C, "vols", lambda *a: dict(vols=V(k))), mk.patch.object(S.K, "a_venir", lambda v, h: v): h = S.r_vols(S.datetime(2026, 12, 30, 7, 0, tzinfo=S.Q.TUNIS), "TUNIS", "Vols Tunis", "x")
            s.assertEqual(isinstance(h, dict), deux)
            for page in (h.values() if deux else [h]): [s.assertIn(f">Ville{i}<", page) for i in range(k)]; s.assertNotIn("ellipsis", page)
            if deux: s.assertEqual(len(h), 2)
if __name__ == "__main__": unittest.main()
