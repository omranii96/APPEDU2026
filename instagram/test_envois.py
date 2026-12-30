import contextlib, io, json, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock
import envois as E, messages as M
N = datetime.now(timezone.utc).replace(microsecond=0); T = lambda h=1: (N - timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%S+0000")
LIEN = "https://drive.google.com/file/d/AbC-1/view"; SUITE = "\n\nTon PDF : " + LIEN; DEP = E.PDFS + "Visit-Djerba-{}.pdf"
JEU = [dict(mot=m, titre=m, reponse=f"Voici {m} : un texte de guide assez long pour être reconnu dans la conversation, jour 1, jour 2.", pages=[], pdf=f"Visit-Djerba-{m}.pdf", lien=LIEN if m == "SEMAINE" else "", date="2026-12-29") for m in ("SEMAINE", "FAMILLE", "DESERT", "VENT")]
NOUS = {"id": E.ACCOUNT, "username": "visitedjerba"}
def com(i, t, u="9", h=1, rep=()): return dict(id=i, text=t, timestamp=T(h), **{"from": dict(id=u, username="u" + u)}, **({"replies": {"data": [dict(id="r", **{"from": q}) for q in rep]}} if rep else {}))
def msg(i, t, u="9", **k): return dict(id=i, created_time=T(1 - int(i) / 100), message=t, **{"from": NOUS if u == "nous" else dict(id=u, username="u" + u)}, **k)
class Fin(unittest.TestCase):
    def test_programme_perime(s):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "g.json"; g = lambda m, **k: dict(mot=m, reponse=f"Voici {m}, le programme complet.", pdf=f"{m}.pdf", **k); f.write_text(json.dumps([g("AGENDA", fin="2020-01-01"), g("SORTIES", fin="2999-01-01"), g("FAQ")]))
            G = E.guides(f); s.assertEqual((G["agenda"]["pdf"], G["agenda"]["mot"], G["agenda"]["reponse"]), ("FAQ.pdf", "AGENDA", E.PERIME)); s.assertEqual(G["sorties"]["pdf"], "SORTIES.pdf")
    def test_phrases_courantes(s):
        G = E.guides()
        for x in ("Bonne journée", "ça marche merci", "merci beaucoup", "votre réponse svp", "bonne journée à vous", "la mer est belle", "super merci"): s.assertIsNone(E.seul(x, G), x)
        for x, m in (("FAQ", "FAQ"), ("enfant svp", "ENFANTS"), ("Ramadan", "RAMADAN"), ("le guide dormir svp", "DORMIR")): s.assertEqual(E.seul(x, G)["mot"], m)
    def test_enfants_recoit_famille(s): G = E.guides(); s.assertEqual((G["enfants"]["pdf"], G["enfants"]["reponse"]), (G["famille"]["pdf"], G["famille"]["reponse"])); s.assertNotEqual(G["parents"]["pdf"], G["famille"]["pdf"])
    def test_autre_mot_libre(s):
        with tempfile.TemporaryDirectory() as d: f = Path(d) / "g.json"; f.write_text(json.dumps([dict(mot="A", reponse="ok", pdf="A.pdf", aussi=["B"]), dict(mot="B", reponse="ok", pdf="B.pdf")])); s.assertRaises(ValueError, E.guides, f)
class Base(unittest.TestCase):
    neuf = False   # vrai : la personne ecrit pour la premiere fois
    def setUp(s):
        d = tempfile.TemporaryDirectory(); s.addCleanup(d.cleanup); d = Path(d.name); (d / "g.json").write_text(json.dumps(JEU)); s.absents = {}; s.posts = []; s.err = {}; s.P = [dict(id="p", caption="Une semaine ici ?\nCommente SEMAINE et on t'envoie le programme.", timestamp=T(5), comments_count=3)]; s.C = []; s.conv = []; E._VU.clear()
        for o, n, v in ((E, "GUIDES", d / "g.json"), (E, "GUIDES_EN", d / "en.json"), (E, "TENTES", d / "t"), (E, "VERROU", d / "v"), (E, "PAUSE", 0), (E, "AUTOMATE", d / "ACTIF"), (E, "call", s.faux), (E, "piece", E.adresse), (E, "lisible", lambda u: s.absents.get(u, True)), (M, "lire", lambda: [C if s.neuf else [msg("0", E.TEXTES["inviter"][0].format(mot="SEMAINE"), "nous"), *C] for C in s.conv])):
            p = mock.patch.object(o, n, v); p.start(); s.addCleanup(p.stop)
        s.G = E.guides(); s.sortie = io.StringIO(); c = contextlib.redirect_stdout(s.sortie); c.__enter__(); s.addCleanup(c.__exit__, None, None, None)
    def faux(s, chemin, post=False, **k):
        if not post:
            s.assertNotIn("is_user_follow", str(k))
            if chemin.endswith("/media"): return dict(data=s.P)
            D = s.C if isinstance(s.C, list) else s.C[k.get("after", "")]; r = dict(data=D)
            if not isinstance(s.C, list) and "after" not in k: r["paging"] = dict(cursors=dict(after="2"), next="u")
            return r
        s.posts.append((chemin, k))
        for q, x in s.err.items():
            if q in json.dumps(k): raise x
        return dict(id="1")
    def prives(s): return [json.loads(k["message"]) for c, k in s.posts if c.endswith("/messages")]
    def publics(s): return [k["message"] for c, k in s.posts if c.endswith("/replies")]
class Mots(Base):
    def test_annonce(s):
        for t, r in (("Commente SEMAINE", "SEMAINE"), ("commente « semaine » et on t'envoie", "SEMAINE"), ("Commente le mot DÉSERT", "DESERT"), ("Commentez FAMILLE", "FAMILLE"), ("Une semaine à Djerba", None), ("Commente ton plat préféré de la semaine", None), (None, None)): s.assertEqual((E.annonce(t, s.G) or {}).get("mot"), r, t)
    def test_fautes(s):
        [s.assertTrue(E.proche(a, "semaine"), a) for a in ("semaine", "semaines", "semane", "semaien", "semainr", "smaine")]; [s.assertFalse(E.proche(a, "semaine"), a) for a in ("semen", "samedi", "semainier")]; s.assertFalse(E.proche("vend", "vent"))
    def test_message_seul(s):
        for t, r in (("SEMAINE", "SEMAINE"), ("semaine svp 🙏", "SEMAINE"), ("Bonjour, le guide famille s'il vous plaît", "FAMILLE"), ("désert !", "DESERT"), ("semaines", "SEMAINE"), ("on a passé une semaine", None), ("une semaine", None), ("belle famille", None), ("semaine prochaine", None), ("semaine ou famille ?", None), ("merci", None), ("", None)): s.assertEqual((E.seul(t, s.G) or {}).get("mot"), r, t)
    def test_oui(s):
        [s.assertTrue(E.dit_oui(t), t) for t in ("OUI", "oui stp", "Oui merci !", "ok", "oui avec plaisir")]; [s.assertFalse(E.dit_oui(t), t) for t in ("oui mais c'est combien ?", "non", "merci", "oui j'arrive demain", "")]
    def test_guides_invalides(s):
        for k, v in (("reponse", "va sur https://x.y"), ("reponse", "é" * 351), ("reponse", ""), ("pdf", ""), ("pdf", "../x.pdf"), ("lien", "https://exemple.com/a.pdf"), ("lien", "https://drive.google.com.x.y/file/d/a"), ("lien", "https://drive.google.com/drive/my-drive"), ("lien", LIEN + "a" * 990), ("mot", "DEUX MOTS")):
            E.GUIDES.write_text(json.dumps([{**JEU[0], k: v}])); self = s; self.assertRaises(ValueError, E.guides)
        E.GUIDES.write_text(json.dumps([JEU[0], JEU[0]])); s.assertRaises(ValueError, E.guides)
class Commentaires(Base):
    def go(s, apply=True, **k): return E.commentaires(s.G, apply, N, **k)
    def test_envoi(s):
        s.C = [com("1", "Semaine !")]; s.assertEqual(s.go().envoyes, 1); c, k = s.posts[0]; s.assertEqual(json.loads(k["recipient"]), {"comment_id": "1"}); s.assertIn(s.prives()[0]["text"], [x.format(mot="SEMAINE") for x in E.TEXTES["inviter"]]); s.assertIn(s.publics()[0], E.ECRIT); s.assertNotIn("u9", s.sortie.getvalue())
    def rate(s): s.assertEqual(len(s.publics()), 1); s.assertIn(s.publics()[0], [x.format(mot="SEMAINE") for x in E.TEXTES["rate"]])
    def test_robot(s): s.C = [com("1", "SEMAINE, c'est un robot ?")]; s.go(); s.assertEqual(s.posts, [])
    def test_simulation(s): s.C = [com("1", "SEMAINE")]; s.go(False); s.assertEqual(s.posts, []); s.assertFalse(E.TENTES.exists())
    def test_ignores(s):
        s.C = [com("1", "Magnifique !"), com("2", "SEMAINE", "2", rep=[NOUS]), com("3", "SEMAINE", "2"), com("4", "SEMAINE", E.ACCOUNT), com("5", "SEMAINE", "5", h=24 * 8)]; s.go(); s.assertEqual(s.posts, [])
    def test_reponse_d_un_autre(s): s.C = [com("1", "SEMAINE", rep=[dict(id="4", username="x")])]; s.assertEqual(s.go().envoyes, 1)
    def test_juste_le_mot(s):
        """Propriétaire, 30/12/2026 : « on envoie que si le commentaire est Semaine ou SEMAINE ou semaine !! juste le mot !!! »"""
        for x in ["SEMAINE", "Semaine", "semaine", "SEMAINE !", "« semaine »", "Semaine 😍", " semaine\n"]: s.assertEqual((E.demande_commentaire(x, s.G) or {}).get("mot"), "SEMAINE", x)
        for x in ["On vient une semaine en mars, trop hâte", "Une semaine", "semaine svp", "je veux le guide SEMAINE", "SEMAINE SEMAINE", "@ami semaine", "SEMAINNE", "semaines", "semaine نعم", "😍", "🇹🇳", "Trop beau !", "moi", "1", "...", "", "C'est cher le taxi ?", "SEMAINE in english please"]: s.assertIsNone(E.demande_commentaire(x, s.G), x)
        s.C = [com("1", "Je veux bien le programme d'une semaine pour mes parents en mars")]; s.go(); s.assertEqual(s.posts, [])
    def test_autre_guide(s): s.C = [com("1", "FAMILLE")]; s.go(); s.assertIn("FAMILLE", s.prives()[0]["text"])
    def test_une_fois_par_personne(s): s.C = [com("1", "SEMAINE", h=1.05), com("2", "semaine")]; s.assertEqual(s.go().envoyes, 1); s.go(); s.assertEqual(len(s.prives()), 1)
    def test_deux_commentaires_espaces(s): s.C = [com("1", "SEMAINE", h=3, rep=[NOUS]), com("2", "semaine")]; s.assertEqual(s.go().envoyes, 1); s.assertEqual([c for c, _ in s.posts if c.endswith("replies")], ["2/replies"])
    def test_emoji(s): s.P[0]["caption"] = "Commente SEMAINE ou un emoji"; s.C = [com("1", "😍", "1"), com("2", "On arrive en mai", "2")]; s.go(); s.assertEqual(s.posts, [])
    def test_emoji_ancienne_publication(s): s.C = [com("1", "😍")]; s.go(); s.assertEqual(s.posts, [])
    def test_autre_publication(s): s.P[0]["caption"] = "Une semaine à Djerba"; s.C = [com("1", "SEMAINE")]; s.go(); s.assertEqual(s.posts, [])
    def test_publication_ancienne(s): s.P[0]["timestamp"] = T(24 * 31); s.C = [com("1", "SEMAINE")]; s.go(); s.assertEqual(s.posts, [])
    def test_refus(s): s.C = [com("1", "SEMAINE")]; s.err = {"comment_id": RuntimeError('Meta 400 : {"error":{"code":551}}')}; s.go(); s.rate(); s.go(); s.assertEqual(len(s.prives()), 2)   # avec puis sans bouton
    def test_incertain(s):
        for x in (TimeoutError(), RuntimeError('Meta 500 : {"error":{"code":2}}')): s.setUp(); s.C = [com("1", "SEMAINE")]; s.err = {"comment_id": x}; s.go(); s.rate(); s.go(); s.assertEqual(len(s.prives()), 1)
    def test_limite(s): s.C = [com("1", "SEMAINE"), com("2", "SEMAINE", "2")]; s.err = {"comment_id": RuntimeError('Meta 400 : {"error":{"code":613}}')}; s.assertEqual(E.passage(True, N), 1); s.assertEqual(len(s.posts), 1); s.assertFalse(E.TENTES.exists())
    def test_plafond(s):
        s.C = [com(str(i), "SEMAINE", str(i)) for i in range(1, 6)]; v = {}
        with mock.patch.object(E, "PLAFOND", 3): s.assertEqual(tuple(s.go(vus=v)), (3, 2)); s.assertEqual(v, {}); s.assertEqual(s.go(vus=v).envoyes, 2); s.assertEqual(v, {"p": 3})
        s.assertEqual(len(s.prives()), 5)
    def test_pagination(s): s.C = {"": [com("1", "SEMAINE", "1")], "2": [com("2", "SEMAINE", "2")]}; s.assertEqual(s.go().envoyes, 2)
    def test_rien_de_nouveau(s): s.C = [com("1", "SEMAINE")]; s.assertEqual(s.go(vus={"p": 3}).envoyes, 0)
    def test_lien_prive_ou_invérifiable(s):
        for v in (False, None): s.absents = {E.telechargement(LIEN): v}; s.assertEqual(E.lien_pdf(s.G["semaine"]), DEP.format("SEMAINE"))
        s.assertEqual(E.lien_pdf({**s.G["semaine"], "lien_verifie": True}), LIEN); s.absents = {E.telechargement(LIEN): False}; s.assertEqual(E.lien_pdf({**s.G["semaine"], "lien_verifie": True}), DEP.format("SEMAINE"))
    def test_rien_en_ligne(s): s.absents = {DEP.format("FAMILLE"): False}; s.C = [com("1", "FAMILLE")]; v = {}; s.assertEqual(tuple(s.go(vus=v)), (0, 1)); s.assertEqual((s.posts, v), ([], {})); s.absents = {}; s.assertEqual(s.go(vus=v).envoyes, 1)
    def test_verrou(s):
        v = E.verrou(); s.C = [com("1", "SEMAINE")]; s.assertEqual(E.passage(True, N), 0); s.assertEqual(s.posts, []); v.close()
class Messages(Base):
    def test_mot(s): s.conv = [[msg("1", "semaine stp", story={"id": "x"})]]; s.assertEqual(E.messages(s.G, True), 1); P = s.prives(); s.assertEqual(P[0], {"text": E.phrase(s.G["semaine"], "1")}); s.assertEqual([p["attachment"] for p in P[1:]], [dict(type="file", payload=dict(url=DEP.format("SEMAINE")))]); s.assertEqual(json.loads(s.posts[0][1]["recipient"]), {"id": "9"})
    def test_oui(s): s.conv = [[msg("1", E.avec(JEU[1]["reponse"], DEP.format("FAMILLE")), "nous"), msg("2", "Oui stp")]]; E.messages(s.G, True); s.assertEqual([p["attachment"]["payload"]["url"] for p in s.prives()], [DEP.format("FAMILLE")])
    def test_oui_sans_guide(s): s.neuf = True; s.conv = [[msg("1", "Tu arrives demain ?", "nous"), msg("2", "oui")], [msg("1", "oui")]]; s.assertEqual(E.messages(s.G, True), 0); s.assertEqual(s.posts, [])
    def test_question_dans_la_rafale(s): s.conv = [[msg("1", "Le bac d'Ajim marche ce soir ?"), msg("2", "SEMAINE")]]; E.messages(s.G, True); s.assertEqual(s.posts, [])
    def test_rafale_polie(s): s.conv = [[msg("1", "Bonjour"), msg("2", "SEMAINE"), msg("3", "merci")]]; s.assertEqual(E.messages(s.G, True), 1)
    def test_photo_ou_vocal(s): s.conv = [[msg("1", "SEMAINE"), msg("2", "", attachments={"data": [1]})]]; E.messages(s.G, True); s.assertEqual(s.posts, [])
    def test_mot_apres_reponse_privee(s): s.conv = [[msg("1", JEU[0]["reponse"] + SUITE, "nous"), msg("2", "SEMAINE")]]; E.messages(s.G, True); s.assertEqual([("attachment" in p) for p in s.prives()], [True])
    def test_redemande_deja_tout_recu(s): s.conv = [[msg("1", JEU[0]["reponse"], "nous"), msg("2", "", "nous", attachments={"data": [1]}), msg("3", "SEMAINE")]]; E.messages(s.G, True); s.assertEqual([("attachment" in p) for p in s.prives()], [True])
    def test_echec_pas_relance(s): s.conv = [[msg("1", "SEMAINE")]]; s.err = {"attachment": TimeoutError()}; E.messages(s.G, True); E.messages(s.G, True); s.assertEqual(len(s.posts), 2); s.assertIn("INCOMPLET", s.sortie.getvalue())
    def test_piece_jointe_refusee(s):
        for n, mot, l in (("1", "SEMAINE", LIEN), ("2", "FAMILLE", DEP.format("FAMILLE"))):
            s.posts.clear(); s.conv = [[msg(n, mot)]]; s.err = {"attachment": RuntimeError('Meta 400 : {"error":{"code":100}}')}
            s.assertEqual(E.messages(s.G, True), 1); s.assertEqual(len(s.posts), 3); s.assertEqual(s.prives()[-1], {"text": "Ton PDF : " + l})
    def test_lien_redemande_deja_donne_a_la_place(s): s.conv = [[msg("1", JEU[0]["reponse"], "nous"), msg("2", "Ton PDF : " + LIEN, "nous"), msg("3", "SEMAINE")]]; E.messages(s.G, True); s.assertEqual([("attachment" in p) for p in s.prives()], [True])
    def test_pdf_absent_du_depot(s): s.absents = {DEP.format("SEMAINE"): False}; s.conv = [[msg("1", "SEMAINE")]]; E.messages(s.G, True); s.assertEqual(s.prives()[1:], [{"text": "Ton PDF : " + LIEN}])
    def test_rien_en_ligne(s): s.absents = {DEP.format("FAMILLE"): False}; s.conv = [[msg("1", "FAMILLE")]]; s.assertEqual(E.messages(s.G, True), 0); s.assertEqual(s.posts, [])
    def test_simulation(s): s.conv = [[msg("1", "SEMAINE")]]; E.messages(s.G, False); s.assertEqual(s.posts, [])
    def test_a_la_main(s):
        s.conv = [[msg("1", "On vient avec trois enfants, tu conseilles quoi ?")]]; s.assertEqual(E.main(["guide", "1", "famille"]), 0); s.assertEqual(s.posts, []); s.assertEqual(E.main(["guide", "1", "FAMILLE", "--apply"]), 0); s.assertEqual(len(s.posts), 2)
        s.assertEqual(E.main(["guide", "1", "FAMILLE", "--apply"]), 1); s.assertEqual(E.main(["guide", "8", "FAMILLE", "--apply"]), 1); s.assertEqual(E.main(["guide", "1", "ZZZ", "--apply"]), 1); s.assertEqual(len(s.posts), 2)
class Automate(Base):
    def test_jamais_deux_envois(s):
        s.conv = [[msg("1", "SEMAINE")]]; s.C = [com("1", "SEMAINE")]; E.AUTOMATE.write_text("oui"); s.assertEqual(E.passage(True, N), 0); s.assertEqual(s.posts, []); E.AUTOMATE.unlink(); E.passage(True, N); s.assertTrue(s.posts)
class Abonnes(Base):
    """Proprietaire, 28/12/2026 : « faire confiance toujours », « sans verification ». L'invitation d'abord, le guide au clic."""
    neuf = True
    def rien_de_secret(s): x = json.dumps(s.prives(), ensure_ascii=False); s.assertNotIn(".pdf", x); s.assertNotIn("drive.google", x); s.assertNotIn("jour 1", x); s.assertNotIn("attachment", x)
    def bouton(s, m): return [q["title"] for q in m.get("quick_replies", [])]
    def test_premiere_demande(s):
        s.conv = [[msg("1", "SEMAINE")]]; s.C = [com("7", "SEMAINE", "7")]; E.passage(True, N); s.assertEqual(len(s.prives()), 2); s.rien_de_secret(); [s.assertEqual(s.bouton(m), ["C'est fait ✅"]) for m in s.prives()]; [s.assertIn(m["text"], [x.format(mot="SEMAINE") for x in E.TEXTES["inviter"]]) for m in s.prives()]; s.assertIn(s.publics()[0], E.ECRIT)
    def test_bouton_apres_abonnement(s):
        i = msg("2", E.PAS_ABONNE.format(mot="SEMAINE"), "nous")
        for t in ("C'est fait ✅", "Envoyer SEMAINE", "c'est fait", "C'est bon je suis abonnée", "ok", "SEMAINE"):
            s.posts.clear(); E.TENTES.unlink(missing_ok=True); s.conv = [[msg("1", "SEMAINE"), i, msg("3", t)]]; s.assertEqual(E.messages(s.G, True), 1, t); s.assertEqual(s.prives()[0]["text"], E.phrase(s.G["semaine"], "3"), t); s.assertIn("attachment", s.prives()[1])
    def test_limite_reprise(s):
        """Limite d'Instagram au premier envoi : rien n'est parti, la demande est reprise au passage suivant."""
        for neuf in (True, False):
            s.posts.clear(); E.TENTES.unlink(missing_ok=True); s.neuf = neuf; s.conv = [[msg("1", "SEMAINE")]]; s.err = {"message": RuntimeError('Meta 403 : {"error":{"code":4}}')}; s.assertRaises(E.Arret, E.messages, s.G, True)
            s.err = {}; s.posts.clear(); s.assertEqual(E.messages(s.G, True), 1); s.assertTrue(s.posts)
    def test_limite_apres_le_texte(s): s.neuf = False; s.conv = [[msg("1", "SEMAINE")]]; s.err = {"attachment": RuntimeError('Meta 403 : {"error":{"code":4}}')}; s.assertRaises(E.Arret, E.messages, s.G, True); s.assertIn("1", E.tentes())
    def test_a_la_main(s): s.conv = [[msg("1", "tu as un truc pour des enfants ?")]]; E.main(["guide", "1", "FAMILLE", "--apply"]); s.assertEqual(len(s.prives()), 2)   # une personne a choisi : le guide part
    def test_commentaire_bouton_refuse(s):
        s.C = [com("1", "SEMAINE")]; s.err = {"quick_replies": RuntimeError('Meta 400 : {"error":{"code":100}}')}; E.commentaires(s.G, True, N); s.assertIn(s.prives()[-1], [{"text": x.format(mot="SEMAINE")} for x in E.TEXTES["inviter"]]); s.assertEqual(len(s.prives()), 2); s.assertIn(s.publics()[0], E.ECRIT)
    def test_simulation(s): s.conv = [[msg("1", "SEMAINE")]]; E.messages(s.G, False); s.assertEqual(s.posts, []); s.assertIn("invitation", s.sortie.getvalue())
    def test_vrais_guides(s):
        with mock.patch.object(E, "GUIDES", Path(E.__file__).parent / "guides/guides.json"): G = E.guides()
        for k, g in G.items():
            s.assertLessEqual(len(E.BOUTON), 20); s.assertEqual(E.analyse([dict(message=E.TEXTES["inviter"][0].format(mot=g["mot"]), **{"from": {"id": E.ACCOUNT}}), dict(message=E.BOUTON, **{"from": {"id": "9"}})], G)[0]["cle"], k)
            s.assertEqual(E.invitation(dict(message=f"Suis @visitedjerba, puis touche le bouton ou écris-nous {g['mot']}"), G)["cle"], k)   # invitations d'avant le 30/12/2026
            for t in (E.A_CONFIRMER, E.PAS_ABONNE, E.TOUJOURS_PAS, *E.TEXTES["inviter"], *E.TEXTES["confirmer"], *E.TEXTES["toujours_pas"]): s.assertEqual(E.invitation(dict(message=t.format(mot=g["mot"])), G)["cle"], k)
class Anglais(Base):
    """Guides en anglais (proprietaire, 28/12/2026) : le mot anglais envoie le guide anglais, textes anglais."""
    neuf = True
    EN = [dict(mot=m, fr=f, reponse=f"Here is the {m} guide, long enough to be recognised in the conversation.", phrase=f"Here you go, {m} is ready", pdf=f"Visit-Djerba-{m}.pdf") for m, f in (("WEEK", "SEMAINE"), ("FAMILY", "FAMILLE"))]
    def setUp(s): super().setUp(); s.ecrire(s.EN); s.G = E.guides()
    def ecrire(s, L): E.GUIDES_EN.write_text(json.dumps(L))
    def test_fichier(s):
        s.assertEqual((s.G["week"]["langue"], s.G["week"]["pdf"], s.G["week"]["phrase"]), ("en", "en/Visit-Djerba-WEEK.pdf", "Here you go, WEEK is ready")); s.ecrire([{**s.EN[0], "pdf": "en/Visit-Djerba-WEEK.pdf"}]); s.assertEqual(E.guides()["week"]["pdf"], "en/Visit-Djerba-WEEK.pdf")
        E.GUIDES_EN.unlink(); s.assertNotIn("week", E.guides())
        for k, v in (("mot", "SEMAINE"), ("mot", "DEUX MOTS"), ("fr", "INCONNU"), ("fr", ""), ("phrase", ""), ("pdf", "../x.pdf"), ("fin", "2030-01-01")): s.ecrire([{**s.EN[0], k: v}]); s.assertRaises(ValueError, E.guides)   # fin : il faut le guide anglais de FAQ
        s.ecrire([s.EN[0], {**s.EN[1], "fr": "SEMAINE"}]); s.assertRaises(ValueError, E.guides)
    def test_commentaire(s):
        s.C = [com("1", "WEEK"), com("2", "SEMAINE", "2")]; E.commentaires(s.G, True, N); a, b = s.prives(); s.assertIn(a["text"], [x.format(mot="WEEK") for x in E.TEXTES["en"]["inviter"]]); s.assertEqual(a["quick_replies"], [dict(content_type="text", title="Done ✅", payload="WEEK")]); s.assertIn(s.publics()[0], E.TEXTES["en"]["ecrit"]); s.assertEqual(b["quick_replies"][0]["title"], E.BOUTON)
    def test_clic(s):
        s.conv = [[msg("1", E.TEXTES["en"]["inviter"][0].format(mot="WEEK"), "nous"), msg("2", "Done ✅")]]; s.assertEqual(E.messages(s.G, True), 1); s.assertTrue(s.prives()[0]["text"].startswith("Here you go, WEEK")); s.assertEqual(s.prives()[1]["attachment"]["payload"]["url"], E.PDFS + "en/Visit-Djerba-WEEK.pdf")
class Pdf(unittest.TestCase):
    def test_piece(s):
        s.assertRegex(E.piece({"pdf": "Visit-Djerba-SEMAINE.pdf"}), r"^https://cdn\.jsdelivr\.net/gh/omranii96/APPEDU2026@[0-9a-f]{40}/instagram/guides/pdf/Visit-Djerba-SEMAINE\.pdf$"); s.assertEqual(E.piece({"pdf": "absent.pdf"}), E.PDFS + "absent.pdf")
    def test_adresse_de_controle(s):
        for a, b in ((LIEN, "https://drive.google.com/uc?export=download&id=AbC-1"), ("https://drive.google.com/open?id=Z9", "https://drive.google.com/uc?export=download&id=Z9"), ("https://docs.google.com/document/d/Q_1/edit", "https://docs.google.com/document/d/Q_1/export?format=pdf"), ("https://x.y/a.pdf", None)): s.assertEqual(E.telechargement(a), b)
    def test_controle(s):
        def lu(**k):
            E._VU.clear()
            with mock.patch.object(E.urllib.request, "urlopen", **k): return E.lisible("https://a")
        for d, r in ((b"%PDF-1.7" + b"x" * 5000, True), (b"", False), (b"%PDF-1.7", False), (b"<html>Connexion" + b"x" * 5000, False)): s.assertIs(lu(return_value=io.BytesIO(d)), r)
        with mock.patch.object(E, "TAILLE", 2000): s.assertIs(lu(return_value=io.BytesIO(b"%PDF-" + b"x" * 5000)), False)
        s.assertIs(lu(side_effect=OSError), None); s.assertIs(lu(side_effect=E.urllib.error.HTTPError("https://a", 404, "", {}, None)), False)
if __name__ == "__main__": unittest.main()
