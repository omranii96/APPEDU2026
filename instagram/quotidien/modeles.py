"""Les 8 rubriques du jour : chaque fonction prend des donnees et rend une page HTML aux couleurs de la charte."""
import os, sys, html, math
ICI = os.path.dirname(os.path.abspath(__file__)); CH = os.path.join(ICI, "..", "charte"); sys.path.insert(0, CH)
_c = os.getcwd(); os.chdir(CH)
import ile as S, lsvg, isle_ref as R  # noqa: E402
os.chdir(_c)
N, G, W, P, L = S.NAVY, S.GOLD, S.WAVE, S.PINK, S.LIME
JOURS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split()
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
def date_fr(d): return f"{JOURS[d.weekday()]} {'1er' if d.day == 1 else d.day} {MOIS[d.month-1]}"
def e(s): return html.escape(str(s or "")).replace("'", "’").replace("&#x27;", "’")
def police():
    for r, _, fs in os.walk(os.path.join(CH, "fonts")):
        for f in fs:
            if "archivo" in f.lower() and "normal" in f and f.endswith("woff2"): return "file://" + os.path.abspath(os.path.join(r, f))
CSS = f"""@font-face{{font-family:A;src:url({police()});font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;height:1920px;overflow:hidden;font:500 38px/1.3 A;color:{N};position:relative}}
.a{{position:absolute}}.t{{font:700 104px/.98 A;font-stretch:125%;letter-spacing:-.03em;text-wrap:balance}}.b{{font-weight:650;font-stretch:112%}}
.c{{font:800 200px/.84 A;font-stretch:62%;letter-spacing:-.02em;text-transform:uppercase}}.sm{{font-size:32px}}svg{{display:block}}"""
def page(corps, fond): return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="background:{fond}">{corps}'
def bloc(s, st, cl=""): return f'<div class="a {cl}" style="{st}">{s}</div>'
def logo(st, w=190, mono=None): return f'<div class=a style="width:{w}px;{st}">{lsvg.svg(mono=mono)}</div>'
def photo(f, st, pos="50% 50%"): return f'<div class=a style="background:url(file://{f}) {pos}/cover;{st}"></div>'
def ile(w, st, fill, pts=()):
    ps = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" stroke="{fill}" stroke-width="{r/3:.0f}"/>' for x, y, r, c in pts)
    return f'<svg class=a viewBox="-8 -8 616 572" style="width:{w}px;{st}"><path d="{S.BODY}" fill="{fill}"/>{ps}</svg>'
def point(lon, lat, r=36, c=P): x, y = R.xy(lon, lat); return (x, y, r, c)
def taille(s, grand, seuil, mini): return max(mini, round(grand * min(1, seuil / max(1, max(map(len, str(s).split())) * 1.0, len(str(s)) / 2.1))))

# --- infos pratiques -------------------------------------------------------------------------------------------
def ciel(kind, w, st):
    nuage = f'<path d="M95 205a52 52 0 0 1 4-104 76 76 0 0 1 146-14 60 60 0 0 1 6 118z" fill="{L}"/>'
    soleil = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{G}"/>'
    pluie = "".join(f'<path d="M{x} 226l-14 46" stroke="{G}" stroke-width="13" stroke-linecap="round"/>' for x in (120, 170, 220))
    d = {"soleil": soleil(160, 150, 118), "eclaircies": soleil(206, 104, 78) + nuage, "nuages": nuage,
         "pluie": nuage + pluie, "orage": nuage + f'<path d="M176 200l-34 56h34l-16 50 58-68h-34l20-38z" fill="{G}"/>',
         "lune": f'<path d="M214 224A92 92 0 1 1 176 62a74 74 0 0 0 38 162z" fill="{G}"/>', "brouillard": "".join(f'<path d="M50 {y}H270" stroke="{L}" stroke-width="20" stroke-linecap="round"/>' for y in (110, 160, 210))}
    return f'<svg class=a viewBox="22 20 288 300" style="width:{w}px;{st}">{d[kind]}</svg>'
