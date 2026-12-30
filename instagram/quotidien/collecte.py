"""Collecte quotidienne, gratuite. Regle : source officielle, ou deux sources concordantes, sinon rien.
Chaque releve garde sa preuve dans donnees/releves/AAAA-MM-JJ.json.
python3 collecte.py adresses   (une fois par mois : catalogue des restaurants, hotels, activites)"""
import csv, html, io, json, math, re, ssl, sys, unicodedata, urllib.parse, urllib.request
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from sources import Absente, ICI, TUNIS, observer
DON = ICI / "donnees"; AGENT = {"User-Agent": "visit-media-search/1.0"}
OACA = "https://www.oaca.nat.tn/vols/api/flight/filter"; NUIT = "https://www.pharmaciedegarde.tn/medenine/"; GARDE = "https://djerba.com.tn/fr/services/health/pharmacies"; HOTELS = "https://djerba.com.tn/fr/hotels"
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
def maintenant(): return datetime.now(TUNIS)
def lire(url):
    c = ssl.create_default_context()
    if "oaca.nat.tn" in url: c.load_verify_locations(ICI / "certificats" / "sectigo-dv-r36.pem")  # intermediaire que le serveur oublie d'envoyer ; la verification reste complete
    for essai in (1, 2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=30, context=c) as f: return f.read().decode("utf-8", "replace")
        except Exception as x:
            if essai == 2: raise Absente(f"source injoignable : {url.split('/')[2]} ({x})") from x
def preuve(j, nom, contenu):
    p = DON / "releves" / f"{j.isoformat()}.json"; p.parent.mkdir(exist_ok=True); d = json.loads(p.read_text("utf-8")) if p.exists() else {}
    d[nom] = dict(releve=maintenant().isoformat(timespec="minutes"), **contenu); p.write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
def texte(s): return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()
def cle(s): return " ".join(re.findall(r"[a-z0-9]+", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()))
def tel(s): return re.sub(r"^(00)?216", "", re.sub(r"\D", "", s))
def bel(t): return f"{t[:2]} {t[2:5]} {t[5:]}" if len(t) == 8 else t

# --- vols : source officielle OACA -----------------------------------------------------------------------------
VILLES = {"NAPOLI CAPODI": "Naples", "TUNIS CARTHAGE": "Tunis", "PARIS ORLY": "Paris Orly", "PARIS CDG": "Paris CDG", "FRANKFURT": "Francfort", "DUESSELDORF": "Düsseldorf", "GENEVE": "Genève", "MUENCHEN": "Munich", "MEDINE": "Médine", "JEDDAH": "Djeddah", "ZUERICH": "Zurich", "ATHENES": "Athènes", "LIEGE": "Liège", "DUBAI": "Dubaï", "MONTREAL": "Montréal", "DIASS": "Dakar", "MITIGA": "Tripoli", "LONDON LHR.": "Londres", "LONDON GATWICK": "Londres", "BASEL EURO AIRPORT": "Bâle", "CAGLIARI ELMAS": "Cagliari", "TOZEUR - NEFTA": "Tozeur"}
CIES = {"NOUVEL AIR": "Nouvelair", "TUI FLY": "TUI fly", "EASYJET AIRLINES": "easyJet", "TRANSAVIA FRANCE": "Transavia"}
def propre(s, table):
    s = re.sub(r"\s+", " ", s).strip(); return " / ".join(table.get(x.strip().upper(), x.strip().title()) for x in s.split("/"))
def appel(j, m, aeroport="DJERBA"):
    q = dict(frmmvtCod=m, frmaeropVil="-1", frmnumVol="", frmairport=aeroport.lower(), frmhour="0", frmday=j.day, frmmonth=j.month, frmacty=j.year)
    try: L = json.loads(lire(OACA + "?" + urllib.parse.urlencode(q)))
    except ValueError as x: raise Absente("l’OACA a répondu dans un format inattendu") from x
    if not isinstance(L, list): raise Absente("l’OACA a répondu dans un format inattendu")
    return L
def statut(c, prevu):
    if re.search("annul", c, re.I): return "Annulé"
    m = re.search(r"(?:Estim|Retard)\S*\s+(\d\d):(\d\d)", c, re.I)
    if m:
        d = int(m[1]) * 60 + int(m[2]) - int(prevu[:2]) * 60 - int(prevu[3:]); d += 1440 if d < -720 else 0
        return f"Prévu {m[1]}:{m[2]}" if d >= 15 else ""
    return "Retardé" if re.search("retard", c, re.I) else ""
