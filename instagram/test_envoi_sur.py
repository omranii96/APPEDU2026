"""Envois surs (30/12/2026) : un faux Instagram qui coupe, ralentit ou garde un envoi en suspens. Rien ne part pour de vrai."""
import contextlib, io, json, os, subprocess, tempfile, threading, time, unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock
import publier as P
T0 = datetime(2027, 1, 4, 15, tzinfo=P.TUNIS); iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%S%z")
class Meta:
    """coupe : la reponse se perd apres acceptation. refuse : la demande se perd avant. muet : Meta ne sait pas dire ou il en est."""
    def __init__(s, monde): s.m, s.C, s.ligne, s.appels, s.coupe, s.refuse, s.muet, s.lent = monde, {}, [], [], 0, 0, False, 0
    def __call__(s, chemin, post=False, **k):
        s.appels.append(chemin); f = chemin.rsplit("/", 1)[-1]
        if f == "media" and post: i = f"c{len(s.C)}"; s.C[i] = dict(etat="FINISHED", story=k.get("media_type") == "STORIES", caption=k.get("caption", "")); return {"id": i}
        if f == "media_publish":
            c = s.C[k["creation_id"]]; time.sleep(s.lent)
            if s.refuse: s.refuse -= 1; raise RuntimeError("coupure avant acceptation")
            assert c["etat"] == "FINISHED", "conteneur deja utilise"
            c["etat"] = "PUBLISHED"; s.ligne.append(dict(id=f"m{len(s.ligne)}", timestamp=iso(s.m.t), story=c["story"], caption=c["caption"]))
            if s.coupe: s.coupe -= 1; raise RuntimeError("delai depasse apres acceptation")
            return {"id": s.ligne[-1]["id"]}
        if f in ("media", "stories"): return {"data": [m for m in s.ligne if m["story"] == (f == "stories")]}
        if f in s.C:
            if s.muet: raise RuntimeError("Meta 500")
            return {"status_code": s.C[f]["etat"]}
        return {"permalink": "lien"}
class Base(unittest.TestCase):
    def setUp(s):
        t = tempfile.TemporaryDirectory(); s.addCleanup(t.cleanup); s.d = Path(t.name); s.t = T0; s.f = s.d / "x.jpg"; s.f.write_bytes(b"x"); s.meta = Meta(s); s.o = io.StringIO()
        for k, v in dict(JOURNAL=s.d / "journal.json", ENCOURS=s.d / "en-cours.json", PAUSE=s.d / "PAUSE", ACCORDS=s.d / "accords.txt", VERROU=s.d / "v", DIFF=s.d / "diff", pousser=lambda m: "sha", url_exists=lambda u: True, wait_ready=lambda *a, **k: None, horloge=lambda: s.t, call=s.meta).items():
            m = mock.patch.object(P, k, v); m.start(); s.addCleanup(m.stop)
    def p(s, i, l="", f="Story", **k): return dict(id=i, format=f, legende=l, fichiers=[s.f], alt="", **k)
    def va(s, *L, vus=(), apply=True, apres=0):
        s.t += timedelta(minutes=apres)
        with contextlib.redirect_stdout(s.o): return P.lancer(list(L), s.t, apply, vus)
