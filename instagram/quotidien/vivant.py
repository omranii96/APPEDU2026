"""« stories plus vivantes et immersives » et « plus de story sans musique » (proprietaire, 30/12/2026). Une story devient une video : fond filme (ou photo qui avance), textes qui arrivent un par un, mascotte qui bouge, et un morceau de ses propres videos.
Meta refuse la musique du catalogue sur une story envoyee par l'API (erreur 2207065) : elle est donc dans la video. Sans musique, seulement les infos pratiques : INFO.
La banque de sons (sons.csv) et les fonds filmes vivent dans le depot prive, verifies par leur empreinte. python3 vivant.py PAGE.html NOM SORTIE.mp4"""
import csv, hashlib, json, re, subprocess, sys, tempfile
from datetime import date
from pathlib import Path
ICI = Path(__file__).resolve().parent; CACHE = ICI / ".sons"; DUREE, FPS = 13, 30
INFO = re.compile(r"(?:^|-)(?:vols|pharmacies|garde|devises|euros|alerte|bac)(?:-|$)")   # « sans musique uniquement : vols, pharmacie, devise, ... »
AMBIANCE = {"meteo": "doux", "ce-soir": "danse", "cesoir": "danse", "week-end": "joyeux", "reveillon": "danse", "voeux": "joyeux", "resolution": "joyeux", "idees": "joyeux", "pepite": "oriental", "question": "oriental", "semaine": "oriental", "actu": "doux", "jeu": "oriental"}
class Muette(Exception): pass
def info(nom): return bool(INFO.search(nom))
def ambiance(nom): return next((v for k, v in AMBIANCE.items() if k in nom), "oriental")
def morceau(nom, j=None):
    """Un morceau different chaque jour et pour chaque story, toujours le meme pour une story donnee."""
    L = [r for r in csv.DictReader((ICI / "sons.csv").open(encoding="utf-8"), delimiter=";") if r["ambiance"] == ambiance(nom)]
    if m := re.search(r"20\d\d-\d\d-\d\d", nom): j = date.fromisoformat(m[0])
    r = L[((j or date.today()).toordinal() + int(hashlib.sha256(re.sub(r"[\d-]", "", nom).encode()).hexdigest(), 16)) % len(L)]; f = CACHE / f"{r['nom']}.m4a"; bon = lambda b: hashlib.sha256(b).hexdigest() == r["sha256"]
    if f.exists() and bon(f.read_bytes()): return f
    b = subprocess.run(["gh", "api", f"repos/omranii96/visitdjerba-medias/contents/sons/{f.name}", "-H", "Accept: application/vnd.github.raw"], capture_output=True, timeout=60).stdout
    if not bon(b): raise Muette(f"morceau {f.name} illisible dans visitdjerba-medias")
    CACHE.mkdir(exist_ok=True); f.write_bytes(b); return f
def ff(*a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], capture_output=True, text=True, timeout=240)
    if r.returncode: raise Muette("ffmpeg : " + r.stderr.strip()[:300])
