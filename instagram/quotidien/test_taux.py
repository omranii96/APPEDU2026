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
    def test_releve_de_la_veille(s):
        """Propriétaire, 30/12/2026 : à 8 h 30, les cours de la veille. Les banques les effacent dans la nuit : on les relève le soir."""
        def T(d, a=3.27, n=6): return [dict(code=c, drapeau="eu", nom=c, en=c, unite=1, achat=a, vente=a + .09, jour=d, banques=n) for c in ("EUR", "USD", "GBP", "CAD", "CHF")]
        def panne(j): raise X.Absente("moins de cinq devises sûres")
        V, A = date(2026, 12, 29), date(2026, 12, 30)
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "r.json"
            with s.assertRaises(X.Absente): X.du_matin(A, f, panne)                       # rien de relevé, rien en ligne
            X.relever(V, f, lambda j: T(V)); s.assertEqual(X.du_matin(A, f, panne), T(V))   # la veille, relevée le soir
            with s.assertRaises(X.Absente): X.relever(A, f, panne)
            s.assertEqual(X.du_matin(A, f, panne), T(V))                                  # une lecture ratée n'efface pas le relevé
            s.assertEqual(X.du_matin(A, f, lambda j: T(A, 3.3)), T(A, 3.3))                # plus récent et complet en ligne : il passe devant
            X.relever(A, f, lambda j: T(date(2026, 12, 28))); s.assertEqual(X.du_matin(A, f, panne), T(V))   # jamais remplacé par plus ancien
            X.relever(V, f, lambda j: T(V, 3.2, 4)); s.assertEqual(X.du_matin(A, f, panne), T(V))            # ni par moins de banques le même jour
            for j in (date(2027, 1, 3), date(2026, 12, 28)):                              # trop vieux, ou daté du futur
                with s.assertRaises(X.Absente): X.du_matin(j, f, panne)
            f.write_text("{", "utf-8")
            with s.assertRaises(X.Absente): X.du_matin(A, f, panne)
if __name__ == "__main__": unittest.main()