class Envois(Base):
    def test_deux_fois_de_suite(s): s.va(s.p("a")); s.va(s.p("a"), apres=60); s.assertEqual(len(s.meta.ligne), 1)
    def test_au_meme_instant(s):
        s.meta.lent = .3; H = [threading.Thread(target=P.lancer, args=([s.p("a")], s.t, True)) for _ in range(3)]
        with contextlib.redirect_stdout(s.o): [h.start() for h in H]; [h.join() for h in H]
        s.assertEqual(len(s.meta.ligne), 1); s.assertIn("un autre envoi est en cours", s.o.getvalue())
    def test_coupure_apres_acceptation(s):
        """Le cas grave : la story est en ligne, nous ne le savons pas. La relance la retrouve et n'envoie rien."""
        for i, (l, f) in enumerate((("", "Story"), ("une légende", "Photo"))):
            s.meta.coupe = 1; s.assertEqual(s.va(s.p(f"a{i}", l, f)), 1); s.assertNotIn(f"a{i}", P.journal())
            s.va(s.p(f"a{i}", l, f), apres=3); s.assertEqual(len(s.meta.ligne), i + 1); s.assertEqual(P.journal()[f"a{i}"]["media"], f"m{i}"); s.assertEqual(P.reservations(), {})
    def test_coupure_retrouvee_meme_plus_tard(s):   # la fenetre de la story est passee : le passage suivant la note quand meme
        s.meta.coupe = 1; s.va(s.p("a")); s.va(apres=300); s.assertIn("a", P.journal())
    def test_coupure_avant_acceptation(s):   # jamais partie : le meme conteneur repart, une seule fois
        s.meta.refuse = 1; s.va(s.p("a")); s.va(s.p("a"), apres=3); s.assertEqual((len(s.meta.ligne), len(s.meta.C)), (1, 1)); s.assertIn("a", P.journal())
    def test_doute(s):   # Meta ne repond pas : on n'envoie rien, meme trois fois
        s.meta.coupe = 1; s.va(s.p("a")); s.meta.muet = True
        for _ in range(3): s.assertEqual(s.va(s.p("a"), apres=5), 1)
        s.assertEqual(len(s.meta.ligne), 1); s.assertIn("INCERTAIN", s.o.getvalue())
    def test_trop_vite(s): s.meta.coupe = 1; s.va(s.p("a")); s.va(s.p("a"), apres=1); s.assertEqual(len(s.meta.ligne), 1); s.assertNotIn("a", P.journal())
    def test_deux_medias_possibles(s):   # une story faite a la main au meme moment : on ne devine pas
        s.meta.coupe = 1; s.va(s.p("a")); s.meta.ligne.append(dict(id="main", timestamp=iso(s.t), story=True, caption="")); s.assertEqual(s.va(s.p("a"), apres=3), 1); s.assertNotIn("a", P.journal()); s.assertEqual(len(s.meta.ligne), 2)
class Rythme(Base):
    def test_ecart(s):
        s.va(s.p("a")); s.assertEqual(s.va(s.p("b"), apres=10), 1); s.assertIn("relance à partir de 15:26", s.o.getvalue()); s.assertEqual(len(s.meta.ligne), 1); s.va(s.p("b"), apres=16); s.assertEqual(len(s.meta.ligne), 2)
    def test_deux_dans_la_meme_commande(s): s.va(s.p("a"), s.p("b")); s.assertEqual(len(s.meta.ligne), 1)
    def test_story_faite_a_la_main(s): s.meta.ligne.append(dict(id="main", timestamp=iso(s.t), story=True, caption="")); s.va(s.p("a"), apres=5); s.assertEqual(len(s.meta.ligne), 1)
    def test_suites_permises(s):
        V = "story-2027-01-04-utile-vols-"; s.va(s.p(V + "tunis-arrivees"), s.p(V + "tunis-departs")); s.assertEqual(len(s.meta.ligne), 2); s.va(s.p(V + "djerba")); s.assertEqual(len(s.meta.ligne), 2)
        s.va(s.p("story-2027-01-04-utile-alerte-rouge")); s.assertEqual(len(s.meta.ligne), 3)
    def test_fil(s):
        s.va(s.p("a", "un", "Photo")); s.va(s.p("b", "deux", "Reel"), apres=60); s.assertEqual(len(s.meta.ligne), 1); s.va(s.p("b", "deux", "Reel"), apres=180); s.assertEqual(len(s.meta.ligne), 2); s.va(s.p("c", "trois", "Photo"), apres=200); s.assertEqual(len(s.meta.ligne), 2)
    def test_fil_a_la_main(s): s.meta.ligne.append(dict(id="main", timestamp=iso(s.t), story=False, caption="moi")); s.va(s.p("a", "un", "Photo"), apres=60); s.assertEqual(len(s.meta.ligne), 1)
