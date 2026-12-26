"""Le carrousel de midi (4:5, 10 images au plus) : couverture, meteo d'aujourd'hui et de demain, pharmacies de cette nuit, vols a venir aujourd'hui et vols de demain."""
import re
from datetime import timedelta
import modeles as M
from modeles import G, L, N, P, W, bloc, ciel, date_fr, e, ile, logo
import sources as Q
def cadres():
    import sys; from pathlib import Path
    d = str(Path(__file__).resolve().parents[1] / "v3/gabarits")
    if d not in sys.path: sys.path.append(d)
    import cadres as X; return X
def page(corps, fond): return M.page(corps, fond).replace("height:1920px", "height:1350px")
def pied(texte, coul): return bloc(texte, f"left:64px;top:1262px;width:800px;color:{coul};font-size:26px;line-height:1.25") + logo("right:64px;top:1196px", 112, None if coul == N else L)
OMBRE = "linear-gradient(180deg,#051F2F66 0,#051F2F00 20%,#051F2F00 46%,#051F2FE0 100%)"
def plein(chemin, cadrage, corps, haut=None): return page(M.photo(chemin, "inset:0", cadrage) + f'<div class=a style="inset:0;background:{haut or OMBRE}"></div>' + corps, N)
def couverture(D, jour, fond=None):   # le cadre « vague » de la charte : la photo, un mot, la date, la temperature dans le soleil
    X = cadres(); f = X.N; photo = X.cadre_vague(fond["chemin"], fond["cadrage"], f) if fond else ile(860, "left:110px;top:60px", W)
    t = X.bloc(f"left:48px;top:1010px;width:250px;height:250px;border-radius:50%;background:{X.G};color:{X.N};display:grid;place-items:center;font-size:104px;letter-spacing:-.05em", f'{D["meteo"]["max"]}°', "t") if "meteo" in D else ""
    g = 326 if t else 56
    return X.page(photo + t + X.bloc(f"left:{g}px;top:{1164 if any(k.endswith("2") for k in D) else 1172}px;width:{850 - g}px;font-size:{51 if any(k.endswith("2") for k in D) else 72}px;line-height:1.02", "Aujourd’hui<br>et demain" if any(k.endswith("2") for k in D) else "Aujourd’hui", "t") + X.bloc(f"left:{g + 4}px;top:1274px;font-size:36px;font-weight:600", e(date_fr(jour))) + X.logo("right:48px;top:1154px", f, 134), f)
def meteo(J2):
    """J2 : [(« Aujourd’hui », jour, donnees), (« Demain », jour, donnees)], un seul bloc s'il manque un jour."""
    def moitie(nom, jour, d, y):
        mom = "".join(f'<div style="flex:1"><div style="font-size:30px">{e(m["nom"])}</div><div class=b style="font-size:50px;margin-top:4px">{m["temp"]}°</div></div>' for m in d["moments"]) + f'<div style="flex:1"><div style="font-size:30px">Vent</div><div class=b style="font-size:50px;margin-top:4px;white-space:nowrap">{e(dict(d["infos"])["Vent"].split(",")[0])}</div></div>'
        return bloc(e(nom), f"left:64px;top:{y}px;color:{L};font-size:76px", "t") + bloc(e(date_fr(jour)), f"left:66px;top:{y + 84}px;color:{L};font-size:36px") + bloc(f'{d["max"]}°', f"left:56px;top:{y + 160}px;color:{L};font-size:190px", "c") + bloc(e(M.MOTS[d["ciel"]]), f"left:330px;top:{y + 218}px;color:{L};font-size:46px", "b") + ciel(d["ciel"], 210, f"right:64px;top:{y + 60}px") + bloc(mom, f"left:64px;right:64px;top:{y + 350}px;display:flex;gap:20px;color:{L}")
    fond = lambda d: W if d["ciel"] in ("soleil", "eclaircies") else N
    f2 = f'<div class=a style="left:0;right:0;top:600px;bottom:0;background:{N if fond(J2[0][2]) == W else W}"></div>' if len(J2) > 1 else ""
    return page(f2 + "".join(moitie(*x, 72 + 600 * i) for i, x in enumerate(J2)) + pied("", L), fond(J2[0][2]))
def a_venir(V, t):
    """Garde les vols pas encore passes a l'heure t (HH:MM), en tenant compte d'un retard annonce."""
    def h(v):
        m = re.search(r"Prévu (\d\d:\d\d)", v.get("statut") or ""); return m[1] if m else v["heure"]
    return [v for v in V if h(v) >= t or h(v) < v["heure"] and "Prévu" in v["statut"] or v.get("statut") == "Retardé"]
