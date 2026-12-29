"""Guides PDF a envoyer en message, et leurs publications. Ne publie rien, n'envoie rien.
python3 fabrique.py MEDIATHEQUE [MOT ...]     cree pdf/Visit-Djerba-MOT.pdf, images/MOT-post-1..3.jpg (1080x1350) et guides.json. MEDIATHEQUE : work/final.json et src/ (jamais dans ce depot public)
Les dates sont dans programme.csv. Les guides ecrits dans ../fetes/guides arrivent par fusion.py (origine « fetes ») : ils remplacent ceux du meme mot et ne sont jamais effaces ici."""
import base64, csv, io, json, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageOps
ICI = Path(__file__).resolve().parent; sys.path[:0] = [str(ICI), str(ICI.parent / "quotidien")]
import style as Y
from jeux import Medias, lum
from modeles import e as _e
from contenu import L
from ajouts import C, F, FIN, K, M as FICHES
def e(s):   # espaces insecables : jamais de « : » ni de « h » seul en debut de ligne
    s = re.sub(r" ([:;!?»%€])", "\u00a0\\1", _e(s)).replace("« ", "«\u00a0")
    s = re.sub(r"(\d min) (?=\d)", "\\1\u00a0", s).replace(" - ", "\u00a0- ")
    return re.sub(r"(\d) (?=(?:h|dinars?|minutes?|min|km|m|kg|ans|jours|août)\b|000)", "\\1\u00a0", re.sub(r"(\d h) (?=\d)", "\\1\u00a0", s))
N, I, J, R = Y.N, Y.I, Y.J, Y.R; H = 1350
# Reduit le texte jusqu'a ce qu'il tienne ; ce qui depasse encore est signale en rouge et bloque la fabrication.
FIT = """<script>document.fonts.ready.then(()=>{for(const d of document.querySelectorAll('[data-h]')){let z=+d.dataset.z;const w=+(d.dataset.w||0);const trop=()=>d.scrollHeight>+d.dataset.h||(w&&[...d.querySelectorAll('.k,.g'),d].some(x=>x.scrollWidth>w));d.style.fontSize=z+'px';while(trop()&&z>+d.dataset.m)d.style.fontSize=(--z)+'px';if(trop())document.body.style.background=document.body.firstElementChild.style.background='#f0f'}})</script>"""
def fit(corps, st, h, z, m, w=0): return f'<div class=a style="{st}" data-h={h} data-z={z} data-m={m} data-w={w}>{corps}</div>'
def page(c, fond): return Y.page(c + FIT, fond, H)
def titre(a, b, st, h, w, z, c1, c2, plume=R, suite=""):
    a = f'<div class=g style="font-size:.66em;color:{c1}">{Y.virgule(e(a), plume, z * .66)}</div>'
    return fit(a + f'<div class=k style="font-size:1em;color:{c2};margin-top:8px;white-space:normal;line-height:.98;text-wrap:balance">{e(b)}</div>' + suite, st + f";width:{w}px", h, z, 44, w)
def voile(h, k=.8): return f'<div class=a style="left:0;right:0;top:0;height:{h}px;background:linear-gradient({N}{round(k*255):02X},{N}{round(k*.85*255):02X} 55%,{N}00)"></div>'
def anglais(mot):
    """(titre anglais, mot anglais) du guide en ligne, sinon rien : jamais un mot qui ne declenche aucun envoi."""
    if mot == "ZERO": return None   # guide anglais NOCOST pas encore en ligne
    return next(((x["titre"], x["mot"]) for x in json.loads((ICI / "guides-en.json").read_text("utf-8")) if x["fr"] == mot), None)
