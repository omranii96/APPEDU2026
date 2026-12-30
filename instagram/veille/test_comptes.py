import io, json, sys, tempfile, unittest, urllib.error
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comptes as C
def pub(i, t, **k): return dict(id=str(i), timestamp=t, permalink=f"https://www.instagram.com/p/{i}/", media_type="IMAGE", media_url="https://x/i.jpg", **k)
class Comptes(unittest.TestCase):
    def test_les_sept_du_proprietaire(self):
        for n in "restaurant_bach_hamba elfondoukdjerba lagoradjerba casino.djerba.partouche radissonbludjerba djerba_resort sunsetdjerba".split(): self.assertIn(n, C.comptes())
    def test_nouveautes(self):
        M = [pub(2, "2026-12-30T10:00:00+0000"), pub(1, "2026-12-20T10:00:00+0000")]
        self.assertEqual([m["id"] for m in C.nouveaux(M, "2026-12-20T10:00:00+00:00")], ["2"])
        self.assertEqual(len(C.nouveaux(M, None, datetime(2026, 12, 30, 12, tzinfo=timezone.utc))), 2)
        self.assertEqual(C.nouveaux(M, "2026-12-30T10:00:00+00:00"), [])
    def test_images(self):
        self.assertEqual(C.adresses(dict(media_type="VIDEO", media_url="v.mp4", thumbnail_url="c.jpg")), ["c.jpg"])
        self.assertEqual(C.adresses(dict(media_type="VIDEO", media_url="v.mp4")), [])
        self.assertEqual(C.adresses(dict(media_type="CAROUSEL_ALBUM", media_url="0", children=dict(data=[dict(media_type="IMAGE", media_url="1"), dict(media_type="IMAGE", media_url="2")]))), ["1", "2"])
    def passage(self, d, lire, lus):
        d = Path(d); (d / "lus.json").write_text(json.dumps(lus)); s = io.StringIO()
        with mock.patch.multiple(C, LUS=d / "lus.json", IMAGES=d / "i", comptes=lambda: ["a"], lire=lire, images=lambda n, m: ["i.jpg"]), redirect_stdout(s):
            C.radar(); yield s.getvalue(); C.vu(); yield json.loads((d / "lus.json").read_text())
    def test_panne_n_est_pas_ras_et_ne_marque_rien(self):
        with tempfile.TemporaryDirectory() as d:
            s, L = self.passage(d, lambda n: None, {"a": "2026-12-01T00:00:00+00:00"})
            self.assertIn("ILLISIBLE", s); self.assertNotIn("RAS", s); self.assertEqual(L, {"a": "2026-12-01T00:00:00+00:00"})
    def test_vu_note_ce_qui_a_ete_montre(self):
        with tempfile.TemporaryDirectory() as d:
            P = [pub(1, "2026-12-20T10:00:00+0000")]; g = self.passage(d, lambda n: P, {"a": "2026-12-01T00:00:00+00:00"})
            self.assertIn("NOUVEAU", next(g)); P.insert(0, pub(2, "2026-12-21T10:00:00+0000"))   # sortie pendant la lecture
            self.assertEqual(next(g), {"a": "2026-12-20T10:00:00+00:00"})
    def test_reseau_coupe(self):
        with mock.patch.object(C.urllib.request, "urlopen", side_effect=urllib.error.URLError("x")): self.assertIsNone(C.lire("a"))
if __name__ == "__main__": unittest.main()
