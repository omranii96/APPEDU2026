"""Stories utiles : bac, aujourd'hui, vols modifies, vigilance, cinema du soir, semaine pratique, idees. Ne publie rien (voir ../publier.py utile).
python3 utile.py            choisit les rubriques de l'heure (table HEURES) ; python3 utile.py bac vols ... pour en nommer
Regle : chaque donnee a une duree de vie (PEREMPTION). Absente, trop vieille ou douteuse, la rubrique saute. Jamais de numero de telephone de reservation. Fond : vraies photos de Djerba."""
import csv, html, json, re, subprocess, sys, tempfile, urllib.parse
from datetime import date, datetime, timedelta
from pathlib import Path
import collecte as C, sources as Q, style as Y, taux as X
from modeles import JOURS, MOIS, bloc, date_fr, e
ICI = Path(__file__).resolve().parent; Absente = Q.Absente; PH = ICI / "photos-libres"; LIEUX = ICI.parents[2] / "media/prive/sources-2027/lieux"   # photos des lieux, depot prive
PEREMPTION = dict(bac=timedelta(minutes=30), mer=timedelta(hours=24), euro=timedelta(days=5))   # age maximal de l'observation au moment du dessin
HEURES = {8: ("alerte", "aujourdhui"), 10: ("bac", "change"), 11: ("vols", "semaine", "idees", "question", "pepite"), 16: ("alerte", "bac-soir", "euros"), 17: ("cesoir",)}
def h(x): return re.sub(r"^0?(\d+):(\d\d)$", lambda m: m[1] + " h" + ("" if m[2] == "00" else " " + m[2]), x)
def texte(brut): return [x.strip() for x in html.unescape(re.sub("<[^>]+>", "\n", re.sub(r"(?s)<(script|style|head|svg).*?</\1>", " ", brut))).split("\n") if x.strip()]
def lire(url):
    b = Q.lire(url); return b.decode("utf-8", "replace") if isinstance(b, bytes) else b
# --- donnees ---------------------------------------------------------------------------------------------------
def bac(n, lire=lire):
    """Attente aux deux embarcaderes, donnee par les voyageurs sur place (rntt.tn). Chaque cote saute s'il a plus de 30 minutes."""
    R = []
    for cote, nom, sens in (("ajim", "Quitter Djerba", "depuis Ajim"), ("jorf", "Venir à Djerba", "depuis Jorf")):
        try:
            b = json.loads(lire(f"https://api2.rntt.tn/bac/{cote}")); vu = datetime.fromtimestamp(float(b["update_date"]) / 1000, Q.TUNIS)
            if not timedelta(minutes=-2) <= n - vu <= PEREMPTION["bac"]: raise Absente(f"dernière observation à {vu:%H:%M le %d/%m}")
            w = json.loads(lire("https://api2.rntt.tn/waiting?" + urllib.parse.urlencode(dict(lat=b["lat"], lng=b["long"], nbbacs=b["nb_bac_in_service"], side=cote)))); m = int(w["hours"]) * 60 + int(w["minutes"])
            if not 0 <= m <= 600 or not 0 <= int(w["cars"]) <= 1000: raise Absente("valeurs impossibles")
            R.append(dict(nom=nom, sens=sens, minutes=m, voitures=int(w["cars"]), vu=vu, bacs=int(b["nb_bac_in_service"])))
        except (Absente, KeyError, ValueError, TypeError) as x: print("  bac", cote, "sauté :", x)
    if not R: raise Absente("aucune observation du bac de moins de 30 minutes")
    return R
def r_bac_soir(n):
    if max(b["minutes"] for b in bac(n)) < 60: raise Absente("moins d'une heure d'attente : la story du matin suffit")
    return r_bac(n)
def duree(m):
    """Arrondi a 10 minutes : l'estimation n'est pas plus precise."""
    m = round(m / 10) * 10
    return "Moins de 10 min" if m < 10 else f"{m} min" if m < 60 else f"{m // 60} h" + (f" {m % 60:02d}" if m % 60 else "")
