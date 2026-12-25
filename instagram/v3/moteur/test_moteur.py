"""Recette 08 automatisée : une méthode test_XNN par ligne de la grille.  python3 test_moteur.py"""
import http.client, json, os, re, tempfile, threading, unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
import cv2, numpy as np
import base as B, controles as C, demo, doublons as D, ecran, etats as E, stats as S

J = date(2027, 3, 10)  # jour fixe : aucun test ne dépend de la date réelle
# Ce qu'aucune machine ne tranche. Le reste de la ligne est quand même testé quand c'est possible.
HUMAIN = {"B02": "voir si le sujet est mal coupé", "B04": "entendre si la langue est naturelle, relire le tunisien", "D04": "reconnaître une paraphrase sans mot commun", "D06": "juger l'intérêt réel d'une archive",
          "E03": "juger si un conseil est évident", "E04": "juger si un texte sert à quelque chose", "K04": "décider de la nouvelle cadence", "M04": "voir une personne, une fresque ou reconnaître une musique", "M08": "repérer un filigrane à l'œil"}


class Cas(unittest.TestCase):
    t = plans = None

    @classmethod
    def setUpClass(cls):
        if Cas.t:
            return  # images et vidéos d'essai fabriquées une seule fois
        Cas._tmp = tempfile.TemporaryDirectory()
        Cas.t = Path(Cas._tmp.name)
        for i in range(6):
            demo.image(Cas.t / f"i{i}.png", 100 + i)
        Cas.plans = [demo.plan(200 + i) for i in range(4)]
        demo.video(Cas.t / "vrai.mp4", sum(Cas.plans, []))
        demo.video(Cas.t / "ordre.mp4", sum(Cas.plans[::-1], []))
        demo.video(Cas.t / "autre.mp4", sum((demo.plan(300 + i) for i in range(4)), []))
        demo.video(Cas.t / "zoom.mp4", demo.zoom(400))

    def setUp(self):
        self.db, self.revues, self.n = B.ouvrir(), [], 0
        self.addCleanup(self.db.close)

    def media(self, id_, **k):
        B.ecrire(self.db, "asset", demo.media(id_, **k))

    def fait(self, id_, **k):
        B.ecrire(self.db, "claim", demo.fait(id_, **{"verifie_le": J.isoformat(), **k}))

    def post(self, id_="P1", creer_media=True, **k):
        self.n += 1
        d = {**demo.fiche(id_, auteur="Rédacteur"), "fichiers": [str(self.t / f"i{self.n - 1}.png")], "position": self.n, "titre": TITRES[self.n - 1], "legende": LEGENDES[self.n - 1], **k}
        if creer_media:
            for a in d["assets"]:
                if not B.lire(self.db, "asset", a):
                    self.media(a, type="video" if d["format"] == "reel" else "photo")
        B.ecrire(self.db, "post", d)
        B.changer(self.db, "post", id_, etat="IDEA")
        return id_

    def noter(self, id_, **k):
        self.revues.append(demo.revue(id_, B.somme(self.db, B.lire(self.db, "post", id_)), **k))

    def constats(self, f, id_="P1", jour=J):
        return f(self.db, B.lire(self.db, "post", id_), jour)

    def bloque(self, constats, code, extrait=""):
        self.assertTrue(any(x["bloque"] and x["code"] == code and extrait in x["motif"] for x in constats), f"attendu {code} « {extrait} », reçu {constats}")

    def libre(self, constats):
        self.assertEqual([x for x in constats if x["bloque"]], [])

    def prete(self, id_="P1", **k):
        """Publication propre, amenée jusqu'à l'attente de validation."""
        self.post(id_, **k)
        self.noter(id_)
        self.assertEqual(E.progresser(self.db, id_, J, self.revues), [])
        self.assertEqual(self.etat(id_), "VALIDATION_PENDING")
        return id_

    def approuvee(self, id_="P1", **k):
        self.prete(id_, **k)
        E.avancer(self.db, id_, "Propriétaire", J, self.revues)
        self.assertEqual(self.etat(id_), "APPROVED")
        return id_

    def etat(self, id_="P1"):
        return B.lire(self.db, "post", id_)["etat"]


TITRES = ["Le port, un mardi", "Avant la pluie", "Trois chaises dehors", "Chez le menuisier", "Une porte entrouverte", "Le chat du café", "Retour de pêche", "Les oliviers", "Route de Guellala", "Dimanche en famille", "Du pain chaud"]
LEGENDES = ["On attend le bac.", "Le ciel est noir au-dessus de Midoun.", "Il manque un quatrième joueur.", "Il ponce, on discute.", "Quelqu'un prépare le thé.", "Il dort sur la caisse.", "Les filets sèchent.", "La récolte commence en novembre.", "Le bus passe devant l'école.", "Grand-mère a fait trop à manger.", "Attention, ça brûle les doigts."]