def vols(j, sens, aeroport="DJERBA"):
    """aeroport : DJERBA ou TUNIS. Un vol de fret n'interesse pas un voyageur : il ne sort pas."""
    ici = () if aeroport == "DJERBA" else (aeroport,)
    m = "A" if sens == "arrivees" else "D"; L = appel(j, m, *ici)
    if j > maintenant().date() + timedelta(days=2): raise Absente("vols non fiables à plus de deux jours")
    if len(L) < (20 if ici else 3): raise Absente(f"l’OACA ne donne que {len(L)} vol(s) pour cette date : relevé jugé incomplet")
    if [v.get("numVol") for v in L] == [v.get("numVol") for v in appel(j + timedelta(days=1), m, *ici)]: raise Absente("l’OACA renvoie la même liste pour deux jours : date non garantie")
    vus, R = set(), []
    for v in L:
        if v.get("aeroport") != aeroport or not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", v.get("heure", "")) or not re.fullmatch(r"[A-Z0-9]{2,3}\d{1,5}[A-Z]?", v.get("numVol", "").strip()) or not v.get("direction", "").strip(): raise Absente("une ligne de l’OACA est illisible : relevé écarté")
        if "cargo" in (v.get("commentaire") or "").lower() or "cargo" in v["compagnie"].lower(): continue
        k = (v["heure"], v["numVol"])
        if k in vus: continue
        vus.add(k); R.append(dict(heure=v["heure"], ville=propre(v["direction"], VILLES), compagnie=propre(v["compagnie"], CIES), vol=v["numVol"].strip(), statut=statut(v.get("commentaire") or "", v["heure"])))
    R.sort(key=lambda v: v["heure"]); preuve(j, "vols-" + "".join(x.lower() + "-" for x in ici) + sens, dict(source=OACA, niveau="officiel", nombre=len(R), brut=L))
    n = maintenant(); return dict(vols=R, source=f"OACA, aéroport de {aeroport.title()}", releve=f"{n:%H:%M} le {n:%d/%m}")

# --- pharmacies : deux sites doivent donner le meme numero ------------------------------------------------------
LOCALITES = {"Midoun": "djerba-midoun/", "Houmt Souk": "djerba-houmt-souk/", "Ajim": "djerba-ajim/"}
def page_du_jour(h, j):
    """pharmaciedegarde.tn : la page doit porter la date du jour et un releve de moins de 24 h."""
    d = re.search(r'class="(?:date|lieu-infos)">[^<\d]*(\d+)(?:er)? (\S+) (\d{4})(?:<| ·)', h); r = re.search(r"Derni(?:er relevé|ère ouverture relevée)[^<]*? le (\d+)(?:er)? (\S+) (\d{4}) à (\d+):(\d+)", h)
    try: jour = date(int(d[3]), MOIS.index(d[2]) + 1, int(d[1])); rel = datetime(int(r[3]), MOIS.index(r[2]) + 1, int(r[1]), int(r[4]), int(r[5]), tzinfo=TUNIS)
    except (TypeError, ValueError) as x: raise Absente("pharmaciedegarde.tn : date illisible") from x
    if jour != j: raise Absente(f"pharmaciedegarde.tn affiche le {jour:%d/%m}, pas le {j:%d/%m} : à lancer le jour même")
    if not timedelta(0) <= maintenant() - rel + timedelta(minutes=10) <= timedelta(hours=24): raise Absente(f"pharmaciedegarde.tn : dernier relevé trop ancien ({rel:%d/%m %H:%M})")
    observer(rel, timedelta(hours=24)); return rel
def lire_local(h, j, zone):
    """Page d'une localite : la liste « Pharmacies de nuit » y est des le matin, avec la date du jour. Le nombre annonce doit etre lu en entier."""
    page_du_jour(h, j); d = re.search(r'<details[^>]* id="nuit">(.*?)</details>', h, re.S)
    if not d: return []
    L = re.findall(r'<li class="ph" id="nuit-\d+".*?</li>', d[1], re.S); nb = re.search(r'class="nb">(\d+)<', d[1])
    lu = [(re.search(r"<h3>(.*?)</h3>", x, re.S), re.search(r"<p>(.*?)</p>", x, re.S), re.search(r"<b>([^<]*\d[^<]*)</b>", x)) for x in L]   # fiche par fiche : jamais le nom de l'une avec le numero de l'autre
    if not nb or int(nb[1]) != len(L) or not all(n for n, _, _ in lu): raise Absente(f"pharmaciedegarde.tn : liste de nuit incomplète à {zone}")
    R = [dict(garde="nuit", nom=texte(n[1]), zone=zone, adresse=texte(a[1]) if a else "", tel=tel(b[1])) for n, a, b in lu if b]   # sans numero, rien a recouper : pas affichee
    return R
