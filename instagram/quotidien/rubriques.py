"""Les stories a heure fixe du proprietaire (29/12/2026), francais et anglais, un gabarit par rubrique, avec la mascotte. Ne publie rien (voir ../publier.py utile).
python3 rubriques.py meteo            7 h      meteo de Djerba, Tunis, Tozeur et Douz, mer, vent, UV, coucher du soleil
python3 rubriques.py meteo-semaine    9 h      python3 rubriques.py meteo-demain   20 h
python3 rubriques.py vols-djerba vols-tunis    0 h 02 et 0 h 36, les vols du jour qui commence
python3 rubriques.py garde            7 h 40   dimanches et jours feries seulement
python3 rubriques.py ce-soir          16 h 30  python3 rubriques.py week-end     13 h 30, le jeudi
python3 rubriques.py devises          8 h 30    devise, achat, vente ; python3 rubriques.py euros : mardi et samedi
python3 rubriques.py pharmacies       18 h     python3 rubriques.py alerte       a chaque passage, ne sort que s'il y a une alerte
Une donnee absente ou perimee fait sauter sa ligne, ou la rubrique. Rien d'important dans les 250 px du haut ni les 300 px du bas (boutons d'Instagram) : la mascotte peut y deborder."""
import json, subprocess, sys, tempfile
from datetime import date, datetime, timedelta
from pathlib import Path
import carrousel as K, collecte as C, fonds as F, habit as H_, modeles as M, sources as Q, style as Y, taux as X, utile as U
from modeles import date_fr, e
ICI = Path(__file__).resolve().parent; Absente = Q.Absente; MASC = Y.V2 / "mascotte"
JOURS_EN = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(); MOIS_EN = "January February March April May June July August September October November December".split()
CIEL_EN = {"soleil": "Sunny", "eclaircies": "Sunny spells", "nuages": "Cloudy", "pluie": "Some rain", "orage": "Storms possible", "brouillard": "Mist"}
MER_EN = {"Belle": "Very calm", "Calme": "Calm", "Ridée": "Rippled", "Peu agitée": "Slight", "Agitée": "Moderate", "Houleuse": "Swell", "Très agitée": "Rough", "Forte": "Very rough", "Très forte": "High", "Grosse": "Very high", "Très grosse": "Phenomenal"}
UV = ((2, "Faible", "Low"), (5, "Modéré", "Moderate"), (7, "Fort", "High"), (10, "Très fort", "Very high"), (99, "Extrême", "Extreme"))
def date_en(j): return f"{JOURS_EN[j.weekday()]}, {MOIS_EN[j.month - 1]} {j.day}"
def mascotte(nom, st, w):
    """L'image officielle fournie par le proprietaire, jamais redessinee. Absente : la story sort sans elle."""
    f = MASC / f"{nom}.png"; return f'<img class=a src="file://{f}" style="width:{w}px;{st}">' if f.exists() else ""
def gabarit(fr, en, j, corps, fin=1300, rub="meteo", masc="salue", mst="right:26px;bottom:0", mw=300, pied=("", ""), cadre="50% 50%"):
    """Commun a toutes (habit.py) : logo, titre francais, titre anglais et date au centre, le corps a partir de 640 px, mascotte en bas a droite. « fin » : la ou le texte s'arrete et ou la photo reprend ses couleurs."""
    return Y.page(H_.decor(F.du_jour(rub, j), fin, cadre) + H_.tete(fr, en, f"{date_fr(j).capitalize()} · {date_en(j)}") + U.bloc(corps, f"left:60px;right:60px;top:640px;color:{Y.I}")
        + (U.bloc(f'<b style="font-weight:700">{e(pied[0])}</b><br>{e(pied[1])}', f"left:60px;width:660px;bottom:312px;color:{Y.I};font-size:29px;line-height:1.3") if pied[0] else "") + mascotte(masc, mst, mw), Y.N)
def bi(fr, en, z=34): return f'<b style="font-weight:700;font-size:{z}px">{e(fr)}</b><span style="font-size:{z * .82:.0f}px"> · {e(en)}</span>'
# --- meteo -----------------------------------------------------------------------------------------------------
def uv(j, brut):
    """Indice UV maximal par ciel degage, meme prevision que la meteo."""
    V = [x["data"]["instant"]["details"].get("ultraviolet_index_clear_sky") for x in json.loads(brut)["properties"]["timeseries"] if datetime.fromisoformat(x["time"].replace("Z", "+00:00")).astimezone(Q.TUNIS).date() == j]
    V = [v for v in V if v is not None]
    if len(V) < 6: raise Absente("indice UV incomplet")
    m = round(max(V)); return (m, *next(x[1:] for x in UV if m <= x[0]))
