"""Le carrousel de midi (4:5, 10 images au plus) : couverture, meteo et vols de demain, pharmacies de cette nuit."""
import modeles as M
from modeles import G, L, N, P, W, bloc, ciel, date_fr, e, ile, logo
import sources as Q
def page(corps, fond): return M.page(corps, fond).replace("height:1920px", "height:1350px")
def pied(texte, coul): return bloc(texte, f"left:64px;top:1262px;width:800px;color:{coul};font-size:26px;line-height:1.25") + logo("right:64px;top:1196px", 112, None if coul == N else L)
OMBRE = "linear-gradient(180deg,#051F2F66 0,#051F2F00 20%,#051F2F00 46%,#051F2FE0 100%)"
LEGER = "linear-gradient(180deg,#051F2F00 60%,#051F2FB8 84%,#051F2FE0 100%)"
def plein(chemin, cadrage, corps, haut=None): return page(M.photo(chemin, "inset:0", cadrage) + f'<div class=a style="inset:0;background:{haut or OMBRE}"></div>' + corps, N)
def photos(c, chemins):
    """Carrousel par lieu, theme ou envie : la photo occupe toute l'image, le texte tient en une phrase."""
    R = []; n = len(c["photos"])
    for i, (p, f) in enumerate(zip(c["photos"], chemins)):
        t = f'<div class=t style="font-size:{124 if max(map(len, c["titre"].split("<br>"))) < 12 else 104}px">{c["titre"]}</div><div class=b style="font-size:42px;margin-top:26px">{e(c["sous"])}</div>' if i == 0 else f'<div class=b style="font-size:50px;line-height:1.16;text-wrap:balance;max-width:800px">{e(p["texte"])}</div>' + (f'<div style="font-size:42px;line-height:1.2;margin-top:20px;max-width:800px;text-wrap:balance;color:{G};font-weight:650">{e(c["question"])}</div>' if i == n - 1 else "")
        R.append(plein(f, p["cadrage"], bloc(t, f"left:64px;right:64px;bottom:64px;color:{L}") + logo("right:56px;top:52px" if i == 0 else "right:64px;bottom:64px", 128 if i == 0 else 92, L), None if i == 0 else LEGER))
    return R
def legende_photos(c):
    cr = list(dict.fromkeys(p["credit"] for p in c["photos"])); t = c["titre"].replace("<br>", " ")
    return "\n\n".join([f"{t}{'' if t[-1] in '?.' else '.'} {c['sous']}", "\n".join(p["texte"] for p in c["photos"] if p["texte"]), c["question"], "Photos : " + ", ".join(cr) + ", via Wikimedia Commons, recadrées."])
def couverture(D, demain, fond=None):
    f = []
    if "arrivees" in D: f.append((len(D["arrivees"]["vols"]), "vols à l’arrivée"))
    if "departs" in D: f.append((len(D["departs"]["vols"]), "vols au départ"))
    if "pharmacies" in D: n = len(D["pharmacies"]["liste"]); f.append((n, f"pharmacie{'s' if n > 1 else ''} cette nuit"))
    if "meteo" in D: f.insert(0, (f'{D["meteo"]["max"]}°', M.MOTS[D["meteo"]["ciel"]].lower()))
    faits = "".join(f'<div style="flex:1"><div class=c style="font-size:120px">{n}</div><div class=b style="font-size:29px;line-height:1.1;margin-top:8px">{t}</div></div>' for n, t in f)
    corps = bloc(f'<div class=t style="font-size:132px">Demain<br>à Djerba</div><div class=b style="font-size:44px;margin:20px 0 40px">{e(date_fr(demain))}</div><div style="display:flex;gap:22px">{faits}</div>', f"left:64px;right:64px;bottom:60px;color:{L}") + logo("right:56px;top:52px", 128, L)
    return plein(fond["chemin"], fond["cadrage"], corps, "linear-gradient(180deg,#051F2F55 0,#051F2F00 22%,#051F2F00 34%,#051F2FF0 88%)") if fond else page(ile(860, "left:110px;top:-60px", W) + corps, N)
