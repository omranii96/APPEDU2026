import os, tempfile, unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock
import publier as P
T = lambda s: datetime.fromisoformat(s).replace(tzinfo=P.TUNIS)
class T_(unittest.TestCase):
    def setUp(s):
        s.t = tempfile.TemporaryDirectory(); s.d = Path(s.t.name); s.addCleanup(s.t.cleanup)
        for n in ("0106C-1", "0106C-2", "0106C-3", "0106C-4", "0106C-5", "0802P-1"): (s.d / f"{n}.jpg").write_bytes(b"x")
        [(s.d / f"{n}.mp4").write_bytes(b"x") for n in ("0108R", "0110R", "0307R")]
    def test_heures(s):
        s.assertEqual([p["id"] for p in P.annee(T("2027-01-06T18:50"), s.d)], ["0106C"]); s.assertEqual(P.annee(T("2027-01-06T18:20"), s.d), []); s.assertEqual(P.annee(T("2027-01-07T00:00"), s.d), [])
        s.assertEqual([p["id"] for p in P.annee(T("2027-01-10T19:10"), s.d)], ["0110R"]); s.assertEqual([p["id"] for p in P.annee(T("2027-08-02T07:50"), s.d)], ["0802P"]); s.assertEqual(P.annee(T("2027-08-02T19:00"), s.d), [])
    def test_avancees(s):
        s.assertEqual([p["id"] for p in P.annee(T("2026-12-27T18:50"), s.d)], ["0108R"]); s.assertEqual([p["id"] for p in P.annee(T("2027-01-08T18:50"), s.d)], ["0307R"])
    def test_retiree(s): s.assertEqual(P.annee(T("2027-01-06T19:00"), s.d, ["0106C"]), [])
    def test_carrousels_a_la_place_des_photos(s):   # pas avance : il remplace la photo du jour
        for n in range(1, 5): (s.d / f"0308S-{n}.jpg").write_bytes(b"x")
        s.assertEqual([(p["id"], p["format"], len(p["fichiers"])) for p in P.annee(T("2027-03-08T18:50"), s.d)], [("0308S", "Carrousel", 4)])
    def test_carrousels_avances(s):   # avance a 13 h, un jour sur deux : la photo revient a sa date, le mois de la legende suit
        for f in [f"0104S-{n}" for n in range(1, 7)] + ["0104P-1"]: (s.d / f"{f}.jpg").write_bytes(b"x")
        p, = P.annee(T("2026-12-29T12:43"), s.d); s.assertEqual(p["id"], "0104S"); s.assertIn("Djerba en décembre,", p["legende"]); s.assertNotIn("Djerba en janvier,", p["legende"])
        s.assertEqual(P.annee(T("2026-12-30T12:43"), s.d), []); s.assertEqual([p["id"] for p in P.annee(T("2027-01-04T18:50"), s.d)], ["0104P"])
    def test_participatif(s):   # une publication de 13 h sur cinq, jamais deux le meme jour, aucun guide promis
        import csv
        lire = lambda f: list(csv.DictReader((P.ICI / "v3/annee" / f).open(encoding="utf-8"), delimiter=";")); Q = lire("participatif.csv"); D = sorted([r["date"] for r in lire("avances.csv") if r["heure"] == "13:00"] + [r["date"] for r in Q])
        s.assertEqual(len(D), len(set(D))); s.assertEqual([D[i] for i in (4, 9, 14, 19)], [r["date"] for r in Q])
        for r in Q:
            (s.d / f"{r['id']}-1.jpg").write_bytes(b"x"); s.assertEqual([(p["id"], p["format"]) for p in P.annee(T(r["date"] + "T12:43"), s.d)], [(r["id"], "Photo")]); s.assertNotRegex(r["legende"], r"(?i)\bcommentez?\b")
    def test_absente(s):
        (s.d / "0106C-3.jpg").unlink()
        with s.assertRaises(P.Stop): P.annee(T("2027-01-06T19:00"), s.d)
    def midi(s, now, n=7, age=0):
        d = s.d / "quotidien/sortie" / f"{now.date()}-carrousel"; d.mkdir(parents=True, exist_ok=True); (d / "legende.txt").write_text("a")
        for i in range(n): f = d / f"0{i+1}.jpg"; f.write_bytes(b"x"); x = (now - timedelta(hours=age)).timestamp(); os.utime(f, (x, x))
        with mock.patch.object(P, "ICI", s.d): return P.midi(now)
    def test_reel_toujours_a_l_essai(s):
        with mock.patch.object(P, "call", return_value={"id": "1"}) as c:
            P.conteneur(dict(format="Reel", legende="a"), ["https://x/a.mp4"]); s.assertEqual(c.call_args.kwargs["trial_params"], '{"graduation_strategy": "SS_PERFORMANCE"}')
            P.conteneur(dict(format="Story", legende=""), ["https://x/a.mp4"]); s.assertNotIn("trial_params", c.call_args.kwargs)
        with mock.patch.object(P, "call", side_effect=RuntimeError("refus")) as c:
            with s.assertRaises(RuntimeError): P.conteneur(dict(format="Reel", legende="a"), ["https://x/a.mp4"])
            s.assertEqual(c.call_count, 1)
    def test_video_seule_envoyee(s):
        import subprocess; g = lambda *c, d: subprocess.run(["git", "-C", str(d), *c], check=True, capture_output=True, text=True).stdout.strip()
        o, r = s.d / "origine", s.d / "copie"; o.mkdir(); g("init", "-q", "--bare", d=o); subprocess.run(["git", "clone", "-q", str(o), str(r)], check=True, capture_output=True)
        g("config", "user.email", "t@t", d=r); g("config", "user.name", "t", d=r); (r / ".gitignore").write_text("*.mp4\n"); g("add", "-A", d=r); g("commit", "-qm", "a", d=r)
        f = r / "diffusion/x/v.mp4"; f.parent.mkdir(parents=True); f.write_bytes(b"x")
        with mock.patch.object(P, "ICI", r), mock.patch.object(P, "BRANCHE", "main"):
            sha = P.pousser("video"); s.assertIn("diffusion/x/v.mp4", g("ls-tree", "-r", "--name-only", sha, d=o))
            import shutil; shutil.rmtree(r / "diffusion"); sha = P.pousser("retrait"); s.assertNotIn("v.mp4", g("ls-tree", "-r", "--name-only", sha, d=o))
    def test_midi(s): s.assertEqual(len(s.midi(T("2027-01-05T11:50"))[0]["fichiers"]), 7)
    def test_midi_perime(s):
        with s.assertRaises(P.Stop): s.midi(T("2027-01-05T16:00"), age=5)
    def test_midi_vide(s):
        with s.assertRaises(P.Stop): s.midi(T("2027-01-05T11:50"), n=1)
    def test_midi_nuit(s):
        with s.assertRaises(P.Stop): s.midi(T("2027-01-05T03:00"))
    def test_doublon(s):
        p = dict(id="x", format="Photo", legende="Salut  toi", fichiers=[], alt="")
        with mock.patch.object(P, "call", return_value={"data": [{"caption": "Salut toi"}]}), mock.patch.object(P, "journal", return_value={}), mock.patch.object(P, "publier") as q: P.lancer([p], T("2027-01-05T11:50"), True); q.assert_not_called()
    def test_journal(s):
        p = dict(id="x", format="Photo", legende="A", fichiers=[], alt="")
        with mock.patch.object(P, "call", return_value={"data": []}), mock.patch.object(P, "journal", return_value={"x": {}}), mock.patch.object(P, "publier") as q: P.lancer([p], T("2027-01-05T11:50"), True); q.assert_not_called()
    def test_simulation(s):
        p = dict(id="x", format="Photo", legende="A", fichiers=[], alt="")
        with mock.patch.object(P, "call", return_value={"data": []}), mock.patch.object(P, "journal", return_value={}), mock.patch.object(P, "publier") as q: P.lancer([p], T("2027-01-05T11:50"), False); q.assert_not_called()
