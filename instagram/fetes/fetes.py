"""Stories (1080x1920), publications (1080x1350) et legendes des fetes de Tunisie et de France. Ne publie rien.
python3 fetes.py MEDIAS SORTIE dates-2027.csv [id ...]     MEDIAS : clone du depot prive (packs/photos et son catalogue)
Sortie : AAAA-MM-JJ-id-story.jpg, -post.jpg, -legende.txt ; planning.csv
Fete lunaire : la date n'est jamais dans l'image ni dans le nom du fichier (lune-id-...), le planning la donne « a confirmer ».
Annee suivante : copier dates-2027.csv, changer les dates, relancer. Rien d'important dans les 250 px du haut ni les 300 px du bas des stories."""
import configparser, csv, re, subprocess, sys, tempfile
from datetime import date
from pathlib import Path
import openpyxl
from PIL import Image, ImageStat
ICI = Path(__file__).resolve().parent; IG = ICI.parent
sys.path[:0] = [str(IG / "quotidien"), str(IG / "v3/annee")]
import style as Y
from modeles import e, date_fr, MOIS
import seo
N, I, J, R = Y.N, Y.I, Y.J, Y.R
CORAIL = "#D9503F"   # la plume sur fond clair, comme dans quotidien/jeux.py

class Photos:
    def __init__(s, racine):
        s.r = Path(racine) / "packs"; F = openpyxl.load_workbook(s.r / "CATALOGUE-VISIT-DJERBA.xlsx", read_only=True)["Photos"].iter_rows(values_only=True)
        t = next(F); s.C = {x[0]: dict(zip(t, x)) for x in F}
    def lire(s, champ, post):
        k, *c = champ.split("@"); f = s.r / "photos" / f"{k}.jpg"; x = s.C[f"{k}.jpg"]
        if not f.exists(): raise SystemExit(f"photo absente du clone : {k}")
        cr = "" if x["Statut"] == "à vous" or "CC0" in f'{x["Licence"]} {x["Crédit à écrire"]}' else x["Crédit à écrire"].replace(", via Wikimedia Commons", "").split(" — ")[-1]
        if x["Statut"] != "à vous" and not x["Crédit à écrire"]: raise SystemExit(f"credit inconnu : {k}")
        a, b = (c[-1] if post else c[0]).split(","); return f, (float(a), float(b)), cr

def boite(f, pos, zone, W, H):
    """Clarte de la photo sous une zone (x0, y0, x1, y1 en px) d'un cadre W x H rempli par la photo."""
    im = Image.open(f); im.draft("L", (900, 900)); im = im.convert("L"); w, h = im.size; z = max(W / w, H / h); dx, dy = (w * z - W) * pos[0] / 100, (h * z - H) * pos[1] / 100
    return ImageStat.Stat(im.crop([int(v) for v in ((zone[0] + dx) / z, (zone[1] + dy) / z, (zone[2] + dx) / z, (zone[3] + dy) / z)])).mean[0]
def img(f, pos, H, haut=0): return Y.photo(f, f"{pos[0]}% {pos[1]}%", f"left:0;right:0;top:{haut}px;height:{H}px")
def corps(t, z): return min(z, int(900 / (.69 * max(len(t), 1))))
def titre(t, y, c1=I, c2=J, plume=R, s1=88, s2=136):
    a, _, b = t.partition(" / "); assert b, t
    return Y.titre(e(a), e(b), y, 72, c2, c1, s1, corps(b, s2), plume)
def ar(t, st, c=I): return Y.bloc(t, f"direction:rtl;letter-spacing:0;color:{c};{st}", "g") if t else ""
def mot(t, st, c=I, z=46): return Y.bloc(e(t), f"color:{c};font-size:{z}px;font-weight:600;line-height:1.26;text-wrap:balance;{st}") if t else ""
def nuit(h, k=.8): return f'<div class=a style="left:0;right:0;top:0;height:{h}px;background:linear-gradient({N}{round(k*255):02X},{N}{round(k*.82*255):02X} 52%,{N}00)"></div>'
def credit(c, col=I): return Y.bloc(e(c), f"left:20px;bottom:12px;color:{col};font-size:14px" + (f";text-shadow:0 1px 3px {N}" if col == I else "")) if c else ""
def sous(t, s1, s2): return round(s1 + 6 + corps(t.partition(" / ")[2], s2) * .93 + 44)   # du haut du titre au haut de la petite phrase
def signe(x, coin=None):
    """Petit logo en bas a droite, version claire ou sombre selon la photo dessous."""
    H = x["H"]; b = 300 if H == 1920 else 64
    cote, z = ("left", (64, 200)) if x["logo"] == "gauche" else ("right", (880, 1016))
    return Y.logo(f"{cote}:64px;bottom:{b}px", 134, boite(x["f"], x["pos"], (z[0], H - b - 150, z[1], H - b), 1080, H) < 135)

