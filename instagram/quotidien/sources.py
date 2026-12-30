"""Donnees des rubriques. Regle : une donnee absente, perimee ou douteuse fait sauter la rubrique, jamais inventer."""
import json, time, urllib.error, math, os, urllib.request
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
ICI = Path(__file__).parent; TUNIS = ZoneInfo("Africa/Tunis"); LAT, LON = 33.8752, 10.8574  # Houmt Souk
VILLES = {"Tunis": (36.8065, 10.1815), "Tozeur": (33.9197, 8.1335), "Douz": (33.4664, 9.0203)}   # avec Djerba (proprietaire, 29/12/2026)
VUES = []   # (heure de la donnee chez la source, jusqu'a quand elle vaut) de tout ce qui a ete lu pour la rubrique en cours. Seule la plus ancienne et la plus courte comptent.
PREVISION = timedelta(hours=12)   # age maximal d'une prevision meteo depuis son calcul
def observer(t, vie): VUES.append((t, t + vie))
def observe(): return dict(observe=min(a for a, _ in VUES), fin=min(b for _, b in VUES)) if VUES else {}
def previsions(d):
    """L'heure de calcul que MET Norway ecrit dans sa reponse."""
    u = d["properties"].get("meta", {}).get("updated_at")
    if u: observer(datetime.fromisoformat(u.replace("Z", "+00:00")).astimezone(TUNIS), PREVISION)
class Absente(Exception): "Rubrique non publiable aujourd'hui ; le message dit pourquoi."
def lire(url, **tetes):
    r = urllib.request.Request(url, headers={"User-Agent": os.environ.get("METEO_UA", "visit-media-search/1.0"), **tetes})
    for attente in (5, 15, 0):
        try:
            with urllib.request.urlopen(r, timeout=30) as f: return f.read()
        except urllib.error.HTTPError as x:  # « trop de requetes » : on patiente comme le site le demande, puis on renonce
            if x.code not in (429, 503) or not attente: raise Absente(f"source injoignable ({x})") from x
            d = x.headers.get("Retry-After") or ""; time.sleep(min(int(d) if d.isdigit() else attente, 30))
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
def meteo(j, brut=None, ou=(LAT, LON)):
    d = json.loads(brut or lire(f"https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={ou[0]}&lon={ou[1]}")); previsions(d)
    H = {}
    for t in d["properties"]["timeseries"]:
        q = datetime.fromisoformat(t["time"].replace("Z", "+00:00")).astimezone(TUNIS)
        if q.date() == j: H[q.hour] = t["data"]
    jour = {h: v for h, v in H.items() if 7 <= h <= 21}
    if not {14, 19} <= set(jour): raise Absente("prévisions incomplètes pour cette date (lancer avant 14 h, ou la veille)")   # le matin deja passe n'est plus affiche
    def ici(h): return next(jour[h][k]["summary"]["symbol_code"] for k in ("next_1_hours", "next_6_hours", "next_12_hours") if k in jour[h])
    T = lambda h: round(jour[h]["instant"]["details"]["air_temperature"])
    mx = max(map(T, jour)); vent = max((v["instant"]["details"]["wind_speed"] * 3.6, v["instant"]["details"]["wind_from_direction"]) for v in jour.values())
    mm = sum(v.get("next_1_hours", {}).get("details", {}).get("precipitation_amount", 0) for v in jour.values())
    ciels = Counter(genre(ici(h)) for h in jour if h <= 19); c = "orage" if ciels["orage"] else "pluie" if ciels["pluie"] >= 3 or mm >= 1 else ciels.most_common(1)[0][0]
    conseil = ("Orages possibles : pas de sortie en mer sans avis du capitaine." if c == "orage" else "Prévois un plan à l’abri : musée, souk couvert ou thé." if c == "pluie"
        else "Ça souffle : choisis une plage abritée." if vent[0] >= 35 else "Chapeau, eau, et de l’ombre entre midi et 16 h." if mx >= 31
        else "Parfait pour marcher dans Djerbahood." if mx <= 22 else "Une journée à finir les pieds dans l’eau.")
    return dict(ciel=c, max=mx, moments=[dict(nom=n, temp=T(h), ciel="lune" if h == 19 and genre(ici(h)) in ("soleil", "eclaircies") and int(soleil(j).split()[0]) < 19 else genre(ici(h))) for n, h in (("Matin", 9), ("Après-midi", 14), ("Soir", 19)) if h in jour],
        infos=[("Vent", f"{round(vent[0]/5)*5} km/h, {rose(vent[1])}"), ("Lever du soleil", soleil(j, True)), ("Coucher du soleil", soleil(j))], conseil=conseil)

def ailleurs(*jours):
    """{ville: [(ciel, maximum) par jour]} ; une ville illisible n'apparait pas, jamais une valeur devinee."""
    R = {}
    for v, ou in VILLES.items():
        try: b = lire(f"https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={ou[0]}&lon={ou[1]}"); R[v] = [(m["ciel"], m["max"]) for m in (meteo(j, b, ou) for j in jours)]
        except Exception as x: print("  météo sautée :", v, "—", x)
    return R
def semaine(j, brut=None):
    """Sept jours a partir de j : [(jour, ciel, maximum)]. Au-dela de deux jours, MET Norway donne un point toutes les 6 h : on lit son maximum annonce."""
    brut = brut or lire(f"https://api.met.no/weatherapi/locationforecast/2.0/complete?lat={LAT}&lon={LON}"); H, R = {}, []
    for t in json.loads(brut)["properties"]["timeseries"]:
        q = datetime.fromisoformat(t["time"].replace("Z", "+00:00")).astimezone(TUNIS); H.setdefault(q.date(), {})[q.hour] = t["data"]
    for k in range(7):
        d = j + timedelta(days=k)
        try: m = meteo(d, brut); R.append((d, m["ciel"], m["max"])); continue   # memes chiffres que les stories du jour et de demain
        except Absente: pass
        S = [v["next_6_hours"] for h, v in H.get(d, {}).items() if 6 <= h <= 14 and "air_temperature_max" in v.get("next_6_hours", {}).get("details", {})]
        if len(S) < 2: raise Absente(f"prévisions incomplètes pour le {d:%d/%m}")
        G = [genre(x["summary"]["symbol_code"]) for x in S]; mm = max(x["details"].get("precipitation_amount", 0) for x in S)
        R.append((d, "orage" if "orage" in G else "pluie" if "pluie" in G and mm >= 1 else next((g for g in reversed(G) if g != "pluie"), "nuages"), round(max(x["details"]["air_temperature_max"] for x in S))))
    return R

def fiche(rubrique, j):
    """Rotation : une fiche par jour, sans repetition avant la fin de la liste."""
    p = ICI / "donnees" / "fiches.json"; L = [f for f in json.loads(p.read_text("utf-8")).get(rubrique, []) if f.get("actif", True)]
    if not L: raise Absente(f"aucune fiche « {rubrique} » active dans fiches.json")
    return L[j.toordinal() % len(L)]
