"""Stories et publication du Ramadan. Ne publie rien.
python3 ramadan.py MEDIAS SORTIE [--le AAAA-MM-JJ] : ce qui sort ce jour-la (annonce la veille, midi, maghrib, tableaux du premier jour, Aid)
python3 ramadan.py MEDIAS SORTIE --exemple         : exemples sur les horaires officiels de 2026, marques EXEMPLE
confirmation.csv (ramadan ou aid ; premier jour ; source) ne se remplit qu'apres l'annonce du Mufti. Sans elle, ou sans l'imsakia officielle, rien ne sort.
MEDIAS : dossier packs/photos/djerba/mosquees du depot prive."""
import argparse, csv, subprocess, sys, tempfile
from datetime import date, datetime, timedelta
from pathlib import Path
ICI = Path(__file__).resolve().parent; Q = ICI.parent / "quotidien"; sys.path.insert(0, str(Q))
from modeles import MOIS, bloc, date_fr, e
import style as Y, horaires as H
PH = [(28, "45% 50%"), (19, "50% 50%"), (24, "20% 50%"), (40, "46% 50%"), (27, "40% 50%"), (11, "58% 50%"), (41, "84% 50%"), (3, "76% 50%"), (22, "68% 50%"), (33, "60% 50%")]   # numero, cadrage
COURT = {2: "fév.", 3: "mars"}
EN = "January February March April May June July August September October November December".split()
def date_en(d): return f"{d.day} {EN[d.month-1]}"
HAUT = {28: 420, 40: 420}   # photo remontee d'autant de pixels : le minaret reste au-dessus du texte
FONDU = "-webkit-mask-image:linear-gradient(#000 78%,transparent)"   # le buste de la mascotte se fond au lieu d'etre coupe net
def fond(M, n, pos, haut=46, h=1920):
    return Y.photo(Path(M) / f"mosquees-{n:02d}.jpg", pos, f"left:0;right:0;top:-{HAUT.get(n, 0) * h // 1920}px;bottom:0") + f'<div class=a style="inset:0;background:linear-gradient({Y.N}00 {haut-14}%,{Y.N}A8 {haut+6}%,{Y.N}D4 {haut+20}%,{Y.N}D4 82%,{Y.N}90),radial-gradient(ellipse 560px 460px at 100% 12%,{Y.N}90,{Y.N}00)"></div>'
def tampon(ex): return bloc("EXEMPLE", f"left:72px;top:196px;background:{Y.R};color:{Y.N};font-size:34px;font-weight:800;padding:8px 20px") if ex else ""
def t(s, x, y, z, c=Y.I, p=500, cl="", plus=""): return bloc(s, f"left:{x}px;top:{y}px;font-size:{z}px;color:{c};" + ("" if cl else f"font-weight:{p};line-height:1.15;") + plus, cl)
def arabe(s, x, y, z, c=Y.R): return bloc(f'<span lang=ar dir=rtl>{s}</span>', f"left:{x}px;top:{y}px;font-size:{z}px;line-height:1.3;color:{c};letter-spacing:0", "g")
VOEUX = {"ramadan": ("رمضان مبارك", "Ramadan mabrouk", "Premier jour", "Ramadan starts tomorrow", 40, "46% 50%", "merci"), "aid": ("عيدكم مبروك", "Aïd mabrouk", "Aïd el-Fitr", "Eid al-Fitr is tomorrow", 11, "58% 50%", "joie")}
# une formule par soir : arabe, francais ou tunisien, anglais
FORMULES = [("صحة فطوركم", "Saha ftourkom", "Enjoy your iftar"), ("شهية طيبة", "Chahya tayba", "Enjoy your meal"), ("صحة شريبتكم", "Saha chribetkom", "Time to break the fast"), ("رمضان كريم", "Bon appétit", "Ramadan Kareem"), ("بالشفاء والهناء", "Bechfe wel hne", "Enjoy your iftar"), ("شهية طيبة", "Bon ftour à tous", "Enjoy it with your loved ones"), ("تقبل الله", "Bon appétit, Djerba", "Time to break the fast")]
def annonce(M, jour, ex=False, h=1920, quoi="ramadan"):
    """La veille a 20 h, une fois la date officielle : on annonce et on souhaite."""
    ar, titre, fr, en, n, pos, pose = VOEUX[quoi]; b = 1010 if h == 1920 else 640
    return Y.page(fond(M, n, pos, 44 if h == 1920 else 36, h) + arabe(ar, 72, b - 20, 96) + t(titre, 68, b + 124, 116, cl="g") + t("C’est demain", 68, b + 266, 92, Y.J, cl="k")
        + t(f"{fr} : {e(date_fr(jour))}", 72, b + 386, 44, p=700) + t(f"{en}, {date_en(jour)}", 72, b + 446, 38)
        + Y.logo("right:68px;top:" + ("258px" if h == 1920 else "64px"), 128) + Y.mascotte(pose, f"right:40px;top:{b+250}px;height:370px;{FONDU}") + (tampon(ex) if h == 1920 else tampon(ex).replace("196px", "64px")), Y.N, h)
