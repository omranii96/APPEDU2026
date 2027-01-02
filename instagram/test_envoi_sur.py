"""Envois surs (30/12/2026) : un faux Instagram qui coupe, ralentit ou garde un envoi en suspens. Rien ne part pour de vrai."""
import contextlib, io, json, os, subprocess, sys, tempfile, threading, time, unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock
import publier as P; ICI = P.ICI
VIVRE = P.vivre; P.vivre = lambda p: p   # ici, de fausses images : la musique est verifiee par quotidien/test_vivant.py
T0 = datetime(2027, 1, 4, 15, tzinfo=P.TUNIS); iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%S%z")
class Meta:
    """coupe : la reponse se perd apres acceptation. refuse : la demande se perd avant. muet : Meta ne sait pas dire ou il en est."""
    def __init__(s, monde): s.m, s.C, s.ligne, s.appels, s.coupe, s.refuse, s.muet, s.lent, s.partis = monde, {}, [], [], 0, 0, False, 0, []
    def __call__(s, chemin, post=False, **k):
        s.appels.append(chemin); f = chemin.rsplit("/", 1)[-1]
        if f == "media" and post: i = f"c{len(s.C)}"; s.C[i] = dict(etat="FINISHED", story=k.get("media_type") == "STORIES", caption=k.get("caption", "")); return {"id": i}
        if f == "media_publish":
            c = s.C[k["creation_id"]]; time.sleep(s.lent)
            if s.refuse: s.refuse -= 1; raise RuntimeError("coupure avant acceptation")
            assert c["etat"] == "FINISHED", "conteneur deja utilise"
            c["etat"] = "PUBLISHED"; s.partis.append(k["creation_id"]); s.ligne.append(dict(id=f"m{len(s.ligne)}", timestamp=iso(s.m.t), story=c["story"], caption=c["caption"]))
            if s.coupe: s.coupe -= 1; raise RuntimeError("delai depasse apres acceptation")
            return {"id": s.ligne[-1]["id"]}
        if f in ("media", "stories"): return {"data": [m for m in s.ligne if m["story"] == (f == "stories")]}
        if f in s.C:
            if s.muet: raise RuntimeError("Meta 500")
            return {"status_code": s.C[f]["etat"]}
        return {"permalink": "lien", **{"timestamp": m["timestamp"] for m in s.ligne if m["id"] == f}}
