"""Mise en page « magazine » : fiches de lieux avec liens, carte de l'ile, programmes. Meme charte que ../../guides/fabrique.py, dont fabriquer.py passe les outils (B, Y)."""
import importlib.util, re
from pathlib import Path
from urllib.parse import quote
s = importlib.util.spec_from_file_location("ile", Path(__file__).resolve().parents[2] / "charte/ile.py"); I_ = importlib.util.module_from_spec(s); s.loader.exec_module(I_)
B = Y = None; N, I, J = "#051F2F", "#F7F7F2", "#F6B93B"; RO = "#B23A2B"; PL = "#D9503F"
def pilule(t, plein, nuit): return f'<span style="display:inline-block;white-space:nowrap;border-radius:99px;padding:.3em .95em;font-weight:700;font-size:.8em;line-height:1.2;{f"background:{J};color:{N};border:2px solid {J}" if plein else f"border:2px solid {(I if nuit else N)}66"}">{t}</span>'
def lien(u, t): return f'<a href="{u}" style="color:inherit;text-decoration:none">{t}</a>'
def balises(h, Q):   # [[ig:compte]] [[site:adresse]]
    h = re.sub(r"\[\[ig:([\w.]+)\]\]", lambda m: f'<a href="https://www.instagram.com/{m[1]}/" style="color:inherit;font-weight:800;text-decoration:underline;text-underline-offset:.16em">@{m[1]}</a>', h)
    return re.sub(r"\[\[site:([\w.]+)\]\]", lambda m: f'<a href="https://www.{m[1]}" style="color:inherit;font-weight:800;text-decoration:underline;text-underline-offset:.16em">{m[1]}</a>', h)
def carte(Q, k): return "https://www.google.com/maps/search/?api=1&amp;query=" + quote(Q[k])
def tete(x, i, n, nuit, y=70, w=800, h=200, z=92): return B.titre(x[1], x[2], f"left:64px;top:{y}px", h, w, z, I if nuit else N, J if nuit else N, "#F3A597" if nuit else PL) + Y.logo(f"right:56px;top:{y+6}px", 112, nuit)
def pied(i, n, nuit): return Y.bloc(f"{i}/{n}", f"right:60px;bottom:26px;color:{I if nuit else N};font-size:26px;font-weight:700") + f'<div class=a id="p{i}" style="left:0;top:0;width:1px;height:1px"></div>'
def boite(c, g):
    if not c: return ""
    a, _, b = c.rpartition("|"); return B.fit(f'<b style="font-weight:800">{B.e(a or "Le conseil")} : </b>{balises(B.e(b), g["Q"])}', f"left:64px;width:830px;bottom:40px;background:{J};color:{N};padding:18px 28px;font-weight:600;line-height:1.28;border-radius:6px", 134, 30, 24)
def colonne(k, y, h, z, m): return B.fit("".join(k), f"left:64px;right:64px;top:{y}px;height:{h}px;display:flex;flex-direction:column;justify-content:space-between;gap:.5em", h, z, m)
def lieux(M, g, x, i, n, web):
    d = x[3]; nuit = d["nuit"]; k = d["cartes"]; f, p, _ = M.photo(x[0]) if x[0] else ("", "", ""); hp = {2: 520, 3: 400, 4: 290, 5: 200}[len(k)] if f else 44; co = I if nuit else N; h = 1350 - hp - 210 - (176 if d["conseil"] else 70)
    def une(c):
        li = (f'<span style="margin-left:auto;display:flex;gap:.5em;font-size:.92em">' + (lien(f'https://www.instagram.com/{c["insta"]}/', pilule("Instagram", 0, nuit)) if c["insta"] else "") + (lien(carte(g["Q"], c["carte"]), pilule("Carte", 1, nuit)) if c["carte"] else "") + "</span>") if web else ""
        return f'<div style="border-top:2px solid {co}33;padding-top:.45em"><div style="display:flex;align-items:center;gap:.7em"><b style="font-weight:800;font-size:1.3em;line-height:1.15;color:{J if nuit else RO}">{B.e(c["nom"])}</b>{li}</div><div style="font-weight:500;line-height:1.3;margin-top:.2em"><b style="font-weight:800">{B.e(c["ou"])}{", en saison" if c["saison"] else ""}.</b> {balises(B.e(c["texte"]), g["Q"])}</div></div>'
    leg = Y.bloc(B.e(d["legende"]), f"left:64px;top:{hp-58}px;background:{N}CC;color:{I};padding:8px 18px;border-radius:99px;font-size:24px;font-weight:700") if d["legende"] else ""
    return B.page((Y.photo(f, p, f"left:0;right:0;top:0;height:{hp}px") if f else "") + leg + tete(x, i, n, nuit, hp + 28, 820, 160, 80) + f'<div style="color:{co}">' + colonne([une(c) for c in k], hp + 205, h, 42, 25) + "</div>" + boite(d["conseil"], g) + pied(i, n, nuit), N if nuit else I)
