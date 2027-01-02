import json, os, tempfile, unittest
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
        [(s.d / f"0110K-{i}.{'mp4' if i in (2, 3, 4, 6) else 'jpg'}").write_bytes(b"x") for i in range(1, 8)]
    def test_heures(s):
        s.assertEqual([p["id"] for p in P.annee(T("2027-01-10T14:50"), s.d, ["0106C"])], ["0110K"]); s.assertEqual(P.annee(T("2027-01-10T14:20"), s.d), []); s.assertEqual(P.annee(T("2027-01-06T19:05"), s.d), [])
        s.assertEqual([p["id"] for p in P.annee(T("2027-01-10T19:10"), s.d)], ["0110R"]); s.assertEqual([p["id"] for p in P.annee(T("2027-08-02T07:50"), s.d)], ["0802P"]); s.assertEqual(P.annee(T("2027-08-02T19:00"), s.d), [])
    def test_avancees(s):
        s.assertEqual([p["id"] for p in P.annee(T("2026-12-27T18:50"), s.d)], ["0108R"]); s.assertEqual([p["id"] for p in P.annee(T("2027-01-03T19:05"), s.d)], ["0307R"])
    def test_ajout_quoi_faire(s):   # programme par le proprietaire le 30/12/2026
        [(s.d / f"0107I-{i}.jpg").write_bytes(b"x") for i in range(1, 8)]; p, = P.annee(T("2027-01-07T14:50"), s.d); s.assertEqual((p["id"], p["format"], len(p["fichiers"])), ("0107I", "Carrousel", 7)); s.assertLess(len(p["legende"]), 2200); s.assertEqual([P.annee(T(x), s.d) for x in ("2027-01-06T14:20", "2027-01-07T13:00", "2027-01-08T10:00")], [[]] * 3)
    def test_retiree(s): s.assertEqual(P.annee(T("2027-01-10T15:00"), s.d, ["0106C", "0110K"]), [])
    def annee_reelle(s):
        import csv
        lire = lambda f: list(csv.DictReader((P.ICI / f).open(encoding="utf-8-sig"), delimiter=";")); return lire("v3/annee/avances.csv"), lire("v3/annee/participatif.csv"), lire("guides/programme.csv")
    def test_le_mois_de_la_legende_suit(s):
        for n in range(1, 7): (s.d / f"0131C-{n}.jpg").write_bytes(b"x")
        p, = P.annee(T("2027-02-16T14:50"), s.d, ["0216K"]); s.assertEqual(p["id"], "0131C"); s.assertIn("Djerba en février,", p["legende"]); s.assertNotIn("Djerba en janvier,", p["legende"])
    def test_carrousel_photos_et_videos(s):
        with mock.patch.object(P, "call", return_value={"id": "1"}) as c, mock.patch.object(P, "wait_ready"):
            P.conteneur(dict(format="Carrousel", legende="a", alt="t"), ["https://x/1.jpg", "https://x/2.mp4"]); k = [x.kwargs for x in c.call_args_list]
        s.assertEqual(k[0], dict(post=True, is_carousel_item="true", image_url="https://x/1.jpg", alt_text="t"))
        s.assertEqual(k[1], dict(post=True, is_carousel_item="true", media_type="VIDEO", video_url="https://x/2.mp4")); s.assertEqual(k[2]["media_type"], "CAROUSEL")
    def test_idees_au_calendrier(s):
        import csv
        """Chaque idee part a 15 h a la place d'une photo seule, avec ses videos, et tous ses fichiers ont une empreinte."""
        lire = lambda f: list(csv.DictReader((P.ICI / f).open(encoding="utf-8-sig"), delimiter=";")); S = (P.ICI / "v3/annee/2027.sha256").read_text(); A = {a["id"]: a for a in lire("v3/annee/avances.csv")}; vus = []; ret = (P.ICI / "v3/annee/retirees.txt").read_text().split()
        D = {a["date"]: a["id"] for a in lire("v3/annee/ajouts.csv") if a["id"] not in ret and a["heure"] == "15:00"}; K = {r["id"]: D[r["date"]] for r in lire("v3/annee/idees.csv") if r["id"] in ret and r["date"] in D}   # une nouvelle version a pris la place
        with mock.patch.object(P, "rapatrier", side_effect=lambda N, *a: (vus.append(N), Path("/"))[1]), mock.patch.object(Path, "exists", return_value=True):
            for r in lire("v3/annee/idees.csv"):
                s.assertEqual((A[r["remplace"]]["date"], A[r["remplace"]]["heure"]), (r["date"], "15:00")); q = datetime.fromisoformat(r["date"] + "T14:43").replace(tzinfo=P.TUNIS)
                s.assertEqual([x["id"] for x in P.annee(q, retires=set(ret) & {r["id"]})], [] if r["id"] in ret else [r["id"]]) if r["id"] not in K else s.assertEqual([x["id"] for x in P.annee(q, retires=ret)], [K[r["id"]]])
                s.assertIn(r["id"], [x["id"] for x in P.annee(q)]); V = [N for N in vus if N[0].startswith(r["id"])]
                for n in V[-1]: s.assertIn("  " + n, S)
        s.assertIn(["0108I-1.jpg", "0108I-2.mp4", "0108I-3.jpg", "0108I-4.mp4", "0108I-5.jpg", "0108I-6.jpg"], vus)
    def test_collection_photo_video(s):
        """Carrousels valides par le proprietaire le 30/12/2026 : couverture en photo, puis une video, une photo... seuls a leur date."""
        S = (P.ICI / "v3/annee/2027.sha256").read_text(); ret = (P.ICI / "v3/annee/retirees.txt").read_text().split()
        with mock.patch.object(P, "rapatrier", return_value=Path("/")), mock.patch.object(Path, "exists", return_value=True):
            for d, i, n in (("14", "0114K", 6), ("20", "0120K", 7), ("28", "0128K", 6)):
                p, = P.annee(T(f"2027-01-{d}T14:50"), retires=ret); N = [f.name for f in p["fichiers"]]
                s.assertEqual((p["id"], N), (i, [f"{i}-{k}." + ("jpg" if k % 2 else "mp4") for k in range(1, n + 1)])); [s.assertIn("  " + x, S) for x in N]; s.assertIn("Contacte-nous en message", p["legende"]); s.assertLess(len(p["legende"]), 2200)
    def test_serie_photo_video_2027(s):
        """Carrousels demandes le 02/01/2027 : un jour libre chacun, rien de remplace, couverture en photo, une video au moins, tous les fichiers ont une empreinte."""
        import csv
        N = [r for r in csv.DictReader((P.ICI / "v3/annee/ajouts.csv").open(encoding="utf-8-sig"), delimiter=";") if r["id"].endswith("N")]; S = (P.ICI / "v3/annee/2027.sha256").read_text(); D = [d for d, _ in s.jours()]; ret = (P.ICI / "v3/annee/retirees.txt").read_text().split(); s.assertEqual(len(N), 112); s.assertLessEqual({("2027-06-15", "0615N"), ("2027-07-15", "0715N")}, {(r["date"], r["id"]) for r in N})   # eclipse : accord du proprietaire le 02/01/2027
        with mock.patch.object(P, "rapatrier", return_value=Path("/")), mock.patch.object(Path, "exists", return_value=True):
            for r in N:
                p, = P.annee(T(r["date"] + "T14:50"), retires=ret); F = [f.name for f in p["fichiers"]]; s.assertEqual((p["id"], r["remplace"], D.count(r["date"])), (r["id"], "", 1)); s.assertTrue(F[0].endswith("-1.jpg")); s.assertTrue([f for f in F if f.endswith(".mp4")])
                [s.assertIn("  " + f, S) for f in F]; s.assertIn("🇬🇧", p["legende"]); s.assertLess(len(p["legende"]), 2200)
    def jours(s):
        """Toutes les publications a venir, comme publier.py les voit : calendrier, guides et fetes, sans les reserves."""
        import csv, json
        lire = lambda f: list(csv.DictReader((P.ICI / f).open(encoding="utf-8-sig"), delimiter=";")); X = lambda f: lire(f"v3/annee/{f}.csv"); A = {r["id"]: r for r in X("avances")}
        R = [r for f in ("carrousels-photo", "savoir", "motion", "participatif", "idees", "ajouts") for r in X(f)]; pris = {r["remplace"] for r in R if r["remplace"] and r["id"] not in A}; ret = (P.ICI / "v3/annee/retirees.txt").read_text().split()
        D = [({**r, **A.get(r["id"], {})}["date"], r["id"]) for r in [r for r in X("calendrier-2027") if r["id"] not in pris] + R if r["id"] not in ret]
        D += [(g["date"], "guide-" + g["mot"]) for g in json.loads((P.ICI / "guides/guides.json").read_text("utf-8")) if g.get("canal") != "story"] + [(r["date"], r["fichier"]) for r in lire("fetes/publication.csv") if r["fichier"].endswith("-post.jpg")]
        return sorted(x for x in D if x[0] >= "2026-12-31")
    def test_une_publication_par_jour_au_plus(s):
        """Choix du proprietaire du 30/12/2026 : une seule publication par jour, jamais plus de trois jours sans rien. Le 31/12/2026, il en a permis plus ce jour-la et le 1er janvier, a trois heures d'ecart."""
        D = [d for d, _ in s.jours()]; s.assertEqual(P.MAX_FIL, 1); s.assertEqual({d: D.count(d) for d in set(D) if D.count(d) > 1}, P.EXCEPTIONS); D = sorted(set(D)); J = [datetime.fromisoformat(d) for d in D if d < "2028"]; s.assertLessEqual(max((b - a).days for a, b in zip(J, J[1:])), 3); s.assertEqual((D[0], D[-1] >= "2027-12-31"), ("2026-12-31", True))
        s.assertEqual([i for d, i in s.jours() if d <= "2027-01-31"], "1231C 1231D 1231E 0101G 2027-01-01-voeux-post.jpg guide-FAMILLE 0307R 0117S 0105K 0106Q 0107I 0221R 0109K 0110K 0111E guide-BUDGET 0113K 0114K 0725R 0116Q 0117K 0118K 0119K 0120K 0121K guide-HIVER 0123K 0124NR 0125K 0126E 0127N 0128K 0129R 0130E 0131I".split())
    def test_soirs_d_annonce_libres(s):   # une publication par jour : la veille possible du Ramadan et de l'Aid reste libre pour les voeux de 20 h
        D = [d for d, i in s.jours() if i not in P.SOUS_ACCORD]; s.assertFalse({"2027-02-07", "2027-02-08", "2027-03-08", "2027-03-09", "2027-03-10"} & set(D))
    def test_sorties_en_story(s):   # le guide reste envoye en message, sans publication
        s.assertEqual(P.guides(T("2026-12-31T14:50")), []); import json; s.assertIn("SORTIES", [g["mot"] for g in json.loads((P.ICI / "automate/donnees.json").read_text("utf-8"))]); s.assertIn("2026-12-31-1310.jpg", (P.ICI / "quotidien/jeux.sha256").read_text())
    def test_calendrier_sans_doublon(s):
        A, Q, G = s.annee_reelle(); s.assertEqual(len(A), len({r["id"] for r in A}))
        E = {r["id"]: r["date"] for r in A}; s.assertEqual([E[k] for k in ("0208P", "0310C", "0517P", "0728C", "1229C")], ["2027-02-08", "2027-03-10", "2027-05-17", "2027-07-28", "2027-12-29"]); s.assertNotIn("0802P", E)
    def test_essai_du_soir(s):   # 21 h : seulement pendant l'essai, jamais un jour de Reel (vendredi, dimanche)
        A, Q, G = s.annee_reelle(); V = [r for r in A + Q + G if r["heure"] == "21:00"]; s.assertEqual(len(V), 7)
        for r in V: s.assertTrue("2027-01-12" <= r["date"] <= "2027-03-31"); s.assertNotIn(datetime.fromisoformat(r["date"]).weekday(), (4, 6))
        s.assertEqual([p["id"] for p in P.annee(T("2027-02-20T20:43"), s.fichiers("0203C"))], ["0203C"]); s.assertEqual(P.annee(T("2027-02-20T14:43"), s.d), [])
    def fichiers(s, i):
        [(s.d / f"{i}-{n}.jpg").write_bytes(b"x") for n in range(1, 11)]; return s.d
    def test_soir_leger(s):   # 19 h : les Reels seulement, vendredi et dimanche
        import csv
        A, *_ = s.annee_reelle(); E = {r["id"]: r for r in A}; C = list(csv.DictReader((P.ICI / "v3/annee/calendrier-2027.csv").open(encoding="utf-8-sig"), delimiter=";"))
        X = [r | E.get(r["id"], {}) for r in C]; s.assertEqual({r["id"] for r in X if r["heure"] == "19:00" and r["format"] != "Reel"}, {"0102P"}); s.assertLessEqual({datetime.fromisoformat(r["date"]).weekday() for r in X if r["heure"] == "19:00" and r["date"] > "2026-12-30"}, {4, 6})
    def test_participatif(s):   # une sur cinq, aucun guide promis
        A, Q, G = s.annee_reelle(); D = sorted(["2026-12-29"] + [r["date"] for r in A + Q + G if r["heure"] in ("15:00", "21:00")]); s.assertEqual([D[i] for i in (4, 9, 14, 19)], [r["date"] for r in Q])
        ret = (P.ICI / "v3/annee/retirees.txt").read_text().split()
        for r in Q:
            if r["id"] in ret: continue   # remplacee le 02/01/2027 par un carrousel du proprietaire
            (s.d / f"{r['id']}-1.jpg").write_bytes(b"x"); s.assertEqual([(p["id"], p["format"]) for p in P.annee(T(r["date"] + "T14:43"), s.d)], [(r["id"], "Photo")]); s.assertNotRegex(r["legende"], r"(?i)\bcommentez?\b")
    def test_absente(s):
        (s.d / "0110K-5.jpg").unlink()
        with s.assertRaises(P.Stop): P.annee(T("2027-01-10T15:00"), s.d)
    def midi(s, now, n=7, age=0):
        d = s.d / "quotidien/sortie" / f"{now.date()}-carrousel"; d.mkdir(parents=True, exist_ok=True); (d / "legende.txt").write_text("a")
        for i in range(n): f = d / f"0{i+1}.jpg"; f.write_bytes(b"x"); x = (now - timedelta(hours=age)).timestamp(); os.utime(f, (x, x))
        with mock.patch.object(P, "ICI", s.d): return P.midi(now)
    def test_reel_trop_court(s):
        """Propriétaire, 30/12/2026 : « les reels sont TROP courts »"""
        import subprocess, tempfile
        with tempfile.TemporaryDirectory() as d:
            for t in (28, 32): subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", f"color=s=64x64:r=5:d={t}", f"{d}/{t}.mp4"], check=True)
            with s.assertRaises(P.Stop): P.assez_long(dict(id="x", format="Reel", fichiers=[f"{d}/28.mp4"]))
            P.assez_long(dict(id="x", format="Reel", fichiers=[f"{d}/32.mp4"])); P.assez_long(dict(id="x", format="Story", fichiers=[f"{d}/28.mp4"]))
            with s.assertRaises(P.Stop): P.assez_long(dict(id="x", format="Reel", fichiers=[f"{d}/absent.mp4"]))
    def test_emotion(s):
        """« sur les reels jamais de contactez nous » : chaque Reel se termine par « envoie-le » ou « en story », a l'image et dans la legende."""
        R = json.loads(P.SCENES.read_text("utf-8")); fins = [r["scene"][-1][0] for r in R]; s.assertEqual(len(fins), len(set(fins)))
        for r in R:
            s.assertRegex(r["scene"][-1][0], r"[Ee]nvoie|envoyer|reçois|en story"); a = P.emotion(r["id"], "Ancien titre.\n\nUne plage.\n\nQuand ?\nEn mai.\n\n🇬🇧 Old\n\nDjerba, Tunisie.")
            s.assertNotRegex((a + str(r["scene"])).replace("J’ai réservé.", "").replace("I’ve booked.", ""), r"(?i)contacte|réserve|book|contact us"); s.assertNotIn("Ancien titre", a); s.assertIn("Quand ?", a); s.assertTrue(a.endswith("Djerba, Tunisie.")); s.assertLess(len(a), 1500)
        s.assertEqual(P.emotion("0124NR", "Telle quelle."), "Telle quelle.")
    def test_musique_obligatoire(s):
        """Propriétaire, 30/12/2026 : « pour tous les reels je veux systématiquement des chansons / musiques d'autres réels »"""
        import json
        with mock.patch.object(P, "call", side_effect=lambda *a, **k: {"id": "1"} if k.get("post") else {"audio_id": a[0]}) as c:
            P.conteneur(dict(id="0307R", format="Reel", legende="a"), ["https://x/a.mp4"]); s.assertEqual(json.loads(c.call_args.kwargs["audio_configuration"]), dict(audio_id="321199697457914", audio_volume=100, video_volume=15))
            with s.assertRaises(P.Stop): P.conteneur(dict(id="SANS", format="Reel", legende="a"), ["https://x/a.mp4"])
        for r in ({"side_effect": RuntimeError("Meta 400 : Not Found")}, {"return_value": {}}):
            with mock.patch.object(P, "call", **r) as c, s.assertRaises(P.Stop): P.conteneur(dict(id="0307R", format="Reel", legende="a"), ["https://x/a.mp4"])
            s.assertFalse(any(x.kwargs.get("post") for x in c.call_args_list))
    def test_reel_normal_ou_essai(s):   # choix.json decide ; normal depuis le 30/12/2026
        m = mock.patch.object(P, "musique", return_value="{}"); m.start(); s.addCleanup(m.stop)
        with mock.patch.object(P, "call", return_value={"id": "1"}) as c:
            s.assertFalse(P.CHOIX["reels_essai"]); P.conteneur(dict(id="0307R", format="Reel", legende="a"), ["https://x/a.mp4"]); s.assertNotIn("trial_params", c.call_args.kwargs); s.assertEqual(c.call_args.kwargs["share_to_feed"], "true")
            with mock.patch.dict(P.CHOIX, {"reels_essai": True}): P.conteneur(dict(id="0307R", format="Reel", legende="a"), ["https://x/a.mp4"]); s.assertEqual(c.call_args.kwargs["trial_params"], '{"graduation_strategy": "SS_PERFORMANCE"}')
            P.conteneur(dict(format="Story", legende=""), ["https://x/a.mp4"]); s.assertNotIn("trial_params", c.call_args.kwargs)
        with mock.patch.object(P, "call", side_effect=RuntimeError("refus")) as c:
            with s.assertRaises(RuntimeError): P.conteneur(dict(id="0307R", format="Reel", legende="a"), ["https://x/a.mp4"])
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
        with mock.patch.multiple(P, fusionner=mock.DEFAULT, pousser=mock.DEFAULT, reservations=lambda: {}, file=lambda: {}), mock.patch.object(P, "call", return_value={"data": [{"caption": "Salut toi"}]}), mock.patch.object(P, "journal", return_value={}), mock.patch.object(P, "publier") as q: P.lancer([p], T("2027-01-05T11:50"), True); q.assert_not_called()
    def test_journal(s):
        p = dict(id="x", format="Photo", legende="A", fichiers=[], alt="")
        with mock.patch.multiple(P, fusionner=mock.DEFAULT, pousser=mock.DEFAULT, reservations=lambda: {}, file=lambda: {}), mock.patch.object(P, "call", return_value={"data": []}), mock.patch.object(P, "journal", return_value={"x": {}}), mock.patch.object(P, "publier") as q: P.lancer([p], T("2027-01-05T11:50"), True); q.assert_not_called()
    def test_simulation(s):
        p = dict(id="x", format="Photo", legende="A", fichiers=[], alt="")
        with mock.patch.multiple(P, fusionner=mock.DEFAULT, pousser=mock.DEFAULT, reservations=lambda: {}, file=lambda: {}), mock.patch.object(P, "call", return_value={"data": []}), mock.patch.object(P, "journal", return_value={}), mock.patch.object(P, "publier") as q: P.lancer([p], T("2027-01-05T11:50"), False); q.assert_not_called()
