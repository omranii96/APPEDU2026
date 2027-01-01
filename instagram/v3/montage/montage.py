#!/usr/bin/env python3
"""Monte de vrais plans filmes (jamais de photo zoomee) : montages.json + un dossier de videos -> MP4 1080x1920.
python3 montage.py --rushes DOSSIER --dest DOSSIER [ID ...]     Plan : [video, debut, fin, {haut, bas, x, sat, lum}]
Le son d'origine n'est repris ("son": true) que s'il est naturel, verifie au spectre puis a l'oreille ; sinon piste muette."""
import argparse, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent / "gabarits")); import charte as K; W, H = 1080, 1920
def sh(*a): 
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])
    return r.stdout
def textes(M, d):
    J = [[str(d / f"logo-{int(x)}.png"), K.html_reel(K.logo_reel(x))] for x in (True, False)]
    for m in M:
        for i, (s, t, *_ ) in enumerate(m["textes"]):
            J.append([str(d / f"{m['id']}-{i}.png"), K.html_reel(K.etiquette_reel(t, s))])
    for f, h in J: Path(f.replace(".png", ".html")).write_text(h, "utf-8")
    (d / "t.json").write_text(json.dumps(J)); (d / "t.js").write_text("const{chromium}=require('playwright'),J=require('./t.json');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});for(const[f,h]of J){await p.goto('file://'+f.replace('.png','.html'));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f,omitBackground:true})}await b.close()})()")
    sh("node", str(d / "t.js"))
