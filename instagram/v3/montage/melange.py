#!/usr/bin/env python3
"""Reels qui melangent plusieurs videos : melanges.json + dossier de videos -> MP4 1080x1920.
python3 melange.py --rushes DOSSIER --dest DOSSIER [--sons DOSSIER] [ID ...]     python3 melange.py --verifier
Scene : {"p": [[video, debut, {x, haut, bas}], ...], "d": secondes, "t": transition vers la scene suivante, "mot": "..."}. Deux plans dans "p" = l'un au-dessus de l'autre.
Transitions : coupe, fondu, glisse, flash. Jamais deux Reels au meme montage, jamais un meme passage deux fois."""
import argparse, itertools, json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent / "gabarits")); W, H, FPS = 1080, 1920, 30
XF = dict(fondu=("fade", .4), glisse=("slideup", .3), flash=("fadewhite", .24))
def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])
    return r.stdout
def verifier(M):
    """Rend la liste des defauts : c'est ce qui garantit que chaque Reel est un montage nouveau."""
    E, pris, formes = [], [], {}
    for m in M:
        S = m["scenes"]; V = [p[0] for s in S for p in s["p"]]; ou = f"{m['id']} : "
        if len(set(V)) < 5: E.append(ou + "moins de 5 videos melangees")
        if max(V.count(v) for v in V) > 3: E.append(ou + "une video sert plus de 3 fois")
        for a, b in zip(S, S[1:]):
            if {p[0] for p in a["p"]} & {p[0] for p in b["p"]}: E.append(ou + f"deux scenes de suite viennent de {a['p'][0][0]}")
        if any("djerba/" not in v for v in V) and sum(s["d"] for s in S if any("djerba/" not in p[0] for p in s["p"])) > .1 * sum(s["d"] for s in S): E.append(ou + "plus de 10 % hors de Djerba")
        f = (tuple(len(s["p"]) for s in S), tuple(s.get("t", "coupe") for s in S[:-1]), tuple(s["d"] for s in S))
        for i, g in formes.items():
            if f == g or f[2] == g[2]: E.append(ou + f"meme montage que {i}")
        formes[m["id"]] = f
        for s in S:
            for v, a, *_ in s["p"]:
                for i, w, c, d in pris:
                    if v == w and a < d and c < a + s["d"]: E.append(ou + f"passage deja pris par {i} : {v} a {a} s")
                pris.append((m["id"], v, a, a + s["d"]))
    return E