MER_RANG = ("Belle", "Calme", "Ridée", "Peu agitée", "Agitée", "Houleuse", "Très agitée", "Forte", "Très forte", "Grosse", "Très grosse")
def mer(j, lire=lire):
    """Zone cotiere de Djerba, Institut national de la meteorologie : le pire du matin et de l'apres-midi."""
    V = []
    for ech in (177, 176):
        d = json.loads(lire(f"https://www.meteo.tn/prevision_marine_cote/{j:%d%m%Y}/{ech}/785"))["data"]
        for x in d.get("0") or []:
            if x.get("datePrevision", "")[:10] != str(j) or (x.get("zonemarine") or {}).get("intituleFr") != "Djerba": raise Absente("bulletin marin d'une autre date ou d'une autre zone")
            maj = datetime.fromisoformat(d["updatedDateCote"]).replace(tzinfo=Q.TUNIS)
            if datetime.now(Q.TUNIS) - maj > PEREMPTION["mer"] and j == datetime.now(Q.TUNIS).date(): raise Absente(f"bulletin marin du {maj:%d/%m à %H:%M}")
            V.append(x)
    if not V: raise Absente("pas de bulletin marin pour Djerba")
    E = [x[k]["intituleFr"].strip().capitalize() for x in V for k in ("mer_etat_1", "mer_etat_2") if x.get(k)]
    if not E or set(E) - set(MER_RANG): raise Absente(f"état de la mer inconnu : {E}")
    H = [float(x[k]) for x in V for k in ("vague_h_siginificatif_1", "vague_h_siginificatif_2") if x.get(k)]
    if not H: raise Absente("hauteur des vagues absente")
    return dict(etat=max(E, key=MER_RANG.index), vagues=max(H), avis=sorted({x["status"] for x in V if (x.get("status") or "Neant").lower() not in ("neant", "néant")}))
def vigilance(n, brut=None):
    """Couleur de Medenine, dont depend Djerba. None si vert. La duree de validite publiee fait foi."""
    t = brut or lire("https://www.meteo.tn/fr/vigilance-meterologique"); L = " ".join(texte(t)); m = re.search(r"Validité (\d{4}-\d\d-\d\d \d\d:\d\d)", L); s = re.search(r'(?s)drupal-settings-json">(.*?)</script>', t)
    if not m or not s: raise Absente("carte de vigilance illisible")
    fin = datetime.fromisoformat(m[1]).replace(tzinfo=Q.TUNIS)
    if fin <= n: raise Absente("carte de vigilance expirée")
    Z = [z for z in json.loads(json.loads(s[1])["vigilance"]["libraryscripts"]["states"]).values() if isinstance(z, dict) and z.get("url", "").endswith("/222")]
    if len(Z) != 1: raise Absente("Médenine absente de la carte de vigilance")
    c = Z[0]["color"].lstrip("#"); r, v, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    if v > r: return None
    import base64; p = Z[0].get("pictogramme") or ""; k = re.search(r"<title>(.*?)</title>", base64.b64decode(p.split(",", 1)[1] + "==").decode("utf-8", "replace")) if "," in p else None
    return dict(niveau="Jaune" if v >= 200 else "Orange" if v >= 90 else "Rouge", quoi=k[1].strip().capitalize() if k else "", fin=fin)
def euro(j, brut=None):
    t = " ".join(texte(brut or lire("https://www.bct.gov.tn/bct/siteprod/index.jsp"))); m = re.search(r"COURS MOYENS DES DEVISES\s+(\d\d)/(\d\d)/(\d{4}).{0,400}?EUR:\s+1\s+(\d,\d{3,4})", t)
    if not m: raise Absente("cours de l'euro illisible")
    d = date(int(m[3]), int(m[2]), int(m[1])); v = float(m[4].replace(",", "."))
    if not timedelta(0) <= j - d <= PEREMPTION["euro"] or not 2.5 < v < 5: raise Absente(f"cours du {d:%d/%m} écarté")
    return dict(valeur=f"{v:.2f}".replace(".", ","), jour=d)
