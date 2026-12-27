"""Le carrousel de midi (4:5, 10 images au plus) : couverture, meteo d'aujourd'hui et de demain, pharmacies de cette nuit, vols a venir aujourd'hui et vols de demain."""
import re
from datetime import timedelta
import modeles as M
from modeles import bloc, date_fr, e
import style as Y
import sources as Q
JOUR = (str(M.ICI) + "/photos-libres/c041.jpg", "50% 62%")   # port d'Ajim, CC0 : aucun credit a afficher
def page(corps, fond): return Y.page(corps, fond, 1350)
def deux(D): return any(k.endswith("2") for k in D)
def couverture(D, jour, fond=None):
    q = date_fr(jour).capitalize() + (" et " + date_fr(jour + timedelta(days=1)) if deux(D) else "")
    return page(Y.photo(*((fond["chemin"], fond["cadrage"]) if fond else JOUR)) + Y.voile() + Y.titre("Aujourd’hui,", "à Djerba", 120, 72, s1=112, s2=158) + bloc(e(q), f"left:76px;top:408px;color:{Y.I};font-size:42px;font-weight:600") + Y.logo("right:56px;bottom:52px", 150), Y.N)
def meteo(J2, ph=JOUR):
    """J2 : [(« Aujourd’hui », jour, donnees), (« Demain », jour, donnees)], un seul bloc s'il manque un jour."""
    def moitie(nom, jour, d):
        cases = [(m["nom"], f'{m["temp"]}°') for m in d["moments"]] + [("Vent", dict(d["infos"])["Vent"].split(",")[0])]
        lig = "".join(f'<div style="display:flex;justify-content:space-between;border-top:2px solid {Y.N}30;padding:7px 0;font-size:34px"><span>{e(a)}</span><b style="font-weight:700">{e(b)}</b></div>' for a, b in cases)
        return f'<div style="flex:1;min-width:0"><div class=g style="font-size:66px">{e(nom)}</div><div style="font-size:34px;margin-top:6px">{e(date_fr(jour))}</div><div style="display:flex;align-items:center;gap:22px;margin:20px 0 12px"><span class=k style="font-size:170px;letter-spacing:-.05em">{d["max"]}°</span></div><div style="font-size:40px;font-weight:700;margin-bottom:18px;white-space:nowrap">{e(M.MOTS[d["ciel"]])}</div>{lig}</div>'
    return page(Y.dehors(J2[0][2]["ciel"], ph, 560) + bloc("", f"left:0;right:0;bottom:0;height:64px;background:{Y.N}") + bloc("".join(moitie(*x) for x in J2), "left:64px;right:64px;top:606px;display:flex;gap:64px") + Y.logo("right:56px;top:48px", 140), Y.I)
def a_venir(V, t):
    """Garde les vols pas encore passes a l'heure t (HH:MM), en tenant compte d'un retard annonce."""
    def h(v):
        m = re.search(r"Prévu (\d\d:\d\d)", v.get("statut") or ""); return m[1] if m else v["heure"]
    return [v for v in V if h(v) >= t or h(v) < v["heure"] and "Prévu" in v["statut"] or v.get("statut") == "Retardé"]
