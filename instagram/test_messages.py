import tempfile, unittest
from pathlib import Path
from unittest import mock
from datetime import datetime, timezone
import messages as M
N = datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc)
def c(*L): return {"messages": {"data": [dict(id=str(i), created_time=t, message="x", **{"from": dict(id=q, username="visitedjerba" if q == M.ACCOUNT else "a")}) for i, (t, q) in enumerate(L)][::-1]}}
class T(unittest.TestCase):
    def test_nouveau(s): s.assertEqual(len(M.attente([c(("2026-12-27T10:00:00+0000", "9"))], N)), 1)
    def test_deja_repondu(s): s.assertEqual(M.attente([c(("2026-12-27T10:00:00+0000", "9"), ("2026-12-27T10:05:00+0000", M.ACCOUNT))], N), [])
    def test_anciens(s): s.assertEqual(M.attente([c(("2026-12-02T10:00:00+0000", "9")), c(("2026-12-26T12:30:00+0000", "9")), c(("2026-12-26T12:29:00+0000", "9"))], N), [])
    def test_veille(s):
        L = [[dict(id="7", created_time="2026-12-27T10:00:00+0000", message="x", **{"from": dict(id="9", username="a")})]]
        with tempfile.TemporaryDirectory() as t, mock.patch("envois.passage", return_value=0), mock.patch.object(M, "VUS", Path(t) / "v"), mock.patch.object(M, "lire", return_value=L), mock.patch.object(M.time, "sleep") as q:
            s.assertEqual(M.veiller(1), 0); s.assertEqual(q.call_count, 1); s.assertEqual(M.neufs(L, M.VUS.read_text().split()), [])
    def test_veille_guide_envoye(s):
        """Un message traite par envois.py ne reveille personne, et la veille continue."""
        L = [[dict(id="7", created_time="2026-12-27T10:00:00+0000", message="SEMAINE", **{"from": dict(id="9", username="a")})]]; h = iter([0, 0, 0, 99])
        with tempfile.TemporaryDirectory() as t, mock.patch("envois.passage", return_value=0) as p, mock.patch.object(M, "VUS", Path(t) / "v"), mock.patch.object(M, "lire", side_effect=[L, [], []]), mock.patch.object(M.time, "sleep"), mock.patch.object(M.time, "monotonic", lambda: next(h)), mock.patch.object(M, "montrer") as m:
            s.assertEqual(M.veiller(1), 0); m.assert_not_called(); s.assertEqual([x.kwargs["quoi"][0] for x in p.call_args_list], ["commentaires", "messages"])
    def test_lire_pages(s):
        maintenant = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+0000"); d = c((maintenant, "9"))
        P = [dict(data=[dict(updated_time=maintenant, messages=c((maintenant, M.ACCOUNT))["messages"])], paging=dict(cursors=dict(after="s"), next="u")), dict(data=[dict(updated_time=maintenant, **d)])]
        with mock.patch.object(M, "call", side_effect=P) as q: s.assertEqual(len(M.lire()), 1); s.assertEqual(q.call_args.kwargs["after"], "s")
    def test_refus(s): [s.assertTrue(M.refus(t)) for t in ("", "va sur https://x.y", "Prix : [prix]", "a" * 901)]; s.assertIsNone(M.refus("Lundi, 18° ☀️"))
class Ton(unittest.TestCase):
    def nous(s, *T): return [dict(message=t, **{"from": dict(id=M.ACCOUNT)}) for t in T]
    def test_exemples_du_proprietaire(s):
        for t in ("Franchement, un bon pull et un coupe-vent devraient suffire. Le soir, prends quand même un truc un peu chaud 😊", "Oui ça devrait aller, surtout si vous restez à l'hôtel !", "Haha impossible de choisir 😄", "Haha t'inquiète, le plus important c'est d'en profiter 😂", "Inchallah 🤲", "❤️"): s.assertEqual(M.ton(t), [], t)
    def test_robot(s):
        for t in ("Avec plaisir ! Bon séjour en famille !", "Oui 😊 profite 🌴", "Oui. Non. Peut-être. Voilà.", "a" * 221, "N’hésite pas si besoin", "18 degrés demain selon la météo"): s.assertTrue(M.ton(t), t)
    def test_repetitions(s):
        s.assertTrue(M.ton("Avec plaisir, à bientôt", s.nous("Avec plaisir 😊"))); s.assertTrue(M.ton("Salut, oui", s.nous("Salut toi"))); s.assertTrue(M.ton("Oui demain 😊", s.nous("Top 😊", "Oui 😊"))); s.assertEqual(M.ton("❤️", s.nous("Top 😊", "Oui 😊")), []); s.assertEqual(M.ton("a" * 300, (), True), [])
if __name__ == "__main__": unittest.main()