def cinema(j, brut=None):
    """Les seances d'un jour a L'Agora et au Cinematdour. Une seance complete ne sort jamais."""
    L = texte(brut or lire("https://www.lagoradjerba.tn/seances")); jour = lu = None; S = []; T = [i for i, x in enumerate(L) if re.fullmatch(r"\d\d:\d\d", x)]
    if not T: raise Absente("programme du cinéma illisible")
    for i, x in enumerate(L):
        if x.lower() in JOURS and i + 3 < len(L) and L[i + 2].isdigit() and L[i + 3].lower() in MOIS: jour = (int(L[i + 2]), MOIS.index(L[i + 3].lower()) + 1); lu = lu or jour == (j.day, j.month)
        if re.fullmatch(r"\d\d:\d\d", x) and jour == (j.day, j.month):
            B = L[i + 1:next((k for k in T if k > i), i + 16)][:15]
            if "Salle :" not in B or any("complet" in y.lower() for y in B) or not any("place" in y for y in B): continue
            titre = next((y for y in B[B.index("Salle :") + 2:] if not re.search(r"[\u0600-\u06ff]|^(Tout public|Nouveauté|VO|VF|VOST\w*|3D|-?\d+ ?ans|Avant-première|Interdit.*|Déconseillé.*)$", y)), None)
            if titre: S.append(dict(heure=x, titre=titre, lieu="L’Agora" if "agora" in B[B.index("Salle :") + 1].lower() else B[B.index("Salle :") + 1]))
    if not lu: raise Absente("pas de séance annoncée pour cette date")
    return S
def agenda(a, b):
    """Les sorties sures de veille/agenda.csv, page du lieu ouverte. Ni complet, ni a confirmer."""
    R = []
    for r in csv.DictReader((ICI.parent / "veille/agenda.csv").open(encoding="utf-8")):
        if r["statut"] != "sûr" or r["lecture"] != "page ouverte" or r["type"] not in ("soirée", "concert", "évènement", "spectacle", "cinéma", "sport", "fête"): continue
        try: d, f = date.fromisoformat(r["date_debut"]), date.fromisoformat(r["date_fin"] or r["date_debut"])
        except ValueError: continue
        if d <= b and f >= a and not (r["titre"].startswith("Réveillon") and a > d): R.append(dict(r, jour=max(d, a)))
    return sorted(R, key=lambda r: r["jour"])
MARCHES = {0: ("Houmt Souk", "toute la matinée"), 3: ("Houmt Souk", "toute la matinée"), 4: ("Midoun", "toute la matinée")}
FERMES = {0: "Djerba Explore et l’huilerie Fsili", 4: "Le fort et le musée de Houmt Souk", 5: "La Ghriba"}
# --- dessin ----------------------------------------------------------------------------------------------------
def ligne(g, sous, d, taille=52, haut=0): return f'<div style="display:flex;align-items:center;justify-content:space-between;gap:30px;border-top:2px solid {Y.I}38;padding:{haut or 24}px 0"><div style="min-width:0"><b style="display:block;font-weight:700;font-size:44px;line-height:1.14">{e(g)}</b>' + (f'<span style="display:block;font-size:35px;line-height:1.25;margin-top:5px">{e(sous)}</span>' if sous else "") + f'</div><b style="font-weight:700;font-size:{taille}px;color:{Y.J};white-space:nowrap;text-align:right">{e(d)}</b></div>'
def carte(ph, petit, grand, lignes, pied="", pose=""):
    """Texte ancre en bas, vraie photo sur tout le reste : jamais de grand vide."""
    f, cadre = ph; s2 = min(124, int(930 / (.66 * len(grand)))); haut = 262 + sum(212 if "font-size:72px" in l else 152 if "display:block;font-size:35px" in l else 116 for l in lignes) + (110 if pied else 0); p = 1920 - 312 - haut
    return Y.page(Y.photo(LIEUX / f[2:] if f.startswith("l:") else PH / f, cadre, f"left:0;right:0;top:0;height:{p + 190}px") + f'<div class=a style="left:0;right:0;top:0;height:{p + 192}px;background:radial-gradient(ellipse 620px 480px at 100% 330px,{Y.N}B0,{Y.N}00),linear-gradient({Y.N}00 {100 * max(0, p - 230) // (p + 190)}%,{Y.N}CC {100 * p // (p + 190)}%,{Y.N} 100%)"></div>' + Y.logo("right:68px;top:258px", 128)
        + (f'<img class=a src="file://{MASCOTTE}/{pose}.png" style="right:30px;top:{p - 478}px;height:530px;-webkit-mask:linear-gradient(#000 74%,#0000 97%)">' if pose and p > 920 else "")
        + f'<div class=a style="left:68px;right:68px;bottom:312px;color:{Y.I}"><div class=g style="font-size:72px;text-shadow:0 0 26px {Y.N}">{Y.virgule(e(petit), Y.R, 72)}</div><div class=k style="font-size:{s2}px;color:{Y.J};margin-top:4px;line-height:.95">{e(grand)}</div><div style="margin-top:34px;border-bottom:2px solid {Y.I}38">{"".join(lignes)}</div>'
        + (f'<p style="margin:26px 0 0;font-size:35px;line-height:1.3;text-wrap:pretty">{e(pied)}</p>' if pied else "") + "</div>", Y.N)