class Base(unittest.TestCase):
    def setUp(s):
        t = tempfile.TemporaryDirectory(); s.addCleanup(t.cleanup); s.d = Path(t.name); s.t = T0; s.f = s.d / "x.jpg"; s.f.write_bytes(b"x"); s.meta = Meta(s); s.o = io.StringIO()
        for k, v in dict(JOURNAL=s.d / "journal.json", ENCOURS=s.d / "en-cours.json", PAUSE=s.d / "PAUSE", ACCORDS=s.d / "accords.txt", VERROU=s.d / "v", DIFF=s.d / "diff", FILE=s.d / "file.json", MACHINE=s.d / "machine", fusionner=lambda: None, pousser=lambda m, bail=None: "sha", url_exists=lambda u: True, wait_ready=lambda *a, **k: None, horloge=lambda: s.t, call=s.meta,
                         musique=lambda i: "{}", assez_long=lambda p: None).items():
            m = mock.patch.object(P, k, v); m.start(); s.addCleanup(m.stop)
    def p(s, i, l="", f="Story", **k): return dict(id=i, format=f, legende=l, fichiers=[s.f], alt="", **k)
    def va(s, *L, vus=(), apply=True, apres=0, quoi=None):
        s.t += timedelta(minutes=apres)
        with contextlib.redirect_stdout(s.o): return P.lancer(list(L), s.t, apply, vus, quoi)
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
            s.va(s.p(f"a{i}", l, f), apres=3); s.assertEqual(len(s.meta.ligne), i + 1); s.assertEqual(P.journal()[f"a{i}"]["media"], f"m{i}" if l else None); s.assertEqual(P.reservations(), {})
    def test_coupure_retrouvee_meme_plus_tard(s):   # la fenetre de la story est passee : le passage suivant la note quand meme
        s.meta.coupe = 1; s.va(s.p("a")); s.va(apres=300); s.assertIn("a", P.journal())
    def test_coupure_avant_acceptation(s):   # jamais partie : le meme conteneur repart, une seule fois
        s.meta.refuse = 1; s.va(s.p("a")); s.va(s.p("a"), apres=3); s.assertEqual((len(s.meta.ligne), len(s.meta.C)), (1, 1)); s.assertIn("a", P.journal())
    def test_doute(s):   # Meta ne repond pas : on n'envoie rien, meme trois fois
        s.meta.coupe = 1; s.va(s.p("a")); s.meta.muet = True
        for _ in range(3): s.assertEqual(s.va(s.p("a"), apres=5), 1)
        s.assertEqual(len(s.meta.ligne), 1); s.assertIn("INCERTAIN", s.o.getvalue())
    def test_trop_vite(s): s.meta.coupe = 1; s.va(s.p("a")); s.va(s.p("a"), apres=1); s.assertEqual(len(s.meta.ligne), 1); s.assertNotIn("a", P.journal())
    def test_deux_medias_possibles(s):   # une story faite a la main au meme moment : partie, c'est sur ; laquelle, on ne devine pas
        s.meta.coupe = 1; s.va(s.p("a")); s.meta.ligne.append(dict(id="main", timestamp=iso(s.t), story=True, caption="")); s.va(s.p("a"), apres=3); j = P.journal()["a"]; s.assertIsNone(j["media"]); s.assertEqual(j["a_confirmer"], ["m0", "main"]); s.assertEqual(len(s.meta.ligne), 2)
    def test_la_story_partie_n_est_plus_listee(s):   # seule une story a la main, plus tard, est visible : elle n'est jamais prise pour la notre
        s.meta.coupe = 1; s.va(s.p("a")); s.meta.ligne[:] = [dict(id="main", timestamp=iso(s.t + timedelta(minutes=40)), story=True, caption="")]; s.va(apres=60); j = P.journal()["a"]; s.assertEqual((j["media"], j["a_confirmer"]), (None, []))
    def test_publication_partie_mais_absente(s):   # le fil : sans la legende sous les yeux, rien n'est note ni renvoye
        s.meta.coupe = 1; s.va(s.p("a", "un", "Photo")); s.meta.ligne.clear()
        for k in range(3): s.assertEqual(s.va(s.p("a", "un", "Photo"), apres=30), 1)
        s.assertEqual(s.meta.ligne, []); s.assertIn("a", P.reservations()); s.assertNotIn("a", P.journal())
    def test_etats(s):
        """Seuls ERROR et EXPIRED, dits par Meta, liberent la place. En cours, inconnu ou muet : on attend."""
        for etat, renvoi in (("IN_PROGRESS", 0), ("NOUVEAU_MOT", 0), (None, 0), ("ERROR", 1), ("EXPIRED", 1), ("FINISHED", 1)):
            for f in (P.JOURNAL, P.ENCOURS): f.unlink(missing_ok=True)
            s.meta.ligne.clear(); s.meta.refuse = 1; s.va(s.p("a"), apres=600); s.meta.C[P.reservations()["a"]["conteneur"]]["etat"] = etat; s.va(s.p("a"), apres=30); s.assertEqual((etat, len(s.meta.ligne)), (etat, renvoi))
    def test_doute_gele_les_voisines(s):   # a est peut-etre en ligne : b attend 25 minutes, puis part
        s.meta.refuse = 1; s.va(s.p("a")); s.meta.muet = True; s.va(s.p("b"), apres=5); s.assertEqual(s.meta.ligne, []); s.va(s.p("b"), apres=25); s.assertEqual(list(P.journal()), ["b"])
    def test_coupure_a_chaque_etape(s):
        """Le programme meurt a chaque ecriture, tour a tour. Apres reprise : une story en ligne, une au journal, aucune place bloquee."""
        class Mort(BaseException): pass
        for n in range(1, 14):
            for f in (P.JOURNAL, P.ENCOURS): f.unlink(missing_ok=True)
            s.meta.ligne.clear(); s.t += timedelta(hours=5); k = [0]; vrai, pousse = P.ecrire, P.pousser
            def compte(g):
                def w(*a, **q):
                    k[0] += 1
                    if k[0] >= n: raise Mort
                    return g(*a, **q)
                return w
            with mock.patch.object(P, "ecrire", compte(vrai)), mock.patch.object(P, "pousser", compte(pousse)):
                try: s.va(s.p("a"))
                except Mort: pass
            s.va(s.p("a"), apres=20); s.va(s.p("a"), apres=20); s.assertEqual((n, len(s.meta.ligne), list(P.journal()), P.reservations()), (n, 1, ["a"], {}))
    def test_heure_de_meta(s):
        vrai = P.call
        def lent(c, **k): r = vrai(c, **k); s.t += timedelta(minutes=2 * c.endswith("media_publish")); return r
        with mock.patch.object(P, "call", lent): s.va(s.p("a"))
        s.assertEqual(P.journal()["a"]["a"], "2027-01-04T15:00+01:00"); s.t = T0
        s.meta.coupe = 1; s.va(s.p("b", "deux", "Photo"), apres=60); s.va(apres=90); j = P.journal()["b"]; s.assertEqual((j["a"][:16], j["retrouve"][:16]), ("2027-01-04T16:00", "2027-01-04T17:30"))