class Jeux(unittest.TestCase):
    def ids(s, now, J={}):
        with mock.patch.object(P, "journal", return_value=J): return [p["id"] for p in P.jeux(T(now), "/tmp")]
    def test_creneaux(s):
        s.assertEqual(s.ids("2026-12-27T09:12"), ["jeu-2026-12-27-0910"]); s.assertEqual(s.ids("2026-12-27T13:10"), ["jeu-2026-12-27-1310"]); s.assertEqual(s.ids("2026-12-27T12:00"), []); s.assertEqual(s.ids("2026-12-27T03:00"), [])
    def test_reponse_sans_question(s): s.assertEqual(s.ids("2026-12-28T20:10"), []); s.assertEqual(s.ids("2026-12-28T20:10", {"jeu-2026-12-28-0910": {}}), ["jeu-2026-12-28-2010"])
    def test_video(s):
        with mock.patch.object(P, "call", return_value={"id": "1"}) as c: P.conteneur(dict(format="Story"), ["https://x/a.mp4"]); s.assertEqual(c.call_args.kwargs, dict(post=True, media_type="STORIES", video_url="https://x/a.mp4"))
    def test_stock_complet(s):
        """Chaque ligne de jeux.txt a son fichier, et chaque jour ses quatre stories au moins."""
        import sys; sys.path.insert(0, str(P.ICI / "quotidien")); L = [l.split() for l in (P.ICI / "quotidien/jeux.txt").read_text("utf-8").splitlines() if l[:2] == "20"]
        a = sorted(f"{d}-{int(h):02d}10" + (".mp4" if t == "vid" else ".jpg") for d, h, t, *_ in L); b = sorted(l.split()[1] for l in (P.ICI / "quotidien/jeux.sha256").read_text().splitlines()); s.assertEqual(a, b); [s.assertTrue({f"{j}-{h}" for h in ("0910", "1310", "1610", "2010")} <= {x[:15] for x in a}, j) for j in {x[:10] for x in a}]