class Jeux(unittest.TestCase):
    def ids(s, now, J={}):
        with mock.patch.object(P, "journal", return_value=J): return [p["id"] for p in P.jeux(T(now), "/tmp")]
    def test_creneaux(s):
        s.assertEqual(s.ids("2026-12-27T09:12"), ["jeu-2026-12-27-0910"]); s.assertEqual(s.ids("2026-12-27T13:10"), ["jeu-2026-12-27-1310"]); s.assertEqual(s.ids("2026-12-27T12:00"), []); s.assertEqual(s.ids("2026-12-27T03:00"), [])
    def test_reponse_sans_question(s): s.assertEqual(s.ids("2026-12-28T20:10"), []); s.assertEqual(s.ids("2026-12-28T20:10", {"jeu-2026-12-28-0910": {}}), ["jeu-2026-12-28-2010"])
    def test_video(s):
        with mock.patch.object(P, "call", return_value={"id": "1"}) as c: P.conteneur(dict(format="Story"), ["https://x/a.mp4"]); s.assertEqual(c.call_args.kwargs, dict(post=True, media_type="STORIES", video_url="https://x/a.mp4"))
    def test_stock_complet(s):
        """Chaque ligne de jeux.txt a son fichier, et le stock va jusqu'a fin decembre 2027 sans etre quotidien."""
        import sys; sys.path.insert(0, str(P.ICI / "quotidien")); L = [l.split() for l in (P.ICI / "quotidien/jeux.txt").read_text("utf-8").splitlines() if l[:2] == "20"]
        a = sorted(f"{d}-{int(h):02d}10" + (".mp4" if t in ("vid", "court") else ".jpg") for d, h, t, *_ in L); b = sorted(l.split()[1] for l in (P.ICI / "quotidien/jeux.sha256").read_text().splitlines()); s.assertEqual(a, b)
        C = {l[0] for l in L if l[2] == "court"}; J = sorted({x[:10] for x in a if "2027-01-01" <= x < "2028"} - C); E = [(datetime.fromisoformat(y) - datetime.fromisoformat(x)).days for x, y in zip(J, J[1:])]; s.assertLessEqual(max(E), 8); s.assertLess(len(J), 100); s.assertGreaterEqual(J[-1], "2027-12-30")
        for c in C: s.assertFalse({str((datetime.fromisoformat(c) + timedelta(days=k)).date()) for k in (-1, 0, 1)} & set(J), c)   # une video courte ne colle jamais une story jeu
        R = {l[0] for l in L if l[2] == "sol"}; s.assertLessEqual(R, {l[0] for l in L if l[2] == "quiz"})
    def test_stock_vide(s):
        import contextlib, io
        for j, vide in (("2027-05-01T12:00", False), ("2028-03-01T12:00", True)):
            with contextlib.redirect_stdout(io.StringIO()) as o: s.ids(j)
            s.assertEqual("STOCK BIENTÔT VIDE" in o.getvalue(), vide)