DRAPEAU = f'<img src="file://{ICI.parent / "charte-v2/drapeaux/gb.svg"}" style="height:.82em;border-radius:4px;vertical-align:-.08em;margin-right:.45em">'
def couverture(M, g, appel):
    f, p, c = M.photo(g["photo"]); a, b = g["titre"].split(" / ")
    bas = (f'<div style="font-size:40px;font-weight:600">Commente</div><div class=k style="font-size:92px;margin-top:2px">{g["mot"]}</div><div style="font-size:34px;font-weight:600;margin-top:12px">et on t’envoie le guide en PDF</div>' if appel else f'<div style="font-size:46px;font-weight:700;line-height:1.2;width:720px">{e(g["sous"])}</div><div style="font-size:32px;font-weight:600;margin-top:10px">Garde ce guide pour ton voyage</div>')
    en = anglais(g["mot"]) if appel else None; h = 350 if en else 290 if appel else 190
    if en: bas += f'<div style="font-size:34px;font-weight:600;margin-top:14px;white-space:nowrap">{DRAPEAU}Comment <b style="font-weight:800">{en[1]}</b> for the English guide</div>'
    return page(Y.photo(f, p, f"left:0;right:0;top:0;height:{H-h+10}px") + voile(700 if en else 620) + titre(a, b, "left:64px;top:70px", 330 + 130 * bool(en), 940, 132, I, J, suite=f'<div style="font-size:44px;font-weight:700;line-height:1.2;color:{I};margin:26px 0 0 4px;text-shadow:0 0 18px {N}">{e(g["sous"])}</div><div style="font-size:37px;font-weight:500;line-height:1.2;color:{I};margin:8px 0 0 4px;text-shadow:0 0 18px {N}">{e(en[0])}</div>' if en else "") + (Y.bloc(e(g["sous"]), f"left:68px;top:420px;color:{I};font-size:42px;font-weight:700;text-shadow:0 0 18px {N},0 0 6px {N};width:944px;line-height:1.25") if appel and not en else "")
        + Y.bloc(bas, f"left:0;right:0;bottom:0;height:{h}px;background:{J};color:{N};padding:34px 64px 0") + Y.logo(f"right:56px;bottom:{(h-150)//2}px", 122, False) + credit(c), N)
def credit(c): return ""   # regle du proprietaire, 27/12/2026 : aucun credit sur les images
def etape(M, g, x, i, n, conseil="", haut=0):
    ph, a, b, lig = x[:4]; conseil = conseil or (x[4] if len(x) > 4 else ""); f, p, c = M.photo(ph); t_ = sum(len(t) for _, t in lig); hp = haut or (290 if t_ > 270 else 330 if len(lig) > 3 or t_ > 215 else 430 if conseil else 480)
    corps = "".join(f'<div style="display:grid;grid-template-columns:{250 if max(len(l) for l, _ in lig) > 3 else 90}px 1fr;gap:26px;border-top:2px solid {N}2E;padding:.62em 0"><b style="font-weight:800;line-height:1.24;color:#B23A2B">{e(l)}</b><span style="font-weight:500;line-height:1.32">{e(t)}</span></div>' for l, t in lig)
    return page(Y.photo(f, p, f"left:0;right:0;top:0;height:{hp}px") + titre(a, b, f"left:64px;top:{hp+38}px", 176, 800, 88, N, N, "#D9503F") + Y.logo(f"right:56px;top:{hp+44}px", 112, False)
        + fit(corps, f"left:64px;right:64px;top:{hp+226}px", (890 - hp) if conseil else 1040 - hp, 39, 35 if haut or not conseil else 34) + (fit(f'<b style="font-weight:800">{e((conseil if "|" in conseil else "Le conseil|" + conseil).split("|")[0])} : </b>{e(conseil.split("|")[-1])}', f"left:64px;width:820px;bottom:44px;background:{J};color:{N};padding:22px 30px;font-weight:600;line-height:1.3;border-radius:6px", 150, 32, 26) if conseil else "") + Y.bloc(f"{i}/{n}", f"right:60px;bottom:28px;color:{N};font-size:28px;font-weight:700") + credit(c), I)
def pratique(M, g, n):
    corps = "".join(f'<div style="border-top:2px solid {I}38;padding:.72em 0;font-weight:600;line-height:1.32">{e(t)}</div>' for t in g["pratique"])
    return page(titre("À savoir,", "Avant de partir", "left:64px;top:84px", 220, 760, 104, I, J) + Y.logo("right:60px;top:92px", 130) + fit(corps, f"left:64px;right:64px;top:350px;color:{I}", 745, 45, 30) + Y.bloc("Activité, table ou désert ?<br>Contacte-nous pour réserver : @visitedjerba", f"left:64px;bottom:64px;color:{J};font-size:35px;line-height:1.3;font-weight:700") + Y.bloc(f"{n}/{n}", f"right:60px;bottom:66px;color:{I};font-size:28px;font-weight:700"), N)