def ile(M, g, x, i, n, web):
    z = x[3]["zones"]; K = 1.16; X, YY = 170, 322
    pts = ""
    for nom, a, b, k, _, cote in z:
        st = {"n": "transform:translate(-50%,-135%)", "s": "transform:translate(-50%,38%)", "e": "transform:translate(24px,-50%)", "o": "transform:translate(calc(-100% - 24px),-50%)"}[cote]
        pts += f'<div class=a style="left:{X+a*K-13}px;top:{YY+b*K-13}px;width:26px;height:26px;border-radius:99px;background:{J};border:4px solid {N}"></div>'
        pts += f'<a class=a href="{carte(g["Q"], k)}" style="left:{X+a*K}px;top:{YY+b*K}px;{st};color:{N};text-decoration:none;font-weight:800;font-size:27px;white-space:nowrap;background:{I}E6;padding:2px 10px;border-radius:6px">{B.e(nom)}</a>'
    li = "".join(f'<a href="{carte(g["Q"], k)}" style="color:{I};text-decoration:none;display:block;border-top:2px solid {I}33;padding:.4em 0"><b style="font-weight:800;color:{J}">{B.e(nom)}</b><div style="font-weight:500;line-height:1.25;font-size:.94em">{B.e(t)}</div></a>' for nom, _, _, k, t, _ in z)
    return B.page(tete(x, i, n, True, 64, 820, 190, 88) + f'<svg class=a style="left:{X}px;top:{YY}px" width="{600*K}" height="{545*K}" viewBox="0 0 600 545"><path d="{I_.BODY}" fill="#1C6F91"/></svg>' + pts + Y.bloc("Touche un nom : Google Maps s’ouvre", f"left:66px;top:248px;color:{I};font-size:30px;font-weight:600")
        + B.fit(f'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;column-gap:26px">{li}</div>', f"left:64px;right:64px;top:{YY+545*K+6:.0f}px", 1290 - (YY + 545 * K + 6), 29, 23) + pied(i, n, True), N)