class Couts(Cas):
    def fournisseur(self, **k):
        B.ecrire(self.db, "provider", {**dict(id="essai", licence="libre", quota=2, cache_heures=24, cout_marginal=0, carte_requise=False, verifie_le="2027-03-01", actif=True, arret=False), **k})

    def test_C01(self):
        appels = []
        f = lambda: appels.append(1) or (200, "ok")
        for k in (dict(carte_requise=True), dict(carte_requise=None), dict(cout_marginal=.01), dict(cout_marginal=None), dict(actif=False), dict(actif=None), dict(arret=True), dict(licence=None), dict(verifie_le=None)):
            self.fournisseur(**k)
            with self.assertRaisesRegex(C.Ferme, "COST_RISK"):
                C.appeler(self.db, "essai", "x", f)
        self.assertEqual(appels, [])
        self.fournisseur()
        self.assertEqual(C.appeler(self.db, "essai", "x", f), "ok")
        self.assertTrue(all(p["actif"] is False for p in B.json_ou_vide(B.ICI / "fournisseurs.json")))
        self.post(cout=3)
        self.bloque(self.constats(C.cout), "COST_RISK")

    def test_C02(self):
        self.fournisseur()
        t = datetime(2027, 3, 10, tzinfo=timezone.utc)
        appels = []
        def f(code=200):
            appels.append(code)
            return code, "données"
        C.appeler(self.db, "essai", "a", f, t)
        with self.assertRaisesRegex(C.Ferme, "429"):
            C.appeler(self.db, "essai", "b", lambda: f(429), t)
        self.assertEqual(C.appeler(self.db, "essai", "a", f, t), "données")  # réponse gardée encore valable
        for quand in (t, t + timedelta(hours=2), t + timedelta(hours=30)):   # pause, puis quota atteint, puis réponse gardée périmée
            with self.assertRaisesRegex(C.Ferme, "épuisé"):
                C.appeler(self.db, "essai", "c" if quand < t + timedelta(hours=9) else "a", f, quand)
        self.assertEqual(appels, [200, 429])

    def test_C03(self):
        os.environ["ESSAI_TOKEN"] = "valeur-tres-secrete-42"
        try:
            self.fournisseur()
            with self.assertRaises(C.Ferme):
                C.appeler(self.db, "essai", "x", lambda: (500, "erreur api_key=abcdef123456 valeur-tres-secrete-42 Authorization: Bearer zzz999yyy"))
            self.approuvee(script="lien access_token=abcdef123456 et valeur-tres-secrete-42")
            d = E.exporter(self.db, "P1", self.t / "exp", J, self.revues)
        finally:
            del os.environ["ESSAI_TOKEN"]
        ecrit = str([tuple(r) for r in self.db.execute("select * from journal")]) + (d / "manifeste.json").read_text("utf-8")
        for s in ("abcdef123456", "valeur-tres-secrete-42", "zzz999yyy"):
            self.assertNotIn(s, ecrit)
        self.assertIn("***", ecrit)


class Medias(Cas):
    def test_M01(self):
        self.post(assets=["X"], creer_media=False)
        for lic in (None, "", "trouvé sur Google", "Instagram", "CC BY-NC 4.0", "CC BY-ND 4.0"):
            self.media("X", licence=lic)
            self.bloque(self.constats(C.droits), "RIGHTS_UNKNOWN")
        for k, lic, v in (("commercial", "CC BY 4.0", False), ("adaptation", "CC0", False), ("commercial", "Pexels", None), ("adaptation", "propriétaire", None)):
            self.media("X", licence=lic, **{"commercial": True, "adaptation": True, k: v})
            self.bloque(self.constats(C.droits), "RIGHTS_UNKNOWN", "permis")
        self.media("X", droits_statut="RIGHTS_UNKNOWN")
        self.bloque(self.constats(C.droits), "RIGHTS_UNKNOWN")
        m = E.progresser(self.db, "P1", J)
        self.bloque(m, "RIGHTS_UNKNOWN")
        self.assertEqual(self.etat(), "SEARCHED")  # jamais un rendu prêt

    def test_M02(self):
        self.post(assets=["X"], creer_media=False)
        self.media("X", licence="CC BY 4.0", auteur="Amel Ben Ali")
        self.bloque(self.constats(C.droits), "RIGHTS_UNKNOWN", "Amel Ben Ali")
        B.changer(self.db, "post", "P1", credits="Photo : Amel Ben Ali, CC BY 4.0")
        self.libre(self.constats(C.droits))
        for k in ("preuve", "auteur", "source_page", "licence_url"):
            self.media("X", licence="CC BY 4.0", **{"auteur": "Amel Ben Ali", k: None})
            self.bloque(self.constats(C.droits), "RIGHTS_UNKNOWN", "il manque")

    def test_M03(self):
        self.post(assets=["X"], creer_media=False, credits="Auteur Démo, CC BY-SA 4.0")
        self.media("X", licence="CC BY-SA 4.0")
        self.bloque(self.constats(C.droits), "RIGHTS_UNKNOWN", "même licence")
        self.media("X", licence="CC BY-SA 4.0", partage_compatible={"par": "Propriétaire", "le": "2027-01-01"})
        self.libre(self.constats(C.droits))

    def test_M04(self):
        self.post(format="reel", assets=["X"], creer_media=False)
        for k in ("droits_personnes", "droits_oeuvres", "droits_audio"):
            for v in (None, "refusé", "à vérifier"):
                self.media("X", type="video", **{k: v})
                m = [x for x in self.constats(C.droits) if x["bloque"]]
                self.assertEqual(len(m), 1, (k, v, m))
        self.media("X", type="video")
        self.libre(self.constats(C.droits))

    def test_M05(self):
        self.post(titre="Plage de Djerba", assets=["X"], creer_media=False)
        for k in (dict(gps=[36.4, 25.4]), dict(gps=None, preuve_geo=None), dict(gps=None, preuve_geo="le titre dit Djerba"), dict(lieu=None), dict(gps=[33.70, 10.72]), dict(gps={}, preuve_geo=None)):
            self.media("X", **k)
            self.bloque(self.constats(C.geo), "GEO_UNKNOWN")
        self.media("X", lieu="Tataouine", gps=[32.9, 10.4], hors_ile=True)
        self.bloque(self.constats(C.geo), "GEO_UNKNOWN", "légende")
        B.changer(self.db, "post", "P1", legende="On est partis à Tataouine.")
        self.libre(self.constats(C.geo))

    def test_M06(self):
        import hashlib
        self.approuvee()
        B.changer(self.db, "asset", "M-P1", preuve_sha256=hashlib.sha256(b"page").hexdigest())
        self.assertFalse(C.reexaminer_preuve(self.db, "M-P1", b"page"))
        self.libre(self.constats(C.droits))
        self.assertTrue(C.reexaminer_preuve(self.db, "M-P1", b"page modifiee"))
        self.bloque(self.constats(C.droits), "RIGHTS_UNKNOWN", "a changé")
        self.assertTrue(self.db.execute("select 1 from journal where action='page de licence modifiée'").fetchone())
        self.assertFalse(E.integrite(self.db, "P1"))

    def test_M07(self):
        genre = lambda n: C.photo_animee(C.mouvement(self.t / n))
        self.assertEqual((genre("zoom.mp4"), genre("vrai.mp4")), ("photo", "filmé"))
        demo.video(self.t / "fixe.mp4", [demo.zoom(400, 1)[0]] * 210)
        self.assertEqual(genre("fixe.mp4"), "photo")
        self.assertEqual(C.photo_animee([]), "doute")
        self.post(format="reel", fichiers=[str(self.t / "zoom.mp4")])
        self.bloque(self.constats(C.rendu), "QA_FAILED", "photo animée")
        self.media("M-P1", type="photo")
        self.bloque(self.constats(C.medias_choisis), "MISSING_ASSET", "vraie vidéo")

    def test_M08(self):
        self.post()
        self.libre(self.constats(C.rendu))
        self.media("M-P1", largeur=640, hauteur=800)
        self.bloque(self.constats(C.rendu), "QA_FAILED", "trop petit")
        self.media("M-P1", filigrane=True)
        self.bloque(self.constats(C.rendu), "QA_FAILED", "filigrane")
        self.media("M-P1", filigrane=None)
        self.assertTrue(any("filigrane" in x["motif"] for x in self.constats(C.rendu)))