def ligne(a, b):   # « Gratuit, / Ou presque » se lit « Gratuit ou presque »
    a = a.rstrip(","); return a, (" " if b.split()[0] in ("Et", "Ou") else " : ") + (b if b.split()[0].rstrip(",") in ("Houmt", "Kairouan", "Tunis", "Tataouine", "Matmata", "Ksar", "Erriadh", "Djerba", "Lundi", "Mos", "Douz", "Ras") else b[0].lower() + b[1:])
def appel(M, g):
    k = "".join(f'<div style="border-top:2px solid {N}2E;padding:.45em 0;font-weight:600">{e("".join(ligne(x[1], x[2])))}</div>' for x in g["pages"] + [FICHES[f] for f in F[g["mot"]].split()])
    k = fit(k, "left:0;right:0;top:0", 610, 40, 32)
    z = min(210, int(930 / (.80 * len(g["mot"]))))
    return page(Y.bloc(f'<div class=g style="font-size:84px">{"Commente"}</div><div class=k style="font-size:{z}px;margin-top:4px">{g["mot"]}</div>', f"left:64px;top:90px;color:{N}") + Y.bloc("On t’envoie le guide en PDF, en message :", f"left:64px;top:450px;color:{N};font-size:38px;font-weight:700") + Y.bloc(k, f"left:64px;right:64px;top:520px;height:620px;color:{N}")
        + Y.bloc("Rien reçu ? Regarde dans tes demandes de messages." + (f'<div style="margin-top:14px;white-space:nowrap">{DRAPEAU}Comment {anglais(g["mot"])[1]} for the English guide</div>' if anglais(g["mot"]) else ""), f"left:64px;bottom:{44 if anglais(g['mot']) else 72}px;color:{N};font-size:33px;font-weight:600;width:760px") + Y.logo("right:60px;bottom:64px", 130, False), J)
def apercu(g, n):
    k = "".join(f'<div style="display:flex;gap:28px;align-items:baseline;border-top:2px solid {N}2E;padding:.5em 0"><b class=k style="font-size:1.5em;width:1.6em;color:#B23A2B">{i}</b><span style="font-weight:700;line-height:1.25">{e(ligne(a, b)[0])}<span style="font-weight:500">{e(ligne(a, b)[1])}</span></span></div>' for i, a, b in n)
    return page(titre("Ton guide,", "Dans l’ordre", "left:64px;top:84px", 230, 760, 104, N, N, "#D9503F") + Y.logo("right:60px;top:92px", 130, False) + Y.bloc(e(g["sous"]), f"left:66px;top:318px;color:{N};font-size:38px;font-weight:600") + fit(k, "left:64px;right:64px;top:400px", 850, 42, 28), I)
def pdf(M, g, sortie, tmp):
    fic = [FICHES[k] for k in F[g["mot"]].split()]; E = [(x, c) for x, c in zip(g["pages"], K[g["mot"]], strict=True)] + [(x, "") for x in fic]; n = len(E) + 3
    P = [couverture(M, g, False), apercu(g, [(i + 3, x[1], x[2]) for i, (x, _) in enumerate(E)] + [(n, "À savoir,", "avant de partir")])] + [etape(M, g, x, i + 3, n, c, 0 if c else 290) for i, (x, c) in enumerate(E)] + [pratique(M, g, n)]
    def reduit(m):   # photos a la bonne taille : un PDF leger qui s'ouvre vite
        im = ImageOps.exif_transpose(Image.open(m[1].replace("%20", " ").replace("%27", "'").replace("%28", "(").replace("%29", ")"))).convert("RGB"); im.thumbnail((2000, 1500)); r = max(1080 / im.width, (1180 if "height:1170" in m[0] else 440) / im.height)
        if r < 1: im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, "JPEG", quality=80); return f"url(data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}) {m[2]}/cover;{m[3]}"
    H_ = []
    for h in P: h = re.sub(r"url\(file://([^)]*?\.(?:jpe?g|png|JPE?G|webp|avif|JPE|PNG))\) ([^/]*)/cover;([^\"]*)", reduit, h); st, co = h.split("</style>", 1); co = co.replace(FIT, ""); fo = re.search(r'<body style="background:([^"]*)">', co)[1]; H_.append(f'<section style="background:{fo}">' + co.split(">", 1)[1] + "</section>")
    css = P[0].split("<style>")[1].split("</style>")[0]
    f = Path(tmp, g["mot"] + ".html"); f.write_text(f'<!doctype html><html lang=fr><meta charset=utf-8><title>{e(g["titre"].replace(" /", ""))} - Visit Djerba</title><style>{css}@page{{size:1080px 1350px;margin:0}}body{{height:auto;overflow:visible}}section{{position:relative;width:1080px;height:1350px;overflow:hidden;break-after:page;-webkit-print-color-adjust:exact;print-color-adjust:exact}}section:last-of-type{{break-after:auto}}</style><body>' + "".join(H_) + FIT.replace("document.body.style.background=document.body.firstElementChild.style.background='#f0f'", "document.title+=' | DEPASSE '+d.textContent.slice(0,40)"), "utf-8")
    r = subprocess.run(["node", "-e", "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);console.log(await p.title());await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true,tagged:true});await b.close()})()", str(f), str(sortie)], capture_output=True, text=True, check=True)
    if "DEPASSE" in r.stdout: print(g["mot"], ":", r.stdout.strip()); return 0
    return n