class Rythme(Base):
    def test_ecart(s):
        s.va(s.p("a")); s.assertEqual(s.va(s.p("b"), apres=10), 1); s.assertIn("relance à partir de 15:26", s.o.getvalue().replace("de 15:26,", "de 15:26")); s.assertEqual(len(s.meta.ligne), 1); s.va(s.p("b"), apres=16); s.assertEqual(len(s.meta.ligne), 2)
    def test_deux_dans_la_meme_commande(s): s.va(s.p("a"), s.p("b")); s.assertEqual(len(s.meta.ligne), 1)
    def test_story_faite_a_la_main(s): s.meta.ligne.append(dict(id="main", timestamp=iso(s.t), story=True, caption="")); s.va(s.p("a"), apres=5); s.assertEqual(len(s.meta.ligne), 1)
    def test_suites_permises(s):
        V = "story-2027-01-04-utile-vols-"; s.va(s.p(V + "tunis-arrivees"), s.p(V + "tunis-departs")); s.assertEqual(len(s.meta.ligne), 2); s.va(s.p(V + "djerba")); s.assertEqual(len(s.meta.ligne), 2)
        s.va(s.p("story-2027-01-04-utile-alerte-rouge")); s.assertEqual(len(s.meta.ligne), 3)
    def test_fil(s):   # une seule par jour, choix du proprietaire du 30/12/2026
        n = lambda k: s.assertEqual(len(s.meta.ligne), k); s.va(s.p("a", "un", "Photo")); s.va(s.p("b", "deux", "Reel"), apres=300); n(1); s.va(s.p("b", "deux", "Reel"), apres=1140); n(2)
    def test_fil_a_deux(s):   # le reglage peut remonter : trois heures d'ecart
        with mock.patch.object(P, "MAX_FIL", 2):
            s.va(s.p("a", "un", "Photo")); s.va(s.p("b", "deux", "Reel"), apres=60); s.assertEqual(len(s.meta.ligne), 1); s.va(s.p("b", "deux", "Reel"), apres=180); s.assertEqual(len(s.meta.ligne), 2); s.va(s.p("c", "trois", "Photo"), apres=200); s.assertEqual(len(s.meta.ligne), 2)
    def test_fil_exception(s):   # jours permis par le proprietaire : le plafond du jour seulement, trois heures d'ecart toujours
        with mock.patch.object(P, "EXCEPTIONS", {"2027-01-04": 2}):
            n = lambda k: s.assertEqual(len(s.meta.ligne), k); s.va(s.p("a", "un", "Photo")); s.va(s.p("b", "deux", "Photo"), apres=60); n(1); s.va(s.p("b", "deux", "Photo"), apres=125); n(2); s.va(s.p("c", "trois", "Photo"), apres=190); n(2)
    def test_reel_note_au_journal(s): s.va(s.p("r", "un", "Reel")); s.assertIs(P.journal()["r"]["essai"], False)
    def test_fil_a_la_main(s): s.meta.ligne.append(dict(id="main", timestamp=iso(s.t), story=False, caption="moi")); s.va(s.p("a", "un", "Photo"), apres=60); s.assertEqual(len(s.meta.ligne), 1)
    def test_file(s):
        """b, trop proche, attend dans la file avec son sceau, part a la relance, une seule fois ; perimee ou changee, elle est abandonnee."""
        b = {**s.p("b", vu="v"), "fin": s.t + timedelta(minutes=90)}; vu = ["v=" + P.sceau(b)]; L = [b]
        with mock.patch.object(P, "liste", lambda q, n, k=None: [p for p in L if n < p["fin"]] if q == "utile" else []):
            s.va(s.p("a")); s.va(b, vus=vu, quoi="utile", apres=5); s.assertEqual((P.file()["b"]["etat"], P.file()["b"]["prochain"][11:16]), ("attend", "15:26"))
            s.va(quoi="file", apres=10); s.assertEqual(len(s.meta.ligne), 1); s.va(quoi="file", apres=11); s.assertEqual(list(P.journal()), ["a", "b"]); s.assertEqual(P.file()["b"]["etat"], "publié"); s.va(quoi="file", apres=30); s.assertEqual(len(s.meta.ligne), 2)
            for i, abime in (("c", False), ("d", True)):
                L[:] = [{**b, "id": i, "fin": s.t + timedelta(minutes=70)}]; s.va(s.p("x" + i), apres=30); s.va(L[0], vus=["v=" + P.sceau(L[0])], quoi="utile", apres=1)
                if abime: s.f.write_bytes(b"autre")
                s.va(quoi="file", apres=26 if abime else 80); s.assertNotIn(i, P.journal())
            s.assertEqual(P.file()["c"]["etat"], "abandonné : expiré")
    def test_file_trop_tard(s): s.va(s.p("a")); s.va({**s.p("b"), "fin": s.t + timedelta(minutes=20)}, quoi="fetes", apres=5); s.assertEqual(P.file()["b"]["etat"], "abandonné : trop tard")
    def test_file_priorite(s): s.assertEqual(sorted(["jeu-x", "fete-x-story", "story-x-utile-meteo", "story-x-utile-alerte-rouge"], key=P.urgence), ["story-x-utile-alerte-rouge", "story-x-utile-meteo", "fete-x-story", "jeu-x"])
    def test_story_a_la_main_pendant_la_preparation(s):
        with mock.patch.object(P, "wait_ready", lambda *a, **k: s.meta.ligne.append(dict(id="main", timestamp=iso(s.t), story=True, caption=""))): s.va(s.p("a"))
        s.assertEqual([m["id"] for m in s.meta.ligne], ["main"]); s.assertEqual(P.reservations(), {})
