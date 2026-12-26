import tempfile, unittest
from pathlib import Path
from unittest import mock
from datetime import datetime, timezone
import messages as M
N = datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc)
def c(*L): return {"messages": {"data": [dict(id=str(i), created_time=t, message="x", **{"from": dict(id=q, username="visitedjerba" if q == M.ACCOUNT else "a")}) for i, (t, q) in enumerate(L)][::-1]}}
class T(unittest.TestCase):
    def test_nouveau(s): s.assertEqual(len(M.attente([c(("2026-12-27T10:00:00+0000", "9"))], N)), 1)
    def test_deja_repondu(s): s.assertEqual(M.attente([c(("2026-12-27T10:00:00+0000", "9"), ("2026-12-27T10:05:00+0000", M.ACCOUNT))], N), [])
    def test_anciens(s): s.assertEqual(M.attente([c(("2026-12-02T10:00:00+0000", "9")), c(("2026-12-26T12:30:00+0000", "9")), c(("2026-12-26T12:29:00+0000", "9"))], N), [])
    def test_veille(s):
        L = [[dict(id="7", created_time="2026-12-27T10:00:00+0000", message="x", **{"from": dict(id="9", username="a")})]]
        with tempfile.TemporaryDirectory() as t, mock.patch.object(M, "VUS", Path(t) / "v"), mock.patch.object(M, "lire", return_value=L), mock.patch.object(M.time, "sleep") as q:
            s.assertEqual(M.veiller(1), 0); s.assertEqual(q.call_count, 1); s.assertEqual(M.neufs(L, M.VUS.read_text().split()), [])
    def test_refus(s): [s.assertTrue(M.refus(t)) for t in ("", "va sur https://x.y", "Prix : [prix]", "a" * 901)]; s.assertIsNone(M.refus("Lundi, 18° ☀️"))
if __name__ == "__main__": unittest.main()
