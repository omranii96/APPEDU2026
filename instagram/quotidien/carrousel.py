"""Le carrousel de midi (4:5, 10 images au plus) : couverture, meteo d'aujourd'hui et de demain, pharmacies de cette nuit, vols a venir aujourd'hui et vols de demain."""
import re
from datetime import timedelta
import modeles as M
from modeles import bloc, date_fr, e
import fonds as F
import style as Y
import sources as Q
JOUR = (str(M.ICI) + "/photos-libres/c041.jpg", "50% 62%")   # port d'Ajim, CC0 : aucun credit a afficher
def page(corps, fond): return Y.page(corps, fond, 1350)
def deux(D): return any(k.endswith("2") for k in D)
def couverture(D, jour, fond=None):
    q = date_fr(jour).capitalize() + (" et " + date_fr(jour + timedelta(days=1)) if deux(D) else "")
    return page(Y.photo(*((fond["chemin"], fond["cadrage"]) if fond else JOUR)) + Y.voile() + Y.titre("Aujourd’hui,", "à Djerba", 120, 72, s1=112, s2=158) + bloc(e(q), f"left:76px;top:408px;color:{Y.I};font-size:42px;font-weight:600") + Y.logo("right:56px;bottom:52px", 150), Y.N)
def meteo(J2, ailleurs=None):
    """J2 : [(« Aujourd’hui », jour, donnees), (« Demain », jour, donnees)], un seul bloc s'il manque un jour. ailleurs : {ville: [(ciel, maximum) par jour de J2]}."""
    V = {"Djerba": [(d["ciel"], d["max"]) for _, _, d in J2], **(ailleurs or {})}; h = 640 // max(3, len(V)); col = f"300px repeat({len(J2)},1fr)"
    tete = f'<div style="display:grid;grid-template-columns:{col};align-items:end;padding-bottom:16px"><span></span>' + "".join(f'<div><div class=g style="font-size:52px">{e(n)}</div><div style="font-size:27px;margin-top:4px;white-space:nowrap">{e(date_fr(j))}</div></div>' for n, j, _ in J2) + "</div>"
    def case(c, t): return f'<div style="display:flex;align-items:center;gap:14px"><div style="position:relative;width:92px;height:96px;flex:none">{Y.ciel(c, 92, "left:0;top:0", Y.I)}</div><div><b class=k style="font-size:74px">{t}°</b><div style="font-size:25px;white-space:nowrap">{e(M.MOTS[c])}</div></div></div>'
    lig = "".join(f'<div style="display:grid;grid-template-columns:{col};align-items:center;height:{h}px;border-top:2px solid {Y.I}30"><div class=k style="font-size:{58 if v == "Djerba" else 48}px">{e(v)}</div>{"".join(case(*x) for x in X)}</div>' for v, X in V.items())
    return page(F.plein(F.du_jour("meteo" if J2[0][2]["ciel"] in Y.BEAU else "gris", J2[0][1], 3), 508, 1350) + bloc(tete + lig, f"left:64px;right:48px;top:508px;color:{Y.I}") + Y.logo("right:56px;top:48px", 140), Y.N)
def a_venir(V, t):
    """Garde les vols pas encore passes a l'heure t (HH:MM), en tenant compte d'un retard annonce."""
    def h(v):
        m = re.search(r"Prévu (\d\d:\d\d)", v.get("statut") or ""); return m[1] if m else v["heure"]
    return [v for v in V if h(v) >= t or h(v) < v["heure"] and "Prévu" in v["statut"] or v.get("statut") == "Retardé"]
