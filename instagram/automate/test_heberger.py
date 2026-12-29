"""python3 automate/test_heberger.py : sans reseau."""
import sys, tempfile, unittest; from pathlib import Path; from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parent)); import heberger as H, installer as I
class T(unittest.TestCase):
    def d(self, **F):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); d = Path(t.name); (d / "en").mkdir()
        for k, v in F.items(): (d / (k.replace("en_", "en/") + ".pdf")).write_bytes(v)
        return d
    def test_manifeste(self):
        M = H.manifeste(H.fichiers(self.d(A=b"%PDF1", en_B=b"%PDF22"))); self.assertEqual(sorted(M), ["/A.pdf", "/B.pdf"]); self.assertEqual(M["/B.pdf"]["size"], 6); self.assertRegex(M["/A.pdf"]["hash"], "^[0-9a-f]{32}$")
    def test_refus(self):
        for F in (dict(A=b"<html>"), dict(A=b"%PDF", en_A=b"%PDF"), dict(A=b"%PDF" + bytes(H.LIMITE)), {}):
            with self.assertRaises(ValueError): H.fichiers(self.d(**F))
    def lancer(self, adresse, buckets, rendu=None):
        vu = []
        def cf(m, c, corps=None, formulaire=()):
            vu.append((m, c)); return True, [dict(id="x")] if c == "/accounts" else dict(subdomain=adresse) if c.endswith("workers/subdomain") else dict(jwt="J", buckets=buckets), []
        with patch.object(I, "cf", cf), patch.object(H, "envoyer", return_value=rendu), patch.object(sys, "argv", ["x", "--apply"]), patch("builtins.print"):
            try: H.main()
            except SystemExit as x: return vu, str(x)
        return vu, ""
    def test_ancienne_adresse(self): vu, x = self.lancer("prenom-nom", []); self.assertIn("ARRÊT", x); self.assertTrue(all(m == "GET" for m, _ in vu))
    def test_sans_confirmation(self): vu, x = self.lancer("visitdjerba", [["a"]]); self.assertIn("ARRÊT", x); self.assertNotIn("PUT", [m for m, _ in vu])
    def test_mise_en_ligne(self):
        vu, x = self.lancer("visitdjerba", [["a"]], "FIN"); self.assertEqual(x, ""); self.assertIn("PUT", [m for m, _ in vu]); self.assertFalse([c for _, c in vu if I.NOM in c])   # l'automate n'est jamais touche
if __name__ == "__main__": unittest.main()