def lire_nuit(h, j):
    rel = page_du_jour(h, j); R = []
    for g in re.findall(r'<section class="groupe" id="g-djerba-.*?</section>', h, re.S):
        zone = texte(re.search(r'class="lieu"><a[^>]*>(.*?)</a>', g, re.S)[1]).replace("Djerba ", "")
        for li in re.findall(r'<li class="ph".*?</li>', g, re.S):
            t = re.search(r'<h3 id="(nuit|garde)-\d+">(.*?)</h3>', li, re.S); n = re.search(r"<b>([^<]*\d[^<]*)</b>", li); a = re.search(r"<p>(.*?)</p>", li, re.S)
            if t and n: R.append(dict(garde="nuit" if t[1] == "nuit" else "jour", nom=texte(t[2]), zone=zone, adresse=texte(a[1]) if a else "", tel=tel(n[1])))
    return R, rel
def lire_garde(h, j):
    """djerba.com.tn : pharmacies classees « nuit », et gardes du week-end avec leurs dates."""
    t = {}; nuit = []
    for ty, c in re.findall(r'<div class="card h-100" data-type="([a-z0-9_-]+)"(.*?)itinéraire', h, re.S):
        nom, n = re.search(r'card-title">(.*?)<', c, re.S), re.search(r'dir="ltr">([^<]+)<', c)
        if nom and n:
            t[cle(texte(nom[1]))] = tel(n[1])
            if ty == "night": nuit.append((cle(texte(nom[1])), tel(n[1])))
    if len(t) < 20: raise Absente("djerba.com.tn : annuaire illisible")
    b = re.search(r'id="pharmacies_on_duty">(.*?)Pharmacies à proximité', h, re.S); g = []
    m = b and re.search(r"garde ce (\d+)-(\d+) ([A-Za-zéû]+)", b[1])
    if m:
        k = next((i for i, x in enumerate(("jan", "fe", "mar", "a[vp]", "ma[iy]", "ju?i?n", "jui?l", "a[ou]", "sep", "oct", "nov", "de")) if re.match(x, cle(m[3]))), None)
        if k is not None and k + 1 == j.month and int(m[1]) <= j.day <= int(m[2]): g = [(cle(texte(x)), t[cle(texte(x))]) for x in re.findall(r'card-title">(.*?)<', b[1], re.S) if cle(texte(x)) in t]
    return nuit, g
def concorde(p, autres):
    """Meme numero ; ou numero tronque de ses deux premiers chiffres ET meme nom complet."""
    noms = set(cle(p["nom"]).split()) - {"pharmacie", "de", "nuit"}
    return any(len(p["tel"]) == 8 and (n == p["tel"] or len(n) == 6 and p["tel"].endswith(n) and set(k.split()) == noms) for k, n in autres)
def lisible(p):
    a = re.sub(r"\s*[-,]?\s*\b(medenine|djerba|jerba|houmt souk|houmet souk|midoun)\b", "", p["adresse"], flags=re.I).strip(" ,-"); n = re.sub(r"^Pharmacie (de Nuit )?", "", p["nom"])
    return {**p, "nom": "Pharmacie " + n, "adresse": (a[:1].upper() + a[1:]) or "adresse par téléphone", "tel": bel(p["tel"])}
def pharmacies(j, a=None, b=None, local=None):
    A, rel = lire_nuit(a or lire(NUIT), j)
    if not any(p["garde"] == "nuit" for p in A) and (local or not a):   # avant 19 h 30, la page du gouvernorat ne montre que les pharmacies de jour
        A += [p for z, u in LOCALITES.items() for p in lire_local((local or (lambda u: lire(NUIT + u)))(u), j, z)]
    nuit, garde = lire_garde(b or lire(GARDE), j)
    ok = [p for p in A if concorde(p, nuit if p["garde"] == "nuit" else garde)]
    ecart = [p["nom"] for p in A if p not in ok]; autres = [k for k, n in nuit + (garde if any(p["garde"] == "jour" for p in A) else []) if not any(concorde(p, [(k, n)]) for p in A)]
    if not a: preuve(j, "pharmacies", dict(sources=[NUIT, GARDE], niveau="deux sites concordants", confirmees=ok, non_confirmees=ecart, seulement_second_site=autres))
    if not any(p["garde"] == "nuit" for p in ok): raise Absente("aucune pharmacie de nuit confirmée par les deux sites")
    return dict(liste=[lisible(p) for p in sorted(ok, key=lambda p: (p["garde"] != "nuit", p["zone"]))], source="pharmaciedegarde.tn et djerba.com.tn, numéros concordants", verifie=f"{rel:%d/%m à %H:%M}")

