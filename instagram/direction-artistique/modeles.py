"""Six modeles nouveaux, dans la charte validee (../quotidien/style.py). Ne publie rien.
python3 modeles.py PHOTOS SORTIE [nom ...]     PHOTOS = packs/photos du depot prive ; images rendues en 1080 x 1350 (post) ou 1080 x 1920 (story)
Chaque modele est une fonction : on change les mots et les photos en bas de ce fichier, jamais la mise en page."""
import subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent / "quotidien"))   # avant ce dossier : style.py importe son propre modeles.py
import style as Y
from modeles import e
N, I, J, R = Y.N, Y.I, Y.J, Y.R; CORAIL = "#D9503F"   # plume sur fond ivoire, comme ailleurs
CSS = "*{word-spacing:.02em}.k{word-spacing:.07em;line-height:.95}.s{font-weight:600;line-height:1.22}.ar{font-family:G;font-weight:600;direction:rtl}"
PH = Path()
def photo(f, pos, st):
    p = PH / f
    if not p.exists(): raise SystemExit(f"photo absente : {p}")
    return Y.photo(str(p), pos, st)
def b(s, st, cl=""): return Y.bloc(s, st, cl)
def voix(a, k, st, s1, s2, c1, c2, v=R, large=790):
    """Le titre a deux voix ; la seconde se regle sur la place libre et ne touche jamais le logo."""
    s2 = min(s2, int(large / (.70 * max(map(len, k))))); return b(f'<div class=g style="font-size:{s1}px;color:{c1}">{Y.virgule(e(a), v, s1)}</div><div class=k style="font-size:{s2}px;line-height:1;color:{c2};margin-top:4px">{"<br>".join(e(x) for x in k)}</div>', st)
def page(corps, fond, h): return Y.page(corps, fond, h).replace("</style>", CSS + "</style>")

def commente(mot, promesse, f, pos):
    """Le mot EST l'image : ecrit aussi grand que possible."""
    z = min(430, int(930 / (.72 * len(mot))))
    return page(photo(f, pos, "left:0;right:0;top:0;height:640px") + b("Commente", f"left:64px;top:690px;color:{I};font-size:104px", "g") + b(mot, f"left:{64-z*.05:.0f}px;top:{800 + (330 - z*.72)/2 - z*.11:.0f}px;color:{J};font-size:{z}px", "k")
        + b(e(promesse), f"left:66px;bottom:62px;width:740px;color:{I};font-size:44px", "s") + Y.logo("right:64px;bottom:58px", 128), N, 1350), 1350

SAT = "djerba/vue-du-ciel/vue-du-ciel-01.jpg"   # NASA Earth Observatory, domaine public
VIA = {("GUELLALA", "AJIM"): [(420, 632), (385, 612), (250, 620), (200, 640)]}   # le trait contourne la baie
LIEUX = {"HOUMT SOUK": (430, 196), "ERRIADH": (418, 360), "GUELLALA": (430, 665), "AJIM": (160, 668)}   # position sur l'image satellite, en milliemes
def itineraire(a, k, arrets):
    """La vraie ile vue du ciel, et le trajet trace dessus. Traits droits entre les arrets : ce n'est pas un GPS."""
    q = 1.25; dx = -84; dy = -52; pts = [(LIEUX[n][0] * q + dx, LIEUX[n][1] * q + dy) for n, *_ in arrets]; cartes = ""; trace = []
    for i, (n, *_) in enumerate(arrets): trace += [(x * q + dx, y * q + dy) for x, y in (VIA.get((arrets[i-1][0], n), []) if i else [])] + [pts[i]]
    for i, ((n, quand, f, pos, cx, cy), (x, y)) in enumerate(zip(arrets, pts)):
        cartes += f'<div class=a style="left:{x-34:.0f}px;top:{y-34:.0f}px;width:68px;height:68px;border-radius:50%;background:{J};border:5px solid {N};display:grid;place-items:center;font:600 40px/1 G;padding-top:5px">{i+1}</div>'
        cartes += b(photo(f, pos, "left:0;top:0;width:166px;height:166px") + b(f'<div class=k style="font-size:40px;color:{J}">{e(n)}</div><div class=s style="font-size:36px;color:{I};margin-top:8px;white-space:nowrap">{e(quand)}</div>', "left:186px;top:37px"), f"left:{cx}px;top:{cy}px;width:510px;height:166px;background:{N}")
    route = f'<svg class=a style="left:0;top:0" width=1080 height=1350><polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in trace)}" fill="none" stroke="{N}" stroke-width="20" stroke-linejoin="round"/><polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in trace)}" fill="none" stroke="{J}" stroke-width="10" stroke-linejoin="round"/></svg>'
    return page(photo(SAT, "0 0", f"left:{dx}px;top:{dy}px;width:{1000*q:.0f}px;height:{1000*q:.0f}px") + b("", f"left:0;right:0;bottom:0;height:560px;background:linear-gradient({N}00,{N} 58%)") + route + cartes
        + voix(a, k, "left:64px;bottom:62px", 88, 104, I, J) + Y.logo("right:64px;bottom:62px", 128), N, 1350), 1350

