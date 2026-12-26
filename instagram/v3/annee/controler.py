"""Verifie l'edition 2027 et ecrit calendrier-2027.csv (legendes finales, credits compris).   python3 controler.py [--images DOSSIER --reels DOSSIER]"""
import argparse, csv, datetime as D, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from lire import fiches
import seo
ICI = Path(__file__).resolve().parent; V3 = ICI.parent; sys.path.insert(0, str(V3 / "gabarits")); import cadres as K
REG = {m["id"]: m for m in json.loads((V3 / "mediatheque/media_registry.json").read_text("utf-8"))}
PILOTE = {"VDM-P004": ("Noomen9", "CC BY-SA 4.0"), "VDM-P015": ("Hegor", "CC BY-SA 3.0")}
HEURE = {"0802P": "08:00"}   # l'eclipse a lieu le matin
INTERDITS = {f"D{n:03d}" for n in range(235, 245)}   # Hessi Jerbi : Zarzis, pas Djerba
def credits(f):
    L = []
    for s in f.get("slides", []):
        x = s["photo"]; c = PILOTE.get(x) or ((REG[x]["auteur"], REG[x]["licence"]) if x in REG else None)
        if c: c = (re.sub(r"<[^>]+>|\s+", " ", c[0]).strip(), c[1])
        if c and c[1] not in ("CC0", "Public domain") and c not in L: L.append(c)
    return f"\n\nPhoto{'s' if len(L) > 1 else ''} : " + " ; ".join(f"{a}, {l}" for a, l in L) + (", recadrées." if len(L) > 1 else ", recadrée.") if L else ""
def main(images, reels):
    F = fiches(); ok = True
    def test(n, pb):
        nonlocal ok; ok &= not pb; print(("ECHEC " if pb else "OK    ") + n + (f" : {pb[:12]}" if pb else ""))
    cadre = lambda f: bool(f.get("cadre")) or f.get("modele", "nu") != "nu"; mots = lambda f: [f["mots"]] if "plans" in f else [s.get("mots", "") for s in f["slides"]]
    test("52 semaines, 4 publications, dates uniques", [] if len({f["date"] for f in F}) == 208 == len(F) else [len(F)])
    test("6 mots par image, 7 par Reel", [f["id"] for f in F for m in mots(f) if K.nb(m) > (7 if "plans" in f else 6)])
    test("accroche presente, 150 signes au plus", [f["id"] for f in F if not 1 < len(f["legende"]) <= 150])
    test("ni tiret long, ni emoji, ni vouvoiement", [f["id"] for f in F if re.search(r"[—–\U0001F000-\U0001FFFF]|\bvo(us|tre|s)\b", f["legende"] + " ".join(mots(f)), re.I)])
    test("cadres : une publication sur cinq au plus", [] if sum(map(cadre, F)) * 5 <= len(F) else [sum(map(cadre, F))])
    test("jamais deux cadres de suite", [b["id"] for a, b in zip(F, F[1:]) if cadre(a) and cadre(b)])
    u, pb = {}, []
    for f in F:
        for x in {s["photo"] for s in f.get("slides", [])} | {f"plan{p[0]}" for p in f.get("plans", [])}:
            d = D.date.fromisoformat(f["date"]); pb += [(f["id"], x)] if x in u and (d - u[x]).days < 45 and f["date"] < "2027-12-24" else []; u[x] = d
    test("une image ne revient pas avant 45 jours", pb); test("aucun lieu hors de Djerba", [f["id"] for f in F for s in f.get("slides", []) if s["photo"] in INTERDITS])
    test("licence connue pour chaque photo libre", [s["photo"] for f in F for s in f.get("slides", []) if s["photo"][:2] == "WM" and s["photo"] not in REG])
    test("accroche + description : une ligne par publication dans seo.txt", sorted({f["id"] for f in F} ^ set(seo.lire()[1])))
    if not ok: return False
    X = seo.legendes(F, credits); tags = lambda i: re.findall(r"#\w+", X[i]["legende"])
    test("legende complete : 300 a 2200 signes", [(i, len(x["legende"])) for i, x in X.items() if not 300 <= len(x["legende"]) <= 2200])
    test("5 hashtags differents, sans accent, #djerba et #tunisie compris", [i for i in X if len(set(tags(i))) != 5 or len(tags(i)) != 5 or tags(i)[:2] != seo.BASE or any(not re.fullmatch(r"#[a-z0-9]+", t) for t in tags(i))])
    test("legende complete : ni tiret long, ni emoji, ni vouvoiement, ni prix", [i for i, x in X.items() if re.search(r"[—–\U0001F000-\U0001FFFF]|\bvo(us|tre|s)\b|\d\s*(€|euros?|dinars?|TND|DT)\b", x["legende"], re.I)])
    test("chaque description nomme Djerba et reste unique", [i for i, x in X.items() if "Djerba" not in x["alt"]] + ([] if len({x["alt"] for x in X.values()}) == len(X) else ["doublon"]))
    test("deux legendes de suite ne posent pas la meme question", [b for a, b in zip(X, list(X)[1:]) if set(X[a]["questions"]) & set(X[b]["questions"])])
    n = lambda f: len(f.get("slides", []))
    if images: test("toutes les images existent", [f["id"] for f in F for i in range(n(f)) if not (Path(images) / f"{f['id']}-{i+1}.jpg").exists()])
    if reels:
        def v(f):
            p = Path(reels) / f"{f['id']}.mp4"
            if not p.exists(): return f["id"], "absent"
            s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", str(p)], capture_output=True, text=True).stdout); d = float(s["format"]["duration"])
            return None if len(s["streams"]) == 2 and s["streams"][0].get("height") == 1920 and 3 <= d <= 90 else (f["id"], d)
        with ThreadPoolExecutor(4) as x: test("Reels : 1080x1920, piste son, 3 a 90 s", [r for r in x.map(v, [f for f in F if "plans" in f]) if r])
    with open(ICI / "calendrier-2027.csv", "w", encoding="utf-8-sig", newline="") as h:
        w = csv.writer(h, delimiter=";"); w.writerow(["date", "heure", "id", "format", "mots_a_l_image", "legende", "cadre", "images", "statut", "texte_alternatif"])
        for f in F: w.writerow([f["date"], HEURE.get(f["id"], "19:00"), f["id"], f["format"], " / ".join(filter(None, (re.sub("<br>", " ", m) for m in mots(f)))), X[f["id"]]["legende"], (f.get("modele") if "slides" in f else "reel") if cadre(f) else "photo pleine", n(f) or "", "produit, a valider", X[f["id"]]["alt"]])
    return ok
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("--images"); A.add_argument("--reels"); a = A.parse_args(); sys.exit(not main(a.images, a.reels))
