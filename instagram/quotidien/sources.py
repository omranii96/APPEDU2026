"""Donnees des rubriques. Regle : une donnee absente, perimee ou douteuse fait sauter la rubrique, jamais inventer."""
import csv, json, math, os, urllib.request
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
ICI = Path(__file__).parent; TUNIS = ZoneInfo("Africa/Tunis"); LAT, LON = 33.8752, 10.8574  # Houmt Souk
class Absente(Exception): "Rubrique non publiable aujourd'hui ; le message dit pourquoi."
def lire(url, **tetes):
    r = urllib.request.Request(url, headers={"User-Agent": os.environ.get("METEO_UA", "visit-media-search/1.0"), **tetes})
    try:
        with urllib.request.urlopen(r, timeout=30) as f: return f.read()
    except Exception as x: raise Absente(f"source injoignable ({x})") from x

def soleil(j, lever=False):
    n = j.timetuple().tm_yday; g = 2 * math.pi / 365 * (n - 1)
    eq = 229.18 * (.000075 + .001868 * math.cos(g) - .032077 * math.sin(g) - .014615 * math.cos(2*g) - .040849 * math.sin(2*g))
    dec = .006918 - .399912 * math.cos(g) + .070257 * math.sin(g) - .006758 * math.cos(2*g) + .000907 * math.sin(2*g) - .002697 * math.cos(3*g) + .00148 * math.sin(3*g)
    la = math.radians(LAT); ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(dec)) - math.tan(la) * math.tan(dec)))
    m = 720 - 4 * (LON + (ha if lever else -ha)) - eq
    return (datetime(j.year, j.month, j.day, tzinfo=ZoneInfo("UTC")) + timedelta(minutes=m)).astimezone(TUNIS).strftime("%-H h %M")
def genre(code):
    c = code.split("_")[0]
    if "thunder" in c: return "orage"
    if "rain" in c or "sleet" in c or "snow" in c: return "pluie"
    return {"clearsky": "soleil", "fair": "soleil", "partlycloudy": "eclaircies", "fog": "brouillard"}.get(c, "nuages")
def rose(a): return "nord,nord-est,est,sud-est,sud,sud-ouest,ouest,nord-ouest".split(",")[round(a / 45) % 8]
def meteo(j, brut=None):
    d = json.loads(brut or lire(f"https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={LAT}&lon={LON}"))
    H = {}
    for t in d["properties"]["timeseries"]:
        q = datetime.fromisoformat(t["time"].replace("Z", "+00:00")).astimezone(TUNIS)
        if q.date() == j: H[q.hour] = t["data"]
    jour = {h: v for h, v in H.items() if 7 <= h <= 21}
    if not {9, 14, 19} <= set(jour): raise Absente("prévisions incomplètes pour cette date (lancer avant 9 h, ou la veille)")
    def ici(h): return next(jour[h][k]["summary"]["symbol_code"] for k in ("next_1_hours", "next_6_hours", "next_12_hours") if k in jour[h])
    T = lambda h: round(jour[h]["instant"]["details"]["air_temperature"])
    mx = max(map(T, jour)); vent = max((v["instant"]["details"]["wind_speed"] * 3.6, v["instant"]["details"]["wind_from_direction"]) for v in jour.values())
    mm = sum(v.get("next_1_hours", {}).get("details", {}).get("precipitation_amount", 0) for v in jour.values())
    ciels = Counter(genre(ici(h)) for h in jour if h <= 19); c = "orage" if ciels["orage"] else "pluie" if ciels["pluie"] >= 3 or mm >= 1 else ciels.most_common(1)[0][0]
    conseil = ("Orages possibles : pas de sortie en mer sans avis du capitaine." if c == "orage" else "Un musée le matin, un thé à l’abri l’après-midi." if c == "pluie"
        else "Ça souffle : choisis une plage abritée." if vent[0] >= 35 else "Chapeau, eau, et de l’ombre entre midi et 16 h." if mx >= 31
        else "Parfait pour marcher dans Djerbahood." if mx <= 22 else "Une journée à finir les pieds dans l’eau.")
    return dict(ciel=c, max=mx, moments=[dict(nom=n, temp=T(h), ciel="lune" if h == 19 and genre(ici(h)) in ("soleil", "eclaircies") and int(soleil(j).split()[0]) < 19 else genre(ici(h))) for n, h in (("Matin", 9), ("Après-midi", 14), ("Soir", 19))],
        infos=[("Vent", f"{round(vent[0]/5)*5} km/h, {rose(vent[1])}"), ("Lever du soleil", soleil(j, True)), ("Coucher du soleil", soleil(j))], conseil=conseil)

def table(nom):
    p = ICI / "donnees" / nom
    if not p.exists(): raise Absente(f"fichier {nom} absent")
    with p.open(encoding="utf-8-sig", newline="") as f: return [{k: (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
def vols(j, sens):
    L = [r for r in table("vols.csv") if r["date"] == j.isoformat() and r["sens"] == sens]
    if not L: raise Absente(f"aucun vol relevé pour le {j.isoformat()}")
    return dict(vols=sorted(L, key=lambda r: r["heure"].zfill(5)), source=L[0]["source"], releve=L[0]["releve"])
def pharmacies(j):
    L = [r for r in table("pharmacies.csv") if r["du"] and r["du"] <= j.isoformat() <= r["au"]]
    L = [r for r in L if r["nom"] and r["tel"] and r["source"] and r["verifie"]]
    if not L: raise Absente("aucune garde vérifiée pour cette date")
    if min(r["verifie"] for r in L) < (j - timedelta(days=7)).isoformat(): raise Absente("liste de garde vérifiée il y a plus de 7 jours")
    v = date.fromisoformat(min(r["verifie"] for r in L))
    return dict(liste=sorted(L, key=lambda r: (r["garde"] != "nuit", r["zone"])), source=L[0]["source"], verifie=v.strftime("%d/%m/%Y"))
def fiche(rubrique, j):
    """Rotation : une fiche par jour, sans repetition avant la fin de la liste."""
    p = ICI / "donnees" / "fiches.json"; L = [f for f in json.loads(p.read_text("utf-8")).get(rubrique, []) if f.get("actif", True)]
    if not L: raise Absente(f"aucune fiche « {rubrique} » active dans fiches.json")
    return L[j.toordinal() % len(L)]