def vols(d, jour, sens, quand="Demain"):
    n = len(d["vols"]); nb = -(-n // 16); pas = -(-n // nb); arr = sens == "arrivees"; c = Y.J if arr else Y.R; R = []
    for i in range(nb):
        V = d["vols"][i * pas:(i + 1) * pas]; h = min(76, 820 // max(8, len(V)))
        lig = "".join(f'<div style="display:grid;grid-template-columns:150px 1fr auto;align-items:center;height:{h}px;border-top:2px solid {Y.I}38;white-space:nowrap"><b style="font-weight:700;font-size:40px;color:{c}">{e(v["heure"])}</b><span style="overflow:hidden;text-overflow:ellipsis"><b style="font-weight:700;font-size:{36 if len(v["ville"]) < 20 else 28}px">{e(v["ville"])}</b><span style="font-size:26px;margin-left:16px">{e(v["compagnie"])}</span></span><span style="text-align:right;font-size:28px">{"<b style=font-weight:700;color:"+Y.J+">"+e(v["statut"])+"</b> &nbsp;" if v.get("statut") else ""}{e(v["vol"])}</span></div>' for v in V)
        R.append(page(Y.titre("Chez nous," if arr else "Déjà,", "ils arrivent" if arr else "ils repartent", 56, c=c, v=Y.R if arr else Y.J, s1=78, s2=118)
            + bloc(f'<b style="font-weight:700">{e(quand)}</b>, ' + e(date_fr(jour)) + (" · à venir" if quand != "Demain" else "") + (f" · {i+1}/{nb}" if nb > 1 else ""), f"left:64px;top:266px;color:{Y.I};font-size:38px") + bloc(lig, f"left:64px;right:64px;top:338px;color:{Y.I}")
            + bloc("Un horaire peut changer : vérifie avec ta compagnie.", f"left:64px;bottom:64px;width:820px;color:{Y.I};font-size:32px;line-height:1.25") + Y.logo("right:56px;bottom:40px", 98), Y.N))
    return R
def pharmacies(d, jour):
    S = d["liste"]; T = [S[i:i+5] for i in range(0, len(S), 5)]; nuit = all(p["garde"] == "nuit" for p in S)
    def rang(p): return Y.ligne(f'<b style="font-weight:700;font-size:44px;line-height:1.15;display:block">{e(p["zone"])}{"" if nuit else " · nuit" if p["garde"] == "nuit" else " · jour"}</b><span style="font-size:{31 if len(p["adresse"]) < 40 and len(p["nom"]) < 40 else 26}px;line-height:1.22;display:block">{e(p["nom"])}<br>{e(p["adresse"])}</span>', e(p["tel"]), 156, 50)
    # Ce qui n'est pas confirme n'apparait pas, et on ne l'ecrit pas (demande du proprietaire, 26/12/2026).
    return [page(Y.titre("", "Pharmacies<br>" + ("de cette nuit" if nuit else "de garde"), 66, s2=118) + bloc(e(date_fr(jour)), f"left:66px;top:304px;color:{Y.I};font-size:40px")
        + bloc("".join(map(rang, t)), f"left:64px;right:64px;top:382px;color:{Y.I}") + bloc(f'<span style="color:{Y.J}">Mis à jour tous les jours à 18 h, en story.</span><br>Appelle avant de te déplacer.<br>Urgence médicale : 190 (SAMU)', f"left:64px;bottom:48px;color:{Y.I};font-size:34px;font-weight:600") + Y.logo("right:56px;bottom:40px", 98), Y.N) for t in T]
def composer(D, auj, fond=None):
    """D : rubriques obtenues ; le suffixe 2 designe demain. Une rubrique absente disparait partout, couverture et legende comprises."""
    if len(D) < 2: raise Q.Absente("moins de deux rubriques vérifiées : pas de carrousel")
    dem = auj + timedelta(days=1); mt = [(n, j, D[k]) for n, j, k in (("Aujourd’hui", auj, "meteo"), ("Demain", dem, "meteo2")) if k in D]
    tete = [couverture(D, auj, fond)] + ([meteo(mt)] if mt else []) + (pharmacies(D["pharmacies"], auj) if "pharmacies" in D else [])
    v1 = [x for s in ("arrivees", "departs") if s in D for x in vols(D[s], auj, s, "Aujourd’hui")]; v2 = [x for s in ("arrivees", "departs") if s + "2" in D for x in vols(D[s + "2"], dem, s)]
    P_ = tete + v1 + v2
    if len(P_) > 10:   # Instagram en accepte 10 : l'ete, on garde les vols de demain, plus utiles pour s'organiser
        P_ = tete + v2; [D.pop(k, None) for k in ("arrivees", "departs")]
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
    for t, cles in (("Quels vols arrivent à Djerba ?", ("arrivees", "arrivees2")), ("Quels vols partent de Djerba ?", ("departs", "departs2"))):
        if v := villes(D, *cles): l.append(f"{t}\n{'Depuis' if 'arrivent' in t else 'Vers'} {', '.join(v)}. Les horaires sont sur les images : vérifie toujours avec ta compagnie.")
    if "pharmacies" in D: l.append("Quelle pharmacie est ouverte cette nuit à Djerba ?\n" + "\n".join(f"{p['nom']}, {p['zone']} : {p['tel']}" for p in D["pharmacies"]["liste"]) + "\nAppelle avant de te déplacer. La liste est mise à jour tous les jours à 18 h, en story.")
    l.append("Enregistre cette publication et suis @visitedjerba : on recommence chaque jour.")
    mots = ([f"météo Djerba, température à Djerba en {en}"] if met else []) + (["aéroport Djerba-Zarzis, vols Djerba, arrivées et départs"] if vols else []) + (["pharmacie de nuit Djerba, pharmacie de garde Houmt Souk et Midoun"] if "pharmacies" in D else [])
    l.append(", ".join(mots).capitalize().replace("djerba", "Djerba").replace("zarzis", "Zarzis").replace("houmt souk", "Houmt Souk").replace("midoun", "Midoun") + ", vacances à Djerba, île de Djerba, Tunisie. Djerba weather, Djerba airport, Tunisia. جربة تونس")
    tags = (["#meteo"] if met else []) + (["#aeroport"] if vols else []) + (["#pharmacie"] if "pharmacies" in D else []) + ["#vacances", "#voyage"]
    return "\n\n".join(x for x in l + [" ".join(c), " ".join(["#djerba", "#tunisie"] + tags[:3])] if x)