def prenoms(a, k, noms, fin, f, pos):
    """Une liste en deux ecritures : chaque prenom en francais et en arabe, sur la meme ligne."""
    h = 86; L = "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;height:{h}px;border-top:3px solid {N}2E"><span class=k style="font-size:62px">{e(x)}</span><span class=ar style="font-size:62px;line-height:{h}px;margin-top:-9px">{y}</span></div>' for x, y in noms); y = 296; bas = y + h * len(noms)
    return page(voix(a, k, "left:64px;top:60px", 88, 118, N, N, CORAIL) + Y.logo("right:64px;top:76px", 134, False) + b(L, f"left:64px;right:64px;top:{y}px;color:{N}") + photo(f, pos, f"left:0;right:0;top:{bas+8}px;bottom:0") + b("", f"left:0;right:0;top:{bas+8}px;height:190px;background:linear-gradient({N}B0,{N}00)")
        + b(e(fin), f"left:64px;top:{bas+36}px;color:{I};font-size:48px", "s"), I, 1350), 1350

def envoie(a, k, f, pos):
    """Le dos d'une carte postale : le message a gauche, le timbre et l'adresse a remplir a droite."""
    H = 836; lignes = "".join(f'<div style="height:82px;border-bottom:4px solid {N}66"></div>' for _ in range(2))
    return page(photo(f, pos, f"left:0;right:0;top:0;height:{H}px") + voix(a, k, f"left:64px;top:{H+124}px", 76, 108, N, N, CORAIL, 690) + b("", f"left:704px;top:{H+64}px;bottom:64px;width:4px;background:{N}66")
        + b("", f"right:64px;top:{H+58}px;width:176px;height:204px;border:4px solid {N}66") + Y.logo(f"right:86px;top:{H+82}px", 132, False) + b(lignes, f"left:756px;right:64px;top:{H+284}px") + b("À", f"left:756px;top:{H+304}px;font-size:56px;color:{N}", "g"), I, 1350), 1350

def semaine(a, k, jours, conseil, f, pos):
    """Une semaine en sept lignes : les jours utiles deviennent grands et jaunes, les autres se taisent."""
    y, L = 520, ""
    for j, lieu in jours:
        h = 176 if lieu else 72
        L += (f'<div style="height:{h}px;background:{J};color:{N};margin:8px 0;padding:0 64px;display:flex;align-items:center;justify-content:space-between"><span class=k style="font-size:84px">{e(j)}</span><span class=g style="font-size:66px;white-space:nowrap">{e(lieu)}</span></div>' if lieu else f'<div style="height:{h}px;padding:0 64px;display:flex;align-items:center;color:{I}B8"><span class=s style="font-size:44px">{e(j.capitalize())}</span></div>'); y += h + (16 if lieu else 0)
    return page(voix(a, k, "left:64px;top:262px", 88, 118, I, J) + Y.logo("right:64px;top:278px", 134) + b(L, "left:0;right:0;top:520px") + photo(f, pos, f"left:0;right:0;top:{y+124}px;bottom:0") + b("", f"left:0;right:0;top:{y+123}px;height:130px;background:linear-gradient({N},{N}00)") + b(e(conseil), f"left:64px;top:{y+44}px;color:{I};font-size:46px", "s"), N, 1920), 1920