def photo(x):
    """Titre en haut, ou en bas (place = bas) quand un visage occupe le haut."""
    H = x["H"]; d = sous(x["titre"], 88, 136); bas = x["place"] == "bas"; y = H - (300 if H == 1920 else 64) - d - 116 if bas else 262 if H == 1920 else 76
    v = f'<div class=a style="left:0;right:0;bottom:0;height:{H-y+330}px;background:linear-gradient({N}00,{N}C8 42%,{N}EB)"></div>' if bas else nuit(900 if H == 1920 else 640)
    return Y.page(img(x["f"], x["pos"], H) + v + titre(x["titre"], y) + mot(x["phrase"], f"left:74px;right:{250 if bas else 150}px;top:{y+d}px") + ar(x["arabe"], f"right:72px;top:{y+6}px;font-size:46px") + (Y.logo(f"right:64px;bottom:{300 if H == 1920 else 64}px", 134) if bas else signe(x)) + credit(x["credit"]), N, H)
def carte(x):
    H = x["H"]; p = 1130 if H == 1920 else 850
    return Y.page(img(x["f"], x["pos"], p) + titre(x["titre"], p + 52, N, N, CORAIL, 80, 128) + mot(x["phrase"], f"left:74px;width:700px;top:{p+52+sous(x['titre'], 80, 128)}px", N, 44) + ar(x["arabe"], f"right:72px;top:{p+58}px;font-size:46px", N) + Y.logo(f"right:64px;top:{p+300}px", 134, False) + credit(x["credit"], N), I, H)
def sobre(x):
    a, _, b = x["titre"].partition(" / "); p = 760
    return Y.page(img(x["f"], x["pos"], p, 262) + Y.bloc(e(a), f"left:72px;top:{262+p+70}px;font-size:60px;color:{I}", "g") + Y.bloc(e(b), f"left:72px;right:72px;top:{262+p+146}px;font-size:{min(92, int(1700/len(b)))}px;line-height:1.05;color:{I}", "g") + mot(x["phrase"], f"left:74px;top:{262+p+290}px;width:700px", I, 40) + Y.logo("right:64px;bottom:300px", 120) + credit(x["credit"]), N, x["H"])
def an(x):
    """L'annee sur toute la largeur ; le zero jaune est pose sur le vrai soleil de la photo (champ soleil : sa place en %)."""
    H, y = x["H"], 262 if x["H"] == 1920 else 76; A = str(x["annee"]); c = 236; cx, cy = 418, y + 263
    sx, sy = (float(v) / 100 for v in x["soleil"].split(",")); w, h = Image.open(x["f"]).size; Z = max(cy / sy, (H - cy) / (1 - sy), cx / sx * h / w, (1080 - cx) / (1 - sx) * h / w); L = Z * w / h
    fond = f'<img class=a src="file://{x["f"]}" style="width:{L:.0f}px;height:{Z:.0f}px;left:{cx - sx * L:.0f}px;top:{cy - sy * Z:.0f}px">'
    chiffre = "".join(f'<i style="width:{c}px;height:{c}px;border-radius:50%;background:{J};margin:0 4px"></i>' if d == "0" else f"<span>{d}</span>" for d in A)
    return Y.page(fond + nuit(y + 420, .5) + Y.bloc(Y.virgule(e(x["titre"]), R, 104), f"left:72px;top:{y}px;font-size:104px;color:{I}", "g")
        + Y.bloc(chiffre, f"left:60px;right:64px;top:{y+138}px;height:250px;display:flex;align-items:center;justify-content:space-between;font-size:330px;line-height:250px;letter-spacing:0;color:{I}", "k") + ar(x["arabe"], f"right:72px;top:{y+530}px;font-size:84px") + mot(x["phrase"], f"left:74px;bottom:{310 if H == 1920 else 74}px;width:560px") + Y.logo(f"right:64px;bottom:{300 if H == 1920 else 64}px", 134) + credit(x["credit"]), N, H)
def compte(x):
    a, _, b = x["titre"].partition(" / "); n, u = b.split()
    return Y.page(img(x["f"], x["pos"], 1920) + nuit(1240, .78) + Y.bloc(e(a), f"left:72px;top:262px;font-size:88px;color:{I}", "g") + Y.bloc(f'{n}<span style="font-size:150px;margin-left:34px">{e(u)}</span>', f"left:60px;top:392px;font-size:560px;line-height:.78;color:{J}", "k") + mot(x["phrase"], "left:74px;right:200px;top:880px", z=50) + signe(x) + credit(x["credit"]), N)