MOTS = {"soleil": "Grand soleil", "eclaircies": "Belles éclaircies", "nuages": "Ciel voilé", "pluie": "Un peu de pluie", "orage": "Orage possible", "brouillard": "Brume"}
def meteo(d, jour):
    c = d["ciel"]; fond = {"soleil": W, "eclaircies": W}.get(c, N)
    mom = "".join(f'<div style="flex:1;text-align:center"><div class=sm>{e(m["nom"])}</div><div style="height:150px;position:relative">{ciel(m["ciel"], 128, "left:calc(50% - 64px);top:14px")}</div><div class=b style="font-size:60px">{m["temp"]}°</div></div>' for m in d["moments"])
    infos = "".join(f'<div style="display:flex;justify-content:space-between;padding:22px 0;{"border-top:3px solid " + N + "33" if i else ""}"><span>{e(a)}</span><b class=b>{e(b)}</b></div>' for i, (a, b) in enumerate(d["infos"]))
    return page(bloc(e("Météo à Djerba"), f"left:64px;top:240px;color:{L};font-size:84px", "t") + bloc(e(date_fr(jour)), f"left:64px;top:336px;color:{L};font-size:42px")
        + ciel(c, 400, "right:44px;top:410px") + bloc(f'{d["max"]}°', f"left:46px;top:430px;color:{L};font-size:400px", "c")
        + bloc(e(MOTS[c]), f"left:64px;top:800px;width:700px;color:{L};font-size:60px", "b")
        + bloc(mom, f"left:64px;right:64px;top:920px;height:290px;display:flex;color:{L}")
        + bloc(infos, f"left:64px;right:64px;top:1240px;background:{L};padding:14px 40px;border-radius:32px;font-size:40px")
        + bloc(e(d["conseil"]), f"left:64px;top:1630px;width:680px;color:{L};font-size:40px", "b") + logo("right:64px;top:1612px", 140, L)
        + bloc("Prévisions : MET Norway, CC BY 4.0", f"left:64px;top:1770px;color:{L};font-size:26px"), fond)