def r_bac(n):
    B = bac(n); vu = min(b["vu"] for b in B)
    return carte(("bac.jpg", "38% 60%"), "Le bac d’Ajim,", f"à {h(f'{vu:%H:%M}')}", [ligne(b["nom"], f'{b["sens"]}, {b["voitures"]} voiture{"s" if b["voitures"] > 1 else ""} en attente', duree(b["minutes"]), 72 if b["minutes"] >= 5 else 46, 40) for b in B], "Attente estimée d’après les voyageurs sur place. Elle change vite : regarde l’heure en haut avant de prendre la route.")
def r_aujourdhui(n):
    j = n.date(); w = j.weekday(); L = []
    if j < date(2026, 12, 31): raise Absente("commence le 31 décembre, après les stories du réveillon")
    L.append(ligne("Le marché", MARCHES[w][1], MARCHES[w][0]) if w in MARCHES else ligne("La criée aux poissons", "vers 9 h, au marché central", "Houmt Souk"))
    try: m = mer(j); L.append(ligne("La mer", f"vagues jusqu’à {m['vagues']:.1f} m".replace(".", ","), m["etat"]))
    except Exception as x: print("  mer sautée :", x)
    if w in FERMES: L.append(ligne("Fermé aujourd’hui", FERMES[w], ""))
    L.append(ligne("Coucher du soleil", "", Q.soleil(j)))
    if len(L) < 3: raise Absente("pas assez d'informations sûres")
    return carte((("c047.jpg", "50% 60%"), ("c046.jpg", "50% 55%"), ("c056.jpg", "50% 60%"), ("c145.jpg", "50% 55%"))[j.toordinal() % 4], "Djerba,", "aujourd’hui", L, f"{date_fr(j).capitalize()}.")
def r_alerte(n):
    v = vigilance(n); L = []
    try: m = mer(n.date())
    except Exception as x: print("  mer sautée :", x); m = None
    if not v and not (m and m["avis"]): raise Absente("pas d'alerte pour Djerba : rien à dire")
    if v: L.append(ligne(f"Vigilance {v['niveau'].lower()}", "gouvernorat de Médenine, dont Djerba", v["quoi"] or v["niveau"], 48)); L.append(ligne("Jusqu’au", "", f"{date_fr(v['fin'].date())}, {h(f'{v['fin']:%H:%M}')}", 40))
    if m: L.append(ligne("La mer", f"vagues jusqu’à {m['vagues']:.1f} m".replace(".", ","), m["etat"]))
    return carte(("c136.jpg", "50% 50%"), "Attention,", "météo", L, "Avant une sortie en mer ou le bac, demande sur place si les départs sont maintenus. Urgence en mer ou à terre : 198.")