def programme():
    """guides/programme.csv : la date de chaque guide, et « fin » pour ceux qui perdent leur sens apres un jour precis."""
    return {r["mot"]: {k: r[k] for k in ("date", "heure", "fin") if r[k]} for r in csv.DictReader((ICI / "programme.csv").open(encoding="utf-8"), delimiter=";")}
def ecrire(S):
    P_ = programme(); assert {g["mot"] for g in S} == set(P_) and len(S) == len(P_), {g["mot"] for g in S} ^ set(P_)
    S = sorted(({k: v for k, v in g.items() if k != "fin"} | P_[g["mot"]] for g in S), key=lambda g: (g["date"], g["heure"])); (ICI / "guides.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), "utf-8"); return S
def main(racine, mots=()):
    M = Medias(racine); out = ICI / "images"; out.mkdir(exist_ok=True); (ICI / "pdf").mkdir(exist_ok=True); S = []; ko = []
    P_ = programme(); AUTRES = [g for g in json.loads((ICI / "guides.json").read_text("utf-8")) if g.get("origine") == "fetes"]; pris = {g["mot"] for g in AUTRES}; A = [g for g in L if g["mot"] not in pris]
    with tempfile.TemporaryDirectory() as t:
        for g in A:
            m = g["mot"]; g["legende"] = g["legende"].replace(" en message.", " en PDF, en message."); rep = C[m] + "\n\n" + FIN; assert len(rep.encode()) < 700, (m, len(rep.encode())); assert "en PDF" in g["legende"], m; assert f"Commente {m} et on t’envoie" in g["legende"] and g["tags"].count("#") == 5, m
            S.append(dict(mot=m, titre=g["titre"].replace(" /", ""), public=g["public"], reponse=rep, pdf=f"Visit-Djerba-{m}.pdf", lien="", pages=[], post=[f"{m}-post-{i}.jpg" for i in (1, 2, 3)], legende=g["legende"] + "\n\n" + g["tags"],
                alt=f'{g["titre"].replace(" /", "")}. {g["sous"]}. Guide Visit Djerba à recevoir en commentant {m}.', sources=g["sources"], **P_[m]))
            if mots and m not in mots: continue
            P = {f"{m}-post-1": couverture(M, g, True), f"{m}-post-2": etape(M, g, g["pages"][0], 2, 3, K[m][0] if "|" in K[m][0] else ""), f"{m}-post-3": appel(M, g)}
            n = pdf(M, g, ICI / "pdf" / f"Visit-Djerba-{m}.pdf", t); (Path(t) / f"{m}.html").unlink(); ko += [m] * (not 5 <= n <= 10)
            for k, h in P.items(): Path(t, k + ".html").write_text(h, "utf-8")
        if ko: raise SystemExit(f"a corriger : {ko}")
        subprocess.run(["node", str(ICI.parent / "quotidien/rendu.js"), t, str(out), str(H)], check=True)
        for f in Path(t).glob("*.html"):
            i = out / (f.stem + ".jpg"); im = Image.open(i).convert("RGB"); q = 90
            if im.size != (1080, H) or any(im.getpixel(p) [0] > 200 and im.getpixel(p)[1] < 60 and im.getpixel(p)[2] > 200 for p in ((8, 1342), (540, 1345), (1072, 1000))): raise SystemExit(f"texte qui dépasse : {i.name}")
            while True:
                im.save(i, quality=q, optimize=True, progressive=False)
                if i.stat().st_size < 350_000: break
                q -= 4
    S = ecrire(S + AUTRES); print(len(S), "guides,", len(list(out.glob("*.jpg"))), "images")
if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