class Garde(Base):
    def pendant(s, f, p=None):
        """Execute f au dernier moment : pendant la derniere poussee vers GitHub, juste avant l'envoi."""
        p = p or s.p("a")
        with mock.patch.object(P, "pousser", lambda m, bail=None: f() if m.startswith("Envoi ") else "sha"): s.va(p, vus=[f"{p.get('vu')}={P.sceau(p)}"])
        s.assertEqual(s.meta.ligne, []); s.assertEqual(P.reservations(), {})
    def test_pause_a_la_derniere_seconde(s): s.pendant(lambda: P.PAUSE.write_text("stop")); P.PAUSE.unlink(); s.va(s.p("a")); s.assertEqual(len(s.meta.ligne), 1)
    def test_perimee_pendant_la_preparation(s): s.pendant(lambda: setattr(s, "t", s.t + timedelta(minutes=1)), {**s.p("a", vu="v"), "fin": s.t + timedelta(seconds=50)})
    def test_image_changee_apres_validation(s):
        """L'original change entre la validation et l'envoi : c'est la copie validee qui part, jamais la nouvelle."""
        p = s.p("a", vu="v"); vu = "v=" + P.sceau(p); envoye = []; vrai = P.figer
        def fige(q): r = vrai(q); s.f.write_bytes(b"refusee"); return r
        with mock.patch.object(P, "figer", fige), mock.patch.object(P, "pousser", lambda m, bail=None: envoye.extend(f.read_bytes() for f in (s.d / "diff").rglob("*.jpg")) or "sha"): s.va(p, vus=[vu])
        s.assertEqual(set(envoye), {b"x"}); s.assertEqual(len(s.meta.ligne), 1)
    def test_sceau_complet(s):
        p = {**s.p("a", "texte", vu="v"), "fin": T0, "preuve": {"lu": "1"}}; g = s.d / "y.jpg"; g.write_bytes(b"y"); p["fichiers"] = [s.f, g]; n = P.sceau(p); s.assertEqual(len(n), 64)
        for k, v in dict(id="b", format="Photo", legende="Texte", alt="z", fin=T0 + timedelta(1), preuve={"lu": "2"}, fichiers=[g, s.f]).items(): s.assertNotEqual(P.sceau({**p, k: v}), n, k)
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
        s.assertEqual(s.meta.ligne, []); p = s.p("0208P", "y", "Photo"); bon = ["0208P", "2027-01-05", "https://www.exemple.tn/annonce", "2027-01-05", "2027-01-05", P.sceau(p)]; s.t = T0 + timedelta(days=1)
        for k, v in ((1, ""), (1, "2027-01-06"), (2, "annonce officielle"), (3, "2027-01-06"), (4, "2027-01-04"), (5, "0" * 64)): P.ACCORDS.write_text(";".join(bon[:k] + [v] + bon[k + 1:])); s.va(p); s.assertEqual(P.journal(), {}, (k, v))
        P.ACCORDS.write_text(";".join(bon)); s.va({**p, "legende": "autre texte"}); s.assertEqual(P.journal(), {})
        with mock.patch.object(P, "wait_ready", lambda *a, **k: P.ACCORDS.write_text("")): s.va(p)
        s.assertEqual(P.journal(), {}); P.ACCORDS.write_text(";".join(bon)); s.va(p); s.assertEqual(list(P.journal()), ["0208P"])
    def test_heure_de_lecture(s):
        """Une image toute neuve, dessinee avec des donnees vieilles, ne part pas ; une image sans fiche ou modifiee non plus."""
        d = s.d / "quotidien/sortie/2027-01-04-stories"; d.mkdir(parents=True); F = {n: d / f"utile-{n}.jpg" for n in ("bac", "devises", "nue", "changee", "demain")}
        for f in F.values(): f.write_bytes(b"x")
        P.sceller([F["bac"]], s.t - timedelta(minutes=25)); P.sceller([F["devises"], F["changee"]], s.t - timedelta(minutes=30), {"utile-devises": dict(observe=s.t - timedelta(hours=15))}); P.sceller([F["demain"]], s.t + timedelta(hours=2)); F["changee"].write_bytes(b"z")
        with mock.patch.object(P, "ICI", s.d): s.assertEqual([p["vu"] for p in P.utile(s.t)], ["utile-devises"])
    def test_heure_d_observation(s):
        """Lue a l'instant, mais observee il y a longtemps ou plus valable : ne part pas. Bac, garde d'hier, alerte levee."""
        d = s.d / "quotidien/sortie/2027-01-04-stories"; d.mkdir(parents=True); m = lambda n: timedelta(minutes=n)
        for n, fin in (("bac", m(-1)), ("pharmacies", m(-600)), ("alerte-orange", m(-5)), ("alerte-rouge", m(30))): f = d / f"utile-{n}.jpg"; f.write_bytes(b"x"); P.sceller([f], s.t, {f.stem: dict(observe=s.t - m(40), fin=s.t + fin, source="https://x")})
        with mock.patch.object(P, "ICI", s.d): p, = P.utile(s.t); s.assertEqual(p["vu"], "utile-alerte-rouge"); s.assertEqual(p["preuve"]["observe"], "2027-01-04T14:20:00+01:00")
    def test_validite_depuis_l_observation(s):
        """La limite vient de l'heure de la donnee chez la source, meme si nous venons de la lire. Une source qui date ses donnees et n'a pas de date : rien."""
        d = s.d / "quotidien/sortie/2027-01-04-stories"; d.mkdir(parents=True); h = lambda n: timedelta(hours=n)
        for n, obs, vie in (("meteo", 1, 12), ("meteo-demain", 13, 12), ("pharmacies", 23.5, 24), ("devises", 200, 120)): f = d / f"utile-{n}.jpg"; f.write_bytes(b"x"); P.sceller([f], s.t, {f.stem: dict(observe=s.t - h(obs), fin=s.t - h(obs) + h(vie))})
        f = d / "utile-meteo-semaine.jpg"; f.write_bytes(b"x"); P.sceller([f], s.t)
        with mock.patch.object(P, "ICI", s.d): L = {p["vu"]: p for p in P.utile(s.t)}
        s.assertEqual(set(L), {"utile-meteo", "utile-pharmacies"}); s.assertEqual(L["utile-pharmacies"]["fin"], s.t + timedelta(minutes=30)); s.assertEqual(L["utile-meteo"]["fin"], s.t + timedelta(minutes=90))
    def test_source_sans_heure(s):   # les vols : la source ne date rien, la preuve le dit au lieu d'inventer
        d = s.d / "quotidien/sortie/2027-01-04-stories"; d.mkdir(parents=True); f = d / "utile-vols-djerba.jpg"; f.write_bytes(b"x"); P.sceller([f], s.t)
        with mock.patch.object(P, "ICI", s.d): p, = P.utile(s.t)
        s.assertEqual(p["preuve"]["observe"], "non donnée par la source")
    def soiree(s, i="fete-a-reveillon-x-story"): return {**s.p(i), "fin": s.t + timedelta(hours=2), "pages": {"https://x/a": "bon"}}
    def test_soiree_relue_juste_avant(s):
        """Changee, annulee ou illisible chez l'organisateur : elle ne part pas, et rien ne reste reserve."""
        for etat in ("autre", None):
            with mock.patch.object(P, "page", lambda u: etat): s.va(s.soiree())
            s.assertEqual((s.meta.ligne, P.reservations()), ([], {}))
        with mock.patch.object(P, "page", mock.Mock(side_effect=["bon", "autre"])): s.va(s.soiree())   # annulee pendant la preparation
        s.assertEqual(s.meta.ligne, [])
        with mock.patch.object(P, "page", lambda u: "bon"): s.va(s.soiree())
        s.assertEqual(len(s.meta.ligne), 1)
    def test_soiree_reportee_relue(s):
        """Bonne a 15 h, trop proche d'une autre story, annulee avant la relance : la file la relit aussi."""
        b = s.soiree(); etat = ["bon"]
        with mock.patch.object(P, "liste", lambda q, n, k=None: [b]), mock.patch.object(P, "page", lambda u: etat[0]):
            s.va(s.p("a")); s.va(b, quoi="fetes", apres=5); s.assertEqual(P.file()[b["id"]]["etat"], "attend")
            etat[0] = "annulée"; s.va(quoi="file", apres=22); s.assertEqual(list(P.journal()), ["a"]); s.assertEqual(P.file()[b["id"]]["etat"], "attend")
            etat[0] = "bon"; s.va(quoi="file", apres=5); s.assertIn(b["id"], P.journal())
    def test_reveillon_toujours_relu(s):   # chaque soiree a venir du programme a sa page et son empreinte
        import csv
        L = [r["fichier"][:-4] for r in csv.DictReader((P.ICI / "fetes/publication.csv").open(encoding="utf-8"), delimiter=";") if "-reveillon-" in r["fichier"] and r["date"] >= "2026-12-30" and "12-31" not in r["date"]]
        s.assertEqual(len(L), 8); C = P.controles(); [s.assertRegex(C["fete-" + i][0], r"^https://") for i in L]
    def test_reprise_meme_image_autre_contenu(s):
        """Un envoi coupe garde un conteneur pret. Meme image, mais legende, format ou essai change : on repart de zero."""
        for k, (f1, plus) in enumerate((("Photo", dict(legende="corrigée")), ("Reel", dict(essai=True)), ("Photo", dict(alt="autre")), ("Photo", dict(format="Story", legende="")))):
            i = f"r{k}"; s.meta.refuse = 1; s.va(s.p(i, f"faute {k}", f1), apres=1500); avant = P.reservations()[i]["conteneur"]; q = {**s.p(i, f"faute {k}", f1), **plus}; essai = q.pop("essai", None)
            with mock.patch.dict(P.CHOIX, {"reels_essai": not P.CHOIX["reels_essai"]} if essai else {}): s.va(q, apres=3)
            s.assertIn(i, P.journal()); s.assertNotEqual(s.meta.partis[-1], avant, k)
            if k == 0: s.assertEqual(s.meta.ligne[-1]["caption"], "corrigée")
    def test_pdf(s):
        s.assertEqual(P.pages_pdf(b"%PDF-1.7 x %%EOF"), 0); s.assertEqual(P.pages_pdf(b"<html>"), 0); s.assertEqual(P.pages_pdf((P.ICI / "guides/pdf/Visit-Djerba-FAMILLE.pdf").read_bytes()), 32); s.assertEqual(P.pages_pdf((P.ICI / "guides/pdf/en/Visit-Djerba-FAMILY.pdf").read_bytes()), 32)
    def test_statistique_impossible(s):
        import bilan as B
        with mock.patch.object(B, "call", return_value={"data": [{"name": "reach", "values": [{"value": -1}]}, {"name": "views", "values": [{"value": 0}]}]}): s.assertEqual(B.mesures("1", "reach,views"), {"views": 0})
    def test_invitation_seulement_sur_les_reels(s):   # choix du 02/01/2027 : jamais « Contacte-nous » sous les Reels, une invitation a partager ; une autre legende part telle qu'elle est ecrite
        import csv
        r = next(x for x in csv.DictReader((P.ICI / "v3/annee/calendrier-2027.csv").open(encoding="utf-8-sig"), delimiter=";") if x["id"] == "0802P"); (s.d / "0802P-1.jpg").write_bytes(b"x")
        p, = P.annee(datetime(2027, 8, 2, 7, 50, tzinfo=P.TUNIS), s.d); s.assertEqual((p["format"], p["legende"]), ("Photo", r["legende"])); s.assertNotRegex(p["legende"], "(?i)contacte-nous|réserve")
        (s.d / "0110R.mp4").write_bytes(b"x"); q, = P.annee(datetime(2027, 1, 10, 19, 10, tzinfo=P.TUNIS), s.d); s.assertEqual(q["format"], "Reel"); s.assertRegex(q["legende"], "[Ee]nvoie|envoyer|reçois|en story"); s.assertNotRegex(q["legende"], "(?i)contacte-nous|réserve")