def fete(arabe, a, k, f, pos, voile=.34, bas=False, cadre="inset:0"):
    """L'arabe d'abord et en tres grand, a droite ; le francais lui repond en bas a gauche."""
    v = f"{round(voile*255):02X}"; z = min(250, int(950 / max(map(len, arabe)) / .46))
    return page(photo(f, pos, cadre) + b("", f"left:0;right:0;top:0;height:900px;background:linear-gradient({N}{v},{N}{v} 55%,{N}00)") + b("", f"left:0;right:0;bottom:0;height:520px;background:linear-gradient({N}00,{N}E6 70%)")
        + b("<br>".join(arabe), f"right:64px;top:10px;color:{I};font-size:{z}px;line-height:1.02;text-align:right;white-space:nowrap", "ar") + voix(a, k, "left:64px;bottom:62px", 128 if len(a) < 6 else 88, 128, I, J, large=790 if bas else 1000) + Y.logo("right:64px;bottom:62px" if bas else "left:64px;top:72px", 130), N, 1350), 1350

D = "djerba/"
EXEMPLES = {
    "1-commente-mot": lambda: commente("BAC", "On t’envoie le guide de la traversée en message.", D + "bac-d-ajim/bac-d-ajim-02.jpg", "40% 45%"),
    "2-itineraire": lambda: itineraire("Un jour,", ["QUATRE ARRÊTS"], [
        ("HOUMT SOUK", "Le matin, le souk", D + "houmt-souk/houmt-souk-08.jpg", "50% 75%", 506, 96), ("ERRIADH", "Midi, les fresques", D + "djerbahood/djerbahood-03.jpg", "50% 50%", 506, 316),
        ("GUELLALA", "Puis les potiers", D + "poterie-de-guellala/poterie-de-guellala-14.jpg", "50% 50%", 506, 690), ("AJIM", "Le soir, le port", D + "bac-d-ajim/bac-d-ajim-02.jpg", "62% 30%", 64, 880)]),
    "3-prenoms": lambda: prenoms("Cet été,", ["ON ATTEND"], [("YASMINE", "ياسمين"), ("SAMI", "سامي"), ("MARIEM", "مريم"), ("YOUSSEF", "يوسف"), ("INÈS", "إيناس"), ("SKANDER", "إسكندر"), ("NOUR", "نور")], "Ton prénom manque ? Écris-le.", D + "lagune-et-ras-rmel/lagune-et-ras-rmel-02.jpg", "50% 41%"),
    "4-envoie-la-a": lambda: envoie("Envoie-la à celui", ["QUI TRAÎNE", "DERRIÈRE"], D + "dromadaires/dromadaires-01.jpg", "50% 100%"),
    "5-info-pratique": lambda: semaine("Les marchés", ["DE LA SEMAINE"], [("LUNDI", "Houmt Souk"), ("MARDI", ""), ("MERCREDI", ""), ("JEUDI", "Houmt Souk"), ("VENDREDI", "Midoun"), ("SAMEDI", ""), ("DIMANCHE", "")], "Viens le matin.", D + "houmt-souk/houmt-souk-07.jpg", "50% 70%"),
    "6-fete-aid": lambda: fete(["عيد", "مبارك"], "Aïd", ["MABROUK"], D + "mosquees/mosquees-40.jpg", "46% 50%"),
    "6-fete-20-mars": lambda: fete(["عيد", "الاستقلال"], "20 mars,", ["L’INDÉPENDANCE"], D + "borj-el-kebir/borj-el-kebir-03.jpg", "0 0", .24, True, "left:-570px;top:-100px;width:2340px;height:1755px"),
}
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    PH = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True); choix = sys.argv[3:] or list(EXEMPLES)
    for H in (1350, 1920):
        with tempfile.TemporaryDirectory() as t:
            for n in choix:
                h, haut = EXEMPLES[n]()
                if haut == H: Path(t, n + ".html").write_text(h, "utf-8")
            if any(Path(t).iterdir()): subprocess.run(["node", str(ICI.parent / "quotidien/rendu.js"), t, str(out), str(H)], check=True)
    print(len(choix), "images dans", out)