class Guides(unittest.TestCase):
    def faire(s, now, **x):
        import json
        with tempfile.TemporaryDirectory() as t:
            d = Path(t); (d / "images").mkdir(); (d / "pdf").mkdir(); (d / "pdf/A.pdf").write_bytes((P.ICI / "guides/pdf/Visit-Djerba-SORTIES.pdf").read_bytes()); (d / "pdf/F.pdf").write_bytes(b"%PDF-1.7 x %%EOF"); [(d / "images" / n).write_bytes(b"x") for n in ("A-post-1.jpg", "A-post-2.jpg", "A-1.jpg")]
            g = dict(mot="A", legende="Commente A et on t'envoie", alt="a", post=["A-post-1.jpg", "A-post-2.jpg"], pages=[], pdf="A.pdf", reponse="ok", date="2026-12-29", heure="19:00"); (d / "guides.json").write_text(json.dumps([{**g, **x}])); return [p["id"] for p in P.guides(T(now), d)]
    def test_heure(s): s.assertEqual(s.faire("2026-12-29T18:50"), ["guide-A"]); s.assertEqual(s.faire("2026-12-29T12:00"), []); s.assertEqual(s.faire("2026-12-30T00:10"), [])
    def test_incomplet(s):
        for x in (dict(post=["B-1.jpg"]), dict(pdf=""), dict(pdf="B.pdf"), dict(pdf="F.pdf"), dict(reponse=""), dict(reponse="é" * 351), dict(legende="Regarde")):
            with s.assertRaises(P.Stop): s.faire("2026-12-29T18:50", **x)
    def test_legende_demande_le_mot_seul(s):
        for L in ("Ton commentaire déclenche l'envoi du guide gratuit à nos abonnés", "Commente A ou un emoji", "Commente A ou ce que tu veux"):
            with s.assertRaises(P.Stop, msg=L): s.faire("2026-12-29T18:50", legende=L)
        s.assertEqual(s.faire("2026-12-29T18:50", legende="Tu le veux ? Commente A"), ["guide-A"])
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
        for t, L in {"2026-12-30T11:10": ["2026-12-30-j2-story"], "2026-12-30T13:15": ["2026-12-30-reveillon-djerba-aqua-resort-story", "2026-12-30-reveillon-la-taverne-story"], "2026-12-30T18:30": ["2026-12-30-resolution-story", "2026-12-30-reveillon-sidi-mansour-story"], "2026-12-31T18:30": ["2026-12-31-reveillon-story"], "2026-12-31T20:11": ["2026-12-31-reveillon-story"], "2027-01-01T00:05": ["2027-01-01-voeux-story"], "2027-01-01T10:11": ["2027-01-01-voeux-post"], "2027-01-01T10:50": ["2027-01-01-ensemble-story", "2027-01-01-voeux-post"], "2026-12-28T09:10": []}.items(): s.assertEqual(sorted(s.ids(t)), sorted("fete-" + x for x in L), t)
    def test_en_attente(s): s.assertEqual(s.ids("2027-02-14T08:10"), []); s.assertEqual(set((P.ICI / "fetes/en-attente.csv").read_text("utf-8").splitlines()[1:]) & set((P.ICI / "fetes/publication.csv").read_text("utf-8").splitlines()), set())
    def test_reveillon(s): c = (P.ICI / "fetes/publication.csv").read_text("utf-8"); s.assertNotIn("dar-el-bhar", c); s.assertEqual(sum("-reveillon-" in l and l[:10] < "2026-12-31" for l in c.splitlines()), 18); s.assertEqual(s.ids("2026-12-27T10:10"), ["fete-2026-12-27-reveillon-restaurant-203-story"])
    def test_pas_de_fete_lunaire(s): s.assertNotIn("lune-", (P.ICI / "fetes/publication.csv").read_text("utf-8")); s.assertEqual(s.ids("2027-02-08T09:10"), [])
if __name__ == "__main__": unittest.main()