def vols(d, jour, sens):
    """sens = arrivees ou departs. Tous les vols : une image par tranche de 11."""
    arr = sens == "arrivees"; n = len(d["vols"]); nb = -(-n // 11); pas = -(-n // nb)
    return [_vols(d, jour, arr, d["vols"][i * pas:(i + 1) * pas], i + 1, nb) for i in range(nb)]
def _vols(d, jour, arr, vols, page_n, nb):
    lig = "".join(f'<div style="display:grid;grid-template-columns:180px 1fr 230px;align-items:center;height:{min(106, 970 // max(9, len(vols)))}px;border-top:3px solid {L}33"><b class=b style="font-size:50px;color:{G}">{e(v["heure"])}</b><span><b class=b style="font-size:{38 if len(v["ville"]) < 18 else 30}px;display:block;line-height:1">{e(v["ville"])}</b><span style="font-size:26px;line-height:1;display:block;margin-top:4px">{e(v.get("compagnie"))}</span></span><span style="text-align:right;font-size:30px;line-height:1.15">{e(v["vol"])}{"<br><b style=color:"+P+">"+e(v["statut"])+"</b>" if v.get("statut") else ""}</span></div>' for v in vols)
    avion = f'<svg class=a viewBox="0 0 100 100" style="right:70px;top:250px;width:170px;transform:rotate({135 if arr else 45}deg)"><path d="M50 4c5 0 7 8 7 18v14l37 24v9L57 58v20l11 9v7l-18-5-18 5v-7l11-9V58L6 69v-9l37-24V22C43 12 45 4 50 4z" fill="{G}"/></svg>'
    return page(bloc("Ils arrivent<br>à Djerba" if arr else "Ils quittent<br>l<span style=margin-right:.09em>’</span>île", f"left:64px;top:240px;color:{L};font-size:96px", "t") + avion
        + bloc(e(date_fr(jour)) + (" · arrivées" if arr else " · départs") + (f" · {page_n}/{nb}" if nb > 1 else ""), f"left:64px;top:446px;color:{L};font-size:40px")
        + bloc(lig, f"left:64px;right:64px;top:530px;color:{L}")
        + bloc("Un horaire peut changer : vérifie avec ta compagnie avant de partir.", f"left:64px;top:1540px;width:700px;color:{L};font-size:34px")
        + bloc(f'Source : {e(d["source"])}, relevé à {e(d["releve"])}', f"left:64px;top:1650px;width:760px;color:{L};font-size:26px") + logo("right:64px;top:1510px", 170, L), N)

def pharmacies(d, jour):
    """d["liste"] : nom, zone, adresse, tel, garde (jour|nuit). 5 au plus par image."""
    lig = "".join(f'<div style="background:{L};border-radius:28px;padding:26px 34px 28px;margin-bottom:20px;display:grid;grid-template-columns:1fr auto;gap:4px 20px"><b class=b style="font-size:42px;line-height:1.12">{e(p["nom"])}</b><b class=b style="font-size:30px;background:{N if p["garde"]=="nuit" else G};color:{L if p["garde"]=="nuit" else N};border-radius:30px;padding:6px 24px 8px;align-self:start;justify-self:end">{"Nuit" if p["garde"]=="nuit" else "Jour"}</b><span style="font-size:32px">{e(p["zone"])}, {e(p["adresse"])}</span><b class=b style="font-size:38px;color:{W};white-space:nowrap">{e(p["tel"])}</b></div>' for p in d["liste"][:5])
    croix = f'<svg class=a viewBox="0 0 100 100" style="right:64px;top:250px;width:170px"><path d="M36 6h28v30h30v28H64v30H36V64H6V36h30z" fill="{L}"/></svg>'
    return page(bloc("Pharmacies<br>de " + ("nuit" if all(p["garde"] == "nuit" for p in d["liste"]) else "garde"), f"left:64px;top:240px;color:{L};font-size:100px", "t") + croix + bloc(e(date_fr(jour)), f"left:64px;top:456px;color:{L};font-size:42px")
        + bloc(lig, "left:64px;right:64px;top:540px") + bloc("Appelle avant de te déplacer.<br>Urgence médicale : 190 (SAMU)", f"left:64px;top:1510px;width:720px;color:{L};font-size:42px", "b")
        + bloc(f'Source : {e(d["source"])}, relevé le {e(d["verifie"])}', f"left:64px;top:1650px;width:720px;color:{L};font-size:26px") + logo("right:64px;top:1500px", 160, L), W)

# --- zooms du jour ---------------------------------------------------------------------------------------------
def titre(f, y, grand, coul, h=250, larg=952):
    "Nom puis raison, l'un sous l'autre : un nom long ne recouvre jamais la phrase."
    return bloc(f'<div class=t style="font-size:{taille(f["nom"], grand, 17, 50)}px;color:{coul[0]};line-height:1">{e(f["nom"])}</div><div style="font-size:38px;color:{coul[1]};margin-top:20px;text-wrap:balance">{e(f["pourquoi"])}</div>', f"left:64px;top:{y}px;width:{larg}px;height:{h}px")
def trois(f, coul, y, filet=None):
    return "".join(bloc(f'<b class=b style="display:block;font-size:40px;line-height:1.1;margin-bottom:6px">{e(b)}</b><span style="font-size:30px">{e(a)}</span>', f"left:{64+i*324}px;top:{y}px;width:300px;color:{coul};border-top:4px solid {filet or coul};padding-top:20px") for i, (a, b) in enumerate(f["infos"][:3]))
def restaurant(f, jour):
    return page(bloc("Le restaurant<br>du jour", f"left:64px;top:240px;font-size:72px", "t") + logo("right:64px;top:236px", 150, N)
        + bloc("", f"left:150px;top:440px;width:780px;height:780px;border-radius:50%;background:{L};box-shadow:0 30px 60px #051f2f44") + photo(f["photo"], "left:206px;top:496px;width:668px;height:668px;border-radius:50%", f.get("cadrage", "50% 50%"))
        + titre(f, 1262, 84, (N, N)) + trois(f, N, 1520), G)
def hotel(f, jour):
    return page(photo(f["photo"], "left:140px;top:460px;width:800px;height:800px;border-radius:400px 400px 0 0", f.get("cadrage", "50% 50%")) + bloc("", f"left:110px;top:1260px;width:860px;height:22px;background:{G}")
        + bloc("L’hôtel du jour", f"left:64px;top:250px;color:{L};font-size:92px", "t") + titre(f, 1312, 78, (L, L), 230, 780) + trois(f, L, 1550) + logo("right:64px;top:1330px", 130, L), W)
def excursion(f, jour):
    enc = f"left:64px;top:240px;width:952px;height:1440px;background:{L};border-radius:44px;-webkit-mask:radial-gradient(circle 34px at 0 930px,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 34px at 100% 930px,transparent 98%,#000) right/51% 100% no-repeat"
    return page(bloc(photo(f["photo"], "left:0;top:0;width:952px;height:640px", f.get("cadrage", "50% 50%")) + bloc("L’excursion du jour", f"left:0;top:560px;background:{G};padding:16px 34px 20px 48px;font-size:42px", "b")
        + bloc(e(f["nom"]), f"left:48px;top:688px;width:856px;font-size:{taille(f['nom'],80,17,52)}px", "t") + f'<div class=a style="left:52px;right:52px;top:928px;border-top:5px dashed {N}55"></div>'
        + bloc(e(f["pourquoi"]), "left:48px;top:975px;width:856px;font-size:38px")
        + "".join(bloc(f'<span style="font-size:28px">{e(a)}</span><br><b class=b style="font-size:38px">{e(b)}</b>', f"left:{48+i*296}px;top:1110px;width:280px;line-height:1.2") for i, (a, b) in enumerate(f["infos"][:3]))
        + bloc(e(f["action"]), f"left:48px;right:48px;bottom:48px;background:{N};color:{L};border-radius:60px;text-align:center;padding:28px;font-size:38px", "b"), enc), P)
def activite(f, jour):
    return page(photo(f["photo"], "left:0;top:0;width:1080px;height:1180px;clip-path:polygon(0 0,100% 0,100% 78%,0 100%)", f.get("cadrage", "50% 50%"))
        + bloc("L’activité<br>du jour", f"left:64px;top:240px;background:{L};color:{N};padding:22px 34px 30px;font-size:62px", "t")
        + titre(f, 1180, 100, (G, L), 330) + trois(f, L, 1530, G) + logo("right:64px;top:1030px", 140, L), N)
def spot(f, jour):
    x = [point(*f["gps"], 44)] if f.get("gps") else []
    return page(photo(f["photo"], "inset:0", f.get("cadrage", "50% 50%")) + bloc("", f"left:0;right:0;top:0;height:640px;background:linear-gradient({N}cc,transparent)")
        + bloc("Le spot du jour", f"left:64px;top:250px;color:{L};font-size:92px", "t") + bloc(e(date_fr(jour)), f"left:64px;top:354px;color:{L};font-size:40px")
        + bloc(bloc(e(f["nom"]), f"left:44px;top:40px;width:600px;font-size:{taille(f['nom'],66,13,46)}px", "t") + bloc(e(f["pourquoi"]), "left:44px;top:190px;width:590px;font-size:36px")
        + (ile(230, "right:40px;top:52px", N, x)) + bloc(e(f["lieu"]), "right:40px;top:276px;width:230px;text-align:center;font-size:32px", "b"), f"left:64px;top:1290px;width:952px;height:390px;background:{L};border-radius:36px"), N)

def adresse(f, jour):
    """Fiche sans photo : une vraie adresse sur la carte. Rien n'est promis sur la qualite ni les horaires."""
    T = {"restaurant": ("Une table<br>à Djerba", G, N, W, "Tu y as déjà mangé ? Raconte-nous tout."), "hotel": ("Un hôtel<br>à Djerba", W, L, L, "Tu y as déjà dormi ? On veut ton avis."), "activite": ("Une visite<br>à Djerba", P, N, N, "Tu y es déjà passé ? C’était comment ?")}[f["rubrique"]]
    fond, enc, carte, q = T[1:]; pt = P if f["rubrique"] == "restaurant" else G if f["rubrique"] == "hotel" else L
    return page(bloc(T[0], f"left:64px;top:240px;color:{enc};font-size:96px", "t") + logo("right:64px;top:240px", 160, None if enc == N else L)
        + ile(820, "left:130px;top:470px", carte if fond != W else L, [point(*f["gps"], 40, pt)])
        + bloc(f'<div class=t style="font-size:{taille(f["nom"], 84, 16, 50)}px;line-height:1">{e(f["nom"])}</div><div class=b style="font-size:44px;margin-top:22px">Côté {e(f["lieu"])} · {e(f["tel"])}</div><div style="font-size:38px;margin-top:20px">{e(q)}</div>', f"left:64px;right:64px;top:1240px;color:{enc}")
        + bloc("Appelle avant d’y aller : horaires et saison peuvent changer.<br>" + e(f["credit"]), f"left:64px;right:64px;top:1600px;color:{enc};font-size:26px"), fond)
