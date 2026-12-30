"""30/12/2026 : la validite part de l'heure de la donnee chez la source, et chaque soiree est relue. Aucun appel reel."""
import json, sys, unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock
ICI = Path(__file__).resolve().parent; sys.path[:0] = [str(ICI), str(ICI.parent / "veille")]
import collecte as C, rubriques as S, soirees as V, sources as Q
T = datetime(2026, 12, 30, 7, tzinfo=Q.TUNIS); h = lambda n: timedelta(hours=n)
def soiree(plus="", date="31/12/2026", autour=""): return f'<title>Fête</title><meta property="og:image" content="https://x/a.jpg">{"menu " * 60}<p>Description</p><p>Dîner. {plus}</p><p>Date: {date} Heure de début: 19:00 Lieu: La Taverne Téléphone: 54 06 06 06 SORTIRADJERBA Votre guide {autour}</p>'
class Fraicheur(unittest.TestCase):
    def setUp(s): Q.VUES.clear()
    def test_la_plus_ancienne_compte(s):
        Q.observer(T - h(1), h(12)); Q.observer(T - h(8), h(12)); Q.observer(T - h(20), h(24)); s.assertEqual(Q.observe(), dict(observe=T - h(20), fin=T + h(4))); Q.VUES.clear(); s.assertEqual(Q.observe(), {})
    def test_heure_de_calcul_de_la_meteo(s):
        Q.previsions({"properties": {"meta": {"updated_at": "2026-12-30T01:15:15Z"}}}); s.assertEqual(Q.observe()["observe"], datetime(2026, 12, 30, 2, 15, 15, tzinfo=Q.TUNIS)); Q.VUES.clear(); Q.previsions({"properties": {}}); s.assertEqual(Q.observe(), {})
    def test_releve_des_pharmacies(s):
        with mock.patch.object(C, "maintenant", lambda: T): C.page_du_jour('<p class="date">mercredi 30 décembre 2026<</p>Dernier relevé national des pharmacies le 30 décembre 2026 à 02:00', T.date())
        s.assertEqual(Q.observe(), dict(observe=T - h(5), fin=T + h(19)))
    def test_devises(s): S.date_cours([dict(jour=T.date())]); s.assertEqual(Q.observe()["fin"], datetime(2027, 1, 4, tzinfo=Q.TUNIS))
class Soirees(unittest.TestCase):
    U = V.AG + "/shop-page/events/a/b/"
    def test_empreinte(s):
        a = V.cle(s.U, soiree()); s.assertEqual(a, V.cle(s.U, soiree(autour="nouvelle publicité"))); s.assertIsNone(V.cle(s.U, "")); s.assertIsNone(V.cle(s.U, "erreur " * 100))
        for x in (soiree("Tarif : 200 TND"), soiree("La soirée est complète."), soiree(date="30/12/2026"), soiree().replace("19:00", "20:00"), soiree().replace("a.jpg", "b.jpg")): s.assertNotEqual(a, V.cle(s.U, x))
        s.assertTrue(V.alertee(s.U, soiree("Annulée"))); s.assertFalse(V.alertee(s.U, soiree("Menu complet")))
    def test_ligne_sautee(s):
        P = {}; A = [dict(lieu=x, sources=s.U + x) for x in "abc"] + [dict(lieu="d")]; R = {"a": soiree(), "b": soiree("Annulée"), "c": ""}
        with mock.patch.object(V, "lire", lambda u: R[u[-1]]): s.assertEqual(S.relire(A, P), [True, False, False, True]); s.assertEqual(list(P), [s.U + "a"])
if __name__ == "__main__": unittest.main()