class Guides(unittest.TestCase):
    def faire(s, now, **x):
        import json
        with tempfile.TemporaryDirectory() as t:
            d = Path(t); (d / "images").mkdir(); (d / "pdf").mkdir(); (d / "pdf/A.pdf").write_bytes(b"%PDF-1.4"); (d / "pdf/F.pdf").write_bytes(b"faux"); [(d / "images" / n).write_bytes(b"x") for n in ("A-post-1.jpg", "A-post-2.jpg", "A-1.jpg")]
            g = dict(mot="A", legende="Commente A et on t'envoie", alt="a", post=["A-post-1.jpg", "A-post-2.jpg"], pages=[], pdf="A.pdf", reponse="ok", date="2026-12-29", heure="19:00"); (d / "guides.json").write_text(json.dumps([{**g, **x}])); return [p["id"] for p in P.guides(T(now), d)]
    def test_heure(s): s.assertEqual(s.faire("2026-12-29T18:50"), ["guide-A"]); s.assertEqual(s.faire("2026-12-29T12:00"), []); s.assertEqual(s.faire("2026-12-30T00:10"), [])
    def test_incomplet(s):
        for x in (dict(post=["B-1.jpg"]), dict(pdf=""), dict(pdf="B.pdf"), dict(pdf="F.pdf"), dict(reponse=""), dict(reponse="é" * 351), dict(legende="Regarde")):
            with s.assertRaises(P.Stop): s.faire("2026-12-29T18:50", **x)
    def test_accroche_libre(s):
        from unittest import mock
        L = "Tu pars avec combien d'enfants ? Ton commentaire déclenche l'envoi du guide gratuit à nos abonnés"
        with mock.patch.object(P, "associer_ou_stop") as a: s.assertEqual(s.faire("2026-12-29T18:50", legende=L), ["guide-A"]); a.assert_called_once_with("A")
        with mock.patch.object(P, "associer_ou_stop", side_effect=P.Stop("D1")), s.assertRaises(P.Stop): s.faire("2026-12-29T18:50", legende=L)
        with mock.patch.object(P, "associer_ou_stop"), s.assertRaises(P.Stop): s.faire("2026-12-29T18:50", legende="Tu viens quand à Djerba ?")
    def test_association_reprise(s):
        import json
        from unittest import mock
        with tempfile.TemporaryDirectory() as t:
            j = Path(t) / "j.json"; j.write_text(json.dumps({"guide-A": dict(media="12", guide="A", libre=True), "x": dict(media="13")}))
            with mock.patch.object(P, "JOURNAL", j):
                with mock.patch.object(P, "associer_ou_stop", side_effect=P.Stop("panne")): s.assertEqual(P.associer_en_attente(), 1)
                with mock.patch.object(P, "associer_ou_stop") as a: s.assertEqual(P.associer_en_attente(), 0); a.assert_called_once_with("A", "12"); s.assertEqual(P.associer_en_attente(), 0); a.assert_called_once()
