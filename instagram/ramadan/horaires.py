"""Horaires du Ramadan a Djerba, par localite. L'imsakia officielle de l'INM (PDF du gouvernorat de Medenine) fait foi, jamais de moyenne ni de minutes ajoutees.
python3 horaires.py AAAA         cherche le PDF officiel, controle, ecrit horaires-AAAA.csv ; code 2 si l'INM ne l'a pas encore publie
python3 horaires.py --releve     releve du jour (releve.json) : date hegirienne, jour du Ramadan, imsak, fajr, maghrib, avec le statut de chaque heure
L'API AlAdhan (methode 18, Tunisie) et le calcul du soleil ne servent qu'a controler. En 2026 l'iftar officiel tombait 3 min APRES le leur :
un horaire calcule ferait rompre le jeune trop tot, il n'est donc jamais publie. Ecart inexplique : ValueError, rien ne sort, un humain tranche."""
import csv, html, json, math, re, subprocess, sys, tempfile, urllib.parse, urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
ICI = Path(__file__).resolve().parent; TUNIS = ZoneInfo("Africa/Tunis"); INM = "https://www.meteo.tn"
# nom : (nom dans le PDF, latitude, longitude)
VILLES = {"Houmt Souk": ("جربة حومة السوق", 33.876, 10.857), "Midoun": ("جربة ميدون", 33.808, 10.992), "Ajim": ("جربة أجيم", 33.725, 10.755), "El May": ("جربة الماي", 33.80, 10.88), "Mellita": ("جربة مليتة", 33.86, 10.77)}
AFFICHEES = ("Houmt Souk", "Midoun", "Ajim")
class PasPublie(Exception): pass
def ouvrir(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r: return r.read(), r.geturl()
def minutes(h): a, b = h.split(":"); return int(a) * 60 + int(b)
def hm(a, b): return f"{int(a):02d}:{int(b):02d}"
def coucher(d, ville="Houmt Souk"):
    """Coucher du soleil en minutes, heure de Tunis (a deux minutes pres). Calcul independant de l'API."""
    _, lat, lon = VILLES[ville]; g = 2 * math.pi / 365 * (d.timetuple().tm_yday - 1 + .75)
    eq = 229.18 * (.000075 + .001868 * math.cos(g) - .032077 * math.sin(g) - .014615 * math.cos(2*g) - .040849 * math.sin(2*g))
    dec = .006918 - .399912 * math.cos(g) + .070257 * math.sin(g) - .006758 * math.cos(2*g) + .000907 * math.sin(2*g)
    la = math.radians(lat); ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(dec)) - math.tan(la) * math.tan(dec)))
    return 720 - 4 * (lon - ha) - eq + 60
def controler(T):
    """T : {ville: {date: (imsak, iftar)}}. Leve ValueError au moindre doute."""
    if manque := set(VILLES) - set(T): raise ValueError(f"localite absente : {sorted(manque)}")
    ref = sorted(T["Houmt Souk"])
    for v, X in T.items():
        J = sorted(X)
        if len(J) not in (29, 30) or J != ref or (J[-1] - J[0]).days != len(J) - 1: raise ValueError(f"{v} : {len(J)} jours, dates qui ne se suivent pas")
        for k, d in enumerate(J):
            i, f = X[d]; e = minutes(f) - coucher(d, v)
            if not -1 <= e <= 8: raise ValueError(f"{v}, {d} : iftar {f} a {e:.0f} min du coucher du soleil")
            if not 180 <= minutes(i) <= 390: raise ValueError(f"{v}, {d} : imsak {i} impossible")
            if abs(minutes(f) - minutes(T["Houmt Souk"][d][1])) > 4: raise ValueError(f"{v}, {d} : trop loin de Houmt Souk")
            if k and max(abs(minutes(X[d][n]) - minutes(X[J[k-1]][n])) for n in (0, 1)) > 3: raise ValueError(f"{v}, {d} : saut d'horaire")
    return T
def lire_texte(s, an):
    s = re.sub(r"[\u200e\u200f\u202a-\u202e\u2066-\u2069]", "", s); T = {}; noms = {a: v for v, (a, _, _) in VILLES.items()}
    if str(an) not in s: raise ValueError(f"ce PDF n'est pas celui de {an}")
    for p in s.split("\f"):
        m = re.search(r"مدينة\s+(.+)", p)
        if not m or (v := noms.get(m.group(1).strip())) is None: continue
        T[v] = {date(an, int(mo), int(j)): (hm(ih, im), hm(fh, fm)) for fh, fm, ih, im, mo, j in re.findall(r"^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+\S+\s+\d+\s*$", p, re.M)}
    return controler(T)