def choix(x):
    L = "".join(f'<div style="display:flex;align-items:center;height:128px"><span style="flex:none;width:96px;height:96px;border-radius:50%;background:{c};color:{N};display:grid;place-items:center;font:600 60px/1 G;padding-top:6px">{l}</span><b style="font-weight:700;font-size:56px;margin-left:28px;white-space:nowrap">{e(t.strip())}</b></div>' for l, c, t in zip("ABC", (J, R, I), x["choix"].split("|")))
    return Y.page(img(x["f"], x["pos"], 1110) + nuit(760) + titre(x["titre"], 262) + Y.bloc(L, f"left:72px;top:1140px;color:{I}") + mot(x["phrase"], "left:74px;top:1546px", z=42) + Y.logo("right:64px;top:1480px", 128) + credit(x["credit"]), N)

def textes(annee):
    c = configparser.ConfigParser(delimiters=("=",), comment_prefixes=(";",), interpolation=None); c.read(ICI / "textes.txt", "utf-8")
    return {s: {k: v.replace("{annee}", str(annee)).replace("{hegire}", str(annee - 578)) for k, v in c[s].items()} for s in c.sections()}
def legende(t, d, cr):
    """Accroche, questions que les gens tapent (reponses deja verifiees dans v3/annee/seo.txt, choisies par le champ questions), mots recherches, credit, 5 hashtags."""
    T, _, _ = seo.lire(); G = {k.replace("\u00a0", " "): v for k, v in T["+"]["qr"]}; q = [f"{k}\n{G[k]}" for k in (x.strip() for x in t.get("questions", "").split("|")) if k]
    return "\n\n".join([t["legende"], *q, f"{f'Djerba en {MOIS[d.month-1]}, ' if d else ''}{T['='] if t.get('arabe') else re.sub(r'[ .]*[\u0600-\u06FF ]+$', '.', T['='])}"] + ([f"Photo : {cr}, recadrée."] if cr else []) + [" ".join(seo.BASE + t["tags"].split())])
def main(medias, sortie, fichier, voulus=()):
    P, out = Photos(medias), Path(sortie); out.mkdir(parents=True, exist_ok=True); D = list(csv.DictReader(Path(fichier).read_text("utf-8").splitlines(), delimiter=";")); annee = max(int(x["date"][:4]) for x in D if x["date"]); T = textes(annee); plan = []
    if len({x["id"] for x in D}) != len(D) or {x["id"] for x in D} - set(T): raise SystemExit(f"id en double ou sans texte : {({x['id'] for x in D} - set(T))}")
    with tempfile.TemporaryDirectory() as tmp:
        for d in D:
            t = T[d["id"]]; j = date.fromisoformat(d["date"]) if d["date"] else None; lune = d["certitude"] == "lunaire"; tete = f"{'lune' if lune else d['date'] or 'sans-date'}-{d['id']}"
            if lune and re.search("|".join(MOIS), " ".join((t["titre"], t["phrase"], t.get("legende", "")))): raise SystemExit(f"{d['id']} : une fete lunaire ne porte pas de date")
            for g in t["formats"].split():
                plan.append({"fichier": f"{tete}-{g}.jpg", "date": d["date"], "heure proposée": (t.get("heure", "") if g == "story" else "10:40") if d["date"] else "", "certitude": "à confirmer (lune)" if lune else d["certitude"], "pays": d["pays"], "fête": d["nom"], "texte alternatif": t.get("alt", "")})
                if voulus and d["id"] not in voulus: continue
                f, pos, cr = P.lire(t["photo"], g == "post"); x = dict(dict(arabe="", phrase="", place="", logo=""), **t, f=f, pos=pos, credit=cr if g == "story" else "", H=1920 if g == "story" else 1350, annee=annee)
                Path(tmp, g).mkdir(exist_ok=True); Path(tmp, g, f"{tete}-{g}.html").write_text(globals()[t["modele"]](x), "utf-8")
                if g == "post": l = legende(t, None if lune else j, cr); assert len(l) <= 2200 and l.count("#") <= 5, tete; (out / f"{tete}-legende.txt").write_text(l + "\n", "utf-8")
        for g, h in (("story", "1920"), ("post", "1350")):
            if Path(tmp, g).exists(): subprocess.run(["node", str(IG / "quotidien/rendu.js"), str(Path(tmp, g)), str(out), h], check=True)
    with (out / f"planning-{annee}.csv").open("w", newline="", encoding="utf-8-sig") as f: w = csv.DictWriter(f, plan[0].keys(), delimiter=";"); w.writeheader(); w.writerows(plan)
    print(len(plan), "images au planning, dans", out)
if __name__ == "__main__":
    if len(sys.argv) < 4: sys.exit(__doc__)
    main(*sys.argv[1:4], sys.argv[4:])
