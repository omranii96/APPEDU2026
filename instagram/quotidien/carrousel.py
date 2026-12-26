"""Le carrousel de midi (4:5, 10 images au plus) : couverture, meteo et vols du jour, pharmacies de cette nuit."""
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
    return X.page(photo + t + X.bloc(f"left:{g}px;top:1172px;width:{850 - g}px;font-size:72px", "Aujourd’hui", "t") + X.bloc(f"left:{g + 4}px;top:1274px;font-size:36px;font-weight:600", e(date_fr(jour))) + X.logo("right:48px;top:1154px", f, 134), f)
def meteo(d, jour):
    fond = W if d["ciel"] in ("soleil", "eclaircies") else N
    mom = "".join(f'<div style="flex:1;text-align:center"><div class=sm>{e(m["nom"])}</div><div style="height:126px;position:relative">{ciel(m["ciel"], 108, "left:calc(50% - 54px);top:10px")}</div><div class=b style="font-size:56px">{m["temp"]}°</div></div>' for m in d["moments"])
    return page(bloc("On met quoi<br>aujourd’hui ?", f"left:64px;top:72px;color:{L};font-size:92px", "t") + bloc(e(date_fr(jour)), f"left:64px;top:268px;color:{L};font-size:40px")
        + bloc(f'{d["max"]}°', f"left:52px;top:336px;color:{L};font-size:270px", "c") + ciel(d["ciel"], 330, "right:64px;top:300px") + bloc(e(M.MOTS[d["ciel"]]), f"left:64px;top:578px;width:900px;color:{L};font-size:54px", "b")
        + bloc(mom, f"left:64px;right:64px;top:820px;display:flex;color:{L}")
        + pied(f'<b class=b style="font-size:28px">{e(d["conseil"])}</b><br>Prévisions : MET Norway, CC BY 4.0', L).replace("top:1262px", "top:1206px"), fond)