def monter(m, R, D, d):
    E, F = [], []; n = len(m["plans"])
    for i, (v, a, b, *o) in enumerate(m["plans"]):
        o = o[0] if o else {}; src = str(R / f"{v}.mp4"); w, h = map(int, sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src).strip().strip(",").split(",")[:2])
        z = o.get("lent", 1); E += ["-ss", str(a), "-t", str(round((b - a) * z + .2, 3) if z < 1 else round(b - a, 3)), "-i", src]   # lent : .7 = ralenti a 70 %, images melangees
        L = []   # un ancien texte incruste se coupe au cadrage (haut, bas) : l'effacer laisse des trainees
        y0, y1 = o.get("haut", 0) * h, o.get("bas", 1) * h; hh = y1 - y0; ww = hh * W / H
        if ww > w: ww = w; hh2 = w * H / W; y0 += (hh - hh2) / 2; hh = hh2
        L += [f"crop={int(ww)//2*2}:{int(hh)//2*2}:{int((w-ww)*o.get('x',.5))}:{int(y0)}", f"scale={W}:{H}:flags=lanczos", f"eq=saturation={o.get('sat', 1)}:brightness={o.get('lum', 0)}:contrast={1 + 1.5 * o.get('lum', 0)}", "unsharp=5:5:0.35", *([f"setpts=PTS/{z}", "minterpolate=fps=30:mi_mode=blend", f"trim=duration={b - a:.3f}"] if z < 1 else ["fps=30"]), "setsar=1", "format=yuv420p", "settb=AVTB,setpts=PTS-STARTPTS"]
        F.append(f"[{i}:v]" + ",".join(L) + (f",split=3[x{i}][y{i}][z{i}];[y{i}]reverse,setpts=PTS-STARTPTS[r{i}];[x{i}][r{i}][z{i}]concat=n=3:v=1:a=0" if o.get("boomerang") else "") + f"[p{i}]")
    F.append("".join(f"[p{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[c0]"); duree = sum((p[2] - p[1]) * (3 if len(p) > 3 and p[3].get("boomerang") else 1) for p in m["plans"])
    for i, (s, t, a, b) in enumerate(m["textes"]):
        k = 0.01 if s == "num" else 0.35; E += ["-framerate", "2", "-loop", "1", "-t", f"{duree}", "-i", str(d / f"{m['id']}-{i}.png")]
        F.append(f"[{n+i}:v]format=rgba,fps=30" + ("" if s == "num" else f",fade=in:st={a}:d={k}:alpha=1,fade=out:st={b-k}:d={k}:alpha=1") + f"[t{i}]")
        F.append(f"[c{i}][t{i}]overlay=enable='between(t,{a},{b-.02})':shortest=0:eof_action=pass[c{i+1}]")
    k = len(m["textes"]); t = 0; T = {True: [], False: []}   # sous les mots, le degrade est sombre
    for (v, a, b, *o), g in zip(m["plans"], F):
        z = d / f"{m['id']}-z.png"; sh("ffmpeg", "-y", "-v", "error", "-ss", str((a + b) / 2), "-i", str(R / f"{v}.mp4"), "-vf", g.split("]", 1)[1].split(",eq=")[0], "-frames:v", "1", str(z)); q = [int(c * (W, H)[i % 2]) for i, c in enumerate(K.ZONE)]
        fin = t + (b - a) * (3 if o and o[0].get("boomerang") else 1); clair = K.ImageStat.Stat(K.Image.open(z).convert("L").crop(q)).mean[0] < 135; B = sorted({t, fin} | {y for x in m["textes"] for y in x[2:4] if t < y < fin})
        for p, q in zip(B, B[1:]): T[clair or any(x[2] <= (p + q) / 2 < x[3] for x in m["textes"])].append((p, q))
        t = fin; z.unlink()
    for j, x in enumerate((True, False)):
        E += ["-framerate", "2", "-loop", "1", "-t", f"{duree}", "-i", str(d / f"logo-{int(x)}.png")]; F.append(f"[{n+k+j}:v]format=rgba,fps=30[lg{j}]"); quand = "+".join(f"gte(t,{p:.2f})*lt(t,{q:.2f})" for p, q in T[x] if q > p) or "0"
        F.append(f"[{f'c{k}' if j == 0 else 'l0'}][lg{j}]overlay=enable='{quand}':shortest=0:eof_action=pass[{'l0' if j == 0 else 'sig'}]")
    k += 1
    F.append(f"[sig]setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[v]"); s = D / f"{m['id']}.mp4"; piste = f"{n+k+1}:a"
    if m.get("ambiance"):   # vraie prise de son libre, sous l'image ; jamais de musique non autorisee
        E += ["-stream_loop", "-1", "-ss", str(m.get("depart", 0)), "-i", m["ambiance"]]; F.append(f"[{n+k+1}:a]atrim=0:{duree:.3f},asetpts=PTS-STARTPTS,highpass=f=60,loudnorm=I=-22:TP=-2:LRA=11,aresample=48000,afade=in:d=0.4,afade=out:st={max(0, duree-0.8):.2f}:d=0.8[a]"); piste = "[a]"
    elif m.get("son"):
        F.append("".join(f"[{i}:a]" for i in range(n)) + f"concat=n={n}:v=0:a=1,highpass=f=70,loudnorm=I=-20:TP=-2:LRA=11,aresample=48000,afade=in:d=0.4,afade=out:st={duree-0.8:.2f}:d=0.8[a]"); piste = "[a]"
    sh("ffmpeg", "-y", "-v", "error", *E, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", ";".join(F), "-map", "[v]", "-map", piste, "-t", f"{duree:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(s))
    print(m["id"], f"{duree:.1f} s", s.stat().st_size // 1000, "ko", flush=True)
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("ids", nargs="*"); A.add_argument("--rushes", required=True); A.add_argument("--dest", required=True); a = A.parse_args()
    M = [m for m in json.loads((ICI / "montages.json").read_text("utf-8")) if not a.ids or m["id"] in a.ids]; D = Path(a.dest); d = D / "textes"; d.mkdir(parents=True, exist_ok=True); textes(M, d)
    with ThreadPoolExecutor(3) as x: list(x.map(lambda m: monter(m, Path(a.rushes), D, d), M))