def sonde(f, quoi): return subprocess.run(["ffprobe", "-v", "error", *quoi, "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip()
def a_du_son(f): return bool(sonde(f, ["-select_streams", "a", "-show_entries", "stream=codec_type"]))
def duree(f): return float(sonde(f, ["-show_entries", "format=duration"]) or 0)
SORTIE = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-r", FPS, "-g", 60, "-flags", "+cgop", "-threads", 4, "-c:a", "aac", "-b:a", "128k", "-ar", 48000, "-ac", 2, "-map_metadata", -1, "-fflags", "+bitexact", "-flags:v", "+bitexact+cgop", "-flags:a", "+bitexact", "-movflags", "+faststart", "-use_editlist", 0]
def fondu(d): return f"apad=whole_dur={d},atrim=0:{d},afade=t=in:d=0.12,afade=t=out:st={d - 1.3:.2f}:d=1.3,alimiter=limit=0.84:level=0"
def avance(n, z=.1): return f"scale=2160:3840:force_original_aspect_ratio=increase:flags=bicubic,crop=2160:3840,zoompan=z='1+{z}*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps={FPS}"
def flou(filtre):
    """Le meme fond, floute ou assombri comme dans la page."""
    v = lambda k, d: float(m[1]) if (m := re.search(k + r"\(([\d.]+)", filtre)) else d
    b, s, l = v("blur", 0), v("saturate", 1), v("brightness", 1); F = [f"scale=270:480,gblur=sigma={b / 4:.2f}:steps=2,scale=1080:1920:flags=bicubic"] * (b > 0) + [f"eq=saturation={s}"] * (s != 1) + [f"colorchannelmixer=rr={l}:gg={l}:bb={l}"] * (l != 1); return ",".join(F or ["null"])
def animer(page, nom, sortie):
    """page : le HTML de la story. nom : sert a choisir le morceau, ou le silence des infos pratiques."""
    muet = info(nom); son = None if muet else morceau(nom); n = DUREE * FPS
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); (t / "page.html").write_text(page, "utf-8"); subprocess.run(["node", str(ICI / "vivant.js"), t / "page.html", t, "0.95" if muet else "3"], check=True, timeout=240); d = json.loads((t / "infos.json").read_text())
        if not d["fonds"]: raise Muette("aucun fond reconnu dans la page")
        ph = Path(d["fonds"][0]["photo"]); film = ph.with_suffix(".mp4"); E, G = [], []
        if film.exists() and film.stem.startswith("v-"): E += ["-stream_loop", -1, "-i", film]; G.append(f"[0:v]fps={FPS},trim=0:{DUREE},setpts=PTS-STARTPTS,format=gbrp[b]")
        else: E += ["-i", ph]; G.append(f"[0:v]{avance(n)},format=gbrp[b]")
        c, k = "b", 1
        for i, f in enumerate(d["fonds"]):
            if i == 0: continue
            G.append(f"[{c}]split[p{i}][q{i}]"); G.append(f"[q{i}]{flou(f['filtre'])},format=gbrp[r{i}]")
            if f["masque"]: E += ["-loop", 1, "-framerate", FPS, "-t", DUREE, "-i", t / f"m{i}.png"]; G.append(f"[{k}:v]format=gbrp[z{i}]"); G.append(f"[p{i}][r{i}][z{i}]maskedmerge[c{i}]"); k += 1
            else: G.append(f"[p{i}]nullsink"); G.append(f"[r{i}]null[c{i}]")
            c = f"c{i}"
        E += ["-framerate", FPS, "-i", t / "t%03d.png"]; G.append(f"[{c}][{k}:v]overlay=0:0:eof_action=repeat:format=auto[v]"); c = "v"; k += 1
        if m := d["mascotte"]:   # elle entre par le bas, puis se balance doucement ; posee au bord, elle ne descend que hors de l'image
            E += ["-loop", 1, "-framerate", FPS, "-t", DUREE, "-i", t / "mascotte.png"]; a = "(1-cos(2*PI*(t-1.3)/2.6))*7*gte(t,1.3)"; e = "240*pow(max(0,1-(t-.45)/.85),3)" if not muet else "0"
            G.append(f"[{k}:v]format=rgba,fade=t=in:st={0 if muet else .35}:d={.01 if muet else .4}:alpha=1[ma]"); G.append(f"[{c}][ma]overlay=x='7*sin(2*PI*t/5.2)*gte(t,0)':y='{e}{'+' if m['y'] + m['h'] >= 1910 else '-'}{a}':format=auto[w]"); c = "w"; k += 1
        G.append(f"[{c}]format=yuv420p[o]"); A = ["-an"]
        if son: E += ["-i", son]; G.append(f"[{k}:a]{fondu(DUREE)}[s]"); A = ["-map", "[s]"]
        ff(*E, "-filter_complex_threads", 2, "-filter_complex", ";".join(G), "-map", "[o]", *A, "-t", DUREE, *SORTIE, sortie)
    verifier(sortie, nom); return dict(son=son.stem if son else "", film=ph.stem)
def verifier(f, nom):
    if not 3 <= duree(f) <= 60: raise Muette(f"{nom} : durée {duree(f)} s")
    if not info(nom) and not a_du_son(f): raise Muette(f"{nom} : pas de musique")
def sonoriser(f, nom, sortie):
    """Une story deja prete dans le stock : la video garde ses images et recoit un morceau ; l'image fixe avance doucement."""
    f = Path(f); son = morceau(nom); d = min(59, max(3.2, duree(f))) if f.suffix == ".mp4" else 12
    if f.suffix == ".mp4" and d > 13.5: E = ["-stream_loop", -1, "-i", son]
    else: E = ["-i", son]
    if f.suffix == ".mp4": ff("-i", f, *E, "-map", "0:v", "-map", "1:a", "-t", d, "-af", fondu(d), "-c:v", "copy", *SORTIE[SORTIE.index("-c:a"):], sortie)
    else: ff("-i", f, *E, "-filter_complex", f"[0:v]{avance(d * FPS, .035)},format=yuv420p[o]", "-map", "[o]", "-map", "1:a", "-t", d, "-af", fondu(d), *SORTIE, sortie)
    verifier(sortie, nom); return son.stem
def planche(f, sortie):
    """L'image qu'on relit avant d'envoyer : la derniere seconde de la video, donc exactement ce qui part."""
    ff("-sseof", "-1", "-i", f, "-frames:v", 1, "-q:v", 2, sortie)
def pages_citees(page):
    """« identifier à chaque fois les pages, sans afficher le nom sur la story » (proprietaire, 30/12/2026) : les comptes des lieux ecrits sur l'image, chacun confirme par Meta (veille/pages-lieux.csv). Un lieu sans compte sur n'est pas identifie : jamais un compte devine."""
    import html; t = " ".join(re.sub(r"<style.*?</style>|<[^>]+>", " ", html.unescape(page), flags=re.S).lower().replace("'", "’").split())
    return {r["compte"]: r["lieu"] for r in csv.DictReader((ICI.parent / "veille/pages-lieux.csv").open(encoding="utf-8"), delimiter=";") if re.search(rf"(?<!\w){re.escape(r['lieu'].lower())}(?!\w)", t)}
def finir(dossier, pages, infos=None):
    """Appele par rubriques.py, utile.py et actu.py apres le dessin : chaque image devient une video, et l'image relue devient la derniere seconde de cette video. Un rendu rate laisse l'image : publier.py lui donnera au moins sa musique."""
    infos = {} if infos is None else infos
    for nom, page in pages.items():
        f = Path(dossier, nom + ".jpg"); v = f.with_suffix(".mp4"); v.unlink(missing_ok=True)
        if not f.exists(): continue
        if T := pages_citees(page): infos[nom] = {**(infos.get(nom) or {}), "tags": T}
        try: r = animer(page, f"{Path(dossier).name[:10]}-{nom}", v); planche(v, f)
        except (Muette, OSError, ValueError, subprocess.SubprocessError) as x: v.unlink(missing_ok=True); print("  sans animation :", nom, "—", str(x)[:200]); continue
        infos[nom] = {**(infos.get(nom) or {}), "video": hashlib.sha256(v.read_bytes()).hexdigest(), **({"musique": r["son"]} if r["son"] else {})}; print("  animée :", v.name, "·", r["son"] or "sans musique (info pratique)")
    return infos
if __name__ == "__main__": print(animer(Path(sys.argv[1]).read_text("utf-8"), sys.argv[2], sys.argv[3]))
