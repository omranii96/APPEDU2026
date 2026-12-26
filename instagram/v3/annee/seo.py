"""Construit la legende complete d'une publication 2027 : accroche, description, questions que les gens tapent, mots recherches, credit, 5 hashtags.
Tout le texte vient de seo.txt.   python3 seo.py [identifiant] affiche les legendes."""
import csv, re
from pathlib import Path
ICI = Path(__file__).resolve().parent
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
BASE = ["#djerba", "#tunisie"]
insec = lambda s: re.sub(r" (?=[?!:;])", "\u00a0", s.strip())
def lire(texte=None):
    """Rend (themes, publications, suites)."""
    T, P, S, t = {}, {}, [], None
    for l in (texte or (ICI / "seo.txt").read_text("utf-8")).splitlines():
        if not l.strip() or l[0] == "#": continue
        if l[0] == "@":
            t, tags, mots = [x.strip() for x in l[1:].split("|")]; T[t] = dict(tags=tags.split(), mots=mots, qr=[]); continue
        if l[0] == ">": S.append(insec(l[1:])); continue
        if l[0] == "=": T["="] = l[1:].strip(); continue
        a = [insec(x) for x in l.split("|")]
        if l[0] == "?": T[t]["qr"].append((a[0][1:].strip(), a[1])); continue
        if a[0] in P: raise ValueError(f"{a[0]} : ecrit deux fois")
        P[a[0]] = (a[1], a[2])
    return T, P, S
def dates():
    f = ICI / "avances.csv"
    return {r["id"]: r["date"] for r in csv.DictReader(f.read_text("utf-8").splitlines(), delimiter=";")} if f.exists() else {}
def legendes(F, credits=lambda f: ""):
    """F : fiches de lire.py. Rend {id: dict(legende, alt, questions, date)}. L'ordre des questions suit la vraie date de sortie."""
    T, P, S = lire(); A = dates(); R, vu, g, avant = {}, {}, 0, set(); G = T["+"]["qr"]
    for n, f in enumerate(sorted(F, key=lambda f: A.get(f["id"], f["date"]))):
        i = f["id"]; d = A.get(i, f["date"]); theme, phrase = P[i]; t = T[theme]
        k = vu.get(theme, 0); vu[theme] = k + 1; Q = [t["qr"][k % len(t["qr"])]]
        if theme != "eclipse":   # le jour de l'eclipse, rien ne passe avant la consigne pour les yeux
            while G[g % len(G)][0] in {q for q, _ in t["qr"]} | avant: g += 1
            Q.append(G[g % len(G)]); g += 1
        avant = {q for q, _ in Q}; en = MOIS[int(d[5:7]) - 1]
        B = [f["legende"], phrase, *(f"{q}\n{r}" for q, r in Q), S[n % len(S)], f"Djerba en {en}, {t['mots']}, {T['=']}"]
        R[i] = dict(date=d, alt=phrase, questions=[q for q, _ in Q], legende="\n\n".join(B) + credits(f) + "\n\n" + " ".join(BASE + t["tags"]))
    return R
if __name__ == "__main__":
    import sys
    from controler import credits
    from lire import fiches
    for i, x in legendes(fiches(), credits).items():
        if len(sys.argv) < 2 or i in sys.argv[1:]: print(f"--- {i} ({x['date']}, {len(x['legende'])} signes)\n{x['legende']}\n")
