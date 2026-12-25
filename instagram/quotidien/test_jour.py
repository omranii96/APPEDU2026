import json, unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch
import accroches as A, modeles as M, sources as Q
J = date(2026, 12, 26)
def brut(code="clearsky_day", vent=5):
    t0 = datetime(2026, 12, 26, tzinfo=timezone.utc) - timedelta(hours=1)
    return json.dumps({"properties": {"timeseries": [{"time": (t0 + timedelta(hours=i)).isoformat().replace("+00:00", "Z"), "data": {"instant": {"details": {"air_temperature": 10 + i / 4, "wind_speed": vent, "wind_from_direction": 315}}, "next_1_hours": {"summary": {"symbol_code": code}, "details": {"precipitation_amount": 0}}}} for i in range(26)]}})
def garde(**k): return {**dict(du="2026-12-20", au="2026-12-31", garde="nuit", nom="P", zone="Midoun", adresse="a", tel="1", source="CNOPT", verifie="2026-12-24"), **k}
class T(unittest.TestCase):
    def test_meteo(self):
        d = Q.meteo(J, brut()); self.assertEqual(d["ciel"], "soleil"); self.assertEqual(d["moments"][2]["ciel"], "lune"); self.assertIn("20 km/h, nord-ouest", d["infos"][0][1])
        self.assertIn("orage", Q.meteo(J, brut("rainandthunder"))["ciel"]); self.assertIn("abritée", Q.meteo(J, brut(vent=12))["conseil"])
    def test_meteo_incomplete(self):
        with self.assertRaises(Q.Absente): Q.meteo(J + timedelta(days=5), brut())
    def test_pharmacies(self):
        for lignes, ok in (([garde()], 1), ([garde(verifie="2026-12-10")], 0), ([garde(au="2026-12-25")], 0), ([garde(tel="")], 0), ([garde(source="")], 0), ([], 0)):
            with patch.object(Q, "table", return_value=lignes):
                if ok: self.assertEqual(len(Q.pharmacies(J)["liste"]), 1)
                else:
                    with self.assertRaises(Q.Absente): Q.pharmacies(J)
    def test_vols_du_jour_seulement(self):
        v = dict(date="2026-12-25", sens="arrivees", heure="9:00", ville="Lyon", vol="X", source="s", releve="r")
        with patch.object(Q, "table", return_value=[v]):
            with self.assertRaises(Q.Absente): Q.vols(J, "arrivees")
    def test_spots_sans_repetition(self): self.assertEqual(len({Q.fiche("spot", J + timedelta(days=i))["nom"] for i in range(12)}), 12)
    def test_accroches_30_jours(self):
        H, vus = [], []
        for i in range(60):
            j = J + timedelta(days=i); t = A.choisir(["spot"], j, cle="s", hist=H)[0]; lev = next(a["levier"] for a in A.banque() if a["texte"] == t)
            H.append(dict(jour=j.isoformat(), cle="s", texte=t, levier=lev)); vus.append(t)
        for i in range(60): self.assertNotIn(vus[i], vus[max(0, i - 29):i])
        self.assertEqual(A.choisir(["spot"], J, cle="s", hist=H), [vus[0]])
    def test_accroches_uniques(self): L = [a["texte"] for a in A.banque()]; self.assertEqual(len(L), len(set(L))); self.assertTrue(all(len(a) == 4 for a in A.banque()))
    def test_texte_echappe(self): self.assertNotIn("<script", M.spot(dict(nom="<script>", pourquoi="x", lieu="y", photo="z"), J))
if __name__ == "__main__": unittest.main()