def mosaique(M, g, x, i, n, web):
    k = ""
    for j, (ph, a, t) in enumerate(x[3]["tuiles"]):
        f, p, _ = M.photo(ph); X, T = (0, 545)[j % 2], 250 + (j // 2) * 465
        k += Y.photo(f, p, f"left:{X}px;top:{T}px;width:535px;height:455px") + f'<div class=a style="left:{X}px;top:{T}px;width:535px;height:455px;background:linear-gradient({N}00 25%,{N}E6 72%)"></div>' + Y.bloc(f'<b style="font-weight:800;font-size:44px;color:{J}">{B.e(a)}</b><div style="font-size:28px;font-weight:600;line-height:1.28;margin-top:6px">{B.e(t)}</div>', f"left:{X+34}px;width:470px;top:{T+455-24}px;transform:translateY(-100%);color:{I}")
    return B.page(tete(x, i, n, False, 52, 820, 180, 84) + k + boite(x[3]["conseil"], g) + pied(i, n, False), I)
def programmes(M, g, x, i, n, web):
    k = [f'<div style="border-top:2px solid {N}33;padding-top:.5em"><b class=g style="font-size:1.75em;color:{RO};letter-spacing:-.02em">{B.e(a)}</b>' + "".join(f'<div style="display:flex;gap:.6em;align-items:center;margin-top:.42em"><b style="flex:none;width:1.65em;height:1.65em;border-radius:99px;background:{J};display:flex;align-items:center;justify-content:center;font-size:.82em;font-weight:800">{j}</b><span style="font-weight:600;line-height:1.25">{B.e(t)}</span></div>' for j, t in enumerate(l, 1)) + "</div>" for a, l in x[3]["progs"]]
    return B.page(tete(x, i, n, False) + f'<div style="color:{N}">' + colonne(k, 300, 850, 38, 28) + "</div>" + boite(x[3]["conseil"], g) + pied(i, n, False), I)
def reponses(M, g, x, i, n, web):
    d = x[3]; nuit = d.get("nuit"); co = I if nuit else N; f, p, _ = M.photo(x[0]) if x[0] else ("", "", ""); hp = 270 if f else 0
    k = [f'<div style="border-top:2px solid {co}33;padding-top:{.3 if f else .55}em"><b style="font-weight:800;font-size:1.12em;color:{J if nuit else RO}">{B.e(a)}</b><div style="font-weight:500;line-height:1.3;margin-top:.15em">{B.e(t)}</div></div>' for a, t in d["lignes"]]
    return B.page((Y.photo(f, p, f"left:0;right:0;top:0;height:{hp}px") if f else "") + tete(x, i, n, nuit, hp + (24 if f else 70), 800, 170 if f else 200, 84 if f else 92) + f'<div style="color:{co}">' + colonne(k, 300 + (180 if f else 0), 960 - (180 if f else 0), 40, 26 if f else 28) + "</div>" + pied(i, n, nuit), N if nuit else I)
def chasse(M, g, x, i, n, web):
    d = x[3]; f, p, _ = M.photo(x[0]); a, z = d["liste"], len(d["liste"])
    k = "".join(f'<div style="display:flex;gap:22px;align-items:center;border-top:2px solid {N}2E;height:{100/(z/2):.2f}%"><span style="flex:none;width:46px;height:46px;border:4px solid {RO};border-radius:10px"></span><b style="font-weight:700;line-height:1.15">{B.e(t)}</b></div>' for t in a)
    li = lien(carte(g["Q"], d["carte"]), pilule("Carte", 1, False)) if web and d["carte"] else ""
    return B.page(Y.photo(f, p, "left:0;right:0;top:0;height:470px") + tete(x, i, n, False, 498, 840, 180, 84) + B.fit(f'{B.e(d["intro"])} {li}', f"left:64px;right:64px;top:690px;color:{N};font-weight:600;line-height:1.35", 100, 34, 28)
        + B.fit(f'<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:40px;height:100%;grid-auto-rows:{100/(z/2):.2f}%">{k.replace(f"height:{100/(z/2):.2f}%", "height:100%")}</div>', f"left:64px;right:64px;top:812px;height:350px;color:{N}", 352, 36, 28) + boite(d["conseil"], g) + pied(i, n, False), I)
def fiche(M, g, x, i, n, web):   # une activite : grande photo, quatre reperes, ce qu'on y fait
    d = x[3]; nuit = d["nuit"]; co = I if nuit else N; f, p, _ = M.photo(x[0]); hp = 500; h = 1350 - hp - 334 - (172 if d["conseil"] else 74)
    pu = "".join(f'<div style="flex:1 1 auto;min-width:0"><div style="font-size:.74em;font-weight:600">{B.e(a)}</div><b style="font-weight:800;line-height:1.12;display:block;color:{J if nuit else RO}">{B.e(b)}</b></div>' for a, b in d["puces"])
    k = [f'<div style="border-top:2px solid {co}33;padding-top:.45em"><b style="font-weight:800">{B.e(a)}{"" if a[-1] in "?!" else "."}</b> <span style="font-weight:500;line-height:1.3">{balises(B.e(b), g["Q"])}</span></div>' for a, b in d["lignes"]]
    li = Y.bloc(" ".join(lien(carte(g["Q"], c), pilule(z, 1, nuit)) for z, c in d["cartes"]), f"right:56px;top:{hp-70}px;font-size:30px;color:{I};background:{N}B0;padding:10px 12px;border-radius:99px") if web and d["cartes"] else ""
    leg = Y.bloc(B.e(d["legende"]), f"left:64px;top:{hp-62}px;background:{N}CC;color:{I};padding:8px 18px;border-radius:99px;font-size:24px;font-weight:700") if d["legende"] else ""
    return B.page(Y.photo(f, p, f"left:0;right:0;top:0;height:{hp}px") + li + leg + tete(x, i, n, nuit, hp + 26, 820, 164, 82) + B.fit(f'<div style="display:flex;gap:1.1em">{pu}</div>', f"left:64px;right:64px;top:{hp+202}px;color:{co};line-height:1.15", 108, 34, 24)
        + f'<div style="color:{co}">' + colonne(k, hp + 318, h, 40, 27) + "</div>" + boite(d["conseil"], g) + pied(i, n, nuit), N if nuit else I)
def diplome(M, g, x, i, n, web):   # a garder, a imprimer ou a remplir au doigt
    d = x[3]; f, p, _ = M.photo(x[0]); tr = lambda y, t: Y.bloc(B.e(t), f"left:190px;top:{y}px;color:{N};font-size:30px;font-weight:600") + f'<div class=a style="left:190px;width:700px;top:{y+98}px;border-top:3px dotted {N}"></div>'
    return B.page(Y.photo(f, p, "left:0;right:0;top:0;height:500px") + f'<div class=a style="left:90px;right:90px;top:330px;bottom:90px;background:{I};border:6px solid {J};border-radius:10px"></div><div class=a style="left:108px;right:108px;top:348px;bottom:108px;border:2px solid {RO};border-radius:4px"></div>'
        + B.titre(x[1], x[2], "left:190px;top:410px", 260, 700, 104, N, RO, PL) + B.fit(B.e(d["texte"]), f"left:190px;width:700px;top:668px;color:{N};font-weight:600;line-height:1.35", 140, 34, 26) + tr(835, "Prénom") + tr(960, "Son plus beau souvenir") + Y.logo("right:190px;bottom:130px", 108, False) + Y.bloc(B.e(d["bas"]), f"left:190px;width:520px;bottom:150px;color:{N};font-size:28px;font-weight:600;line-height:1.3") + pied(i, n, False).replace("bottom:26px", "bottom:30px"), J)
def tableau(M, g, x, i, n, web):
    d = x[3]; w = d.get("cols", "1.5fr .95fr 1.05fr 1.1fr"); num = {y[3]["cle"]: j + 3 for j, y in enumerate(g["pages"])}
    def rang(l, tt=False):
        c = l[-1] if not tt and len(l) > len(d["tete"]) else ""; o, z = (f'<a href="#p{num[c]}" ', "</a>") if web and c in num else ("<div ", "</div>")
        return o + f'style="color:{N if not tt else RO};text-decoration:none;display:grid;grid-template-columns:{w};gap:16px;align-items:center;border-top:2px solid {N}{"00" if tt else "2E"};flex:1;line-height:1.1">' + "".join(f'<span style="font-weight:{800 if j == 0 or tt else 500}">{B.e(t)}</span>' for j, t in enumerate(l[:len(d["tete"])])) + z
    return B.page(tete(x, i, n, False) + B.fit(f'<div style="display:flex;flex-direction:column;height:100%">{rang(d["tete"], True)}{"".join(map(rang, d["rangs"]))}</div>', f"left:64px;right:64px;top:278px;height:{860 if d.get('conseil') else 980}px;color:{N}", 862 if d.get("conseil") else 982, 32, 24) + boite(d.get("conseil", ""), g) + pied(i, n, False), I)
def page(M, g, x, i, n, web=True): return dict(diplome=diplome, fiche=fiche, tableau=tableau, chasse=chasse, carte=ile, mosaique=mosaique, programmes=programmes, reponses=reponses).get(x[3].get("modele"), lieux)(M, g, x, i, n, web)
def envies(g, web=True):
    num = {x[3]["cle"]: j + 3 for j, x in enumerate(g["pages"])}
    k = "".join((f'<a href="#p{num[c]}" ' if web else "<div ") + f'style="color:{N};text-decoration:none;display:grid;grid-template-columns:1fr 1fr {90 if web else 0}px;gap:18px;align-items:center;border-top:2px solid {N}2E;height:{1/len(g["envies"])*100:.3f}%"><b style="font-weight:800;line-height:1.1">{B.e(a)}</b><span style="font-weight:500;line-height:1.1">{B.e(b)}</span>' + (f'<span style="justify-self:end;background:{J};border-radius:99px;padding:.2em .7em;font-weight:800;font-size:.86em;white-space:nowrap">p. {num[c]}</span></a>' if web else "</div>") for a, b, c in g["envies"])
    return B.page(B.titre(*g.get("envies_titre", ("Ce soir,", "Tu as envie de quoi ?")), "left:64px;top:60px", 200, 840, 92, N, N, PL) + Y.logo("right:56px;top:66px", 112, False) + B.fit(k, f"left:64px;right:64px;top:268px;height:1010px", 1012, 32, 26) + '<div class=a id="p2" style="left:0;top:0"></div>', I)
def contact(g, n):
    a, b, t, l = g["contact"]; ig = "https://www.instagram.com/visitedjerba/"
    return B.page(B.titre(a, b, "left:64px;top:90px", 260, 780, 116, N, N, PL) + Y.logo("right:60px;top:96px", 140, False) + B.fit(B.e(t), f"left:64px;width:900px;top:400px;color:{N};font-weight:600;line-height:1.3", 200, 42, 34) + Y.bloc(lien(ig, "Écris à @visitedjerba"), f"left:64px;top:610px;background:{N};color:{J};padding:26px 44px;border-radius:99px;font-size:44px;font-weight:800")
        + B.fit(f'<b style="font-weight:800">Nos autres guides</b>' + "".join(f'<div style="border-top:2px solid {N}33;padding:.42em 0;margin-top:.1em;font-weight:600">{B.e(z)}</div>' for z in l), f"left:64px;width:760px;top:780px;color:{N}", 440, 36, 28) + Y.bloc("Ils sortent un par un sur notre compte.", f"left:64px;bottom:60px;color:{N};font-size:30px;font-weight:600") + pied(n, n, False), J)
