"""Lit 2027.txt et en fait des fiches datees : 52 semaines x lundi, mercredi, vendredi, dimanche."""
import datetime as D, json, re
from pathlib import Path
ICI = Path(__file__).resolve().parent; JOURS = [0, 2, 4, 6]
def fiches():
    F, s, j = [], 0, 0; pil = {c["id"]: c for c in json.loads((ICI.parent / "pilote/images.json").read_text("utf-8"))}
    leg = {c["id"]: c for c in json.loads((ICI.parent / "pilote/pilote.json").read_text("utf-8"))}
    for l in (ICI / "2027.txt").read_text("utf-8").splitlines():
        if re.fullmatch(r"W\d+", l): s, j = int(l[1:]), 0; continue
        if not l or l[0] == "#": continue
        t, src, mots, legende, *cadre = [re.sub(r" (?=[?!:])", "\u00a0", x.strip()) for x in l.split("|")]
        d = D.date(2027, 1, 4) + D.timedelta(7 * (s - 1) + JOURS[j]); j += 1
        f = dict(id=f"{d:%m%d}{t}", date=str(d), format=dict(P="Photo", C="Carrousel", R="Reel")[t], legende=legende)
        c = cadre[0].split() if cadre and cadre[0] else []
        if src[0] == "=": p = pil[src[1:]]; f |= dict(legende=re.split(r"\n\nPhoto", leg[src[1:]]["legende"])[0], modele=p["modele"], fond=p.get("fond", "chaux"), slides=p["slides"])
        elif t == "R":
            f |= dict(plans=[[int(a), float(b) if b else None] for a, _, b in (x.partition(":") for x in src.split())], mots=mots, cadre=bool(c), fond=c[1] if len(c) > 1 else "encre")
        else:
            L = [x.strip().partition("=") for x in src.split(";")]
            f |= dict(modele=c[0] if c else "nu", fond=c[1] if len(c) > 1 else "chaux", slides=[dict(photo=a, mots=(b or (mots if i == 0 else ""))) for i, (a, _, b) in enumerate(L)])
        F.append(f)
    return F
if __name__ == "__main__":
    from collections import Counter
    F = fiches(); print(len(F), Counter(f["format"] for f in F), "avec cadre :", sum(f.get("cadre") or f.get("modele", "nu") != "nu" for f in F))
    u = Counter(s["photo"] for f in F for s in f.get("slides", [])); print(len(u), "photos ; reprises :", {k: v for k, v in u.items() if v > 1})
    u = Counter(p[0] for f in F for p in f.get("plans", [])); print(len(u), "plans ; repris :", {k: v for k, v in u.items() if v > 1})
    print([f["id"] for f in F if not f["legende"]], [f["id"] for f in F if len(f.get("mots", "").split()) > 9])
    P = json.load(open("/tmp/claude-0/s/666538178751/scratchpad/prod/pool.json")) if Path("/tmp/claude-0/s/666538178751/scratchpad/prod/pool.json").exists() else None
    if P: print("introuvables :", [s["photo"] for f in F for s in f.get("slides", []) if s["photo"] not in P])
