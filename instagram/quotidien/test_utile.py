"""python3 test_utile.py : aucune donnee perimee, douteuse ou d'une autre date ne doit passer. Sans reseau."""
import json, sys, unittest
from datetime import date, datetime, timedelta
sys.dont_write_bytecode = True
import utile as U
T = U.Q.TUNIS; N = datetime(2026, 12, 28, 10, 23, tzinfo=T)
def site(age, cars=73, h=1, m=19): return lambda u: json.dumps(dict(hours=h, minutes=m, cars=cars) if "waiting" in u else dict(lat=1, long=2, nb_bac_in_service=2, update_date=int((N - timedelta(minutes=age)).timestamp() * 1000)))
def cine(etat="71 places restantes", jour="28"): return "".join(f"<p>{x}</p>" for x in ("20:00", "Films", "Lundi", "الإثنين", jour, "décembre", "20:30", "2h12", "Salle :", "L'Agora Djerba", "Tout public", "VF", "Jumanji", "Jake Kasdan", etat, "Réserver"))
def carte(couleur, fin="2026-12-29 07:00"): return f'Validité {fin}<script data="drupal-settings-json">' + json.dumps({"vigilance": {"libraryscripts": {"states": json.dumps({"0": [], "TUN96": {"color": couleur, "url": "/fr/detail_vigilance/222"}})}}}) + "</script>"
class Essais(unittest.TestCase):
    def test_bac_frais(s): s.assertEqual([(b["minutes"], b["voitures"]) for b in U.bac(N, site(12))], [(79, 73)] * 2)
    def test_bac_vieux(s): s.assertRaises(U.Absente, U.bac, N, site(31))
    def test_bac_futur(s): s.assertRaises(U.Absente, U.bac, N, site(-10))
    def test_bac_absurde(s): s.assertRaises(U.Absente, U.bac, N, site(5, h=40))
    def test_duree(s): s.assertEqual([U.duree(x) for x in (0, 12, 79, 120, 141)], ["Moins de 10 min", "10 min", "1 h 20", "2 h", "2 h 20"])
    def test_cinema(s): s.assertEqual(U.cinema(N.date(), cine()), [dict(heure="20:30", titre="Jumanji", lieu="L’Agora")])
    def test_cinema_complet(s): s.assertEqual(U.cinema(N.date(), cine("Complet")), [])
    def test_cinema_autre_jour(s): s.assertRaises(U.Absente, U.cinema, N.date(), cine(jour="29"))
    def test_vigilance(s):
        s.assertIsNone(U.vigilance(N, carte("#63bb2c"))); s.assertEqual([U.vigilance(N, carte(c))["niveau"] for c in ("#ffff3f", "#f7a600", "#e2001a")], ["Jaune", "Orange", "Rouge"])
        s.assertRaises(U.Absente, U.vigilance, N, carte("#ffff3f", "2026-12-28 07:00"))
        sans = lambda c, d: carte(c).replace("Validité 2026-12-29 07:00", f"Diffusion {d}")   # carte sans durée de validité, lue le 30/12/2026
        h = f"{N - timedelta(hours=5):%Y-%m-%d %H:%M}"; s.assertIsNone(U.vigilance(N, sans("#63bb2c", h)))
        for c, d in (("#f7a600", h), ("#63bb2c", f"{N - timedelta(hours=25):%Y-%m-%d %H:%M}")): s.assertRaises(U.Absente, U.vigilance, N, sans(c, d))
    def test_euro(s):
        t = "COURS MOYENS DES DEVISES  24/12/2026 USD: 1 3,1400 EUR: 1 3,3263 LYD"; s.assertEqual(U.euro(date(2026, 12, 28), t)["valeur"], "3,33"); s.assertRaises(U.Absente, U.euro, date(2026, 12, 31), t)
    def test_mer(s):
        x = dict(datePrevision="2026-12-27 00:00", zonemarine=dict(intituleFr="Djerba")); s.assertRaises(U.Absente, U.mer, N.date(), lambda u: json.dumps(dict(data={"0": [x], "updatedDateCote": "2026-12-28 08:00"})))
    def test_agenda(s): s.assertFalse([r for r in U.agenda(date(2026, 12, 28), date(2027, 1, 3)) if r["statut"] != "sûr"])
    def test_sans_numero(s):
        import re; s.assertFalse(re.search(r"\+216|\b[2-9]\d \d{3} \d{3}\b", (U.ICI / "donnees/idees.json").read_text() + (U.ICI.parent / "veille/reveillon/stories.py").read_text() + (U.ICI.parent / "fetes/guides/contenu.py").read_text()))
    def test_pas_tous_les_jours(s):
        P = lambda *a: U.prevues(datetime(*a, 11, 28, tzinfo=T)); s.assertEqual([[x for x in P(2027, 1, 4 + k) if x != "bac-soir"] for k in range(7)], [["semaine"], [], [], ["question"], [], ["idees"], []]); s.assertEqual(P(2027, 1, 14), ["pepite"])
        s.assertEqual(U.prevues(datetime(2027, 1, 4, 10, 28, tzinfo=T)), []); s.assertEqual(U.prevues(datetime(2027, 1, 5, 14, 28, tzinfo=T)), ["bac-soir"])
    def test_pepites(s):
        P = json.loads((U.ICI / "donnees/idees.json").read_text("utf-8"))["pepites"]; s.assertEqual(len(P) % 2, 0)   # sinon les lieux fermes le vendredi glissent sur un vendredi
        for i, p in enumerate(P):
            s.assertEqual(len(p["lignes"]), 3)
            if i % 2: s.assertNotRegex(json.dumps(p, ensure_ascii=False), "fermée? le vendredi")
if __name__ == "__main__": unittest.main()
