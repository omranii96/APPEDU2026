"""Musique, mentions et fonds filmes des stories."""
import csv, json, subprocess, sys, tempfile, unittest
from datetime import datetime
from pathlib import Path
from unittest import mock
import fonds as F, vivant as V
sys.path.append(str(V.ICI.parent)); import publier as P
def clip(d, nom, son):
    f = Path(d, nom); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=teal:s=108x192:r=30:d=4", *(["-f", "lavfi", "-i", "sine=d=4"] if son else []), "-pix_fmt", "yuv420p", str(f)], check=True); return f
class T(unittest.TestCase):
    def setUp(s): t = tempfile.TemporaryDirectory(); s.addCleanup(t.cleanup); s.d = Path(t.name)
    def test_seules_les_infos_sont_muettes(s):
        for x in ("vols-djerba", "vols-tunis", "pharmacies", "garde", "devises", "euros", "alerte-jaune", "bac", "bac-soir"): s.assertTrue(V.info(f"story-2026-12-31-utile-{x}"), x)
        for x in ("story-2026-12-31-utile-ce-soir", "story-2026-12-31-utile-week-end", "story-2026-12-31-utile-meteo", "story-2026-12-31-actu", "fete-2027-01-01-voeux-story", "jeu-2027-01-02-1210", "story-2026-12-31-utile-regarde"): s.assertFalse(V.info(x), x)
    def test_banque(s):
        L = list(csv.DictReader((V.ICI / "sons.csv").open(encoding="utf-8"), delimiter=";")); A = {r["ambiance"] for r in L}; s.assertGreaterEqual(len(L), 50); s.assertLessEqual(set(V.AMBIANCE.values()) | {"oriental"}, A); s.assertTrue(all(len(r["sha256"]) == 64 for r in L))
    def test_un_morceau_par_jour(s):
        with mock.patch.object(V, "CACHE", s.d), mock.patch("subprocess.run", return_value=mock.Mock(stdout=b"faux")), s.assertRaises(V.Muette): V.morceau("2026-12-31-utile-ce-soir")
        N = [V.morceau(f"2027-01-{j:02d}-utile-ce-soir").stem for j in range(4, 11)]; s.assertEqual(len(set(N)), len(N)); s.assertEqual(V.morceau("2027-01-05-utile-ce-soir"), V.morceau("2027-01-05-utile-ce-soir"))
    def test_jamais_muette(s):
        """Une image ou une video sans son du stock recoit un morceau ; deja sonore ou info pratique, rien ne change ; sans morceau, elle ne part pas."""
        p = lambda i, f: dict(id=i, format="Story", fichiers=[f]); m, b = clip(s.d, "a.mp4", False), clip(s.d, "b.mp4", True)
        r = P.vivre(p("jeu-2027-01-02-1210", m)); s.assertTrue(V.a_du_son(r["fichiers"][0])); s.assertAlmostEqual(V.duree(r["fichiers"][0]), 4, delta=.2); s.assertEqual(P.somme(P.vivre(p("jeu-2027-01-02-1210", m))["fichiers"][0]), P.somme(r["fichiers"][0]))
        for q in (p("jeu-2027-01-02-1210", b), p("story-2027-01-02-utile-vols-djerba", m), dict(id="x", format="Photo", fichiers=[m])): s.assertIs(P.vivre(q), q)
        with mock.patch.object(V, "morceau", side_effect=V.Muette("x")), s.assertRaises(P.Stop): P.vivre(p("jeu-2027-01-02-1210", m))
    def test_video_scellee(s):
        n = datetime(2026, 12, 31, 13, 30, tzinfo=P.TUNIS); f = s.d / "utile-ce-soir.jpg"; f.write_bytes(b"i"); v = clip(s.d, "utile-ce-soir.mp4", True)
        P.sceller([f], n, {"utile-ce-soir": dict(video=P.somme(v), tags={"elfondoukdjerba": "El Fondouk"})}); p = P.du_jour(n, f, P.AGE_MIDI, "story-x"); s.assertEqual((p["fichiers"], p["apercu"], p["tags"]), ([v], f, ["elfondoukdjerba"]))
        v.write_bytes(b"autre"); s.assertIsNone(P.du_jour(n, f, P.AGE_MIDI, "story-x")); v.unlink(); s.assertIsNone(P.du_jour(n, f, P.AGE_MIDI, "story-x"))
    def test_mentions(s):
        s.assertEqual(V.pages_citees("<style>Villa Azur</style><b>EL&nbsp;FONDOUK</b> 21 h, L'Agora, Dar Dhiafa"), {"elfondoukdjerba": "El Fondouk", "lagoradjerba": "L’Agora"})
        with mock.patch.object(P, "call", side_effect=[RuntimeError("refus"), {"id": "7"}]) as c: s.assertEqual(P.story("m", "https://x/a.mp4", ["elfondoukdjerba"]), "7"); s.assertIn("user_tags", c.call_args_list[0].kwargs); s.assertNotIn("user_tags", c.call_args_list[1].kwargs)
        with mock.patch.object(P, "call", return_value={"id": "7"}) as c: P.story("m", "https://x/a.mp4", ["elfondoukdjerba"]); s.assertEqual(json.loads(c.call_args.kwargs["user_tags"]), [{"username": "elfondoukdjerba"}])
    def test_fonds_filmes(s):
        S = {l.split()[1] for l in (F.ICI / "fonds.sha256").read_text().splitlines()}
        for n in {x for v in F.P.values() for x in v}: s.assertIn(n + ".jpg", S); s.assertTrue(not n.startswith("v-") or n + ".mp4" in S, n)
        s.assertEqual({k for k, v in F.P.items() if set(v) & set(F.SAHARA)}, {"sept-jours", "week-end"})   # ailleurs, personne n'ecrit « Le Sahara » sur l'image : on ne montre que Djerba
        import habit as H
        with mock.patch.object(F, "clarte", return_value=90): s.assertIn("Le Sahara", H.decor("/x/v-dunes.jpg")); s.assertNotIn("Le Sahara", H.decor("/x/v-plage.jpg"))
    def test_rendu_rate(s):
        (s.d / "x.jpg").write_bytes(b"i")
        with mock.patch.object(V, "animer", side_effect=V.Muette("x")): s.assertNotIn("video", V.finir(s.d, {"x": "<p>"}).get("x", {}))
        s.assertFalse((s.d / "x.mp4").exists()); s.assertTrue((s.d / "x.jpg").exists())
if __name__ == "__main__": unittest.main()
