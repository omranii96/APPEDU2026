"""Reels cinematographiques : python3 test_studio.py"""
import copy, json, sys, unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent / "v3" / "montage"))
import studio as S
R = json.loads((Path(S.__file__).parent / "studio.json").read_text("utf-8"))

class Studio(unittest.TestCase):
    def faute(s, f, mot):
        L = copy.deepcopy(R); f(L); E = S.verifier(L); s.assertTrue(any(mot in e for e in E), E)
    def test_reels_livres_sans_defaut(s): s.assertEqual(S.verifier(R), [])
    def test_moins_de_huit_videos_refuse(s):
        def f(L):
            for c in L[0]["scenes"][:-1]:
                for p in c["plans"]: p[0] = "a"
        s.faute(f, "1 videos")
    def test_sans_musique_refuse(s): s.faute(lambda L: L[0].pop("son"), "pas de musique")
    def test_passage_repris_refuse(s): s.faute(lambda L: L[1]["scenes"][1]["plans"].__setitem__(0, copy.deepcopy(L[0]["scenes"][1]["plans"][0])), "deja pris par " + R[0]["id"])
    def test_meme_montage_refuse(s): s.faute(lambda L: L.append({**copy.deepcopy(L[0]), "id": "X"}), "meme montage que")
    def test_duree_hors_limites_refusee(s): s.faute(lambda L: L[0]["scenes"][1].update(n=60), "dure")
    def test_trop_d_ecrans_divises_refuse(s): s.faute(lambda L: [c.update(forme="trois") for c in L[0]["scenes"][:-1]], "plein ecran")
    def test_coupe_d_origine_dans_un_plan_refusee(s):
        I = {v: dict(d=1e4, c=[]) for M in R for v, *_ in S.sources(M)}; s.assertEqual(S.verifier(R, I), [])
        v, a, b = S.sources(R[0])[1]; I[v]["c"] = [(a + b) / 2]; s.assertTrue(any("coupe d'origine" in e for e in S.verifier(R, I)))
    def test_boucle_rejoint_le_premier_plan(s):
        for M in R:
            L = S.sources(M); s.assertEqual(L[-1][0], L[0][0]); s.assertLess(abs(L[-1][2] - L[0][1]), .06)
    def test_coupes_calees_sur_la_musique(s):
        for M in R: s.assertEqual(sum(S.etapes(M)), S.temps(M, sum(c["n"] for c in M["scenes"])))
    def test_vitesse_progressive(s):
        p = np.diff(S.avance({"v": [2, .5]}, 60)) * S.FPS; s.assertAlmostEqual(p[0], 2, 1); s.assertAlmostEqual(p[-1], .5, 1); s.assertTrue((np.diff(p) <= 1e-9).all())
    def test_chaque_musique_est_creditee(s):
        for M in R: s.assertIn("CC0", M["credit_son"])
    def test_musiques_toutes_differentes(s): s.assertEqual(len({M["son"] for M in R}), len(R))

if __name__ == "__main__": unittest.main()
