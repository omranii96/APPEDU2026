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
    def test_pour_automate(s):
        m = lambda x, t="2026-12-27T11:55:00+0000", q="9", **k: dict(id="1", created_time=t, message=x, **{"from": dict(id=q, username="a")}, **k); G = {"agenda": 1}
        with tempfile.TemporaryDirectory() as t, mock.patch("envois.AUTOMATE", Path(t) / "ACTIF"):
            s.assertFalse(M.pour_automate([m("AGENDA")], G, N)); (Path(t) / "ACTIF").touch()
            s.assertTrue(M.pour_automate([m("AGENDA")], G, N)); s.assertTrue(M.pour_automate([m("ça coûte ?"), m("x", q=M.ACCOUNT), m("Agenda !")], G, N))
            s.assertFalse(M.pour_automate([m("AGENDA", "2026-12-27T11:49:00+0000")], G, N))   # l'automate a manque la demande
            for F in ([m("agenda et le prix ?")], [m("C'est quel hôtel ?"), m("AGENDA")], [m("AGENDA"), m("Merci")], [m("AGENDA", attachments={"data": [1]})], [m("AGENDA", q=M.ACCOUNT)]): s.assertFalse(M.pour_automate(F, G, N))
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
class Je(unittest.TestCase):
    """Proprietaire, 30/12/2026 : « quand tu réponds ne réponds pas avec on mais je ! »"""
    def test_je(s):
        for t in ("On te dit ça demain", "Merci d'avoir pensé à nous", "passe le bonjour de notre part", "We love it, are you coming?", "send it to us, thanks"): s.assertTrue(any("je" in x for x in M.ton(t)), t)
        for t in ("Ahhh j'adore, tu viens quand ?", "Non, je regarde et je te dis", "It's on the beach, are you coming?", "Mon île préférée"): s.assertEqual(M.ton(t), [], t)
class Mentions(unittest.TestCase):
    def m(s, q, t="", quand="2026-12-27T10:00:00+0000", story=None): return dict(id=f"{q}{t}{quand}", created_time=quand, message=t, story=story, **{"from": dict(id=q)})
    def men(s, h="10"): return s.m("9", quand=f"2026-12-27T{h}:00:00+0000", story={"mention": {}})
    def test_textes(s):
        for T in M.MERCI.values():
            for t in T: s.assertEqual(M.ton(t), []); s.assertIsNone(M.refus(t)); s.assertIn("@visitedjerba", t)
    def test_premiere(s): s.assertIn("@visitedjerba", M.merci([s.men()], N))
    def test_anglais(s): s.assertIn(M.merci([s.m("9", "hello I love the island", "2026-12-20T10:00:00+0000"), s.m(M.ACCOUNT, "Thanks", "2026-12-20T11:00:00+0000"), s.men()], N), M.MERCI["en"])
    def test_deja_rappele(s):
        r = lambda j: s.m(M.ACCOUNT, M.MERCI["fr"][0], f"2026-12-{j}T09:00:00+0000"); s.assertEqual(M.merci([r(27), s.men()], N), ""); s.assertIn(M.merci([r(20), s.men()], N), M.ENCORE)
    def test_autre_chose(s): s.assertIsNone(M.merci([s.men("09"), s.m("9", "Bonjour, une question")], N)); s.assertIsNone(M.merci([s.m("9", story={"reply_to": {}})], N))
    def test_un_seul_envoi(s):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(M, "VUS", Path(t) / "v"), mock.patch.object(M, "MENTIONS", Path(t) / "m"), mock.patch.object(M, "call", side_effect=[OSError("panne")]) as q:
            s.assertRaises(OSError, M.mentions, [[s.men()]], True, N); s.assertEqual(M.mentions([[s.men()]], True, N), 0); s.assertEqual(q.call_count, 1)
class Ton(unittest.TestCase):
    def nous(s, *T): return [dict(message=t, **{"from": dict(id=M.ACCOUNT)}) for t in T]
    def test_exemples_du_proprietaire(s):
        for t in ("Franchement, un bon pull et un coupe-vent devraient suffire. Le soir, prends quand même un truc un peu chaud 😊", "Oui ça devrait aller, surtout si vous restez à l'hôtel !", "Haha impossible de choisir 😄", "Haha t'inquiète, le plus important c'est d'en profiter 😂", "Inchallah 🤲", "❤️", "Ahhh j'imagine... alors tu reviens quand ? 🥹❤️", "Ahhh enfin !!! 😍", "Avec plaisirrr 🫶 profite bien !!", "Encore plus... mais tu nous croiras pas tant que t'auras pas vu de tes propres yeux 👀😂", "Haha oui c'est l'assistant de la page qui te répond 😄"): s.assertEqual(M.ton(t), [], t)
    def test_robot(s):
        for t in ("Avec plaisir ! Bon séjour en famille !", "Oui 😊🌴☀️🫶 profite", "Non je suis pas un robot 😂", "Oui. Non. Peut-être. Voilà.", "a" * 221, "N’hésite pas si besoin", "18 degrés demain selon la météo"): s.assertTrue(M.ton(t), t)
    def test_repetitions(s):
        s.assertTrue(M.ton("Avec plaisir, à bientôt", s.nous("Avec plaisir 😊"))); s.assertTrue(M.ton("Salut, oui", s.nous("Salut toi"))); s.assertTrue(M.ton("Oui demain 😊", s.nous("Top 😊", "Bah 😊", "Ah 😂", "Mdr 😅"))); s.assertEqual(M.ton("❤️", s.nous("Top 😊", "Oui 😊")), []); s.assertEqual(M.ton("a" * 300, (), True), [])
if __name__ == "__main__": unittest.main()