def ailleurs(T, d, n, y, z=40): return bloc("".join(f'<span style="margin-right:34px">{v} <b style="font-weight:800">{T[v][d][n]}</b></span>' for v in H.AFFICHEES[1:]), f"left:72px;top:{y}px;font-size:{z}px;color:{Y.I};white-space:nowrap")
def midi(M, T, p, d, ex=False):
    """12 h : l'iftar de ce soir et l'imsak de demain, celui d'aujourd'hui est deja passe. Le 29e jour, demain n'est pas encore connu : pas d'imsak."""
    k = (d - p).days; n, pos = PH[k % len(PH)]; m = d + timedelta(days=1); X = T["Houmt Souk"]
    c = fond(M, n, pos, 40) + t(f"Ramadan, jour {k+1}", 68, 800, 100, cl="g") + t(f"{e(date_fr(d)).capitalize()}, Houmt Souk", 72, 918, 42)
    c += t("Iftar ce soir", 72, 1006, 50, p=700) + t("Iftar tonight", 72, 1064, 36) + t(X[d][1], 62, 1118, 212, Y.J, cl="k") + ailleurs(T, d, 1, 1330)
    if k < 28 and m in X: c += bloc("", f"left:72px;width:530px;top:1406px;border-top:2px solid {Y.I}50") + t("Imsak demain", 72, 1428, 44, p=700) + t("Imsak tomorrow", 72, 1480, 34) + t(X[m][0], 386, 1432, 92, Y.I, cl="k") + ailleurs(T, m, 0, 1548)
    return Y.page(c + Y.logo("right:68px;top:258px", 128) + Y.mascotte("repas", f"right:36px;top:1036px;height:470px;{FONDU}") + tampon(ex), Y.N)
def mois(M, T, p, ville="Houmt Souk", ex=False):
    """Tout le mois d'une localite sur une story, a garder en capture."""
    L = [(k + 1, d, *T[ville][d]) for k in range(30) if (d := p + timedelta(days=k)) in T[ville]]; n, pos = {"Houmt Souk": (27, "40% 0%"), "Midoun": (19, "50% 0%"), "Ajim": (28, "45% 0%")}[ville]; G = "display:grid;grid-template-columns:62px 142px 1fr 1fr;"
    def col(X, x):
        r = "".join(f'<div style="{G}align-items:center;height:59px;border-top:1px solid {Y.I}30;font-size:35px"><b style="font-weight:800;color:{Y.R}">{j}</b><span style="font-size:29px">{"1er" if d.day == 1 else d.day} {COURT.get(d.month, MOIS[d.month-1])}</span><span>{i}</span><b style="font-weight:800;color:{Y.J}">{f}</b></div>' for j, d, i, f in X)
        return bloc(f'<div style="{G}font-size:28px;font-weight:700;padding-bottom:10px"><span></span><span></span><span>Imsak</span><span>Iftar</span></div>' + r, f"left:{x}px;top:618px;width:452px;color:{Y.I};font-variant-numeric:tabular-nums")
    return Y.page(Y.photo(Path(M) / f"mosquees-{n:02d}.jpg", pos, "inset:0") + f'<div class=a style="inset:0;background:linear-gradient({Y.N}30,{Y.N}90 16%,{Y.N}DC 32%,{Y.N}DC 85%,{Y.N}B0)"></div>'
        + t("Tout le Ramadan", 68, 330, 100, cl="g") + t(f"à {ville}", 68, 446, 112, Y.J, cl="k") + col(L[:15], 64) + col(L[15:], 564) + t("Le jour 30 dépend de l’annonce de l’Aïd", 72, 1574, 32) + Y.logo("right:68px;top:258px", 128) + tampon(ex), Y.N)