class DeuxMachines(unittest.TestCase):
    """Deux vrais clones d'un vrai depot : GitHub est l'arbitre."""
    def setUp(s):
        t = tempfile.TemporaryDirectory(); s.addCleanup(t.cleanup); s.d = Path(t.name); s.g("init", "-q", "--bare", "-b", "main", str(s.d / "o"), d=s.d); s.meta = Meta(s); s.t = T0
        for m in "ab":
            s.g("clone", "-q", str(s.d / "o"), str(s.d / m), d=s.d); s.g("config", "user.email", "t@t", d=s.d / m); s.g("config", "user.name", m, d=s.d / m)
            if m == "a": (s.d / "a/instagram").mkdir(); (s.d / "a/instagram/journal.json").write_text("{}"); s.g("add", "-A", d=s.d / "a"); s.g("commit", "-qm", "0", d=s.d / "a"); s.g("push", "-q", "origin", "HEAD:main", d=s.d / "a")
        s.f = s.d / "x.jpg"; s.f.write_bytes(b"x")
    def g(s, *c, d): return subprocess.run(["git", "-C", str(d), *c], check=True, capture_output=True, text=True).stdout.strip()
    def sur(s, m, **plus):
        I = s.d / m / "instagram"; (s.d / f"id-{m}").write_text(m)
        return mock.patch.multiple(P, ICI=I, BRANCHE="main", MACHINE=s.d / f"id-{m}", VERROU=s.d / f"v-{m}", **{n: I / f for n, f in dict(JOURNAL="journal.json", ENCOURS="en-cours.json", FILE="file.json", PAUSE="PAUSE", ACCORDS="accords.txt", DIFF="diffusion").items()}, horloge=lambda: s.t, call=s.meta, url_exists=lambda u: True, **{"wait_ready": lambda *a, **k: None, **plus})
    def p(s, i): return dict(id=i, format="Story", legende="", fichiers=[s.f], alt="")
    def va(s, m, i, **plus):
        with s.sur(m, **plus), mock.patch.object(P.time, "sleep"), contextlib.redirect_stdout(io.StringIO()) as o: P.lancer([s.p(i)], s.t, True); return o.getvalue()
    def croise(s, i, j):
        """b tente sa publication pendant que a prepare la sienne, au pire moment."""
        s.g("pull", "-q", "origin", "main", d=s.d / "b"); R = []
        def milieu(*a, **k):
            if not R: R.append(subprocess.run([sys.executable, "-c", ENFANT, str(s.d), j], capture_output=True, text=True, cwd=ICI))
        o = s.va("a", i, wait_ready=milieu); return o, R[0]
    def test_meme_envoi(s):
        o, r = s.croise("a1", "a1"); s.assertIn("PUBLIÉ", o); s.assertIn("une autre machine publie déjà", r.stdout, r.stderr); s.assertEqual(len(s.meta.ligne), 1); s.va("b", "a1"); s.assertEqual(len(s.meta.ligne), 1)
    def test_deux_envois_differents(s):
        o, r = s.croise("a1", "b1"); s.assertIn("une autre machine publie déjà", r.stdout, r.stderr); s.assertEqual(len(s.meta.ligne), 1); s.assertIn("TROP TÔT", s.va("b", "b1")); s.t += timedelta(minutes=30); s.va("b", "b1"); s.assertEqual(len(s.meta.ligne), 2)
    def test_course_a_la_poussee(s):
        """Les deux ont lu « personne » avant de reserver : GitHub n'accepte que la premiere."""
        with s.sur("a"): P.reserver("a1", a=s.t.isoformat(), format="Story", legende="", sommes=[]); P.pousser("Diffusion a1", bail="a1")
        with s.sur("b", fusionner=lambda: None), mock.patch.object(P.time, "sleep"), contextlib.redirect_stdout(io.StringIO()) as o: P.lancer([s.p("b1")], s.t, True)
        s.assertIn("une autre machine publie déjà (a1)", o.getvalue()); s.assertEqual(s.meta.ligne, [])
    def test_machine_arretee(s):   # l'autre est morte en preparant : sa place se libere apres un quart d'heure, pas avant
        with s.sur("a"): P.reserver("a1", a=s.t.isoformat(), format="Story", legende="", sommes=[]); P.pousser("Diffusion a1", bail="a1")
        s.t += timedelta(minutes=14); s.va("b", "a1"); s.assertEqual(s.meta.ligne, []); s.t += timedelta(minutes=2); s.va("b", "a1"); s.assertEqual(len(s.meta.ligne), 1)
    def test_pause_poussee_par_une_autre_machine(s):
        def pause(*a, **k): (s.d / "b/instagram/PAUSE").write_text("stop"); s.g("add", "-A", d=s.d / "b"); s.g("commit", "-qm", "pause", d=s.d / "b"); s.g("push", "-q", "origin", "HEAD:main", d=s.d / "b")
        s.g("pull", "-q", "origin", "main", d=s.d / "b")
        def milieu(*a, **k): s.g("pull", "-q", "--no-edit", "origin", "main", d=s.d / "b"); pause()
        s.assertIn("PAUSE générale", s.va("a", "a1", wait_ready=milieu)); s.assertEqual(s.meta.ligne, [])
ENFANT = """
import sys, contextlib; from unittest import mock; from pathlib import Path; import test_envoi_sur as T, publier as P
s = T.DeuxMachines(); s.d = Path(sys.argv[1]); s.t = T.T0; s.meta = T.Meta(s); s.f = s.d / "x.jpg"; print(s.va("b", sys.argv[2])); sys.exit(len(s.meta.ligne))
"""
if __name__ == "__main__": unittest.main()