def r_vols(n):
    j = n.date(); L = []
    for sens, mot in (("arrivees", "de"), ("departs", "vers")):
        try: V = C.vols(j, sens)["vols"]
        except Absente as x: print("  vols", sens, "sautés :", x); continue
        for v in V:
            p = re.search(r"(\d\d):(\d\d)", v["statut"]); prevu = int(v["heure"][:2]) * 60 + int(v["heure"][3:]); ret = (int(p[1]) * 60 + int(p[2]) - prevu) % 1440 if p else 0
            if v["heure"] < f"{n:%H:%M}" and not (p and p[0] > f"{n:%H:%M}") or not (v["statut"] == "Annulé" or ret >= 30): continue
            L.append((v["heure"], ligne(f'{mot.capitalize()} {v["ville"]}', f'{v["compagnie"]}, {v["vol"]}, prévu à {h(v["heure"])}', "Annulé" if v["statut"] == "Annulé" else h(p[0]), 50)))
    if not L: raise Absente("aucun vol annulé ni retardé de 30 minutes ou plus")
    return carte(("c041.jpg", "50% 60%"), "Les vols,", "ce qui change", [x for _, x in sorted(L)[:5]], f"Relevé à {h(f'{n:%H:%M}')}, aéroport de Djerba. Vérifie toujours auprès de ta compagnie.", "annule" if all("Annulé" in x for _, x in L[:5]) else "retard")
def r_cesoir(n):
    """Un seul lieu par story (regle du proprietaire) : ici les films de L'Agora. Les soirees ont chacune leur story, par la veille des sorties."""
    P = {}
    for s in cinema(n.date()):
        if s["lieu"] == "L’Agora" and s["heure"] >= max("18:00", f"{n + timedelta(minutes=30):%H:%M}"): P.setdefault(s["titre"], []).append(h(s["heure"]))
    if not P: raise Absente("aucune séance avec des places ce soir")
    return carte(("c066.jpg", "50% 60%"), "Au cinéma,", "ce soir", [ligne(t, "", " · ".join(H[:3]), 46) for t, H in list(P.items())[:5]], "À L’Agora Djerba, à Houmt Souk. Il restait des places à notre passage.")
def r_semaine(n):
    j = n.date(); L = [ligne("Marché de Houmt Souk", "le matin", "Lundi, jeudi", 44), ligne("Marché de Midoun", "le matin", "Vendredi", 44)]; pied = ""
    try: x = euro(j); L.insert(0, ligne("1 euro", "cours moyen de la Banque centrale", f"{x['valeur']} dinars", 60)); pied = f"Cours du {date_fr(x['jour'])}. Chaque bureau de change affiche le sien."
    except Exception as x: print("  euro sauté :", x)
    d = next((j + timedelta(days=k) for k in range(7) if (j + timedelta(days=k)).weekday() == 6 and (j + timedelta(days=k)).day <= 7), None)
    if d: L.append(ligne("Musées gratuits", "Tunisiens et résidents seulement", "Dimanche", 44))
    L += [ligne("Fermés", "Djerba Explore et l’huilerie Fsili", "Lundi", 44), ligne("Fermés", "le fort et le musée de Houmt Souk", "Vendredi", 44)]
    return carte(("c079.jpg", "50% 60%"), "La semaine,", "pratique", L[:6], pied)
