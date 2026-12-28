"""L'automate (JavaScript) et envois.py (Python) doivent prendre les memes decisions, et donnees.json suivre les guides."""
import json, random, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
ICI = Path(__file__).resolve().parent; sys.path[:0] = [str(ICI), str(ICI.parent)]
import envois as E, preparer
JS = """import * as R from "./regles.mjs"; import fs from "node:fs"; const {D,jour,T,C}=JSON.parse(fs.readFileSync(0)); const G=R.guides(D,jour), k=g=>g?g.cle:null;
console.log(JSON.stringify({G:Object.fromEntries(Object.entries(G).map(([c,g])=>[c,[g.mot,g.reponse,g.phrase,g.langue||null]])),T:T.map(t=>[R.mots(t),k(R.annonce(t,G)),k(R.seul(t,G)),k(R.demande(t,G.semaine,G)),R.ditOui(t),R.ouvert(t),R.queEmojis(t),R.fache(t),R.plainte(t),k(R.demande(t,G.semaine,G,true))]),C:C.map(c=>{const r=R.analyse(c,G);return r?[r.g.cle,r.avecTexte,R.confiance(c,G)]:null})}))"""
class Parite(unittest.TestCase):
    def test_donnees_a_jour(s): s.assertEqual(json.loads((ICI / "donnees.json").read_text("utf-8")), preparer.donnees())
    def test_textes(s):
        t = (ICI / "regles.mjs").read_text("utf-8")
        s.assertEqual((ICI / "textes.mjs").read_text("utf-8"), preparer.textes())
        for x in (E.A_CONFIRMER, E.PAS_ABONNE, E.TOUJOURS_PAS, E.PERIME, E.TON_PDF, E.BOUTON, *E.EN.values()): s.assertIn(json.dumps(x, ensure_ascii=False), t)
    def test_memes_decisions(s):
        from datetime import datetime, timedelta, timezone
        d = tempfile.TemporaryDirectory(); s.addCleanup(d.cleanup); f = Path(d.name) / "en.json"; f.write_text(json.dumps([dict(mot=m, fr=x, reponse=f"Here is the {m} guide for your trip.", phrase=f"Here you go, {m} is ready", pdf=f"{m}.pdf", **k) for m, x, k in (("WEEK", "SEMAINE", {}), ("FAMILY", "FAMILLE", {}), ("QUESTIONS", "FAQ", {}), ("NEWYEAR", "SORTIES", dict(fin="2020-01-01")))])); p = mock.patch.object(E, "GUIDES_EN", f); p.start(); s.addCleanup(p.stop)
        G = E.guides(); r = random.Random(7); L = list(G); g0 = [g["mot"] for g in G.values()]
        V = sorted(E.FAIT) + g0 * 3 + ["Désert", "houmt souk", "trois jours", "c’est", "pas", "non", "robot", "humain", "combien", "Commente", "commentez le mot", "🙏", "!", "œuf", "une", "passé", "ENFANT", "Été", "WEEK", "WEEK", "family", "new year", "english", "in", "anglais", "please", "not", "human", "for"]
        def faute(m): i = r.randrange(len(m)); return r.choice((m[:i] + m[i + 1:], m[:i] + "x" + m[i:], m[:i] + "z" + m[i + 1:], m[:i] + m[i + 1:i + 2] + m[i:i + 1] + m[i + 2:]))
        phrase = lambda: " ".join(faute(m) if r.random() < .15 else m for m in r.choices(V, k=r.randint(0, 6)))
        T = ["", "on a passé une semaine", "SEMAINE svp 🙏", "Commente le mot DÉSERT", "Commente FAMILLE ou un emoji 😍", "Commente FAMILLE, ou n’importe quel emoji", "Commentez FAMILLE, un emoji ou ce que vous voulez", "Commente FAMILLE ou écris ce que tu veux", "Mange ce que tu veux. Commente FAMILLE", "Arnaque !", "This is a scam", "are you a real person?", "is this automated", "I never received it", "the link doesn't work", "the guide in English please", "SEMAINE in english please", "vous parlez anglais ?", "Je n’ai jamais rien reçu", "j’ai bien reçu merci", "le lien ne marche pas", "remboursez-moi", "On n’est pas déçus du voyage", "Je pars à Djerba en mai", "Commente SEMAINE ou n’importe quoi", "Commente SEMAINE", *"😍|🐊🏖️🍦|👍🏽|❤️|🇹🇳|👨‍👩‍👧|😍 !|1️⃣|😡|😍😡|👎🏾|🖕|?|...|😍 combien|☀️ ☀️|نعم 😍".split("|")] + g0 + [phrase() for _ in range(4000)]
        nous = {"id": E.ACCOUNT}; eux = {"id": "9"}
        def conv():
            C = []
            for _ in range(r.randint(1, 5)):
                g = G[r.choice(L[:4] + ["week", "family"])]
                if r.random() < .45: C.append({"from": nous, "message": r.choice((g["reponse"], E.phrase(g, r.random()), E.avec(E.phrase(g), "u"), E.avec(g["reponse"], "u"), E.TON_PDF + "u", "", "Bonjour !", *(t.format(mot=g["mot"]) for t in E.TEXTES["en"]["inviter"]), *(t.format(mot=g["mot"]) for t in (E.PAS_ABONNE, E.TOUJOURS_PAS, E.A_CONFIRMER, *E.TEXTES["inviter"], *E.TEXTES["confirmer"], *E.TEXTES["toujours_pas"], *E.TEXTES["patienter"]))))}); r.random() < .2 and C[-1].update(attachments={"data": [1]})
                else: C.append({"from": eux, "message": r.choice((g["mot"], g["mot"], "oui", "ok merci", "c'est fait", "Done ✅", "I followed you", "I'm not following", "yes please", "je suis abonnée", "je ne suis pas abonné", "", phrase()))})
            return C
        C = [conv() for _ in range(6000)]; k = lambda g: g["cle"] if g else None
        D = preparer.donnees(); jour = str((datetime.now(timezone.utc) + timedelta(hours=1)).date())
        q = subprocess.run(["node", "--input-type=module", "-e", JS], cwd=ICI, input=json.dumps(dict(D=D, jour=jour, T=T, C=C)), capture_output=True, text=True); s.assertEqual(q.returncode, 0, q.stderr[-800:]); J = json.loads(q.stdout)
        s.assertEqual(J["G"], {c: [g["mot"], g["reponse"], g["phrase"], g.get("langue")] for c, g in G.items()})
        for t, j in zip(T, J["T"], strict=True): s.assertEqual(j, [E.mots(t), k(E.annonce(t, G)), k(E.seul(t, G)), k(E.demande_commentaire(t, G["semaine"], G)), E.dit_oui(t), E.ouvert(t), E.que_emojis(t), E.fache(t), E.plainte(t), k(E.demande_commentaire(t, G["semaine"], G, True))], t)
        P = [(a := E.analyse(c, G)) and [a[0]["cle"], a[1], E.confiance(c, G)] for c in C]
        for c, j, p in zip(C, J["C"], P, strict=True): s.assertEqual(j, p, c)
        s.assertGreater(sum(p is not None for p in P), 800)
if __name__ == "__main__": unittest.main()
