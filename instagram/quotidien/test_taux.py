"""Cours de change : mediane, dates, refus. Aucun acces au reseau."""
import tempfile, unittest
from pathlib import Path
from datetime import date
import taux as X
J = date(2026, 12, 29)
def page(L, ref="3.3255", u="1 eur"): return f"<h1>{u}</h1><b>=</b> {ref} TND" + '<tr><td>Meilleurs taux</td><td class="text-right b55"> 9.0 </td><td class="text-right b55"> 1.0 </td></tr>' + "".join(f'<tr class=""><a href="/fr/banque/b{i}"><span class="badge badge-success">{d}</span><td class="text-right b55"> {a} </td><td class="text-right b55"> {v} </td></tr>' for i, (d, a, v) in enumerate(L))
B = [("2026-12-29", "3.2700", "3.3500"), ("2026-12-29", "3.2650", "3.3570"), ("2026-12-29", "3.2800", "3.3600"), ("2026-12-29", "3.2930", "3.3800"), ("2026-12-28", "3.1500", "3.5000")]
class Taux(unittest.TestCase):
    def test_banque_du_milieu(s): s.assertEqual(X.cours(page(B), "eur", 1, J), dict(achat=3.27, vente=3.357, jour=J, banques=4))
    def test_refus(s):
        for L, ref, u, j in ((B[:3], "3.3255", "1 eur", J), (B, "2.9000", "1 eur", J), (B, "3.3255", "10 eur", J), (B, "3.3255", "1 eur", date(2027, 1, 5)), ([(d, "0.0", "0.0") for d, *_ in B], "3.3255", "1 eur", J), ([(d, v, a) for d, a, v in B], "3.3255", "1 eur", J)):
            with s.assertRaises(X.Absente): X.cours(page(L, ref, u), "eur", 1, j)
    def test_sans_euro_pas_de_tableau(s):
        with s.assertRaises(X.Absente): X.tableau(J, lambda u: "")
    def test_tendance(s):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "h.csv"; g = lambda k, v: X.tendance(date(2026, 12, k), v, f)
            s.assertIsNone(g(10, 3.0)); s.assertEqual(g(11, 3.02), ("hausse", date(2026, 12, 10))); s.assertEqual(g(11, 3.02)[1], date(2026, 12, 10)); s.assertEqual(g(12, 3.021)[0], "stable"); s.assertEqual(g(14, 3.0), ("baisse", date(2026, 12, 12))); s.assertIsNone(g(25, 3.1))
if __name__ == "__main__": unittest.main()