def lien_pdf(an, ouvrir=ouvrir):
    """La page de l'annee : adresse habituelle d'abord, puis les actualites de l'INM."""
    pages = [f"{INM}/fr/actualites/imsakia-ramadan-{an-579}-{an}"]
    try: pages += [urllib.parse.urljoin(INM, x) for x in re.findall(r'href="([^"]*imsak[^"]*)"', ouvrir(f"{INM}/fr/actualites")[0].decode("utf-8", "replace"), re.I) if str(an) in x]
    except OSError: pass
    for u in dict.fromkeys(pages):
        s, ou = ouvrir(u)
        if "not-found" in ou: continue
        for x in re.findall(r'href="([^"]+\.pdf)"', s.decode("utf-8", "replace"), re.I):
            if re.search("m[eé]denine", urllib.parse.unquote(html.unescape(x)), re.I) and re.search(f"{an}-|{an-579}", x): return urllib.parse.urljoin(INM, html.unescape(x))
    raise PasPublie(f"l'INM n'a pas encore publie l'imsakia {an} de Medenine")
def telecharger(an):
    with tempfile.TemporaryDirectory() as t:
        f = Path(t, "i.pdf"); f.write_bytes(ouvrir(lien_pdf(an))[0]); s = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, check=True).stdout.decode("utf-8")
    return lire_texte(s, an)
def ecrire(T, f): Path(f).write_text("ville;date;imsak;iftar\n" + "".join(f"{v};{d};{i};{x}\n" for v in VILLES for d, (i, x) in sorted(T[v].items())), "utf-8")
def charger(an):
    f = ICI / f"horaires-{an}.csv"
    if not f.exists(): raise PasPublie(f"pas d'horaires officiels pour {an}")
    T = {}
    with open(f, encoding="utf-8") as x:
        for r in csv.DictReader(x, delimiter=";"): T.setdefault(r["ville"], {})[date.fromisoformat(r["date"])] = (r["imsak"], r["iftar"])
    return controler(T)
def aladhan(d, ville):
    _, la, lo = VILLES[ville]; x = json.loads(ouvrir(f"https://api.aladhan.com/v1/timings/{d:%d-%m-%Y}?latitude={la}&longitude={lo}&method=18&school=0&timezonestring=Africa%2FTunis")[0])["data"]
    if x["meta"]["timezone"] != "Africa/Tunis" or x["meta"]["method"]["id"] != 18: raise ValueError("AlAdhan : mauvais fuseau ou mauvaise methode")
    return {"hegire": x["date"]["hijri"]["date"], **{k: x["timings"][c][:5] for k, c in (("imsak", "Imsak"), ("fajr", "Fajr"), ("maghrib", "Maghrib"))}}
def comparer(d, ville, officiel, calcule):
    """Officiel contre calcule : 2 a 4 min d'ecart sont normales, au-dela on bloque."""
    for n, k in ((0, "imsak"), (1, "maghrib")):
        e = minutes(officiel[n]) - minutes(calcule[k])
        if not -6 <= e <= 6: raise ValueError(f"{ville}, {d} : {k} officiel {officiel[n]}, calcule {calcule[k]}. A valider par un humain")
def releve(d, premier=None):
    try: T = charger(d.year)
    except PasPublie: T = {}
    R = {"date": str(d), "jour_ramadan": (d - premier).days + 1 if premier and 0 <= (d - premier).days < 30 else None, "localites": {}}
    for v in AFFICHEES:
        c = aladhan(d, v); o = T.get(v, {}).get(d)
        if o: comparer(d, v, o, c)
        R["hegire_calculee"] = c["hegire"]
        R["localites"][v] = {"imsak": o[0] if o else c["imsak"], "maghrib": o[1] if o else c["maghrib"], "fajr": c["fajr"], "statut": "officiel (INM), fajr calcule" if o else "calcule, a ne pas publier", "ecart_maghrib_min": minutes(o[1]) - minutes(c["maghrib"]) if o else None}
    return R
def main(a):
    if a == "--releve":
        R = releve(datetime.now(TUNIS).date()); (ICI / "releve.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), "utf-8"); print(json.dumps(R, ensure_ascii=False, indent=1)); return 0
    try: T = telecharger(int(a))
    except PasPublie as x: print(x); return 2
    J = sorted(T["Houmt Souk"])
    for v in AFFICHEES:
        for d in (J[0], J[len(J) // 2], J[-1]): comparer(d, v, T[v][d], aladhan(d, v))
    ecrire(T, ICI / f"horaires-{a}.csv"); print(f"{len(J)} jours, {len(T)} localites, du {J[0]} au {J[-1]}"); return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1]))