class Garde(Base):
    def test_pause(s):   # aucun appel, pas meme une lecture ; et la reprise ne perd rien
        P.PAUSE.write_text("deuil"); s.assertEqual(s.va(s.p("a")), 1); s.assertEqual(s.meta.appels, []); s.assertIn("deuil", s.o.getvalue()); P.PAUSE.unlink(); s.va(s.p("a")); s.assertEqual(len(s.meta.ligne), 1)
    def test_pause_pendant_l_envoi(s):
        with mock.patch.object(P, "wait_ready", lambda *a, **k: P.PAUSE.write_text("stop")): s.va(s.p("a"))
        s.assertEqual(s.meta.ligne, []); P.PAUSE.unlink(); s.va(s.p("a"), apres=3); s.assertEqual(len(s.meta.ligne), 1)
    def test_image_regardee(s):
        p = s.p("a", vu="utile-devises"); b = "utile-devises=" + P.sceau(p); s.va(p); s.assertEqual(s.meta.ligne, []); s.assertIn("--vu " + b, s.o.getvalue())
        s.f.write_bytes(b"autre image"); s.va(p, vus=[b]); s.assertEqual(s.meta.ligne, []); s.va(p, vus=["utile-devises=" + P.sceau(p)]); s.assertEqual(len(s.meta.ligne), 1)
    def test_image_refusee_jamais_reprise(s):   # une autre tache publie la sienne : la refusee reste
        g = s.d / "y.jpg"; g.write_bytes(b"y"); a, b = s.p("a", vu="utile-devises"), {**s.p("b", vu="utile-ce-soir"), "fichiers": [g]}; s.va(a, b, vus=["utile-ce-soir=" + P.sceau(b)]); s.assertEqual(list(P.journal()), ["b"])
    def test_religion_et_eclipse(s):
        for i in ("0208P", "0802P", "guide-ECLIPSE"): s.va(s.p(i, i, "Photo"), apres=300)
        s.assertEqual(s.meta.ligne, []); P.ACCORDS.write_text("0802P;\n0208P;annonce officielle du 7 février\n"); s.va(s.p("0802P", "x", "Photo"), s.p("0208P", "y", "Photo")); s.assertEqual(list(P.journal()), ["0208P"])
    def test_heure_de_lecture(s):
        """Une image toute neuve, dessinee avec des donnees vieilles, ne part pas ; une image sans fiche ou modifiee non plus."""
        d = s.d / "quotidien/sortie/2027-01-04-stories"; d.mkdir(parents=True); F = {n: d / f"utile-{n}.jpg" for n in ("bac", "devises", "nue", "changee", "demain")}
        for f in F.values(): f.write_bytes(b"x")
        P.sceller([F["bac"]], s.t - timedelta(minutes=25)); P.sceller([F["devises"], F["changee"]], s.t - timedelta(minutes=30)); P.sceller([F["demain"]], s.t + timedelta(hours=2)); F["changee"].write_bytes(b"z")
        with mock.patch.object(P, "ICI", s.d): s.assertEqual([p["vu"] for p in P.utile(s.t)], ["utile-devises"])
    def test_pdf(s):
        s.assertEqual(P.pages_pdf(b"%PDF-1.7 x %%EOF"), 0); s.assertEqual(P.pages_pdf(b"<html>"), 0); s.assertEqual(P.pages_pdf((P.ICI / "guides/pdf/Visit-Djerba-FAMILLE.pdf").read_bytes()), 32); s.assertEqual(P.pages_pdf((P.ICI / "guides/pdf/en/Visit-Djerba-FAMILY.pdf").read_bytes()), 32)
    def test_statistique_impossible(s):
        import bilan as B
        with mock.patch.object(B, "call", return_value={"data": [{"name": "reach", "values": [{"value": -1}]}, {"name": "views", "values": [{"value": 0}]}]}): s.assertEqual(B.mesures("1", "reach,views"), {"views": 0})
    def test_aucune_invitation_ajoutee(s):   # une legende part telle qu'elle est ecrite
        import csv
        r = next(x for x in csv.DictReader((P.ICI / "v3/annee/calendrier-2027.csv").open(encoding="utf-8-sig"), delimiter=";") if x["id"] == "0802P"); (s.d / "0802P-1.jpg").write_bytes(b"x")
        p, = P.annee(datetime(2027, 8, 2, 7, 50, tzinfo=P.TUNIS), s.d); s.assertEqual(p["legende"], r["legende"]); s.assertFalse(hasattr(P, "contact"))
if __name__ == "__main__": unittest.main()
