"""Le film de l'adhan : trois stories de moins de 60 s, sur des images de Djerba seulement. Instagram coupe une story video a 60 s.
python3 film.py base MEDIAS ADHAN DOSSIER      une fois : adhan-1.mp4, adhan-2.mp4, adhan-3.mp4 sans texte
python3 film.py jour DOSSIER CALQUE SORTIE     chaque jour : pose l'heure du jour (calque de ramadan.py)
MEDIAS : dossier packs du depot prive. ADHAN : l'enregistrement fourni par le proprietaire ; on n'en garde que le son.
On ne coupe l'adhan que dans ses silences, jamais au milieu d'une phrase."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np
L, H, FPS, FONDU = 1080, 1920, 30, 1.2
PARTIES = [(0, 53.2), (53.2, 110.7), (110.7, 167.5)]
TETE = 0.8   # s de silence avant le premier mot : Instagram peut avaler le debut d'une story, jamais le premier « Allahou Akbar »
GAIN = 4.5   # dB, le meme pour les trois : le volume ne saute pas d'une story a l'autre
P, C = "photos/djerba/mosquees/mosquees-%02d.jpg", "videos/djerba/couchers-de-soleil/%s.mp4"
# photo : (fichier, centre x, centre y, zoom debut, zoom fin) ; video : (fichier, debut s, vitesse)
PLANS = [[(P % 40, .47, .42, 1.0, 1.14), (C % "ponton-au-couchant-a83", 13, .46), (P % 11, .57, .40, 1.05, 1.18), (C % "ciel-rose-a-maree-basse-c064", .3, .7), (P % 28, .45, .5, 1.12, 1.0)],
         [(P % 8, .33, .42, 1.0, 1.1), (C % "barques-et-ciel-dore-c079", 13, .5), (P % 24, .42, .4, 1.0, 1.12), (C % "coucher-de-soleil-a-deux-037", 1, .9), (P % 12, .5, .42, 1.16, 1.02)],
         [(P % 41, .80, .45, 1.0, 1.12), (C % "ciel-de-feu-sur-le-ponton-c088", 4.4, .38), (P % 40, .47, .42, 1.14, 1.0), (C % "ponton-au-couchant-a83", 13.5, .4), (P % 32, .16, .45, 1.0, 1.12)]]
def cadre(im, cx, cy, z):
    h, w = im.shape[:2]; k = max(L / w, H / h) * z; x = min(max(cx * w, L / 2 / k), w - L / 2 / k); y = min(max(cy * h, H / 2 / k), h - H / 2 / k)
    return cv2.warpAffine(im, np.float32([[k, 0, L / 2 - k * x], [0, k, H / 2 - k * y]]), (L, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def plan(racine, p, n):
    f = str(racine / p[0])
    if f.endswith(".jpg"):
        im = cv2.imread(f)
        for i in range(n): yield cadre(im, p[1], p[2], p[3] + (p[4] - p[3]) * i / n)
        return
    if not Path(f).exists(): raise SystemExit(f"{p[0]} : fichier absent")
    v = cv2.VideoCapture(f); fps = v.get(5); v.set(1, round(p[1] * fps)); a = v.read()[1]; b = a; k = 0
    for i in range(n):   # ralenti par fondu entre deux images : doux, sans saccade
        t = i / FPS * p[2] * fps
        while k < int(t) + 1:
            ok, x = v.read(); a, k = b, k + 1
            if not ok: raise SystemExit(f"{p[0]} : trop court pour {n / FPS:.1f} s")
            b = x
        yield cadre(cv2.addWeighted(a, 1 - t % 1, b, t % 1, 0), .5, .5, 1)
def base(racine, adhan, out, k):
    a, b = PARTIES[k]; tete = 0 if k else TETE; n = round((b - a + tete) * FPS); m = len(PLANS[k]); f = round(FONDU * FPS); u = -(-(n + (m - 1) * f) // m); F = [plan(racine, p, u) for p in PLANS[k]]
    e = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{L}x{H}", "-r", str(FPS), "-i", "-", "-ss", str(a), "-t", str(b - a), "-i", str(adhan), "-map", "0:v", "-map", "1:a",
        "-af", (f"afade=in:d=0.15," if k else f"adelay={round(TETE * 1000)}:all=1,") + f"volume={GAIN}dB,alimiter=limit=0.84:level=false,afade=out:st={b - a + tete - .4}:d=0.4,aresample=48000", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(n / FPS), str(out / f"adhan-{k+1}.mp4")], stdin=subprocess.PIPE)
    for i in range(n):
        j = min(i // (u - f), m - 1); x = next(F[j]); r = i - j * (u - f)
        if j and r < f: w = r / f; x = cv2.addWeighted(garde[r], 1 - w, x, w, 0)
        if j + 1 < m and r == u - f - 1: garde = [next(F[j]) for _ in range(f)]
        e.stdin.write(x.tobytes())
    e.stdin.close()
    if e.wait(): raise SystemExit("ffmpeg a echoue")
def jour(d, calque, sortie):
    sortie.mkdir(parents=True, exist_ok=True)
    for k in (1, 2, 3): subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(d / f"adhan-{k}.mp4"), "-i", str(calque), "-filter_complex", "[0:v][1:v]overlay=format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "24", "-maxrate", "4M", "-bufsize", "8M", "-preset", "veryfast", "-c:a", "copy", "-movflags", "+faststart", str(sortie / f"maghrib-{k}.mp4")], check=True)
if __name__ == "__main__":
    A = [Path(x) for x in sys.argv[2:]]
    if sys.argv[1] == "base":
        A[2].mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(3) as X: list(X.map(lambda k: base(*A, k), range(3)))
    else: jour(*A)