def scene(s, extra, R, f):
    n = len(s["p"]); h = H // n; E, F = [], []; d = s["d"] + extra
    for i, (v, a, *o) in enumerate(s["p"]):
        o = o[0] if o else {}; src = R / f"{v}.mp4"; q = json.loads(sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", str(src))); w0, h0 = q["streams"][0]["width"], q["streams"][0]["height"]
        assert a + d <= float(q["format"]["duration"]) + .04, f"{v} : trop court pour {a} + {d:.2f}"
        y0, y1 = o.get("haut", 0) * h0, o.get("bas", 1) * h0; ch = y1 - y0; cw = ch * W / h
        if cw > w0: cw = w0; k = w0 * h / W; y0 += (ch - k) * o.get("y", .5); ch = k
        E += ["-ss", str(a), "-t", f"{d + .1:.3f}", "-i", str(src)]
        F.append(f"[{i}:v]crop={int(cw)//2*2}:{int(ch)//2*2}:{int((w0-cw)*o.get('x', .5))}:{int(y0)},scale={W}:{h}:flags=lanczos,unsharp=5:5:.35,eq=saturation={o.get('sat', 1)}:brightness={o.get('lum', 0)},fps={FPS},setsar=1[p{i}]")
    F.append("[p0]null[v]" if n == 1 else "".join(f"[p{i}]" for i in range(n)) + f"vstack=inputs={n}[v]")
    sh("ffmpeg", "-y", "-v", "error", *E, "-filter_complex", ";".join(F), "-map", "[v]", "-frames:v", str(round(d * FPS)), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-video_track_timescale", "30000", str(f))
def calques(m, d):
    """Le logo seul a la fin, et quelques mots courts : la touche doit rester tres legere."""
    import charte as K, style as Y; J = [(d / "logo.png", K.html_reel(Y.logo("left:440px;top:300px", 200, m.get("logo_sombre", True))))]
    for i, s in enumerate(m["scenes"]):
        if s.get("mot"): J.append((d / f"mot-{i}.png", K.html_reel(f'<div class="a g" style="left:72px;top:300px;font-size:104px;color:{K.I};text-shadow:0 2px 26px {K.N}AA">{Y.virgule(s["mot"], K.R, 104)}</div>')))
    for f, h in J: f.with_suffix(".html").write_text(h, "utf-8")
    (d / "j.json").write_text(json.dumps([str(f) for f, _ in J])); (d / "j.js").write_text("const{chromium}=require('playwright'),J=require('./j.json');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});for(const f of J){await p.goto('file://'+f.replace('.png','.html'));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f,omitBackground:true})}await b.close()})()"); sh("node", str(d / "j.js"))
def monter(m, R, D, sons):
    S = m["scenes"]; x = [XF[s["t"]][1] if s.get("t", "coupe") != "coupe" else 0 for s in S[:-1]] + [0]
    with tempfile.TemporaryDirectory() as t:
        d = Path(t); calques(m, d)
        with ThreadPoolExecutor(3) as e: list(e.map(lambda i: scene(S[i], x[i], R, d / f"s{i}.mp4"), range(len(S))))
        E = [a for i in range(len(S)) for a in ("-i", str(d / f"s{i}.mp4"))]; F = [f"[{i}:v]settb=AVTB[a{i}]" for i in range(len(S))]; c, T = "[a0]", [0.0]
        for i, s in enumerate(S[:-1]):
            T.append(T[-1] + s["d"]); F.append(f"{c}[a{i+1}]" + (f"xfade=transition={XF[s['t']][0]}:duration={x[i]}:offset={T[-1]:.3f}" if x[i] else "concat=n=2:v=1:a=0") + f",settb=AVTB[c{i+1}]"); c = f"[c{i+1}]"
        duree = T[-1] + S[-1]["d"]; k = len(S)
        P = [("logo", duree - 1.9, duree + 1)] + [(f"mot-{i}", T[i] + .15, T[i] + max(1.7, s["d"]) - .1) for i, s in enumerate(S) if s.get("mot")]
        for j, (f, a, b) in enumerate(P):
            E += ["-loop", "1", "-framerate", str(FPS), "-t", f"{duree}", "-i", str(d / f"{f}.png")]; F.append(f"[{k+j}:v]format=rgba,fade=in:st={a:.2f}:d=0.3:alpha=1,fade=out:st={b-.3:.2f}:d=0.3:alpha=1[t{j}]"); F.append(f"{c}[t{j}]overlay=enable='between(t,{a:.2f},{b:.2f})':eof_action=pass[o{j}]"); c = f"[o{j}]"
        E += ["-stream_loop", "-1", "-ss", str(m.get("son_debut", 0)), "-i", str(sons / m["son"])]
        F.append(f"[{k+len(P)}:a]aresample=48000,aformat=channel_layouts=stereo,{'acompressor=threshold=-24dB:ratio=6:attack=2:release=120:makeup=4,' if m.get('serrer') else ''}loudnorm=I=-16:TP=-1.5,afade=in:d=0.25,afade=out:st={duree-.7:.2f}:d=0.7[son]")
        f = D / f"{m['id']}.mp4"; sh("ffmpeg", "-y", "-v", "error", *E, "-filter_complex", ";".join(F), "-map", c, "-map", "[son]", "-t", f"{duree:.3f}", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", str(f))
    assert float(sh("ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", str(f)).strip() or 0) > duree - .3, m["id"] + " : son absent ou trop court"
    return f"{m['id']} {duree:.1f} s, {len(S)} scenes, {len({p[0] for s in S for p in s['p']})} videos"
if __name__ == "__main__":
    A = argparse.ArgumentParser(); A.add_argument("ids", nargs="*"); A.add_argument("--rushes"); A.add_argument("--dest"); A.add_argument("--sons"); A.add_argument("--verifier", action="store_true"); a = A.parse_args()
    M = json.loads((ICI / "melanges.json").read_text("utf-8")); E = verifier(M)
    if E: sys.exit("\n".join(E))
    if a.verifier: sys.exit(print(len(M), "montages, tous differents") or 0)
    D = Path(a.dest); D.mkdir(parents=True, exist_ok=True)
    for m in M:
        if not a.ids or m["id"] in a.ids: print(monter(m, Path(a.rushes), D, Path(a.sons)))