def d_meteo(n, j=None):
    j = j or n.date(); brut = U.lire(f"https://api.met.no/weatherapi/locationforecast/2.0/complete?lat={Q.LAT}&lon={Q.LON}"); d = dict(meteo=Q.meteo(j, brut), ailleurs={v: X[0] for v, X in Q.ailleurs(j).items()})
    for k, f in (("uv", lambda: uv(j, brut)), ("mer", lambda: U.mer(j))):
        try: d[k] = f()
        except Exception as x: print("  ", k, "sauté :", x)
    return d
def ciel(rub, c): return rub if c in Y.BEAU else "gris"   # une photo de ciel bleu un jour de pluie mentirait
def r_meteo(n, d=None, plus=0):
    j = n.date() + timedelta(days=plus); d = d or d_meteo(n, j); m = d["meteo"]; vent = dict(m["infos"])["Vent"].split(",")[0]
    bas = min(x["temp"] for x in m["moments"]) if m["moments"] else None; cie = lambda c, z: f'<div style="position:relative;width:{z}px;height:{z}px;flex:none">{Y.ciel(c, z, "left:0;top:0", Y.I)}</div>'
    case = lambda f, a, v: f'<div style="flex:1 1 auto"><div style="font-size:27px;font-weight:700;white-space:nowrap">{e(f)}</div><div style="font-size:23px;white-space:nowrap">{e(a)}</div><div style="font-weight:700;font-size:38px;margin-top:5px;white-space:nowrap">{e(v)}</div></div>'
    L = [("Lever", "Sunrise", Q.soleil(j, True)), ("Coucher", "Sunset", Q.soleil(j)), ("Vent", "Wind", vent)] + ([("UV " + d["uv"][1].lower(), d["uv"][2], f'{d["uv"][0]}')] if "uv" in d else [])
    mer = f'<div class=f style="padding:16px 0 15px;font-size:31px;display:flex;justify-content:space-between"><span><b style="font-weight:700">Mer {e(d["mer"]["etat"].lower())}</b> · Sea: {MER_EN[d["mer"]["etat"]].lower()}</span><b style="font-weight:700">{f"{d['mer']['vagues']:.1f}".replace(".", ",")} m</b></div>' if "mer" in d else ""
    ville = lambda v, c, t: f'<div style="display:flex;align-items:center;gap:12px"><b style="font-size:34px;font-weight:700">{e(v)}</b>{cie(c, 60)}<b style="font-size:42px;font-weight:700">{t}°</b></div>'
    bande = (f'<div style="display:flex;align-items:center;gap:22px;padding-bottom:20px"><b style="font:700 124px/.9 A;letter-spacing:-.04em">{j.day}</b><div style="font-size:32px;line-height:1.16"><b style="font-weight:700;color:{Y.J}">{M.JOURS[j.weekday()].capitalize()}</b><br>{M.MOIS[j.month - 1]} {j.year}<br><span style="font-size:25px">{JOURS_EN[j.weekday()]}, {MOIS_EN[j.month - 1]} {j.day}</span></div><div style="margin-left:auto;display:flex;align-items:center;gap:10px">{cie(m["ciel"], 116)}<b style="font:700 136px/.9 A;letter-spacing:-.05em;color:{Y.J}">{m["max"]}°</b></div></div>'
        f'<div class=f style="display:flex;justify-content:space-between;align-items:baseline;padding:14px 0 13px;font-size:33px"><span><b style="font-weight:700">{e(M.MOTS[m["ciel"]])}</b> · {e(CIEL_EN[m["ciel"]])}</span>' + (f'<span style="font-size:29px">min. {bas}°</span>' if bas is not None and bas < m["max"] else "") + "</div>"
        f'<div class=f style="display:flex;gap:30px;padding:16px 0 15px">{"".join(case(*x) for x in L)}</div>{mer}<div class=f style="display:flex;justify-content:space-between;padding-top:16px">{"".join(ville(v, *x) for v, x in d["ailleurs"].items())}</div>')
    fr, en = ("Demain", "Tomorrow’s weather") if plus else ("Météo", "Weather today"); f = F.du_jour(ciel("meteo-demain" if plus else "meteo", m["ciel"]), j)
    # la photo garde ses couleurs partout ; seule la bande du bas est assombrie, au-dessus des boutons d'Instagram
    return Y.page(Y.photo(f, "50% 50%") + f'<div class=a style="left:0;right:0;top:0;height:620px;background:linear-gradient({Y.N}9C,{Y.N}58 60%,{Y.N}00)"></div><div class=a style="inset:0;-webkit-mask-image:linear-gradient(#0000 880px,#000 1120px)"><div class=a style="inset:-50px;background:url(file://{f}) 50% 50%/cover;filter:blur(18px) saturate(1.3)"></div><div class=a style="inset:0;background:{Y.N}C2"></div></div><style>.g,.t,.s,b,span,div{{text-shadow:0 1px 10px #051F2FB0}}</style>'
        + H_.tete(fr, en) + mascotte(Y.pose_meteo(m["ciel"], m["max"], int(vent.split()[0])), "right:44px;top:742px;-webkit-mask-image:linear-gradient(#000 84%,#0000)", 268)
        + U.bloc(f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:22px"><span class=g style="font-size:60px">Djerba</span></div><span class=g dir=rtl style="position:absolute;left:230px;top:-6px;font-size:62px;color:{Y.J}">جربة</span>{bande}', f"left:60px;right:60px;bottom:318px;color:{Y.I}"), Y.N)
def r_semaine(n, S=None):
    """Les sept jours a venir a Djerba, un par ligne, aujourd'hui compris."""
    j = n.date(); S = S or Q.semaine(j)
    if len(S) != 7 or S[0][0] != j: raise Absente("semaine incomplète")
    un = lambda i, x, c, t: f'<div {"class=f" if i else ""} style="display:flex;align-items:center;gap:26px;height:122px"><div style="width:270px"><b class=v style="display:block;font-size:35px;letter-spacing:.04em">{M.JOURS[x.weekday()].capitalize()}</b><span style="font-size:28px;line-height:1.3;display:block;margin-top:5px">{JOURS_EN[x.weekday()]}</span></div><div style="position:relative;width:88px;height:88px">{Y.ciel(c, 84, "left:0;top:4px", Y.I)}</div><div style="flex:1"><b style="display:block;font-weight:600;font-size:34px;line-height:1.1">{e(M.MOTS[c])}</b><span style="font-size:28px">{e(CIEL_EN[c])}</span></div><b style="font-weight:700;font-size:66px;color:{Y.J}">{t}°</b></div>'
    return gabarit("La semaine", "Weather, next 7 days", j, "".join(un(i, *x) for i, x in enumerate(S)), 1440, ciel("sept-jours", S[0][1]), "montre", mw=226)
# --- vols ------------------------------------------------------------------------------------------------------
def tableau(arr, dep, haut):
    """Une seule image, autant de colonnes qu'il faut. Aucun vol n'est laisse de cote : trop de vols pour rester lisible, la story ne sort pas."""
    k = next((k for k in (1, 2) if max(len(arr), len(dep)) / k * 34 <= haut), 2); nb = -(-max(len(arr), len(dep)) // k); H = min(72, haut // max(1, nb))
    if H < 22: raise Absente("trop de vols pour une seule image lisible")
    def retard(v):
        m = K.re.search(r"Prévu (\d\d):(\d\d)", v.get("statut") or ""); return (int(m[1]) * 60 + int(m[2]) - int(v["heure"][:2]) * 60 - int(v["heure"][3:])) % 1440 if m else 0
    plus = lambda v: 0 < retard(v) <= 180   # « +35 » tient a cote de la ville ; « Annulé » passe dessous
    z = min(34, round(H * .58)) if k == 1 else min(25, round(H * .78))
    nomv = lambda v: v["ville"].replace(" / ", "/")
    def taille(v): return max(15, min(z, int((465 - 34 - 7.2 * z if k == 1 else 220 - 2.75 * z - (7 + 2.2 * z if plus(v) else 0)) / (.6 * len(nomv(v))))))
    zk = min(map(taille, arr + dep))   # une seule taille de nom quand il y a la place
    def un(v, c):
        s = v.get("statut") or ""; tx = nomv(v); zn = zk if k == 1 else taille(v); info = f'<b style="font-weight:700;color:{Y.J}">{f"+{retard(v)}" if k == 2 and plus(v) else e(s.replace("Prévu ", "→ "))}</b>' if s else e(v["vol"]) if k == 1 else ""; sous = k == 2 and s and not plus(v)
        return f'<div style="display:flex;align-items:center;gap:{12 if k == 1 else 7}px;height:{H}px;border-top:1px solid {Y.I}30;white-space:nowrap;font-size:{z}px"><b class=n style="font-weight:700;color:{c}">{e(v["heure"])}</b>{H_.drapeau(tx, round(z * .82)) if k == 1 else ""}<span style="flex:1;min-width:0;font-weight:600;font-size:{zn}px{";line-height:1.05" if sous else ""}">{e(tx)}{f'<br><i style="font-style:normal;font-size:{z * .72:.0f}px">{info}</i>' if sous else ""}</span>{"" if sous else f'<span style="font-size:{z * .8:.0f}px">{info}</span>'}</div>'
    def cote(V, c, f, a): p = -(-len(V) // k) or 1; return f'<div style="flex:1;min-width:0"><div style="white-space:nowrap;margin-bottom:16px"><b class=v style="font-size:38px;color:{c}">{f}</b><div class=s style="font-size:21px;margin-top:7px">{a}</div></div><div style="display:flex;gap:14px">' + "".join(f'<div style="flex:1;min-width:0">{"".join(un(v, c) for v in V[i * p:(i + 1) * p])}</div>' for i in range(k)) + "</div></div>"
    return f'<div style="display:flex;gap:30px">{cote(arr, Y.J, "Arrivées", "Arrivals")}{cote(dep, Y.R, "Départs", "Departures")}</div>'
def r_vols(n, aeroport, fr, en):
    j = n.date(); A, D = (K.a_venir(C.vols(j, s, *(() if aeroport == "DJERBA" else (aeroport,)))["vols"], f"{n:%H:%M}") for s in ("arrivees", "departs"))
    if not A and not D: raise Absente("plus aucun vol aujourd’hui")
    G = [v.get("statut") or "" for v in A + D]; pose = "annule" if "Annulé" in G else "retard" if sum("Prévu" in x or x == "Retardé" for x in G) > len(G) * .15 else "decolle"
    code = " +35 = 35 min late" if any("Prévu" in x for x in G) else ""; page = lambda corps, sfr, sen, code="", p=pose, fin=1420: gabarit(sfr, sen, j, corps, fin, rub="vols-" + aeroport.lower(), masc=p, mw=286, pied=("Vérifie avec ta compagnie.", "Check with your airline." + code))
    m = max(len(A), len(D))
    if m <= 24: return page(tableau(A, D, 790), fr, en, code, fin=min(1420, 740 + 72 * m + 60))
    return {"arrivees": page(seul(A, Y.J, 870), "Arrivées Tunis", "Tunis-Carthage arrivals", code, "atterrit" if pose == "decolle" else pose), "departs": page(seul(D, Y.R, 870), "Départs Tunis", "Tunis-Carthage departures", code)}   # trop de vols pour une image lisible : deux stories, jamais plus
def seul(V, coul, haut):
    """Un seul sens, trois colonnes."""
    p = max(1, -(-len(V) // 3)); H = min(62, haut // p); z = min(28, round(H * .68)); nomv = lambda v: v["ville"].replace(" / ", "/")
    if H < 26: raise Absente("trop de vols pour une image lisible")
    def un(v):
        m = K.re.search(r"Prévu (\d\d):(\d\d)", v.get("statut") or ""); q = (int(m[1]) * 60 + int(m[2]) - int(v["heure"][:2]) * 60 - int(v["heure"][3:])) % 1440 if m else 0; info = f"→{m[1]}:{m[2]}" if q > 180 else f"+{q}" if q else (v.get("statut") or "") if not m else ""
        zn = max(16, min(z, int((301 - 3.9 * z - 20 - (len(info) * .5 * z + 8 if info else 0)) / (.58 * len(nomv(v))))))
        return f'<div style="display:flex;align-items:center;gap:10px;height:{H}px;border-top:1px solid {Y.I}30;white-space:nowrap;font-size:{z}px"><b class=n style="font-weight:700;color:{coul}">{e(v["heure"])}</b>{H_.drapeau(nomv(v), round(z * .82))}<span style="flex:1;min-width:0;font-weight:600;font-size:{zn}px">{e(nomv(v))}</span><b style="font-weight:700;font-size:{z * .8:.0f}px;color:{Y.J}">{e(info)}</b></div>'
    return '<div style="display:flex;gap:28px">' + "".join(f'<div style="flex:1;min-width:0">{"".join(map(un, V[i * p:(i + 1) * p]))}</div>' for i in range(3)) + "</div>"
# --- pharmacies ------------------------------------------------------------------------------------------------
def r_pharma(n, garde):
    j = n.date(); S = [p for p in C.pharmacies(j)["liste"] if p["garde"] == garde]; matin = datetime(j.year, j.month, j.day, 8, 30, tzinfo=Q.TUNIS)
    U.FICHES["pharmacies" if garde == "nuit" else "garde"] = dict(source=C.NUIT if garde == "nuit" else C.GARDE, fin=matin + timedelta(days=1) if garde == "nuit" and n >= matin else matin if garde == "nuit" else matin.replace(hour=19))
    if not S: raise Absente("aucune pharmacie confirmée")
    nuit = garde == "nuit"; Z = {}; [Z.setdefault(p["zone"], []).append(p) for p in S]; Z = sorted(Z.items(), key=lambda z: (-len(z[1]), z[0]))
    un = lambda p: f'<div style="flex:1;min-width:0"><b style="display:block;font-weight:700;font-size:33px;line-height:1.12;color:{Y.J}">{e(K.re.sub(r"^Pharmacie ", "", p["nom"]))}</b><span style="display:block;font-size:26px;line-height:1.2;margin:5px 0 8px">{e(p["adresse"])}</span><b class=n style="font-weight:700;font-size:46px;white-space:nowrap">{e(p["tel"])}</b></div>'
    def ville(z, P):
        """Une ville, son nombre de pharmacies en pastille. A partir de deux, elle prend toute la largeur."""
        L = [P[i:i + 2] for i in range(0, len(P), 2)]; return f'<div class=f style="{"grid-column:1/3;" if len(P) > 1 else ""}padding:20px 0 24px"><div style="display:flex;align-items:center;gap:18px;margin-bottom:14px"><b class=v style="font-size:40px">{e(z)}</b><span class=p style="font-size:30px;padding:3px 15px 5px">{len(P)}</span></div>' + "".join(f'<div style="display:flex;gap:40px;margin-top:{20 if i else 0}px">{"".join(map(un, l))}{"<i style=flex:1></i>" if len(l) == 1 < len(P) else ""}</div>' for i, l in enumerate(L)) + "</div>"
    rangs = sum(-(-len(P) // 2) for _, P in Z if len(P) > 1); seules = -(-sum(len(P) == 1 for _, P in Z) // 2); villes = sum(len(P) > 1 for _, P in Z) + seules; zoom = min(1, (780 if nuit else 850) / (155 * (rangs + seules) + 100 * villes))   # toutes tiennent, en plus petit : la pastille doit dire vrai
    if zoom < .55: raise Absente("trop de pharmacies pour une image lisible")
    return gabarit("Pharmacies", "de nuit · Night pharmacies" if nuit else "de garde · Open today", j, ('<div style="font-size:33px;font-weight:700;margin:0 0 20px;text-align:center">19 h 30 → 8 h 30 · 7:30 pm → 8:30 am</div>' if nuit else "") + f'<div style="zoom:{zoom:.2f};display:grid;grid-template-columns:1fr 1fr;column-gap:40px">{"".join(ville(*z) for z in Z)}</div>', 1380, rub="pharmacies" if nuit else "garde", masc="secours", mw=300, pied=("Appelle avant d’y aller. Urgence : 190", "Call before you go. Emergency: 190"))
FERIES = {(1, 1), (20, 3), (9, 4), (1, 5), (25, 7), (13, 8), (15, 10), (17, 12)}   # feries tunisiens a date fixe ; les fetes lunaires viennent de l'agenda
def ferie(j):
    import csv
    return (j.day, j.month) in FERIES or any(r["statut"] == "sûr" and r["type"] in ("jour férié", "fête") and "férié" in r["titre"] and r["lieu"] == "Tunisie" and r["date_debut"] <= str(j) <= (r["date_fin"] or r["date_debut"]) for r in csv.DictReader((ICI.parent / "veille/agenda.csv").read_text("utf-8").splitlines()))
def r_garde(n):
    if n.weekday() != 6 and not ferie(n.date()): raise Absente("ni dimanche ni jour férié")
    return r_pharma(n, "jour")
# --- sorties ---------------------------------------------------------------------------------------------------
AILLEURS = ("douz", "sabria", "tozeur", "tataouine", "tunis", "matmata", "ksar", "sahara", "zarzis", "sfax", "sousse", "france")
def relire(A, P):
    """Chaque soiree est relue maintenant, sur la page qui l'annonce : illisible, complete ou annulee, sa ligne saute. P recoit {page: empreinte}, comparee encore juste avant l'envoi."""
    sys.path.append(str(ICI.parent / "veille")); import soirees as V
    from concurrent.futures import ThreadPoolExecutor
    def un(r):
        u = (r.get("sources") or "").split(" | ")[0].strip()
        if not u.startswith("http"): return True
        h = V.lire(u); c = V.cle(u, h)
        if not c or V.alertee(u, h): print("  soirée sautée, page", "complète ou annulée :" if c else "illisible :", r["lieu"]); return False
        P[u] = c; return True
    with ThreadPoolExecutor(4) as E: return list(E.map(un, A))
def sorties(a, b, depuis="00:00"):
    """[(jour, heure, titre, lieu)] : l'agenda verifie, puis les films du cinema. Djerba seulement."""
    A = [r for r in U.agenda(a, b) if not any(x in r["lieu"].lower().split(",")[0].split() for x in AILLEURS)]; P = {}
    R = [(r["jour"], r["heure"], r["titre"], r["lieu"]) for r, ok in zip(A, relire(A, P)) if ok]; U.FICHES["ce-soir"] = U.FICHES["week-end"] = dict(source=SOURCES["ce-soir"], pages=P)
    for k in range((b - a).days + 1):
        P = {}
        try:
            for s in U.cinema(a + timedelta(days=k)):
                if s["heure"] >= (depuis if not k else "17:00"): P.setdefault((s["titre"], s["lieu"]), []).append(s["heure"])
        except Exception as x: print("  cinéma sauté :", x)
        R += [(a + timedelta(days=k), " · ".join(U.h(x) for x in H[:3]), t, f"Cinéma, {l}") for (t, l), H in P.items()]
    return sorted(R, key=lambda x: (x[0], int(m[0]) if (m := K.re.match(r"\d+", x[1])) else 19))
def rang(t, l, d, z=36):
    """L'heure a gauche, un filet, puis le nom et le lieu : une seule colonne d'heures a parcourir."""
    q = "<br>".join(e(x) for x in d.split(" · ")); return f'<div style="display:flex;align-items:center;margin-bottom:34px"><b class=n style="width:190px;font-weight:700;font-size:{40 if len(max(d.split(" · "), key=len)) < 9 else 31}px;line-height:1.2">{q}</b><div style="flex:1;min-width:0;border-left:2px solid {Y.J};padding:4px 0 6px 30px"><b class=v style="display:block;font-size:{z}px;line-height:1.16;letter-spacing:.04em;color:{Y.J}">{e(t)}</b><span style="display:block;font-size:31px;margin-top:7px">{e(l)}</span></div></div>'
def artistes(t, n=33):
    """Les premiers noms annonces, entiers : jamais un nom coupe."""
    if not t.startswith("Réveillon :"): return ""
    R = []; [R.append(x) for x in t.split(":", 1)[1].strip().split(", ") if len(", ".join(R + [x])) <= n and len(R) < 3]; return ", ".join(R)
def r_cesoir(n):
    S = sorties(n.date(), n.date(), max("17:00", f"{n + timedelta(minutes=20):%H:%M}"))
    if not S: raise Absente("aucune sortie sûre ce soir")
    if len(S) > 5:   # grand soir : toutes les adresses, sur deux colonnes ; les films laissent la place
        S = [x for x in S if not x[3].startswith("Cinéma")][:20]; p = -(-len(S) // 2); H = min(118, 880 // p); quand = lambda h: U.h(m[0]) if (m := K.re.search(r"\d\d?:\d\d", h)) else "Ce soir"; S = sorted(S, key=lambda x: (0, int(m[1]), int(m[2])) if (m := K.re.search(r"(\d\d?):(\d\d)", x[1])) else (1, 0, 0))
        def un(x):
            nomv = x[3].split(",")[0].removeprefix("Restaurant ").removeprefix("Hôtel "); a = artistes(x[2]); return f'<div class=f style="display:flex;flex-direction:column;justify-content:center;height:{H}px;white-space:nowrap"><b class=v style="font-size:{min(28, int(455 / (.84 * len(nomv))))}px;letter-spacing:.02em;color:{Y.J}">{e(nomv)}</b><span style="font-size:{26 if len(a) < 28 else 23}px;line-height:1.2;margin-top:7px"><b class=n style="font-weight:700;font-size:28px">{e(quand(x[1]))}</b>{" · " + e(a) if a else ""}</span></div>'
        fete = (n.month, n.day) == (12, 31); return gabarit("Réveillon" if fete else "Ce soir", "New Year’s Eve in Djerba" if fete else "Tonight in Djerba", n.date(), '<div style="display:flex;gap:38px">' + "".join(f'<div style="flex:1;min-width:0">{"".join(map(un, S[i * p:(i + 1) * p]))}</div>' for i in range(2)) + "</div>", 1440, rub="ce-soir", masc="fete", mw=330)
    return gabarit("Ce soir", "Tonight in Djerba", n.date(), "".join(rang(t, l, U.h(h) if K.re.match(r"\d", h) else "Ce soir") for _, h, t, l in S), 680 + 150 * len(S), rub="ce-soir", masc="cinema" if all(l.startswith("Cinéma") for *_, l in S) else "fete", mw=360)
def r_weekend(n):
    j = n.date(); v = j + timedelta(days=(4 - j.weekday()) % 7); S = [x for x in sorties(v, v + timedelta(days=2)) if not x[3].startswith("Cinéma")][:5]
    if len(S) < 2: raise Absente("moins de deux sorties sûres ce week-end")
    return gabarit("Week-end", "This weekend in Djerba", v, "".join(rang(t, l, f"{M.JOURS[d.weekday()][:3].capitalize()} · {JOURS_EN[d.weekday()][:3]}") for d, _, t, l in S), 680 + 150 * len(S), rub="week-end", masc="accueille", mw=360)
# --- devises ---------------------------------------------------------------------------------------------------
def nb(v): return f"{v:.3f}".replace(".", ",")
TENDANCE = {"hausse": ("L’euro monte", "The euro is up"), "baisse": ("L’euro baisse", "The euro is down"), "stable": ("L’euro ne bouge pas", "The euro is steady")}
def date_cours(T): d = T[0]["jour"]; Q.observer(datetime(d.year, d.month, d.day, tzinfo=Q.TUNIS), X.AGE + timedelta(days=1))
def r_devises(n, T=None, t=0):
    """Devise, achat, vente. Une seule date sur l'image, celle des cours : le week-end, ce sont les derniers cours affiches."""
    T = T or X.du_matin(n.date()); date_cours(T); t = X.tendance(T[0]["jour"], T[0]["achat"]) if t == 0 else t; z = min(64, 616 // len(T)); col = "display:grid;grid-template-columns:58px 1fr 190px 190px;align-items:center"
    tete = f'<div style="{col};align-items:end;padding-bottom:12px;font-size:31px;font-weight:700;line-height:1.1"><span style="grid-column:1/3">Devise<br><i>Currency</i></span><span class=p style="margin-left:22px;text-align:center;padding:9px 0 10px">Achat<br><i style="color:{Y.N}">Buy</i></span><span style="margin-left:22px;text-align:center;padding:7px 0 8px;border:2px solid {Y.I}90;border-radius:10px">Vente<br><i>Sell</i></span></div>'
    L = "".join(f'<div style="{col};height:{z}px;border-top:2px solid {Y.I}30"><img src="file://{U.DRAPEAUX}/{r["drapeau"]}.svg" style="width:42px;height:42px"><span style="font-size:33px;white-space:nowrap"><b style="font-weight:700">{f"{r['unite']:,}".replace(",", " ")} {r["code"]}</b> <span style="font-size:27px">{e(r["nom"])}</span></span><b class=n style="color:{Y.J}">{nb(r["achat"])}</b><b class=n>{nb(r["vente"])}</b></div>' for r in T)
    bas = f'<div style="border-top:1.5px solid {Y.I}42;padding-top:12px;font-size:26px">En dinars tunisiens · In Tunisian dinars{" · " + U.h(f"{n:%H:%M}") if T[0]["jour"] == n.date() else ""}</div>' + (f'<div style="margin-top:12px;font-size:34px;font-weight:700;color:{Y.J}">{TENDANCE[t[0]][0]} depuis {M.JOURS[t[1].weekday()]}<br><i style="font-size:28px">{TENDANCE[t[0]][1]} since {JOURS_EN[t[1].weekday()]}</i></div>' if t else "")
    return gabarit("Devises", "Exchange rates", T[0]["jour"], f'<style>.n{{font-weight:700;font-size:38px;text-align:right;font-variant-numeric:tabular-nums}}i{{font-style:normal;font-weight:500;font-size:26px;color:{Y.I}}}</style>{tete}{L}{bas}', 1440, rub="devises", masc=t[0] if t else "echange", mw=280, pied=("Tu donnes des euros ? Regarde Achat.", "Exchanging euros? Check Buy. Indicative rates."))
def r_euros(n, T=None):
    """Mardi et samedi : ce que valent quelques billets, au cours d'achat du jour, arrondi au dinar."""
    if not T and n.weekday() not in (1, 5): raise Absente("seulement le mardi et le samedi")
    T = T or X.tableau(n.date()); date_cours(T); a = T[0]["achat"]
    L = "".join(f'<div style="display:grid;grid-template-columns:260px 1fr auto;align-items:center;height:128px;border-top:1.5px solid {Y.I}42"><b style="font-weight:700;font-size:58px">{m} €</b><span style="font-size:30px">environ · about</span><b style="font-weight:700;font-size:62px;color:{Y.J}">{f"{round(m * a):,}".replace(",", " ")} dinars</b></div>' for m in (10, 20, 50, 100, 200, 500))
    return gabarit("Tes euros en dinars", "What are your euros worth?", T[0]["jour"], L, 1400, rub="euros", masc="echange", mw=300, pied=("Garde ton reçu de change jusqu’au départ.", "Keep your exchange receipt until you leave."))
# --- alerte ----------------------------------------------------------------------------------------------------
NIV_EN = {"Jaune": "Yellow", "Orange": "Orange", "Rouge": "Red"}
QUOI_EN = {"vent": "Wind", "pluie": "Rain", "orages": "Storms", "orage": "Storms", "neige": "Snow", "canicule": "Heatwave", "vagues": "Waves", "brouillard": "Fog"}
def avis(f, a, v):
    """Une alerte se lit d'un coup : le fait en grand, sur toute la largeur."""
    return f'<div style="border-left:3px solid {Y.J};padding:2px 0 6px 32px;margin-bottom:40px"><div style="font-size:31px"><b style="font-weight:700">{e(f)}</b> · {e(a)}</div><b class=v style="display:block;font-size:50px;line-height:1.16;letter-spacing:.03em;color:{Y.J};margin-top:8px">{e(v)}</b></div>'
def r_alerte(n):
    v = U.vigilance(n)
    if not v: raise Absente("pas d'alerte pour Djerba")
    U.FICHES["alerte"] = dict(fin=v["fin"], source="https://www.meteo.tn/fr/vigilance-meterologique")
    q = next((x for k, x in QUOI_EN.items() if k in v["quoi"].lower()), "")
    L = [avis(f"Vigilance {v['niveau'].lower()}", f"{NIV_EN[v['niveau']]} weather warning", v["quoi"] + (f" · {q}" if q else "")), avis("Jusqu’au", "Until", f"{date_fr(v['fin'].date())}, {U.h(f'{v['fin']:%H:%M}')}")]
    try: m = U.mer(n.date()); L.append(avis(f"Mer : {m['etat'].lower()}", f"Sea: {MER_EN[m['etat']].lower()}", f"{m['vagues']:.1f} m".replace(".", ",")))
    except Exception as x: print("  mer sautée :", x)
    return gabarit("Alerte", "Weather warning", n.date(), "".join(L), 1180, rub="gris", masc="attention", mw=330, pied=("Bac et sorties en mer : demande avant de partir.", "Ferry and boat trips: ask before you go."))
R = {"meteo": r_meteo, "meteo-semaine": r_semaine, "meteo-demain": lambda n: r_meteo(n, plus=1), "vols-djerba": lambda n: r_vols(n, "DJERBA", "Vols Djerba", "Djerba flights today"), "vols-tunis": lambda n: r_vols(n, "TUNIS", "Vols Tunis", "Tunis-Carthage flights"), "garde": r_garde, "ce-soir": r_cesoir, "week-end": r_weekend, "devises": r_devises, "euros": r_euros, "pharmacies": lambda n: r_pharma(n, "nuit"), "alerte": r_alerte}
OACA, METEO = "https://www.oaca.nat.tn/vols/api/flight/filter", "https://api.met.no/weatherapi/locationforecast/2.0"
SOURCES = {"meteo": METEO, "meteo-semaine": METEO, "meteo-demain": METEO, "vols-djerba": OACA, "vols-tunis": OACA, "pharmacies": C.NUIT, "garde": C.GARDE, "devises": X.SITE, "euros": X.SITE, "ce-soir": "veille/agenda.csv, https://www.lagoradjerba.tn/seances", "week-end": "veille/agenda.csv"}
def nom(x, n): return f"utile-alerte-{U.vigilance(n)['niveau'].lower()}" if x == "alerte" else f"utile-{x}"   # une alerte qui monte d'un niveau ressort, la meme jamais deux fois
def main(N):
    n = datetime.now(Q.TUNIS); out = ICI / "sortie" / f"{n.date()}-stories"; out.mkdir(parents=True, exist_ok=True); F = []; I = {}; P = {}
    with tempfile.TemporaryDirectory() as t:
        for x in N:
            for f in out.glob(f"utile-{x}*.jpg"):
                if f.stem[6:] not in set(R) - {x}: f.unlink(); f.with_suffix(".mp4").unlink(missing_ok=True)   # meteo n'efface pas meteo-semaine
            try:
                Q.VUES.clear(); h = R[x](n); f = nom(x, n); o = Q.observe(); i = {**dict(source=SOURCES.get(x, "")), **U.FICHES.get(x, {})}; i.update(o, **({"fin": min(o["fin"], i["fin"])} if o and i.get("fin") else {}))
                for g, page in ({f"{f}-{k}": v for k, v in h.items()} if isinstance(h, dict) else {f: h}).items(): Path(t, g + ".html").write_text(page, "utf-8"); P[g] = page; F.append(out / f"{g}.jpg"); I[g] = i
            except Exception as k: print("  sautée :", x, "—", k)
        if F: subprocess.run(["node", str(ICI / "rendu.js"), t, str(out)], check=True)
    import vivant; vivant.finir(out, P, I)
    sys.path.append(str(ICI.parent)); from publier import sceller; sceller(F, n, I); print("Stories :", *(F or ["aucune maintenant"])); return 0
if __name__ == "__main__":
    if not sys.argv[1:] or set(sys.argv[1:]) - set(R): sys.exit("rubriques : " + " ".join(R))
    sys.exit(main(sys.argv[1:]))