# --- adresses : Overture Maps (licence CDLA-Permissive), une edition par mois -----------------------------------
SEAU = "https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/"; BOITE = (10.70, 33.65, 11.10, 33.93)
def overture():
    import pyarrow.parquet as pq; from concurrent.futures import ThreadPoolExecutor
    rel = sorted(re.findall(r"<Prefix>release/([^/<]+)/<", lire(SEAU + "?list-type=2&prefix=release/&delimiter=/")))[-1]
    K = re.findall(r"<Key>([^<]+\.parquet)</Key>.*?<Size>(\d+)", lire(SEAU + f"?list-type=2&prefix=release/{rel}/theme=places/type=place/"))
    class Fichier(io.RawIOBase):
        def __init__(s, k, n): s.u, s.n, s.p = SEAU + k, n, 0
        def readable(s): return True
        def seekable(s): return True
        def tell(s): return s.p
        def seek(s, o, w=0): s.p = (0, s.p, s.n)[w] + o; return s.p
        def read(s, k=-1):
            k = s.n - s.p if k is None or k < 0 else min(k, s.n - s.p)
            if k <= 0: return b""
            for i in range(3):
                with urllib.request.urlopen(urllib.request.Request(s.u, headers={**AGENT, "Range": f"bytes={s.p}-{s.p+k-1}"}), timeout=40) as r: b = r.read()
                if len(b) == k: s.p += k; return b
            raise Absente("Overture : lecture incomplète")
    def un(a):
        p = pq.ParquetFile(Fichier(a[0], int(a[1]))); m = p.metadata; c = {m.row_group(0).column(i).path_in_schema: i for i in range(m.num_columns)}
        st = lambda i, n: m.row_group(i).column(c["bbox." + n]).statistics
        g = [i for i in range(m.num_row_groups) if st(i, "xmin").min <= BOITE[2] and st(i, "xmax").max >= BOITE[0] and st(i, "ymin").min <= BOITE[3] and st(i, "ymax").max >= BOITE[1]]
        return p.read_row_groups(g, columns=["names", "basic_category", "taxonomy", "confidence", "websites", "phones", "addresses", "operating_status", "sources", "bbox"]).to_pylist() if g else []
    with ThreadPoolExecutor(8) as ex: return rel, [x for l in ex.map(un, K) for x in l]
def sur_ile(lon, lat): return BOITE[0] <= lon <= BOITE[2] and 33.66 <= lat <= BOITE[3] and not (lon < 10.745 and lat < 33.712) and not (lon > 10.93 and lat < 33.70)
def km(a, b): return math.hypot((a[0] - b[0]) * 92.4, (a[1] - b[1]) * 111)
def village(p):
    V = {"Houmt Souk": (10.857, 33.876), "Midoun": (10.992, 33.808), "Ajim": (10.752, 33.723), "Guellala": (10.858, 33.729), "Erriadh": (10.853, 33.820), "Mezraya": (10.955, 33.845), "Aghir": (11.015, 33.757), "Mellita": (10.775, 33.862), "Sedouikech": (10.925, 33.745)}
    return min(V, key=lambda v: km(V[v], p))
RUB = {"restaurant": {"restaurant", "casual_eatery", "seafood_restaurant"}, "hotel": {"hotel", "resort", "bed_and_breakfast"}, "activite": {"museum", "historic_site", "art_gallery", "cultural_center"}}
VIDES = set("hotel hotels resort spa club beach djerba jerba thalasso thalassa and et by le la les the & by restaurant dar".split())
def meme(a, b):
    x, y = set(cle(a).split()), set(cle(b).split()); x1, y1 = x - VIDES, y - VIDES
    return (x == y) if not x1 or not y1 else x1 == y1
