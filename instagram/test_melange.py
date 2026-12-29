"""Chaque Reel melange doit etre un montage nouveau : python3 instagram/test_melange.py"""
import copy, json, sys, unittest
from pathlib import Path
D = Path(__file__).resolve().parent / "v3/montage"; sys.path.insert(0, str(D))
from melange import verifier
M = json.loads((D / "melanges.json").read_text("utf-8"))

class Melange(unittest.TestCase):
    def setUp(self): self.M = copy.deepcopy(M)
    def refuse(self, mot): self.assertTrue(any(mot in e for e in verifier(self.M)), verifier(self.M))
    def test_les_montages_du_depot_passent(self): self.assertEqual(verifier(self.M), [])
    def test_meme_montage_refuse(self):
        m = copy.deepcopy(self.M[0]); m["id"] = "M99"; self.M.append(m); self.refuse("meme montage que M01")
    def test_passage_reutilise_refuse(self):
        self.M[1]["scenes"][0]["p"][0][:2] = self.M[0]["scenes"][0]["p"][0][:2]; self.refuse("passage deja pris par M01")
    def test_deux_scenes_de_la_meme_video_refusees(self):
        S = self.M[0]["scenes"]; S[1]["p"] = [[S[0]["p"][0][0], 99]]; self.refuse("deux scenes de suite")
    def test_trop_de_desert_refuse(self):
        for s in self.M[0]["scenes"][:4]: s["p"][0][0] = "desert/x" + str(s["d"])
        self.refuse("plus de 10 % hors de Djerba")
    def test_pas_assez_de_videos_refuse(self):
        self.M[0]["scenes"] = self.M[0]["scenes"][:3]; self.refuse("moins de 5 videos")

if __name__ == "__main__": unittest.main()