class Doublons(Cas):
    def deux(self, f, g, **k):
        self.post("A", fichiers=[str(f)], **k)
        self.post("B", fichiers=[str(g)], **k)
        self.assertEqual(D.controler(self.db, B.lire(self.db, "post", "A")), [])  # la première de la paire reste
        return D.controler(self.db, B.lire(self.db, "post", "B"))

    def test_D01(self):
        (self.t / "copie.png").write_bytes((self.t / "i0.png").read_bytes())
        self.bloque(self.deux(self.t / "i0.png", self.t / "copie.png"), "DUPLICATE", "exactement")

    def test_D02(self):
        im = cv2.imread(str(self.t / "i0.png"))
        h, w = im.shape[:2]
        for nom, x, dur in (("compression", cv2.imdecode(cv2.imencode(".jpg", im, [1, 30])[1], 1), True), ("reduction", cv2.resize(im, None, fx=.4, fy=.4), True), ("miroir", im[:, ::-1], True),
                            ("centre", im[h // 10:-h // 10, w // 10:-w // 10], False), ("coin", im[:int(h * .7), :int(w * .7)], False)):
            with self.subTest(nom):
                self.setUp()
                cv2.imwrite(str(self.t / f"{nom}.png"), x)
                r = self.deux(self.t / "i0.png", self.t / f"{nom}.png")
                self.assertEqual([x["bloque"] for x in r], [dur])
        self.setUp()
        self.assertEqual(self.deux(self.t / "i0.png", self.t / "i1.png"), [])

    def test_D03(self):
        self.bloque(self.deux(self.t / "vrai.mp4", self.t / "ordre.mp4", format="reel"), "DUPLICATE", "l'ordre")
        self.setUp()
        self.assertEqual(self.deux(self.t / "vrai.mp4", self.t / "autre.mp4", format="reel"), [])

    def test_D04(self):
        self.assertGreaterEqual(sum(D.ressemblance(*p) >= D.TEXTE for p in D.PARAPHRASES), 11)
        self.assertLessEqual(sum(D.ressemblance(*p) >= D.TEXTE for p in D.DISTINCTS), 1)
        self.post("A", titre="Tu connais cet endroit ?", legende="Le port dort encore. Tu viens quand ?", cta="Garde ce guide avant de préparer tes vacances.")
        self.post("B", titre="Tu connais ce lieu ?", legende="Des filets partout. Tu viens quand ?", cta="Enregistre ce guide pour préparer ton séjour.")
        m = " ".join(x["motif"] for x in D.controler(self.db, B.lire(self.db, "post", "B")))
        for x in ("accroche", "question", "invitation"):
            self.assertIn(x, m)

    def test_D05(self):
        for i in "AB":
            self.post(i, concept="Que faire quand il pleut", claims=["F1"], gabarit=i, assets=[f"M-{i}"])
        self.bloque(D.controler(self.db, B.lire(self.db, "post", "B")), "DUPLICATE", "Même idée")
        B.changer(self.db, "post", "B", claims=["F1", "F2"])
        self.libre(D.controler(self.db, B.lire(self.db, "post", "B")))

    def test_D06(self):
        exc = [dict(type="archive", motif="même vue en 1992 et en 2027", par="Propriétaire", nouveaute="comparaison datée")]
        r = self.deux(self.t / "i0.png", self.t / "i0.png", exceptions=exc)
        self.libre(r)
        self.assertIn("Exception de Propriétaire", r[0]["motif"])
        del exc[0]["par"]
        self.setUp()
        self.bloque(self.deux(self.t / "i0.png", self.t / "i0.png", exceptions=exc), "DUPLICATE")

    def test_D07(self):
        for i in range(10):
            self.post(f"P{i}", titre=TITRES[i], legende=LEGENDES[i], fichiers=[], lieu="Ajim", famille="Island Guide", date=f"2027-03-{i + 1:02}")
        durs = [i for i in range(10) if any(x["bloque"] for x in D.controler(self.db, B.lire(self.db, "post", f"P{i}")))]
        self.assertEqual(durs, list(range(2, 10)))

    def test_D07_fenetres(self):
        for jours, dur in ((29, True), (30, False)):
            self.setUp()
            self.post("A", titre="On mange quoi ?", date="2027-03-01")
            self.post("B", titre="On mange quoi ?", date=(date(2027, 3, 1) + timedelta(jours)).isoformat())
            self.assertEqual(any(x["bloque"] for x in D.controler(self.db, B.lire(self.db, "post", "B"))), dur)
        for jours, dur in ((89, True), (90, False), (None, True)):
            self.setUp()
            self.post("A", assets=["H", "A2"], date="2027-03-01")
            self.post("B", assets=["H", "B2"], date=jours and (date(2027, 3, 1) + timedelta(jours)).isoformat())
            if jours is None:
                B.changer(self.db, "post", "A", date=None)
            self.assertEqual(any("image principale" in x["motif"] for x in D.controler(self.db, B.lire(self.db, "post", "B"))), dur)


class Faits(Cas):
    def essai(self, jour=J, date_post=None, **k):
        self.fait("F1", **k)
        self.n = 0
        self.post(claims=["F1"], date=date_post)
        return self.constats(C.faits, jour=jour)

    def test_F01(self):
        self.bloque(self.essai(valable_jusqu_au="2027-03-09"), "FACT_EXPIRED", "périmé")
        self.libre(self.essai(valable_jusqu_au="2027-03-10"))
        for v in ("Météo : 22 degrés, vent faible", "Pharmacie de garde : Exemple", "Vol vers Lyon à 8 h"):
            self.bloque(self.essai(valeur=v, valable_jusqu_au="2027-04-01", verifie_le="2027-03-09"), "FACT_EXPIRED", "tous les jours")
            self.libre(self.essai(valeur=v, valable_jusqu_au="2027-03-10"))
        self.bloque(self.essai(valeur=None), "FACT_EXPIRED", "inconnue")
        self.post("P9", claims=["ABSENT"])
        self.bloque(self.constats(C.faits, "P9"), "FACT_EXPIRED")

    def test_F02(self):
        for k in (dict(valable_jusqu_au=None), dict(valable_jusqu_au="2027-12-31", note=None), dict(valable_jusqu_au="à revérifier"), dict(verifie_le=None), dict(verifie_le="2028-01-01")):
            self.bloque(self.essai(**{"valeur": "Entrée : 12 DT", **k}), "FACT_EXPIRED")
        self.libre(self.essai(valeur="Entrée : 12 DT", valable_jusqu_au="2027-12-31", note="adulte, plein tarif"))
        self.post("P9", legende="Un repas pour 10 DT.")
        self.bloque(self.constats(C.faits, "P9"), "FACT_EXPIRED", "10 DT")

    def test_F03(self):
        self.bloque(self.essai(source=None), "FACT_EXPIRED", "source")
        self.bloque(self.essai(url=""), "FACT_EXPIRED", "source")
        self.bloque(self.essai(confiance="basse"), "FACT_EXPIRED", "confirmé")
        for i, t in enumerate(("Top 5 des plages", "La plage n° 1 de Tunisie", "La légende raconte que le roi est venu", "Classée parmi les plus belles îles")):
            self.n = 0
            self.post("P9", titre=t)
            self.bloque(self.constats(C.faits, "P9"), "FACT_EXPIRED")

    def test_F04(self):
        for v in ("Ramadan commence le 8 février 2027", "Le festival ouvre le 3 juillet"):
            self.bloque(self.essai(valeur=v, confiance="moyenne"), "FACT_EXPIRED", "organisateur")
            self.libre(self.essai(valeur=v, confiance="officielle"))


class Rendus(Cas):
    def test_B01(self):
        logo, faux = self.t / "logo.png", self.t / "faux.png"
        cv2.imwrite(str(logo), np.full((100, 300, 3), 200, np.uint8))
        cv2.imwrite(str(faux), np.full((100, 300, 3), 201, np.uint8))
        self.post()
        ancien, C.ICI = C.ICI, self.t
        try:
            essai = lambda l: B.changer(self.db, "post", "P1", logo=l) or self.constats(C.marque)
            bon = {"fichier": str(logo), "boite": [120, 40]}
            self.bloque(essai(bon), "BRAND_MISSING", "original")  # aucun logo approuvé
            (self.t / "marque.json").write_text(json.dumps([{"nom": "logo", "sha256": B.sha256(logo)}]))
            self.assertEqual(essai(bon), [])
            self.bloque(essai({"fichier": str(faux), "boite": [120, 40]}), "BRAND_MISSING", "original")
            self.bloque(essai({"fichier": str(logo), "boite": [120, 60]}), "BRAND_MISSING", "étiré")
            self.bloque(essai({"fichier": "absent.png"}), "BRAND_MISSING", "manque")
            self.assertFalse(essai(None)[0]["bloque"])
        finally:
            C.ICI = ancien

    def zone(self, **k):
        self.n = 0
        self.post(format="reel", zones=[{**dict(texte="On embarque", boite=[120, 300, 600, 120], corps=60, couleur="#FBFAF6", fond="#051F2F"), **k}])
        return C.zones(B.lire(self.db, "post", "P1"), (1080, 1920))

    def test_B02(self):
        self.assertEqual(self.zone(), [])
        self.bloque(self.zone(boite=[120, 1700, 600, 120]), "QA_FAILED", "Place-le en 120, 1390")
        self.bloque(self.zone(boite=[0, 300, 1080, 120]), "QA_FAILED", "trop grand")

    def test_B03(self):
        self.assertAlmostEqual(C.contraste("#000000", "#FFFFFF"), 21, 2)
        self.assertAlmostEqual(C.contraste("#777777", "#FFFFFF"), 4.48, 2)
        self.bloque(self.zone(couleur="#DE9623", fond="#FBFAF6"), "QA_FAILED", "contraste")
        self.bloque(self.zone(corps=20), "QA_FAILED", "trop petit")
        self.bloque(self.zone(boite=[120, 300, 1200, 100]), "QA_FAILED")

    def dire(self, **k):
        self.n = 0
        self.post(**k)
        return self.constats(C.texte)

    def test_B04(self):
        for t in ("Une barque, et toute la mer pour elle", "Les jarres attendent dehors comme des voisines.", "Un palmier, des nuages, personne.", "Un vrai havre de paix.", "Tague trois amis !", "Le port — un matin", "Le sable brille comme un rêve"):
            self.bloque(self.dire(legende=t), "QA_FAILED")
        for t in D.PARAPHRASES[:4] + [(x,) for x in LEGENDES]:
            self.libre(self.dire(legende=t[0]))
        self.bloque(self.dire(legende="توحشت جربة؟", locale="ar-TN"), "QA_FAILED", "relecture")

    def test_B05(self):
        def essai(format, *fs):
            self.n = 0
            self.post(format=format, fichiers=[str(self.t / f) for f in fs])
            return self.constats(C.rendu)
        self.libre(essai("reel", "vrai.mp4"))
        self.libre(essai("carrousel", "i0.png", "i1.png"))
        demo.image(self.t / "carre.png", 7, 1080, 1080)
        self.bloque(essai("carrousel", "i0.png", "carre.png"), "QA_FAILED", "même format")
        self.bloque(essai("carrousel", "i0.png"), "QA_FAILED", "deux images")
        self.bloque(essai("story", "i0.png"), "QA_FAILED", "1080 × 1920")
        self.bloque(essai("reel", "i0.png"), "QA_FAILED", "contenir une vidéo")
        (self.t / "casse.mp4").write_bytes(b"pas une video")
        self.bloque(essai("reel", "casse.mp4"), "QA_FAILED", "lisible")
        court = sum(self.plans, [])[:120]
        demo.video(self.t / "muet.mp4", court * 2, son=False), demo.video(self.t / "court.mp4", court), demo.video(self.t / "lent.mp4", court * 2, ips=25), demo.video(self.t / "petit.mp4", court * 2, taille="720x1280"), demo.video(self.t / "codec.mp4", court * 2, codec="mpeg4")
        for f, m in (("muet.mp4", "piste son"), ("court.mp4", "dure 4"), ("lent.mp4", "30 images"), ("petit.mp4", "720 × 1280"), ("codec.mp4", "H.264")):
            self.bloque(essai("reel", f), "QA_FAILED", m)

    def test_B06(self):
        self.bloque(self.dire(alt=None), "QA_FAILED", "malvoyantes")
        self.bloque(self.dire(format="reel", voix=True), "QA_FAILED", "sous-titres")
        (self.t / "s.srt").write_text("1\n00:00:00,000 --> 00:00:02,000\nBonjour\n")
        self.libre(self.dire(format="reel", voix=True, sous_titres=str(self.t / "s.srt")))
        self.assertTrue(any("voix" in x["motif"] for x in self.dire(format="reel", voix=None)))


class Editorial(Cas):
    def test_E01(self):
        for i in range(30):
            c = i - 26 if i >= 26 else i
            self.n = 0
            self.post(f"P{i}", position=i, titre=f"mot{c}a mot{c}b", legende="", concept=f"idée {c}", fichiers=[], assets=[f"M{i}"], famille=f"famille {i % 7}")
        with self.assertRaisesRegex(E.Refus, "4 contenus du lot sont des copies : P26, P27, P28, P29"):
            E.lot(self.db)
        for i in range(26, 30):
            self.db.execute("delete from post where id=?", (f"P{i}",))
        self.assertEqual(E.lot(self.db), 26)

    def test_E02(self):
        for i in range(12):
            self.post(f"R{i}", format="reel", assets=[], fichiers=[], titre=f"Reel {i}", legende="", script="0-3 s : le port.") if i < len(TITRES) else None
            if i < len(TITRES):
                self.bloque(E.progresser(self.db, f"R{i}", J), "MISSING_ASSET")
                self.assertEqual(self.etat(f"R{i}"), "BRIEFED")
        self.assertEqual({p["etat"] for p in B.tous(self.db, "post")}, {"BRIEFED"})

    def test_E03(self):
        self.post(format="carrousel", famille="Island Guide", legende="Prends de l'eau, un chapeau et ta bonne humeur.")
        self.bloque(self.constats(C.texte), "QA_FAILED", "guide")

    def test_E04(self):
        self.post(alt="Une barque bleue posée sur le sable du port", legende="Une barque bleue posée sur le sable, au port.")
        self.bloque(self.constats(C.texte), "QA_FAILED", "décrit seulement")
        self.post("P2", titre="Le port dort", legende="Le port dort.")
        self.bloque(self.constats(C.texte, "P2"), "QA_FAILED", "répète")

    def test_sobriete(self):
        long = "mot " * 16
        for i, (f, ok, trop) in enumerate((("photo", "Trois petits mots", "un deux trois quatre cinq six"), ("carrousel", "mot " * 15, long), ("reel", "un deux trois quatre cinq six sept", "mot " * 8))):
            self.post(f"A{i}", format=f, mots_image=["", ok])
            self.assertFalse([x for x in self.constats(C.texte, f"A{i}") if "Trop de texte" in x["motif"]])
            self.post(f"B{i}", format=f, mots_image=["", trop], creer_media=False)
            self.bloque(self.constats(C.texte, f"B{i}"), "QA_FAILED", "Trop de texte")

    def test_legende_courte(self):
        self.post(legende="a" * 151)
        self.bloque(self.constats(C.texte), "QA_FAILED", "Légende trop longue")
        self.post("P2", legende="a" * 150 + "\n\nPhoto : Quelqu'un, CC BY-SA 4.0, recadrée.")
        self.assertFalse([x for x in self.constats(C.texte, "P2") if "trop longue" in x["motif"]])

    def test_note_de_qualite(self):
        self.post()
        essai = lambda: E.controler(self.db, "P1", "QA_PASSED", J, self.revues)
        self.bloque(essai(), "QA_FAILED", "Personne")
        for k, m in ((dict(reviewer="redacteur"), "auteur"), (dict(reviewer=""), "signée"), (dict(n=None), "incomplète"), (dict(n=11), "incomplète")):
            self.revues = []
            self.noter("P1", **k)
            self.bloque(essai(), "QA_FAILED", m)
        self.revues = []
        self.noter("P1", n=10)
        self.libre(essai())
        self.revues[0]["notes"]["naturel"]["note"] = 7
        self.assertGreater(C.moyenne(self.revues[0]), 9.5)
        self.bloque(essai(), "QA_FAILED", "Naturel")  # la moyenne ne rattrape rien
        self.revues[0]["notes"]["naturel"]["note"] = 10
        self.media("M-P1", licence=None)
        self.noter("P1", n=10)
        self.bloque(essai(), "RIGHTS_UNKNOWN")


class Approbation(Cas):
    def test_A01(self):
        self.prete()
        with self.assertRaises(E.Refus):
            E.exporter(self.db, "P1", self.t / "e", J, self.revues)
        for nom in (None, " ", "Rédacteur"):
            with self.assertRaises(E.Refus):
                E.avancer(self.db, "P1", nom, J, self.revues)
        self.assertEqual(self.etat(), "VALIDATION_PENDING")
        self.assertFalse((self.t / "e").exists())
        E.avancer(self.db, "P1", "Propriétaire", J, self.revues)
        d = E.exporter(self.db, "P1", self.t / "e", J, self.revues)
        self.assertEqual({f.name for f in d.iterdir()}, {"01.png", "legende.txt", "description.txt", "manifeste.json"})
        self.assertEqual(json.loads((d / "manifeste.json").read_text())["publication"], "NON_AUTORISEE")

    def test_A02(self):
        f = self.t / "change.png"
        for nom, geste in (("légende", lambda: B.changer(self.db, "post", "P1", legende="Autre chose.")), ("heure", lambda: B.changer(self.db, "post", "P1", heure="19:00")), ("date", lambda: B.changer(self.db, "post", "P1", date="2027-04-02")),
                           ("média", lambda: demo.image(f, 998)), ("fait", lambda: self.fait("F1", valeur="Le bac part de Jorf")), ("droits", lambda: B.changer(self.db, "asset", "M-P1", droits_personnes="refusé"))):
            with self.subTest(nom):
                self.setUp()
                demo.image(f, 999)
                self.fait("F1")
                self.approuvee(fichiers=[str(f)], claims=["F1"], heure="18:00", date="2027-04-01")
                self.assertTrue(E.integrite(self.db, "P1"))
                geste()
                with self.assertRaises(E.Refus):
                    E.exporter(self.db, "P1", self.t / "e2", J, self.revues)
                p = B.lire(self.db, "post", "P1")
                self.assertEqual((p["etat"], p["validation"]), ("BRIEFED", None))

    def test_A03(self):
        self.approuvee()
        E.exporter(self.db, "P1", self.t / "e", J, self.revues)
        recu = dict(platform_post_id="1", verifie=True)
        for f in (None, dict(actif=False, decision_par="Propriétaire"), dict(actif=True), dict(actif=True, decision_par="Propriétaire", arret=True)):
            if f:
                B.ecrire(self.db, "provider", {"id": "instagram", **f})
            with self.assertRaisesRegex(E.Refus, "fermée"):
                E.noter_publication(self.db, "P1", recu)
        for f in B.ICI.glob("*.py"):  # aucun fichier du moteur ne sait parler à l'extérieur
            if f.name != "test_moteur.py":
                self.assertNotRegex(f.read_text("utf-8"), r"graph\.facebook|urlopen|requests|http\.client|import publish|smtplib|\bsocket\b", f.name)

    def test_A04(self):
        self.approuvee()
        B.ecrire(self.db, "provider", dict(id="instagram", actif=True, decision_par="Propriétaire"))
        with self.assertRaisesRegex(E.Refus, "exportée"):
            E.noter_publication(self.db, "P1", dict(platform_post_id="1", verifie=True))
        E.exporter(self.db, "P1", self.t / "e", J, self.revues)
        for recu in (None, {}, dict(erreur="API en panne"), dict(platform_post_id="1"), dict(platform_post_id="", verifie=True)):
            with self.assertRaisesRegex(E.Refus, "reçu"):
                E.noter_publication(self.db, "P1", recu)
        self.assertEqual(self.etat(), "EXPORTED")
        self.assertFalse(self.db.execute("select 1 from journal where action='PUBLISHED'").fetchone())

    def test_etats_et_pannes(self):
        contrat = (B.V3 / "CONTRAT.md").read_text("utf-8")
        self.assertIn("États : " + ", ".join(E.ETATS) + ". Blocages : " + ", ".join(E.BLOCAGES), contrat)
        self.post(blocages=["RIGHTS_UNKNOWN"], etat="APPROVED")  # un état annoncé dans la fiche ne vaut rien
        self.bloque(E.progresser(self.db, "P1", J), "RIGHTS_UNKNOWN")
        self.assertEqual(self.etat(), "SEARCHED")
        self.post("P2", zones=[{"boite": "cassé"}])
        self.bloque(E.controler(self.db, "P2", "QA_PASSED", J), "QA_FAILED", "n'a pas pu aller au bout")


class Statistiques(Cas):
    def importer(self, L):
        (self.t / "s.json").write_text(json.dumps(L))
        S.importer(self.db, self.t / "s.json")
        return B.tous(self.db, "performance")

    def test_K01(self):
        p, q = self.importer([dict(id="1", like_count=5, comments_count=0, media_product_type="REELS", timestamp="2026-05-01T10:00:00+0000"), dict(id="2", like_count=3)])
        self.assertEqual((p["likes"], p["commentaires"], p["format"], p["periode"]), (5, 0, "reel", "2026-05"))
        for k in "portee vues temps retention partages enregistrements profil abonnes_nets desabonnements".split():
            self.assertIsNone(p[k], k)
        self.assertIsNone(q["commentaires"])
        self.assertIsNone(S.interactions(q))

    def test_K02(self):
        for a, b in ((5, 0), (5, None), (None, 10)):
            self.assertIsNone(S.ratio(a, b))
        self.assertEqual(S.ratio(0, 10), 0)
        self.assertEqual(S.ratio(5, 10), .5)

    def test_K03(self):
        P = self.importer([dict(id=f"{f}{m}{i}", like_count=i * k, comments_count=0, media_product_type=t, media_type=y, timestamp=f"2026-{m}-01") for f, t, y, k in (("r", "REELS", "VIDEO", 100), ("p", "FEED", "IMAGE", 1)) for m in ("05", "06") for i in range(1, 7)])
        G = S.comparer(P)
        self.assertEqual({k: v["mediane"] for k, v in G.items()}, {("photo", "2026-05"): 3.5, ("photo", "2026-06"): 3.5, ("reel", "2026-05"): 350, ("reel", "2026-06"): 350})
        self.assertEqual(S.rang(next(p for p in P if p["platform_post_id"] == "p056"), P), 1)
        self.assertIsNone(S.rang({**P[0], "format": "story"}, P))

    def test_K04(self):
        s = lambda *v: S.derive([dict(desabonnements=a, qualite=b) for a, b in v])
        self.assertIn("publie moins", s((10, 9), (20, 8), (30, 7)))
        self.assertEqual(s((10, 9), (20, 8), (15, 7)), "Rien à changer.")
        self.assertIn("Pas assez", s((10, 9), (None, 8), (30, 7)))


class Temps(Cas):
    def test_T01(self):
        f, s = B.V3 / "pack/03_Calendrier_feed_2027_2028.csv", B.V3 / "pack/04_Calendrier_stories_2027_2028.csv"
        self.assertEqual(C.calendrier(f, s), [])
        L = f.read_text("utf-8-sig").splitlines()
        (self.t / "f.csv").write_text("\n".join(L + [L[-1]]), "utf-8")
        self.assertEqual(len(C.calendrier(self.t / "f.csv", s)), 2)

    def test_T02(self):
        self.assertEqual(C.heure_publication("2027-07-01", "19:00").hour, 18)
        self.assertEqual([C.heure_publication(d, "19:00", "Europe/Paris").hour for d in ("2027-01-10", "2027-07-01")], [18, 17])
        for j, h in (("2027-03-28", "02:30"), ("2027-10-31", "02:30")):
            with self.assertRaises(ValueError):
                C.heure_publication(j, h, "Europe/Paris")
        self.fait("F1", valable_jusqu_au="2027-03-20")
        self.post(claims=["F1"], date="2027-04-01")
        self.bloque(self.constats(C.faits), "FACT_EXPIRED", "périmé")  # valable aujourd'hui, plus le jour prévu

    def test_T03(self):
        for i, d, c in (("A", "2027-02-01", ["F1"]), ("B", "2027-08-01", ["F2"])):
            self.post(i, concept="Une journée à Ajim", date=d, claims=c)
        r = D.controler(self.db, B.lire(self.db, "post", "B"))
        self.libre(r)
        self.assertTrue(any("à confirmer" in x["motif"] for x in r))


class Ecran(Cas):
    def test_parcours(self):
        d = demo.fabriquer(self.t / "demo")
        at = ecran.Atelier(d, ":memory:", d / "decisions.json", "Propriétaire")
        s = ecran.serveur(at, 0)
        threading.Thread(target=s.serve_forever, daemon=True).start()
        def appel(m, u, corps=None, **h):
            c = http.client.HTTPConnection("127.0.0.1", s.server_port, timeout=30)
            c.request(m, u, urlencode(corps) if corps else None, h)
            r = c.getresponse()
            return r, r.read()
        choisir = lambda id_, choix, note="", jeton=None: appel("POST", "/decider", dict(id=id_, choix=choix, note=note, jeton=at.jeton if jeton is None else jeton))
        try:
            h = appel("GET", "/?id=D1")[1].decode()
            self.assertIn("Le port, sans filtre", h)
            self.assertNotIn("Ce qui empêche", h)
            h = appel("GET", "/?id=D4")[1].decode()
            self.assertRegex(h, r"value=valider disabled")
            r, h = choisir("D4", "valider")
            self.assertEqual(r.status, 409)
            self.assertIn("licence inconnue", h.decode())
            self.assertFalse((d / "decisions.json").exists())
            self.assertEqual(choisir("D1", "valider", jeton="faux")[0].status, 403)
            self.assertEqual(appel("GET", "/", Host="ailleurs.example")[0].status, 403)
            self.assertEqual(choisir("D2", "revoir")[0].status, 409)
            self.assertEqual(choisir("D2", "revoir", "Trop long <b>")[0].status, 303)
            self.assertIn("Trop long &lt;b&gt;", appel("GET", "/?id=D2")[1].decode())
            self.assertEqual(choisir("D4", "refuser")[0].status, 303)
            self.assertEqual(choisir("D1", "valider")[0].status, 303)
            self.assertEqual([x["choix"] for x in json.loads((d / "decisions.json").read_text())], ["revoir", "refuser", "valider"])
            r, x = appel("GET", "/media/D3/0", Range="bytes=0-9")
            self.assertEqual((r.status, len(x)), (206, 10))
            self.assertEqual(appel("GET", "/media/D3/9")[0].status, 404)
            f = d / "pilote/pilote.json"
            def etat():
                db = E.preparer(":memory:", d, d / "decisions.json")[0]
                self.addCleanup(db.close)
                return B.lire(db, "post", "D1")["etat"]
            self.assertEqual(etat(), "APPROVED")  # la validation survit à une reconstruction
            f.write_text(f.read_text("utf-8").replace("Le port, un mardi.", "Le port, un jeudi."), "utf-8")
            self.assertNotEqual(etat(), "APPROVED")
            self.assertIn("Modifié, à revalider", appel("GET", "/?id=D1")[1].decode())
        finally:
            s.shutdown()
            s.server_close()
            at.db.close()


class Couverture(unittest.TestCase):
    def test_chaque_ligne_de_la_recette(self):
        """Chaque ligne de 08 a son test ; HUMAIN dit ce qui reste à l'œil en plus."""
        lignes = set(re.findall(r"^\| ([A-Z]\d\d) \|", (B.V3 / "pack/08_Recette_et_tests.md").read_text("utf-8"), re.M))
        tests = {n[5:8] for c in Cas.__subclasses__() for n in dir(c) if re.match(r"test_[A-Z]\d\d", n)}
        self.assertEqual(len(lignes), 43)
        self.assertEqual(lignes, tests)
        self.assertLessEqual(set(HUMAIN), lignes)

    def test_tables_et_fichiers_absents(self):
        db = B.ouvrir()
        self.addCleanup(db.close)
        self.assertEqual({r[0] for r in db.execute("select name from sqlite_master where type='table'")}, {*B.COLONNES, "journal", "cache", "analyse"})
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(set(B.charger(db, t).values()), {0})
            (Path(t) / "donnees").mkdir()
            for i in "ab":
                (Path(t) / f"donnees/medias-{i}.json").write_text(json.dumps([{"id": i}]))
            self.assertEqual(B.charger(db, t)["asset"], 2)
            (Path(t) / "donnees/medias-b.json").write_text("cassé")
            with self.assertRaises(ValueError):
                B.charger(db, t)
        self.assertIsNone(B.lire(db, "asset", "a")["commercial"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
