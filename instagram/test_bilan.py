import unittest
import bilan as B
def r(i, f, s, age=5): return dict(id=i, famille=f, score=s, age=age, date=f"2027-01-{i:0>2}", heure="15:00", lien=str(i))
class T(unittest.TestCase):
    def test_repeter(s): s.assertEqual(B.conseils([r(k, "guide", v) for k, v in zip(range(10, 15), (4, 4, 4, 4, 9))])["repeter"], [14])
    def test_arreter(s):
        X = B.conseils([r(k, "photo", 1) for k in range(10, 15)] + [r(k, "guide", 9) for k in range(15, 21)]); s.assertEqual(X["arreter"], ["photo"])
    def test_trop_peu(s): s.assertEqual(B.conseils([r(10, "photo", 1), r(11, "guide", 50)])["arreter"], [])
    def test_trop_recent(s): s.assertEqual(B.conseils([r(10, "photo", 1, age=0)])["familles"], {})
    def test_familles(s): s.assertEqual([B.famille(i, p) for i, p in (("0104S", "FEED"), ("guide-ZERO", "FEED"), ("0108R", "REELS"), ("", "FEED"))], ["infographie", "guide", "reel d'essai", "hors calendrier"]); s.assertEqual(B.famille("0221R", "REELS", False), "reel")
    def test_score(s): s.assertEqual(B.score(10, 1, 1, 1), 22)
    def test_stories(s):
        from datetime import datetime
        L = [dict(date="2027-01-05", heure="07:00", id=i, portee=str(p), reponses="1", releve=x) for i, p, x in (("story-2027-01-05-meteo", 40, "2027-01-05 22:23"), ("story-2027-01-05-utile-vols", 9, "2027-01-05 11:38"), ("jeu-2027-01-05-1010", 20, "2027-01-06 05:00"))]
        s.assertEqual(B.bilan_stories(L, datetime(2027, 1, 6)), {"meteo": (1, 40, 1), "jeu": (1, 20, 1)})
    def test_chiffre_refuse(s):
        from unittest import mock
        with mock.patch.object(B, "call", side_effect=RuntimeError("Meta 400")): s.assertEqual(B.mesures("1", "reach"), {})
if __name__ == "__main__": unittest.main()