def vols(d, jour, sens):
    n = len(d["vols"]); nb = -(-n // 12); pas = -(-n // nb); arr = sens == "arrivees"; R = []
    for i in range(nb):
        V = d["vols"][i * pas:(i + 1) * pas]; h = min(94, 830 // max(8, len(V)))
        lig = "".join(f'<div style="display:grid;grid-template-columns:172px 1fr 250px;align-items:center;height:{h}px;border-top:3px solid {L}33"><b class=b style="font-size:46px;line-height:1;color:{G}">{e(v["heure"])}</b><span><b class=b style="font-size:{36 if len(v["ville"]) < 20 else 28}px;display:block;line-height:1">{e(v["ville"])}</b><span style="font-size:25px;line-height:1;display:block;margin-top:3px">{e(v["compagnie"])}</span></span><span style="text-align:right;font-size:28px;line-height:1.08">{e(v["vol"])}{"<br><b style=color:"+P+">"+e(v["statut"])+"</b>" if v.get("statut") else ""}</span></div>' for v in V)
        avion = f'<svg class=a viewBox="0 0 100 100" style="right:64px;top:84px;width:160px;transform:rotate({135 if arr else 45}deg)"><path d="M50 4c5 0 7 8 7 18v14l37 24v9L57 58v20l11 9v7l-18-5-18 5v-7l11-9V58L6 69v-9l37-24V22C43 12 45 4 50 4z" fill="{G}"/></svg>'
        R.append(page(bloc("Ils arrivent<br>chez nous !" if arr else "Ils repartent…<br>déjà ?", f"left:64px;top:72px;color:{L};font-size:92px", "t") + avion
            + bloc(e(date_fr(jour)) + (" · arrivées" if arr else " · départs") + (f" · {i+1}/{nb}" if nb > 1 else ""), f"left:64px;top:268px;color:{L};font-size:38px") + bloc(lig, f"left:64px;right:64px;top:338px;color:{L}")
            + pied(f'Un horaire peut changer : vérifie avec ta compagnie.<br>Source : {e(d["source"])}, relevé à {e(d["releve"])}', L), N))
    return R
def pharmacies(d, jour):
    S = d["liste"]; T = [S[i:i+5] for i in range(0, len(S), 5)]; nuit = all(p["garde"] == "nuit" for p in S)
    croix = f'<svg class=a viewBox="0 0 100 100" style="right:64px;top:84px;width:160px"><path d="M36 6h28v30h30v28H64v30H36V64H6V36h30z" fill="{L}"/></svg>'
    def carte(p): return f'<div style="background:{L};border-radius:26px;padding:20px 32px 22px;margin-bottom:16px;display:grid;grid-template-columns:1fr auto;gap:4px 20px;align-items:center"><b class=b style="font-size:{38 if len(p["nom"]) < 32 else 31}px;line-height:1.12">{e(p["nom"])}</b><b class=b style="font-size:27px;background:{N if p["garde"]=="nuit" else G};color:{L if p["garde"]=="nuit" else N};border-radius:30px;padding:4px 22px 6px;justify-self:end">{"Nuit" if p["garde"]=="nuit" else "Jour"}</b><span style="font-size:30px;line-height:1.2">{e(p["zone"])}, {e(p["adresse"])}</span><b class=b style="font-size:37px;color:{W};white-space:nowrap">{e(p["tel"])}</b></div>'
    # Le week-end, la garde de journee n'est souvent connue qu'apres 13 h : on le dit au lieu de laisser croire que la liste est complete.
    note = "Garde de journée du week-end : pas confirmée à midi.<br>" if nuit and jour.weekday() >= 5 else ""
    return [page(bloc("Pharmacies<br>" + ("cette nuit" if nuit else "de garde"), f"left:64px;top:72px;color:{L};font-size:92px", "t") + croix + bloc(e(date_fr(jour)), f"left:64px;top:268px;color:{L};font-size:38px")
        + bloc("".join(map(carte, t)), "left:64px;right:64px;top:344px") + bloc(f'{note}Appelle avant de te déplacer.<br>Urgence médicale : 190 (SAMU)', f"left:64px;top:{1096 if note else 1142}px;width:800px;color:{L};font-size:33px", "b")
        + pied(f'Source : {e(d["source"])}, relevé le {e(d["verifie"])}', L), W) for t in T]
def composer(D, auj, fond=None):
    """D : rubriques obtenues. Une rubrique absente disparait partout, couverture et legende comprises."""
    if len(D) < 2: raise Q.Absente("moins de deux rubriques vérifiées : pas de carrousel")
    P_ = [couverture(D, auj, fond)] + ([meteo(D["meteo"], auj)] if "meteo" in D else []) + [x for s in ("arrivees", "departs") if s in D for x in vols(D[s], auj, s)] + (pharmacies(D["pharmacies"], auj) if "pharmacies" in D else [])
    if len(P_) > 10: raise Q.Absente(f"{len(P_)} images : Instagram en accepte 10 au plus par l’API")
    return P_
def legende(D, auj, fond=None):
    """Dit ce que montre le carrousel, sans accroche hors sujet. Courte : les horaires et les numeros sont sur les images, on ne les recopie pas."""
    s = (["OACA"] if "arrivees" in D or "departs" in D else []) + (["MET Norway, CC BY 4.0"] if "meteo" in D else []) + (["pharmaciedegarde.tn et djerba.com.tn"] if "pharmacies" in D else [])
    q = [n for k, n in (("meteo", "la météo"), ("arrivees", "les arrivées"), ("departs", "les départs"), ("pharmacies", "les pharmacies " + ("de cette nuit" if all(p["garde"] == "nuit" for p in D.get("pharmacies", {}).get("liste", [])) else "de garde"))) if k in D]
    l = [f"Aujourd’hui à Djerba, {M.date_fr(auj)} : " + ", ".join(q[:-1]) + f" et {q[-1]}.", "Pharmacies : appelle avant de te déplacer." if "pharmacies" in D else "", "Sources : " + ", ".join(s) + "." + (f"\n{fond['credit']}, recadrée." if fond else "")]
    return "\n\n".join(x for x in l if x)