def adresses(L=None, page=None, ed=None):
    if L is None: ed, L = overture()
    H = []
    for i in range(1, 12):
        n = [x for x in (texte(y) for y in re.findall(r'<h5 class="text-capitalize text-bold">(.*?)<span', page or lire(f"{HOTELS}?page={i}"), re.S)) if x and x not in H]; H += n
        if page or not n: break
    if not page and len(H) < 30: raise Absente("djerba.com.tn : liste d’hôtels incomplète")
    limite = (maintenant().date() - timedelta(days=60)).isoformat(); G = defaultdict(list); R = {k: [] for k in RUB}
    for x in L:
        r = next((k for k, v in RUB.items() if x["basic_category"] in v), None); n = (x["names"] or {}).get("primary"); t = tel((x["phones"] or [""])[0])
        if r and n and len(t) == 8 and (x["phones"][0].startswith("+216")) and x["operating_status"] in (None, "open"): G[r, t].append(dict(nom=n, tel=t, conf=x["confidence"], pt=(x["bbox"]["xmin"], x["bbox"]["ymin"]), maj=max(s["update_time"] or "" for s in x["sources"] if s["dataset"] != "Overture")[:10], site=(x["websites"] or [""])[0]))
    for (r, t), l in G.items():
        if len({tuple(sorted(set(cle(x["nom"]).split()) - VIDES)) for x in l}) > 1: continue
        b = max(l, key=lambda x: (x["maj"], x["conf"]))
        if b["conf"] < .85 or b["maj"] < limite or max(km(b["pt"], x["pt"]) for x in l) > 1 or not sur_ile(*b["pt"]): continue
        s2 = r == "hotel" and any(meme(b["nom"], h) for h in H)
        R[r].append(dict(nom=re.sub(r"\s*-?\s*[\u0600-\u06ff][\u0600-\u06ff\s]*$", "", re.sub(r"\s+", " ", b["nom"])).strip(), lieu=village(b["pt"]), tel=bel(t), gps=[round(b["pt"][0], 5), round(b["pt"][1], 5)], site=b["site"], maj=b["maj"], sources=["Overture Maps"] + (["djerba.com.tn"] if s2 else []), confirme=bool(s2)))
    for r in R: R[r].sort(key=lambda x: cle(x["nom"]))
    return dict(edition=ed, releve=maintenant().date().isoformat(), **R)
def valider():
    p = DON / "a-valider.csv"
    if not p.exists(): return set()
    with p.open(encoding="utf-8-sig", newline="") as f: return {(r["rubrique"], tel(r["tel"])) for r in csv.DictReader(f, delimiter=";") if cle(r.get("ok") or "") in ("oui", "ok", "x")}
def ecrire_adresses(d):
    (DON / "adresses.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), "utf-8"); v = valider()
    with (DON / "a-valider.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";"); w.writerow(["ok", "rubrique", "nom", "village", "tel", "site", "carte"])
        for r in RUB:
            for x in d[r]:
                if not x["confirme"]: w.writerow(["oui" if (r, tel(x["tel"])) in v else "", r, x["nom"], x["lieu"], x["tel"], x["site"], f"https://www.google.com/maps?q={x['gps'][1]},{x['gps'][0]}"])
def adresse(rubrique, j):
    p = DON / "adresses.json"
    if not p.exists(): raise Absente("catalogue d’adresses absent : lancer « collecte.py adresses »")
    d = json.loads(p.read_text("utf-8")); v = valider()
    if d["releve"] < (j - timedelta(days=45)).isoformat(): raise Absente("catalogue d’adresses de plus de 45 jours")
    L = [x for x in d.get(rubrique, []) if x["confirme"] or (rubrique, tel(x["tel"])) in v]
    if not L: raise Absente(f"aucune adresse « {rubrique} » confirmée deux fois : écris « oui » dans a-valider.csv")
    x = L[j.toordinal() % len(L)]; m = date.fromisoformat(d["releve"])
    return dict(**x, rubrique=rubrique, credit=f"Sources : {', '.join(x['sources'])}{'' if x['confirme'] else ', vérifié par Visit Djerba'}, {MOIS[m.month-1]} {m.year}")
if __name__ == "__main__":
    if sys.argv[1:] != ["adresses"]: sys.exit(__doc__)
    d = adresses(); ecrire_adresses(d); print("Overture", d["edition"], {r: f"{len(d[r])} dont {sum(x['confirme'] for x in d[r])} confirmées par deux sources" for r in RUB})
