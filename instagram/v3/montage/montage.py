#!/usr/bin/env python3
"""Monte de vrais plans filmes (jamais de photo zoomee) : montages.json + un dossier de videos -> MP4 1080x1920.
python3 montage.py --rushes DOSSIER --dest DOSSIER [ID ...]     Plan : [video, debut, fin, {haut, bas, x, sat, lum}]
Le son d'origine n'est repris ("son": true) que s'il est naturel, verifie au spectre puis a l'oreille ; sinon piste muette."""
import argparse, base64, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent / "gabarits")); import signature as SG; W, H = 1080, 1920
POLICE = ICI.parents[1] / "charte/fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-wdth-normal.woff2"
STYLES = {"ciel": "left:90px;right:170px;top:400px;font-weight:700;font-size:74px;line-height:1.08;letter-spacing:-.02em",
          "phrase": "left:90px;right:170px;top:1130px;font-weight:700;font-size:74px;line-height:1.08;letter-spacing:-.02em",
          "lieu": "left:90px;top:400px;font-weight:700;font-size:62px;letter-spacing:-.01em",
          "num": "left:84px;top:1290px;font-weight:300;font-size:210px;line-height:1;letter-spacing:-.05em"}
def sh(*a): 
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])
    return r.stdout
def textes(M, d):
    f = base64.b64encode(POLICE.read_bytes()).decode(); J = []
    for m in M:
        for i, (s, t, *_ ) in enumerate(m["textes"]):
            J.append([str(d / f"{m['id']}-{i}.png"), f'<style>@font-face{{font-family:A;src:url(data:font/woff2;base64,{f});font-weight:100 900;font-stretch:62% 125%}}*{{margin:0}}body{{width:{W}px;height:{H}px;background:transparent}}p{{position:absolute;font-family:A;color:#fff;text-shadow:0 1px 4px #0009,0 2px 34px #000b;{STYLES[s]}}}</style><p>{SG.ponctuer(t)}</p>'])
        J.append([str(d / f"{m['id']}-logo.png"), SG.html(m.get("logo", "blanc"), 250, h=H)])
    (d / "t.json").write_text(json.dumps(J)); (d / "t.js").write_text("const{chromium}=require('playwright'),J=require('./t.json');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});for(const[f,h]of J){await p.setContent(h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f,omitBackground:true})}await b.close()})()")
    sh("node", str(d / "t.js"))
def monter(m, R, D, d):
    E, F = [], []; n = len(m["plans"])
    for i, (v, a, b, *o) in enumerate(m["plans"]):
        o = o[0] if o else {}; src = str(R / f"{v}.mp4"); w, h = map(int, sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src).strip().strip(",").split(",")[:2])
        E += ["-ss", str(a), "-t", str(round(b - a, 3)), "-i", src]
        L = []   # un ancien texte incruste se coupe au cadrage (haut, bas) : l'effacer laisse des trainees
        y0, y1 = o.get("haut", 0) * h, o.get("bas", 1) * h; hh = y1 - y0; ww = hh * W / H
        if ww > w: ww = w; hh2 = w * H / W; y0 += (hh - hh2) / 2; hh = hh2
        L += [f"crop={int(ww)//2*2}:{int(hh)//2*2}:{int((w-ww)*o.get('x',.5))}:{int(y0)}", f"scale={W}:{H}:flags=lanczos", f"eq=saturation={o.get('sat', 1)}:brightness={o.get('lum', 0)}:contrast={1 + 1.5 * o.get('lum', 0)}", "unsharp=5:5:0.35", "fps=30", "setsar=1", "format=yuv420p", "settb=AVTB,setpts=PTS-STARTPTS"]
        F.append(f"[{i}:v]" + ",".join(L) + f"[p{i}]")
    F.append("".join(f"[p{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[c0]"); duree = sum(p[2] - p[1] for p in m["plans"])
    for i, (s, t, a, b) in enumerate(m["textes"]):
        k = 0.01 if s == "num" else 0.35; E += ["-loop", "1", "-t", f"{duree}", "-i", str(d / f"{m['id']}-{i}.png")]
        F.append(f"[{n+i}:v]format=rgba,fps=30" + ("" if s == "num" else f",fade=in:st={a}:d={k}:alpha=1,fade=out:st={b-k}:d={k}:alpha=1") + f"[t{i}]")
        F.append(f"[c{i}][t{i}]overlay=enable='between(t,{a},{b-.02})':shortest=0:eof_action=pass[c{i+1}]")
    k = len(m["textes"]); E += ["-loop", "1", "-t", f"{duree}", "-i", str(d / f"{m['id']}-logo.png")]; F.append(f"[{n+k}:v]format=rgba,fps=30[lg]"); F.append(f"[c{k}][lg]overlay=shortest=0:eof_action=pass[sig]")   # signature, du debut a la fin
    F.append(f"[sig]setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709[v]"); s = D / f"{m['id']}.mp4"; piste = f"{n+k+1}:a"
    if m.get("son"):
        F.append("".join(f"[{i}:a]" for i in range(n)) + f"concat=n={n}:v=0:a=1,highpass=f=70,loudnorm=I=-20:TP=-2:LRA=11,aresample=48000,afade=in:d=0.4,afade=out:st={duree-0.8:.2f}:d=0.8[a]"); piste = "[a]"
    sh("ffmpeg", "-y", "-v", "error", *E, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", ";".join(F), "-map", "[v]", "-map", piste, "-t", f"{duree:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(s))
    print(m["id"], f"{duree:.1f} s", s.stat().st_size // 1000, "ko", flush=True)
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("ids", nargs="*"); A.add_argument("--rushes", required=True); A.add_argument("--dest", required=True); a = A.parse_args()
    M = [m for m in json.loads((ICI / "montages.json").read_text("utf-8")) if not a.ids or m["id"] in a.ids]; D = Path(a.dest); d = D / "textes"; d.mkdir(parents=True, exist_ok=True); textes(M, d)
    with ThreadPoolExecutor(3) as x: list(x.map(lambda m: monter(m, Path(a.rushes), D, d), M))