def maghrib(T, p, d, ex=False):
    """Calque transparent pose sur le film de l'adhan. Pas de mascotte : c'est l'appel a la priere."""
    ar, fr, en = FORMULES[(d - p).days % len(FORMULES)]
    return Y.page(f'<div class=a style="inset:0;background:linear-gradient({Y.N}70,{Y.N}00 22%,{Y.N}00 38%,{Y.N}B0 52%,{Y.N}D0 66%,{Y.N}E0),radial-gradient(ellipse 560px 460px at 100% 17%,{Y.N}A0,{Y.N}00)"></div>' + arabe(ar, 72, 950, 92) + t(fr, 68, 1084, 108, cl="g") + t(en, 72, 1212, 40) + t(T["Houmt Souk"][d][1], 60, 1282, 220, Y.J, cl="k")
        + t("Maghrib à Houmt Souk", 72, 1502, 44, p=700) + ailleurs(T, d, 1, 1562) + Y.logo("right:68px;top:258px", 128) + tampon(ex), "transparent")
def heure_adhan(T, d):
    """L'heure de publication : la plus tardive des trois localites, pour que personne ne rompe le jeune trop tot."""
    return max(T[v][d][1] for v in H.AFFICHEES)
def confirmations():
    with open(ICI / "confirmation.csv", encoding="utf-8") as x: R = [r for r in csv.DictReader(x, delimiter=";") if r["source"].strip()]
    return {(r["evenement"], r["jour"][:4]): date.fromisoformat(r["jour"]) for r in R}
def du_jour(d):
    """Ce qui sort ce jour-la : ('annonce', jour), ('aid', jour), ('jour', premier, horaires) ou (None,)."""
    C = confirmations(); p, a = C.get(("ramadan", str(d.year))), C.get(("aid", str(d.year))); demain = d + timedelta(days=1)
    if p is None: return (None,)
    if a and (a - p).days not in (29, 30): raise ValueError(f"un Ramadan de {(a - p).days} jours")
    if demain == p: return "annonce", p
    if d < p or (a and d >= a) or (d - p).days > 29: return (None,)
    if (d - p).days == 29 and not a: raise ValueError("30e jour : l'annonce de l'Aid manque dans confirmation.csv")
    T = H.charger(d.year)
    if any(d not in T[v] for v in H.AFFICHEES): raise ValueError(f"pas d'horaire officiel pour le {d}")
    return "jour", p, T, a == demain
def rendre(pages, out, h=1920, png=False):
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        for n, s in pages.items(): Path(d, n + ".html").write_text(s, "utf-8")
        subprocess.run(["node", str(ICI / "calque.js" if png else Q / "rendu.js"), d, str(out), str(h)], check=True)
def main():
    a = argparse.ArgumentParser(); a.add_argument("medias"); a.add_argument("sortie"); a.add_argument("--le"); a.add_argument("--exemple", action="store_true"); a = a.parse_args(); M, S = Path(a.medias).resolve(), Path(a.sortie).resolve()
    if a.exemple:
        T = H.charger(2026); J = sorted(T["Houmt Souk"]); p = J[0]; aid = J[-1] + timedelta(days=1)
        rendre({"annonce-ramadan-story": annonce(M, p, True), "annonce-aid-story": annonce(M, aid, True, quoi="aid"), **{f"mois-{v.lower().replace(' ', '-')}": mois(M, T, p, v, True) for v in H.AFFICHEES}, **{f"midi-jour-{k+1:02d}": midi(M, T, p, d, True) for k, d in enumerate(J)}}, S)
        rendre({"annonce-ramadan-post": annonce(M, p, True, 1350), "annonce-aid-post": annonce(M, aid, True, 1350, "aid")}, S, 1350)
        rendre({f"calque-jour-{k+1:02d}": maghrib(T, p, J[k], True) for k in range(7)}, S, png=True); return
    d = date.fromisoformat(a.le) if a.le else datetime.now(H.TUNIS).date(); R = du_jour(d)
    if R[0] is None: print("Rien a faire."); return
    veille = ("ramadan", R[1]) if R[0] == "annonce" else ("aid", d + timedelta(days=1)) if R[3] else None
    if veille: rendre({f"{d}-20h-{veille[0]}-story": annonce(M, veille[1], quoi=veille[0])}, S); rendre({f"{d}-20h-{veille[0]}-post": annonce(M, veille[1], False, 1350, veille[0])}, S, 1350)
    if R[0] == "jour":
        _, p, T, _ = R; P = {f"{d}-12h-imsak-iftar": midi(M, T, p, d)}
        if d == p: P |= {f"{d}-mois-{v.lower().replace(' ', '-')}": mois(M, T, p, v) for v in H.AFFICHEES}
        rendre(P, S); rendre({f"{d}-calque": maghrib(T, p, d)}, S, png=True); print("Adhan a publier a", heure_adhan(T, d))
if __name__ == "__main__": main()