def r_idees(n):
    j = n.date(); T = json.loads((ICI / "donnees/idees.json").read_text("utf-8")); k = {2: "enfants", 5: "gratuit"}.get(j.weekday())
    try: c = Q.meteo(j)["ciel"] in ("pluie", "orage")
    except Exception: c = False
    L = T["abri" if c else k]; f = L[j.toordinal() // 7 % len(L)]
    return carte((f["photo"], "50% 55%"), f["petit"], f["grand"], [ligne(a, b, d, 40) for a, b, d in f["lignes"] if not (d.startswith("Sauf ") and JOURS[j.weekday()] in d)], f.get("pied", ""))
def r_question(n):
    """Jeudi et dimanche : une vraie question de voyageur, la reponse vient de nos guides verifies. « fin » : date apres laquelle un prix ne sort plus."""
    j = n.date(); L = json.loads((ICI / "donnees/idees.json").read_text("utf-8"))["questions"]; f = L[(j.toordinal() // 7 * 2 + (j.weekday() == 3)) % len(L)]
    if str(j) > f.get("fin", "9999"): raise Absente("prix trop ancien, à revérifier")
    if not (LIEUX / f["photo"][2:]).exists(): raise Absente("photo du dépôt privé absente")
    return carte((f["photo"], "50% 50%"), f["petit"], f["grand"], [ligne(a, b, d, 40) for a, b, d in f["lignes"]], f["pied"])
def r_pepite(n):
    """Mardi et vendredi : places paires le mardi, un lieu ; places impaires le vendredi, une activite. Le fort et Fadhloun ferment le vendredi."""
    j = n.date(); L = json.loads((ICI / "donnees/idees.json").read_text("utf-8"))["pepites"]; f = L[(j.toordinal() // 7 * 2 + (j.weekday() == 4)) % len(L)]
    if str(j) > f.get("fin", "9999"): raise Absente("horaires ou prix trop anciens, à revérifier")
    if not (LIEUX / f["photo"][2:]).exists(): raise Absente("photo du dépôt privé absente")
    return carte((f["photo"], f["cadre"]), f["petit"], f["grand"], [ligne(a, b, d, 40) for a, b, d in f["lignes"]], f["pied"])
MASCOTTE = ICI.parent / "charte-v2/mascotte"; DRAPEAUX = ICI.parent / "charte-v2/drapeaux"
def nb(v, d=3): return f"{v:.{d}f}".replace(".", ",")
def releve(n, jour): return f"{date_fr(jour).capitalize()}" + (f", relevé à {h(f'{n:%H:%M}')}" if jour == n.date() else ", derniers cours affichés")
def fond_change(ph, cadre): return Y.photo(LIEUX / ph, cadre, "left:0;right:0;top:0;height:760px") + f'<div class=a style="left:0;right:0;top:0;height:762px;background:linear-gradient({Y.N}66,{Y.N}B8 35%,{Y.N}E6 60%,{Y.N} 80%)"></div>' + Y.logo("right:64px;top:252px", 128)
def r_change(n):
    """Devise, achat, vente : la mascotte montre le tableau. Dates, cours et devises viennent de taux.py, jamais de ce fichier."""
    T = X.tableau(n.date()); z = min(78, 704 // len(T))
    tete = f'<div style="display:grid;grid-template-columns:1fr 200px 200px;align-items:end;padding:0 24px 14px 0;font-size:30px;font-weight:700;line-height:1.05"><span>Devise<br><i>Currency</i></span><span style="text-align:right;color:{Y.J}">Achat<br><i>Buy</i></span><span style="text-align:right">Vente<br><i>Sell</i></span></div>'
    L = "".join(f'<div style="display:grid;grid-template-columns:58px 1fr 200px 200px;align-items:center;height:{z}px;padding-right:24px;border-top:2px solid {Y.I}30"><img src="file://{DRAPEAUX}/{r["drapeau"]}.svg" style="width:42px;height:42px"><span style="font-size:33px;white-space:nowrap"><b style="font-weight:700">{f"{r['unite']:,}".replace(",", " ")} {r["code"]}</b> <span style="font-size:28px;opacity:.82">{e(r["nom"])}</span></span><b class=n style="color:{Y.J}">{nb(r["achat"])}</b><b class=n>{nb(r["vente"])}</b></div>' for r in T)
    return Y.page(fond_change("holiday-bracelets.jpg", "50% 50%") + f'<style>.n{{font-weight:700;font-size:38px;text-align:right;font-variant-numeric:tabular-nums}}i{{font-style:normal;font-weight:500;font-size:25px;color:{Y.I};opacity:.8}}</style>'
        + f'<div class=a style="left:64px;right:64px;top:262px;color:{Y.I}"><div class=g style="font-size:76px">{Y.virgule("Le change,", Y.R, 76)}</div><div class=k style="font-size:112px;color:{Y.J};margin-top:4px">du jour</div><p style="margin:16px 0 26px;font-size:31px">{releve(n, T[0]["jour"])}<br><span style="font-size:27px;opacity:.82">En dinars tunisiens / In Tunisian dinars</span></p>{tete}{L}</div>'
        + f'<img class=a src="file://{MASCOTTE}/montre.png" style="right:6px;bottom:0;height:405px"><div class=a style="left:64px;width:620px;bottom:300px;color:{Y.I}"><p style="margin:0;font-size:34px;line-height:1.25;font-weight:700;text-wrap:balance">Tu donnes des euros ? Regarde la colonne Achat.</p><p style="margin:8px 0 0;font-size:28px;line-height:1.25;opacity:.85">Exchanging euros? Check the Buy column.</p><p style="margin:14px 0 0;font-size:24px;opacity:.7">Cours indicatifs / Indicative rates</p></div>', Y.N)
def r_euros(n):
    """Mardi et samedi : ce que valent quelques billets, au cours d'achat du jour, arrondi au dinar."""
    T = X.tableau(n.date()); a = T[0]["achat"]
    L = "".join(f'<div style="display:grid;grid-template-columns:260px 1fr auto;align-items:center;height:134px;border-top:2px solid {Y.I}30"><b style="font-weight:700;font-size:58px">{m} €</b><span style="font-size:30px;opacity:.75">environ</span><b style="font-weight:700;font-size:62px;color:{Y.J};text-align:right">{f"{round(m * a):,}".replace(",", " ")} dinars</b></div>' for m in (10, 20, 50, 100, 200, 500))
    return Y.page(fond_change("holiday-bracelets.jpg", "50% 50%") + f'<div class=a style="left:64px;right:64px;top:262px;color:{Y.I}"><div class=g style="font-size:76px">Combien valent</div><div class=k style="font-size:112px;color:{Y.J};margin-top:4px">tes euros ?</div><p style="margin:16px 0 34px;font-size:31px">What are your euros worth?<br><span style="font-size:27px;opacity:.82">{releve(n, T[0]["jour"])}</span></p>{L}</div>'
        + f'<img class=a src="file://{MASCOTTE}/accueille.png" style="right:14px;bottom:0;height:455px"><div class=a style="left:64px;width:400px;bottom:300px;color:{Y.I}"><p style="margin:0;font-size:32px;line-height:1.3;font-weight:700;text-wrap:balance">Garde ton reçu de change jusqu’au départ.</p><p style="margin:8px 0 0;font-size:27px;line-height:1.3;opacity:.85">Keep your exchange receipt until you leave.</p></div>', Y.N)
R = {"change": r_change, "euros": r_euros, "pepite": r_pepite, "question": r_question, "bac": r_bac, "bac-soir": r_bac_soir, "aujourdhui": r_aujourdhui, "alerte": r_alerte, "vols": r_vols, "cesoir": r_cesoir, "semaine": r_semaine, "idees": r_idees}
JOUR = {"semaine": (0,), "idees": (2, 5), "question": (3, 6), "pepite": (1, 4), "euros": (1, 5)}   # rubriques hebdomadaires : seulement ces jours-la (lundi = 0)
def main(voulues=()):
    n = datetime.now(Q.TUNIS); N = [x for x in (voulues or HEURES.get(n.hour, ())) if voulues or n.date().weekday() in JOUR.get(x, range(7))]
    out = ICI / "sortie" / f"{n.date()}-stories"; out.mkdir(parents=True, exist_ok=True)
    for x in N: (out / f"utile-{x}.jpg").unlink(missing_ok=True)
    with tempfile.TemporaryDirectory() as t:
        F = 0
        for x in N:
            try: Path(t, f"utile-{x}.html").write_text(R[x](n), "utf-8"); F += 1
            except Exception as k: print("  sautée :", x, "—", k)
        if F: subprocess.run(["node", str(ICI / "rendu.js"), t, str(out)], check=True)
    print("Stories utiles :", *[str(f) for x in N if (f := out / f"utile-{x}.jpg").exists()] or ["aucune maintenant"]); return 0
if __name__ == "__main__":
    if set(sys.argv[1:]) - set(R): sys.exit("nom inconnu : " + " ".join(sys.argv[1:]))
    sys.exit(main(sys.argv[1:]))
