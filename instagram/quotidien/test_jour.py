import re, json, unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch
import copy, stories as ST, publications as B, redaction as RD, accroches as A, carrousel as K, collecte as C, modeles as M, sources as Q
J = date(2026, 12, 26)
def brut(code="clearsky_day", vent=5):
    t0 = datetime(2026, 12, 26, tzinfo=timezone.utc) - timedelta(hours=1)
    return json.dumps({"properties": {"timeseries": [{"time": (t0 + timedelta(hours=i)).isoformat().replace("+00:00", "Z"), "data": {"instant": {"details": {"air_temperature": 10 + i / 4, "wind_speed": vent, "wind_from_direction": 315}}, "next_1_hours": {"summary": {"symbol_code": code}, "details": {"precipitation_amount": 0}}}} for i in range(26)]}})
ESS = Path(__file__).parent / "essais"; NUIT = (ESS / "nuit.html").read_text("utf-8"); GARDE = (ESS / "garde.html").read_text("utf-8"); V = date(2026, 12, 25)
def le(j, h=21, m=0): return patch.object(C, "maintenant", return_value=datetime(j.year, j.month, j.day, h, m, tzinfo=Q.TUNIS))
def vol(n="TO1234", h="08:40", **k): return {**dict(commentaire="", aeroport="DJERBA", direction="LYON ", heure=h, compagnie="NOUVEL AIR", numVol=n), **k}
def lieu(nom, tel="+21675111222", pt=(10.98, 33.85), conf=.95, maj="2026-12-07", cat="hotel", st=None): return dict(names=dict(primary=nom), basic_category=cat, confidence=conf, websites=None, phones=[tel], operating_status=st, sources=[dict(dataset="meta", update_time=maj)], bbox=dict(xmin=pt[0], ymin=pt[1]))
class T(unittest.TestCase):
    def test_meteo(self):
        d = Q.meteo(J, brut()); self.assertEqual(d["ciel"], "soleil"); self.assertEqual(d["moments"][2]["ciel"], "lune"); self.assertIn("20 km/h, nord-ouest", d["infos"][0][1])
        self.assertIn("orage", Q.meteo(J, brut("rainandthunder"))["ciel"]); self.assertIn("abritée", Q.meteo(J, brut(vent=12))["conseil"])
    def test_meteo_incomplete(self):
        with self.assertRaises(Q.Absente): Q.meteo(J + timedelta(days=5), brut())
    def test_pharmacies_deux_sources(self):
        with le(V): d = C.pharmacies(V, NUIT, GARDE)
        self.assertEqual([p["tel"] for p in d["liste"]], ["75 760 115", "75 650 707", "75 732 027", "75 731 376"])
        with le(V): d = C.pharmacies(V, NUIT, GARDE.replace("75 650 707", "75 650 708"))
        self.assertNotIn("75 650 707", [p["tel"] for p in d["liste"]])
        with le(V): d = C.pharmacies(V, NUIT, GARDE.replace("FAOUZI HARRABI", "FAOUZI AUTRE"))
        self.assertNotIn("75 731 376", [p["tel"] for p in d["liste"]])
    def test_pharmacies_a_midi(self):
        """A midi, la nuit se lit sur la page de chaque localite, avec les memes controles."""
        import re; tete = re.sub(r'<section class="groupe" id="g-djerba-.*?</section>', "", NUIT, flags=re.S)
        def page(u, nb=1, tel="75 650 707"): return tete + (f'<details class="replie" id="nuit"><span class="nb">{nb}</span><li class="ph" id="nuit-1"><h3>Pharmacie Talmoudi ep Slim Sana</h3><p>Avenue</p> <b>00 216 {tel}</b></li></details>' if "houmt" in u else "")
        with le(V): self.assertEqual([p["tel"] for p in C.pharmacies(V, tete, GARDE, page)["liste"]], ["75 650 707"])
        for faux in (lambda u: page(u, 2), lambda u: page(u, 1, "75 650 708")):
            with le(V), self.assertRaises(Q.Absente): C.pharmacies(V, tete, GARDE, faux)
    def test_page_locale_nouvelle_ecriture(self):
        """29/12/2026 : les pages de localite ecrivent la date et le releve autrement ; memes exigences (jour meme, moins de 24 h)."""
        def p(d="Vendredi 25 décembre 2026", r="25 décembre 2026 à 10:16"): return f'<p class="lieu-infos">{d} · 19 pharmacies de jour · 1 pharmacie de nuit</p><p class="lieu-infos">Dernière ouverture relevée à Djerba Midoun le {r}.\n<a></a></p><details class="replie" id="nuit"><span class="nb">1</span><li class="ph" id="nuit-1"><h3>Pharmacie X</h3><p>Avenue</p> <b>75 731 376</b></li></details>'
        with le(V): self.assertEqual([x["tel"] for x in C.lire_local(p(), V, "Midoun")], ["75731376"])
        sans = p().replace('nb">1', 'nb">2').replace('<li class="ph" id="nuit-1">', '<li class="ph" id="nuit-9"><h3>Pharmacie Sans Numéro</h3><p>Rue</p><p><a>Proposer un numéro</a></p></li><li class="ph" id="nuit-1">')
        with le(V): self.assertEqual([(x["nom"], x["tel"]) for x in C.lire_local(sans, V, "Midoun")], [("Pharmacie X", "75731376")])
        for faux in (p("Jeudi 24 décembre 2026"), p(r="24 décembre 2026 à 10:16"), p(r="26 décembre 2026 à 10:16"), p("Bientôt")):
            with le(V), self.assertRaises(Q.Absente): C.lire_local(faux, V, "Midoun")
    def test_pharmacies_perimees(self):
        for quand, j in ((le(J), J), (le(J, 23), V)):
            with quand, self.assertRaises(Q.Absente): C.pharmacies(j, NUIT, GARDE)
        for a, b in ((NUIT, "<html>"), ("<html>", GARDE), (NUIT.replace('id="nuit-', 'id="x-'), GARDE)):
            with le(V), self.assertRaises(Q.Absente): C.pharmacies(V, a, b)
    def test_gardes_du_week_end(self):
        self.assertEqual([len(C.lire_garde(GARDE, x)[1]) for x in (V, J, date(2026, 12, 27), date(2026, 12, 28), date(2027, 1, 26))], [0, 4, 4, 0, 0])
        p = NUIT.replace("Vendredi 25 décembre", "Samedi 26 décembre").replace("le 25 décembre", "le 26 décembre").replace('id="nuit-2086">Pharmacie Talmoudi ep Slim Sana', 'id="garde-9">Pharmacie Aroua Ahlem').replace("<b>75 650 707", "<b>75 654 233")
        with le(J): d = C.pharmacies(J, p, GARDE)
        self.assertEqual([x["nom"] for x in d["liste"] if x["garde"] == "jour"], ["Pharmacie Aroua Ahlem"])
    def essai_vols(self, L, demain=None, j=J):
        with le(V), patch.object(C, "appel", side_effect=[L, demain if demain is not None else [vol("ZZ9")]]), patch.object(C, "preuve"): return C.vols(j, "arrivees")
    def test_vols(self):
        L = [vol("TO3", "22:00"), vol("TO1", commentaire="Estimé 09:30"), vol("TO2", "09:00", commentaire="Estimé 09:05", direction="PARIS ORLY / MONASTIR"), vol("TO1", commentaire="Estimé 09:30"), vol("TO4", "23:50", commentaire="Estimé 00:40"), vol("TO5", "23:55", commentaire="Annulé")]
        d = self.essai_vols(L); self.assertEqual([(v["vol"], v["statut"]) for v in d["vols"]], [("TO1", "Prévu 09:30"), ("TO2", ""), ("TO3", ""), ("TO4", "Prévu 00:40"), ("TO5", "Annulé")]); self.assertEqual(d["vols"][1]["ville"], "Paris Orly / Monastir")
    def test_vols_douteux(self):
        L = [vol(f"TO{i}") for i in range(4)]
        for x, demain, j in ((L[:2], None, J), (L, L, J), (L + [vol("TO9", "25:00")], None, J), (L + [vol(aeroport="TUNIS")], None, J), (L, None, J + timedelta(days=9))):
            with self.assertRaises(Q.Absente): self.essai_vols(x, demain, j)
    def test_vols_tous_affiches(self):
        for n in (3, 11, 12, 21, 34):
            h = M.vols(dict(vols=[dict(heure="08:00", ville="Lyon", compagnie="c", vol=f"AB{i}Z", statut="") for i in range(n)], source="s", releve="r"), J, "departs"); self.assertEqual(len(h), -(-n // 11)); self.assertTrue(all(f"AB{i}Z" in "".join(h) for i in range(n)))
    def test_carrousel(self):
        v = lambda n: dict(vols=[dict(heure="08:00", ville="Lyon", compagnie="c", vol=f"AB{i}Z", statut="") for i in range(n)], source="s", releve="r")
        with le(V): ph = C.pharmacies(V, NUIT, GARDE)
        me = dict(ciel="pluie", max=17, moments=[], infos=[("Vent", "20 km/h, nord")], conseil="c"); D = dict(meteo=me, arrivees=v(20), departs=v(21), pharmacies=ph)
        self.assertEqual(len(K.composer(D, J)), 4)
        with self.assertRaises(Q.Absente): K.composer(dict(meteo=me), J)
        sans = {k: x for k, x in D.items() if k != "pharmacies"}; self.assertNotIn("harmacie", "".join(K.composer(sans, J)) + K.legende(sans, J)); self.assertLess(len(K.legende(D, J)), 2200)
        t = "".join(K.composer(D, J)) + K.legende(D, J); [self.assertNotIn(x, t) for x in ("confirmée", "Source", "OACA", "pharmaciedegarde")]
        self.assertTrue(all("height:1350px" in h for h in K.composer(D, J)))
        t = "".join(K.composer(D, J)) + K.legende(D, J); self.assertNotIn("emain", t); self.assertTrue(K.legende(D, J).startswith("Djerba, aujourd’hui : la météo, les vols et les pharmacies de cette nuit."))
        E = {**D, "meteo2": me, "arrivees2": v(40), "departs2": v(40), "ailleurs": {"Tunis": [("pluie", 11), ("soleil", 12)]}}; h = "".join(K.composer(E, J)); self.assertIn("dimanche 27 décembre", h); self.assertIn("aujourd’hui et demain", K.legende(E, J)); self.assertIn("Tunis : 11° aujourd’hui, 12° demain.", K.legende(E, J)); [self.assertIn(x, h) for x in (">Tunis<", ">11°<", ">12°<")]
    def test_vols_une_seule_image(self):
        """Proprietaire, 29/12/2026 : « les vols dans une seule page ». Aucun vol perdu, arrivees et departs, aujourd'hui et demain."""
        def jour(n, s): return {k: [dict(heure="08:00", ville=f"V{s}{k[0]}{i}Z", compagnie="c", vol="A1", statut="Annulé" if i == 1 else "") for i in range(n)] for k in ("arrivees", "departs")}
        for a, b, images in ((0, 3, 1), (10, 16, 1), (17, 17, 1), (25, 40, 1), (60, 60, 2)):
            J2 = [("Aujourd’hui", J, jour(a, "x")), ("Demain", J + timedelta(days=1), jour(b, "y"))]; P = K.pages_vols([x for x in J2 if x[2]["arrivees"]]); h = "".join(P); self.assertEqual(len(P), images, (a, b))
            for n, s in ((a, "x"), (b, "y")): self.assertTrue(all(h.count(f">V{s}{k}{i}Z<") == 1 for i in range(n) for k in "ad"), (a, b))
            self.assertIn("Annulé", h)
    def test_meteo_ailleurs(self):
        """Tunis, Tozeur et Douz ont leur propre releve ; une ville en panne disparait, jamais inventee."""
        vues = []
        def lire(u): vues.append(u); return (_ for _ in ()).throw(Q.Absente("x")) if "lat=33.9197" in u else brut()
        with patch.object(Q, "lire", lire): R = Q.ailleurs(J)
        self.assertEqual((list(R), len(set(vues))), (["Tunis", "Douz"], 3)); self.assertEqual(R["Douz"], [("soleil", Q.meteo(J, brut())["max"])])
        h = ST.meteo(Q.meteo(J, brut()), J, ailleurs={"Tunis": ("pluie", 9)}); self.assertIn(">9°<", h); self.assertIn("Djerba, samedi", h)
    def test_legende_recherche(self):
        w = lambda *n: dict(vols=[dict(heure="08:00", ville=x, compagnie="c", vol="A1", statut=t) for x, t in n]); me = dict(ciel="pluie", max=17, moments=[], infos=[("Vent", "20 km/h, nord")], conseil="c")
        ph = dict(liste=[dict(nom="Pharmacie X", zone="Midoun", tel="75 000 000", garde="nuit")]); t = K.legende(dict(meteo=me, arrivees=w(("Lyon", ""), ("Nice", "Annulé"), ("Lyon", "")), pharmacies=ph), J)
        self.assertIn("Depuis Lyon.", t); self.assertNotIn("Nice", t); self.assertNotIn("partent", t); self.assertIn("17°", t); self.assertIn("Pharmacie X, Midoun : 75 000 000", t)
        for x in (t, K.legende(dict(meteo=me), J)): tags = re.findall(r"#\w+", x); self.assertEqual((len(tags), len(set(tags)), tags[:2]), (5, 5, ["#djerba", "#tunisie"])); self.assertIsNone(re.search(r"\bvo(us|tre|s)\b|[—–]", x))
        self.assertNotIn("harmacie", K.legende(dict(meteo=me), J)); self.assertNotIn("Quels vols", K.legende(dict(meteo=me), J))
    def test_vols_a_venir(self):
        V = [dict(heure=h, statut=s) for h, s in (("08:00", ""), ("11:00", "Prévu 12:30"), ("11:10", "Retardé"), ("11:39", ""), ("11:40", ""), ("23:50", "Prévu 00:40"))]
        self.assertEqual([v["heure"] for v in K.a_venir(V, "11:40")], ["11:00", "11:10", "11:40", "23:50"])
    def test_semaine(self):
        t0 = datetime(2026, 12, 26, tzinfo=timezone.utc)
        def f(pluie=0, n=40, code="clearsky_day"): return json.dumps({"properties": {"timeseries": [{"time": (t0 + timedelta(hours=6 * i)).isoformat().replace("+00:00", "Z"), "data": {"instant": {"details": {"air_temperature": 12, "wind_speed": 3, "wind_from_direction": 0}}, "next_6_hours": {"summary": {"symbol_code": code}, "details": {"air_temperature_max": 17.6, "precipitation_amount": pluie}}}} for i in range(n)]}})
        S = Q.semaine(J, f()); self.assertEqual((len(S), S[6][0], S[0][1:]), (7, date(2027, 1, 1), ("soleil", 18))); self.assertEqual(Q.semaine(J, f(3, code="rain"))[2][1], "pluie"); self.assertIn("1er janvier", ST.semaine(S, J))
        with self.assertRaises(Q.Absente): Q.semaine(J, f(n=20))
    def test_meteo_lancee_a_midi(self):
        d = json.loads(brut()); d["properties"]["timeseries"] = d["properties"]["timeseries"][12:]
        self.assertEqual([m["nom"] for m in Q.meteo(J, json.dumps(d))["moments"]], ["Après-midi", "Soir"])
        d["properties"]["timeseries"] = d["properties"]["timeseries"][5:]
        with self.assertRaises(Q.Absente): Q.meteo(J, json.dumps(d))
    def test_stories(self):
        with le(V): ph = ST.pharmacies(C.pharmacies(V, NUIT, GARDE), V)
        self.assertEqual(sum(x in ph for x in ("75 760 115", "75 650 707", "75 732 027", "75 731 376")), 4)
        for code, photo in (("clearsky_day", True), ("rain", False)): self.assertEqual("c041" in ST.meteo(Q.meteo(J, brut(code)), J), photo)
        self.assertNotIn("Source", ph); self.assertNotIn("confirmée", ph)
    def test_publications(self):
        T = B.lire(); X = B.credits(); self.assertEqual({k: v for k, v in RD.controler(T, B.PH, X).items() if v}, {}); self.assertGreaterEqual(len({p["format"] for p in T}), 12)
        for p in T: self.assertTrue(1 <= len(p["slides"]) <= 10); self.assertEqual(len(B.images(p)), len(p["slides"])); self.assertLess(len(B.legende(p)), 2200, p["id"])
    def test_redaction_refuse(self):
        p = copy.deepcopy(next(x for x in B.lire() if x["id"] == "ajim")); X = B.credits()
        def pb(**k): q = copy.deepcopy(p); [q["slides"][1].update({a: b}) if a in ("t", "p") else q.update({a: b}) for a, b in k.items()]; return " ".join(RD.controler([q], B.PH, X)["ajim"])
        self.assertEqual(pb(), "")
        for t in ("Une barque, et toute la mer pour elle.", "Bois, pierre, chaux. C’est tout.", "Un joyau à découvrir, tu vas voir."): self.assertTrue(pb(t=t), t)
        self.assertIn("aucun objectif", pb(objectif="")); self.assertIn("7/10", pb(notes={**p["notes"], "naturel": 7})); self.assertIn("déjà utilisée", pb(p=p["slides"][0]["p"])); self.assertIn("sans crédit", pb(p="x.jpg")); self.assertIn("sans source", pb(t="Tu verras 300 barques ici."))
    def test_adresses(self):
        p = '<h5 class="text-capitalize text-bold">HOTEL PALMIER DJERBA &nbsp; <span></h5>'
        L = [lieu("Hôtel Palmier"), lieu("Hôtel Inconnu", "+21675111333"), lieu("Hôtel Double", "+21675111444"), lieu("Hôtel Double", "+21675111444", (11.03, 33.77)), lieu("Vieux", "+21675111555", maj="2026-08-01"), lieu("Zarzis", "+21675111666", (11.06, 33.66)), lieu("Fermé", "+21675111777", st="permanently_closed"), lieu("Flou", "+21675111888", conf=.5), lieu("Étranger", "+33612345678")]
        with le(V): d = C.adresses(L, p, "t")
        self.assertEqual([(x["nom"], x["confirme"]) for x in d["hotel"]], [("Hôtel Inconnu", False), ("Hôtel Palmier", True)])
        self.assertFalse(C.meme("Magic Djerba Mare", "MAGIC ILIADE")); self.assertFalse(C.meme("Djerba Beach", "DJERBA PLAZA")); self.assertFalse(C.meme("Miramar Djerba", "MIRAMAR LE PETIT PALAIS"))
    def test_spots_sans_repetition(self): self.assertEqual(len({Q.fiche("spot", J + timedelta(days=i))["nom"] for i in range(12)}), 12)
    def test_accroches_30_jours(self):
        H, vus = [], []
        for i in range(60):
            j = J + timedelta(days=i); t = A.choisir(["spot"], j, cle="s", hist=H)[0]; lev = next(a["levier"] for a in A.banque() if a["texte"] == t)
            H.append(dict(jour=j.isoformat(), cle="s", texte=t, levier=lev)); vus.append(t)
        for i in range(60): self.assertNotIn(vus[i], vus[max(0, i - 29):i])
        self.assertEqual(A.choisir(["spot"], J, cle="s", hist=H), [vus[0]])
    def test_accroches_uniques(self): L = [a["texte"] for a in A.banque()]; self.assertEqual(len(L), len(set(L))); self.assertTrue(all(len(a) == 4 for a in A.banque()))
    def test_texte_echappe(self): self.assertNotIn("<script", M.spot(dict(nom="<script>", pourquoi="x", lieu="y", photo="z"), J))
if __name__ == "__main__": unittest.main()