def vols(J2):
    """TOUS les vols sur une seule image (proprietaire, 29/12/2026) : arrivees a gauche, departs a droite, un bandeau par jour. J2 : [(« Aujourd’hui », jour, {arrivees, departs})]. Deux colonnes de plus de chaque cote quand il y a foule."""
    def rang(V, k): return [V[i * -(-len(V) // k):(i + 1) * -(-len(V) // k)] for i in range(k)]
    J2 = [(n, j, {s: d.get(s) or [] for s in ("arrivees", "departs")}) for n, j, d in J2]; haut = 1002 - 66 * len(J2)
    nb = lambda k: sum(max(-(-len(V) // k) for V in d.values()) for _, _, d in J2)
    k = 1 if nb(1) <= haut // 27 else 2; h = min(54, haut // max(1, nb(k)))
    if h < 23: raise Q.Absente("trop de vols pour une seule image lisible")
    z = min(29, round(h * .72)) if k == 1 else min(22, round(h * .8))
    def un(v, c):
        s = v.get("statut") or ""; info = f'<b style="font-weight:700;color:{Y.J}">{e(s.replace("Prévu ", "→ "))}</b>' if s else e(v["vol"]) if k == 1 else ""
        return f'<div style="display:flex;align-items:center;gap:{12 if k == 1 else 7}px;height:{h}px;border-top:1px solid {Y.I}30;white-space:nowrap;font-size:{z}px"><b style="font-weight:700;color:{c}">{e(v["heure"])}</b><span style="flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;font-weight:600">{e(v["ville"])}</span><span style="font-size:{z * .82:.0f}px">{info}</span></div>'
    def cote(V, c): return f'<div style="flex:1;min-width:0;display:flex;gap:16px">' + "".join(f'<div style="flex:1;min-width:0">{"".join(un(v, c) for v in L)}</div>' for L in rang(V, k)) + "</div>"
    corps = "".join(f'<div style="height:66px;display:flex;align-items:center;gap:14px;font-size:33px"><b style="font-weight:800;background:{Y.I};color:{Y.N};padding:3px 14px">{e(n)}</b>{e(date_fr(j))}{" · à venir" if n != "Demain" else ""}</div><div style="display:flex;gap:36px">{cote(d["arrivees"], Y.J)}{cote(d["departs"], Y.R)}</div>' for n, j, d in J2)
    tetes = f'<div class=k style="flex:1;font-size:62px;color:{Y.J}">Arrivées</div><div class=k style="flex:1;font-size:62px;color:{Y.R}">Départs</div>'
    return page(F.plein(F.du_jour("vols-djerba", J2[0][1], 2), 60, 1350) + Y.titre("Les vols,", "", 44, 48, s1=72, v=Y.R) + bloc(tetes, "left:48px;right:48px;top:148px;display:flex;gap:36px") + bloc(corps, f"left:48px;right:48px;top:212px;color:{Y.I}")
        + bloc("Un horaire peut changer : vérifie avec ta compagnie.", f"left:48px;bottom:44px;color:{Y.I};font-size:29px") + Y.logo("right:48px;top:36px", 92), Y.N)
def pages_vols(J2):
    """Une seule image ; une par jour seulement si elle devenait illisible (tres grands departs d'ete)."""
    try: return [vols(J2)]
    except Q.Absente: return [vols([x]) for x in J2]
def pharmacies(d, jour):
    S = d["liste"]; T = [S[i:i+5] for i in range(0, len(S), 5)]; nuit = all(p["garde"] == "nuit" for p in S)
    def rang(p): return Y.ligne(f'<b style="font-weight:700;font-size:44px;line-height:1.15;display:block">{e(p["zone"])}{"" if nuit else " · nuit" if p["garde"] == "nuit" else " · jour"}</b><span style="font-size:{31 if len(p["adresse"]) < 40 and len(p["nom"]) < 40 else 26}px;line-height:1.22;display:block">{e(p["nom"])}<br>{e(p["adresse"])}</span>', e(p["tel"]), 156, 50)
    # Ce qui n'est pas confirme n'apparait pas, et on ne l'ecrit pas (demande du proprietaire, 26/12/2026).
    return [page(F.plein(F.du_jour("pharmacies", jour, 1), 60, 1350) + Y.titre("", "Pharmacies<br>" + ("de cette nuit" if nuit else "de garde"), 66, s2=118) + bloc(e(date_fr(jour)), f"left:66px;top:304px;color:{Y.I};font-size:40px")
        + bloc("".join(map(rang, t)), f"left:64px;right:64px;top:382px;color:{Y.I}") + bloc(f'<span style="color:{Y.J}">Mis à jour tous les jours à 18 h, en story.</span><br>Appelle avant de te déplacer.<br>Urgence médicale : 190 (SAMU)', f"left:64px;bottom:48px;color:{Y.I};font-size:34px;font-weight:600") + Y.logo("right:56px;bottom:40px", 98), Y.N) for t in T]
def composer(D, auj, fond=None):
    """D : rubriques obtenues ; le suffixe 2 designe demain. Une rubrique absente disparait partout, couverture et legende comprises."""
    if len(D) < 2: raise Q.Absente("moins de deux rubriques vérifiées : pas de carrousel")
    dem = auj + timedelta(days=1); mt = [(n, j, D[k]) for n, j, k in (("Aujourd’hui", auj, "meteo"), ("Demain", dem, "meteo2")) if k in D]
    v = [(n, j, {s: D[s + x]["vols"] for s in ("arrivees", "departs") if s + x in D}) for n, j, x in (("Aujourd’hui", auj, ""), ("Demain", dem, "2"))]; v = [x for x in v if any(x[2].values())]
    ail = {v_: [X[0 if n == "Aujourd’hui" else 1] for n, _, _ in mt] for v_, X in D.get("ailleurs", {}).items()}
    P_ = [couverture(D, auj, fond)] + ([meteo(mt, ailleurs=ail)] if mt else []) + (pages_vols(v) if v else []) + (pharmacies(D["pharmacies"], auj) if "pharmacies" in D else [])
    if len(P_) > 10: raise Q.Absente(f"{len(P_)} images : Instagram en accepte 10 au plus par l’API")
    return P_
def villes(D, *cles):
    """Villes des vols affiches, sans doublon ni vol annule, dans l'ordre des horaires."""
    return list(dict.fromkeys(v["ville"] for k in cles for v in D.get(k, {}).get("vols", []) if "nnul" not in v["statut"]))
def legende(D, auj, fond=None):
    """Dit ce que montre le carrousel, repond aux questions que les gens tapent avec les seules donnees du jour, puis mots recherches et 5 hashtags (maximum d'Instagram)."""
    vols = any(k.startswith(("arr", "dep")) for k in D); met = "meteo" in D or "meteo2" in D; dem = any(k.endswith("2") for k in D); en = date_fr(auj).split()[-1]
    c = (["Météo : MET Norway, CC BY 4.0."] if met else []) + ([f"{fond['credit']}, recadrée."] if fond else [])   # imposes par leur licence CC BY
    q = (["la météo"] if met else []) + (["les vols"] if vols else []) + (["les pharmacies de cette nuit"] if "pharmacies" in D else [])
    l = [f"Djerba, aujourd’hui{' et demain' if dem else ''} : {', '.join(q[:-1]) + ' et ' if len(q) > 1 else ''}{q[-1]}.", date_fr(auj).capitalize() + "."]
    jours = [(n, D[k]) for n, k in (("Aujourd’hui", "meteo"), ("Demain", "meteo2")) if k in D]
    if jours: l.append("Quel temps fait-il à Djerba ?\n" + "\n".join(f"{n} : {d['max']}° au plus chaud, {M.MOTS[d['ciel']].lower()}, vent {dict(d['infos'])['Vent']}." for n, d in jours))
    if jours and D.get("ailleurs"): l.append("Et ailleurs en Tunisie ?\n" + "\n".join(f"{v} : " + ", ".join(f"{X[0 if n == 'Aujourd’hui' else 1][1]}° {n.lower()}" for n, _ in jours) + "." for v, X in D["ailleurs"].items()))
    for t, cles in (("Quels vols arrivent à Djerba ?", ("arrivees", "arrivees2")), ("Quels vols partent de Djerba ?", ("departs", "departs2"))):
        if v := villes(D, *cles): l.append(f"{t}\n{'Depuis' if 'arrivent' in t else 'Vers'} {', '.join(v)}. Les horaires sont sur l’image : vérifie toujours avec ta compagnie.")
    if "pharmacies" in D: l.append("Quelle pharmacie est ouverte cette nuit à Djerba ?\n" + "\n".join(f"{p['nom']}, {p['zone']} : {p['tel']}" for p in D["pharmacies"]["liste"]) + "\nAppelle avant de te déplacer. La liste est mise à jour tous les jours à 18 h, en story.")
    l.append("Enregistre cette publication et suis @visitedjerba : on recommence chaque jour.")
    mots = ([f"météo Djerba, température à Djerba en {en}"] if met else []) + (["aéroport Djerba-Zarzis, vols Djerba, arrivées et départs"] if vols else []) + (["pharmacie de nuit Djerba, pharmacie de garde Houmt Souk et Midoun"] if "pharmacies" in D else [])
    l.append(", ".join(mots).capitalize().replace("djerba", "Djerba").replace("zarzis", "Zarzis").replace("houmt souk", "Houmt Souk").replace("midoun", "Midoun") + ", vacances à Djerba, île de Djerba, Tunisie. Djerba weather, Djerba airport, Tunisia. جربة تونس")
    tags = (["#meteo"] if met else []) + (["#aeroport"] if vols else []) + (["#pharmacie"] if "pharmacies" in D else []) + ["#vacances", "#voyage"]
    return "\n\n".join(x for x in l + [" ".join(c), " ".join(["#djerba", "#tunisie"] + tags[:3])] if x)