def vols(d, jour, sens, quand="Demain"):
    n = len(d["vols"]); nb = -(-n // 16); pas = -(-n // nb); arr = sens == "arrivees"; R = []
    for i in range(nb):
        V = d["vols"][i * pas:(i + 1) * pas]; h = min(76, 840 // max(8, len(V)))
        lig = "".join(f'<div style="display:grid;grid-template-columns:150px 1fr auto;align-items:center;height:{h}px;border-top:2px solid {L}33;white-space:nowrap"><b class=b style="font-size:38px;color:{G}">{e(v["heure"])}</b><span style="overflow:hidden;text-overflow:ellipsis"><b class=b style="font-size:{34 if len(v["ville"]) < 20 else 27}px">{e(v["ville"])}</b><span style="font-size:24px;margin-left:16px;opacity:.85">{e(v["compagnie"])}</span></span><span style="text-align:right;font-size:26px">{"<b style=color:"+P+">"+e(v["statut"])+"</b> &nbsp;" if v.get("statut") else ""}{e(v["vol"])}</span></div>' for v in V)
        avion = f'<svg class=a viewBox="0 0 100 100" style="right:64px;top:84px;width:160px;transform:rotate({135 if arr else 45}deg)"><path d="M50 4c5 0 7 8 7 18v14l37 24v9L57 58v20l11 9v7l-18-5-18 5v-7l11-9V58L6 69v-9l37-24V22C43 12 45 4 50 4z" fill="{G}"/></svg>'
        R.append(page(bloc("Ils arrivent<br>chez nous !" if arr else "Ils repartent…<br>déjà ?", f"left:64px;top:72px;color:{L};font-size:92px", "t") + avion
            + bloc(f"<b class=b>{e(quand)}</b>, " + e(date_fr(jour)) + (" · arrivées" if arr else " · départs") + (" à venir" if quand != "Demain" else "") + (f" · {i+1}/{nb}" if nb > 1 else ""), f"left:64px;top:268px;color:{L};font-size:38px") + bloc(lig, f"left:64px;right:64px;top:338px;color:{L}")
            + pied(f'Un horaire peut changer : vérifie avec ta compagnie.', L), N))
    return R
def pharmacies(d, jour):
    S = d["liste"]; T = [S[i:i+5] for i in range(0, len(S), 5)]; nuit = all(p["garde"] == "nuit" for p in S)
    croix = f'<svg class=a viewBox="0 0 100 100" style="right:64px;top:84px;width:160px"><path d="M36 6h28v30h30v28H64v30H36V64H6V36h30z" fill="{L}"/></svg>'
    def carte(p): return f'<div style="background:{L};border-radius:26px;padding:20px 32px 22px;margin-bottom:16px;display:grid;grid-template-columns:1fr auto;gap:4px 20px;align-items:center"><b class=b style="font-size:{38 if len(p["nom"]) < 32 else 31}px;line-height:1.12">{e(p["nom"])}</b><b class=b style="font-size:27px;background:{N if p["garde"]=="nuit" else G};color:{L if p["garde"]=="nuit" else N};border-radius:30px;padding:4px 22px 6px;justify-self:end">{"Nuit" if p["garde"]=="nuit" else "Jour"}</b><span style="font-size:30px;line-height:1.2">{e(p["zone"])}, {e(p["adresse"])}</span><b class=b style="font-size:37px;color:{W};white-space:nowrap">{e(p["tel"])}</b></div>'
    # Ce qui n'est pas confirme n'apparait pas, et on ne l'ecrit pas (demande du proprietaire, 26/12/2026).
    return [page(bloc("Pharmacies<br>" + ("cette nuit" if nuit else "de garde"), f"left:64px;top:72px;color:{L};font-size:92px", "t") + croix + bloc(e(date_fr(jour)), f"left:64px;top:268px;color:{L};font-size:38px")
        + bloc("".join(map(carte, t)), "left:64px;right:64px;top:344px") + bloc('Appelle avant de te déplacer.<br>Urgence médicale : 190 (SAMU)', f"left:64px;top:1206px;width:800px;color:{L};font-size:33px", "b")
        + pied('', L), W) for t in T]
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
def legende(D, auj, fond=None):
    """Dit ce que montre le carrousel, sans accroche hors sujet. Courte : les horaires et les numeros sont sur les images."""
    c = (["Météo : MET Norway, CC BY 4.0."] if "meteo" in D or "meteo2" in D else []) + ([f"{fond['credit']}, recadrée."] if fond else [])   # imposes par leur licence CC BY
    q = (["la météo"] if "meteo" in D or "meteo2" in D else []) + (["les vols"] if any(k.startswith(("arr", "dep")) for k in D) else []) + (["les pharmacies de cette nuit"] if "pharmacies" in D else [])
    l = [f"Djerba, aujourd’hui{' et demain' if any(k.endswith('2') for k in D) else ''} : {', '.join(q[:-1]) + ' et ' if len(q) > 1 else ''}{q[-1]}.", M.date_fr(auj).capitalize() + ".", "Pharmacies : appelle avant de te déplacer." if "pharmacies" in D else "", " ".join(c)]
    return "\n\n".join(x for x in l if x)