class Anglais(unittest.TestCase):
    def test_ligne_anglaise(s):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "e.json"; f.write_text('[{"mot":"WEEK","fr":"SEMAINE"},{"mot":"NOCOST","fr":"ZERO"}]')
            s.assertEqual(P.en_anglais("SEMAINE", "Commente SEMAINE\n\n#Djerba #Tunisie", f), "Commente SEMAINE\n\n🇬🇧 Comment WEEK and we’ll send you the guide in English.\n\n#Djerba #Tunisie")
            for m in ("ZERO", "INCONNU"): s.assertEqual(P.en_anglais(m, "x", f), "x")
class Fetes(unittest.TestCase):
    def ids(s, now):
        with tempfile.TemporaryDirectory() as t:
            [(Path(t) / l.split()[1]).write_text("x") for l in (P.ICI / "fetes/fetes.sha256").read_text().splitlines()]; return [p["id"] for p in P.fetes(T(now), t)]
    def test_nouvel_an(s):
        for t, L in {"2026-12-30T11:10": ["2026-12-30-j2-story", "2026-12-30-reveillon-la-taverne-story"], "2026-12-30T18:30": ["2026-12-30-resolution-story"], "2026-12-31T18:30": ["2026-12-31-reveillon-story"], "2027-01-01T00:05": ["2027-01-01-voeux-story"], "2027-01-01T10:50": ["2027-01-01-voeux-post", "2027-01-01-ensemble-story"], "2026-12-28T09:10": []}.items(): s.assertEqual(sorted(s.ids(t)), sorted("fete-" + x for x in L), t)
    def test_en_attente(s): s.assertEqual(s.ids("2027-02-14T08:10"), []); s.assertEqual(set((P.ICI / "fetes/en-attente.csv").read_text("utf-8").splitlines()[1:]) & set((P.ICI / "fetes/publication.csv").read_text("utf-8").splitlines()), set())
    def test_reveillon(s): c = (P.ICI / "fetes/publication.csv").read_text("utf-8"); s.assertNotIn("dar-el-bhar", c); s.assertEqual(sum("-reveillon-" in l and l[:10] < "2026-12-31" for l in c.splitlines()), 18); s.assertEqual(s.ids("2026-12-27T10:10"), ["fete-2026-12-27-reveillon-restaurant-203-story"])
    def test_pas_de_fete_lunaire(s): s.assertNotIn("lune-", (P.ICI / "fetes/publication.csv").read_text("utf-8")); s.assertEqual(s.ids("2027-02-08T09:10"), [])
if __name__ == "__main__": unittest.main()
