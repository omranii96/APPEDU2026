import unittest
import bilan as B
def r(i, f, s, age=5): return dict(id=i, famille=f, score=s, age=age, date=f"2027-01-{i:0>2}", heure="15:00", lien=str(i))
class T(unittest.TestCase):
    def test_repeter(s): s.assertEqual(B.conseils([r(k, "guide", v) for k, v in zip(range(10, 15), (4, 4, 4, 4, 9))])["repeter"], [14])
    def test_arreter(s):
        X = B.conseils([r(k, "photo", 1) for k in range(10, 15)] + [r(k, "guide", 9) for k in range(15, 21)]); s.assertEqual(X["arreter"], ["photo"])
    def test_trop_peu(s): s.assertEqual(B.conseils([r(10, "photo", 1), r(11, "guide", 50)])["arreter"], [])
    def test_trop_recent(s): s.assertEqual(B.conseils([r(10, "photo", 1, age=0)])["familles"], {})
    def test_familles(s): s.assertEqual([B.famille(i, p) for i, p in (("0104S", "FEED"), ("guide-ZERO", "FEED"), ("0108R", "REELS"), ("", "FEED"))], ["infographie", "guide", "reel d'essai", "hors calendrier"])
if __name__ == "__main__": unittest.main()