def meteo(d, jour):
    fond = W if d["ciel"] in ("soleil", "eclaircies") else N
    mom = "".join(f'<div style="flex:1;text-align:center"><div class=sm>{e(m["nom"])}</div><div style="height:126px;position:relative">{ciel(m["ciel"], 108, "left:calc(50% - 54px);top:10px")}</div><div class=b style="font-size:56px">{m["temp"]}°</div></div>' for m in d["moments"])
    infos = "".join(f'<div style="display:flex;justify-content:space-between;padding:15px 0;{"border-top:3px solid " + N + "33" if i else ""}"><span>{e(a)}</span><b class=b>{e(b)}</b></div>' for i, (a, b) in enumerate(d["infos"]))
    return page(bloc("Le temps<br>demain", f"left:64px;top:72px;color:{L};font-size:92px", "t") + bloc(e(date_fr(jour)), f"left:64px;top:268px;color:{L};font-size:40px")
        + bloc(f'{d["max"]}°', f"left:52px;top:336px;color:{L};font-size:270px", "c") + ciel(d["ciel"], 330, "right:64px;top:300px") + bloc(e(M.MOTS[d["ciel"]]), f"left:64px;top:578px;width:900px;color:{L};font-size:54px", "b")
        + bloc(mom, f"left:64px;right:64px;top:660px;display:flex;color:{L}") + bloc(infos, f"left:64px;right:64px;top:912px;background:{L};padding:8px 36px;border-radius:28px;font-size:36px")
        + pied(f'<b class=b style="font-size:28px">{e(d["conseil"])}</b><br>Prévisions : MET Norway, CC BY 4.0', L).replace("top:1262px", "top:1206px"), fond)
def vols(d, jour, sens):
    n = len(d["vols"]); nb = -(-n // 12); pas = -(-n // nb); arr = sens == "arrivees"; R = []
    for i in range(nb):
        V = d["vols"][i * pas:(i + 1) * pas]; h = min(94, 830 // max(8, len(V)))
        lig = "".join(f'<div style="display:grid;grid-template-columns:172px 1fr 250px;align-items:center;height:{h}px;border-top:3px solid {L}33"><b class=b style="font-size:46px;line-height:1;color:{G}">{e(v["heure"])}</b><span><b class=b style="font-size:{36 if len(v["ville"]) < 20 else 28}px;display:block;line-height:1">{e(v["ville"])}</b><span style="font-size:25px;line-height:1;display:block;margin-top:3px">{e(v["compagnie"])}</span></span><span style="text-align:right;font-size:28px;line-height:1.08">{e(v["vol"])}{"<br><b style=color:"+P+">"+e(v["statut"])+"</b>" if v.get("statut") else ""}</span></div>' for v in V)
        avion = f'<svg class=a viewBox="0 0 100 100" style="right:64px;top:84px;width:160px;transform:rotate({135 if arr else 45}deg)"><path d="M50 4c5 0 7 8 7 18v14l37 24v9L57 58v20l11 9v7l-18-5-18 5v-7l11-9V58L6 69v-9l37-24V22C43 12 45 4 50 4z" fill="{G}"/></svg>'
        R.append(page(bloc("Ils arrivent<br>à Djerba" if arr else "Ils quittent<br>l<span style=margin-right:.09em>’</span>île", f"left:64px;top:72px;color:{L};font-size:92px", "t") + avion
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
def composer(D, auj, demain, fond=None):
    """D : rubriques obtenues. Une rubrique absente disparait partout, couverture et legende comprises."""
    if len(D) < 2: raise Q.Absente("moins de deux rubriques vérifiées : pas de carrousel")
    P_ = [couverture(D, demain, fond)] + ([meteo(D["meteo"], demain)] if "meteo" in D else []) + [x for s in ("arrivees", "departs") if s in D for x in vols(D[s], demain, s)] + (pharmacies(D["pharmacies"], auj) if "pharmacies" in D else [])
    if len(P_) > 10: raise Q.Absente(f"{len(P_)} images : Instagram en accepte 10 au plus par l’API")
    return P_
def legende(D, auj, demain, phrase="", fond=None):
    l = [f"Demain à Djerba, {date_fr(demain)}."]
    if "meteo" in D: l.append(f"{D['meteo']['max']}° au plus chaud. {D['meteo']['conseil']}")
    v = [f"{len(D[s]['vols'])} vols {t}" for s, t in (("arrivees", "à l’arrivée"), ("departs", "au départ")) if s in D]
    if v: l.append(" et ".join(v) + ". Vérifie ton horaire avec ta compagnie.")
    if "pharmacies" in D: l.append("Pharmacies " + ("de garde et de nuit" if any(p["garde"] == "jour" for p in D["pharmacies"]["liste"]) else "de nuit") + f", {date_fr(auj)} (appelle avant) :\n" + "\n".join(f"{p['nom']}, {p['zone']} : {p['tel']}" for p in D["pharmacies"]["liste"]))
    s = (["OACA (vols)"] if v else []) + (["MET Norway, CC BY 4.0 (météo)"] if "meteo" in D else []) + (["pharmaciedegarde.tn et djerba.com.tn (pharmacies)"] if "pharmacies" in D else [])
    return "\n\n".join(x for x in [*l, phrase, "Envoie-le à quelqu’un qui atterrit demain." if "arrivees" in D else "", "Sources : " + ", ".join(s) + "." + (f"\n{fond['credit']}, recadrée." if fond else "")] if x)
