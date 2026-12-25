"""Fabrique un petit jeu d'essai clairement fictif (dessins, vidéo de synthèse).  python3 demo.py DOSSIER"""
import json, subprocess, sys
from datetime import date
from pathlib import Path
import cv2, numpy as np
from doublons import scene


def image(f, graine, w=1080, h=1350):
    g = np.random.default_rng(graine)
    cv2.imwrite(str(f), cv2.merge([scene(g, w, h), cv2.GaussianBlur(scene(g, w, h), (0, 0), 9), scene(np.random.default_rng(graine), w, h)]))


def video(f, images, son=True, ips=30, taille="1080x1920", codec="libx264"):
    """Écrit une vidéo à partir d'images grises 270 × 480."""
    c = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "270x480", "-r", str(ips), "-i", "-"]
    c += (["-f", "lavfi", "-i", "anoisesrc=a=0.02:c=brown", "-shortest", "-c:a", "aac"] if son else []) + ["-vf", f"scale={taille.replace('x', ':')}", "-c:v", codec, "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(f)]
    subprocess.run(c, input=b"".join(np.asarray(i, np.uint8).tobytes() for i in images), check=True, timeout=55)


def plan(graine, n=60):
    """Plan « filmé » : le fond glisse, plusieurs objets vont chacun dans leur sens."""
    g = np.random.default_rng(graine)
    fond, objets = scene(g, 420, 480), [(scene(g, int(l), int(l)), g.uniform(0, 200, 2), g.uniform(-3, 3, 2)) for l in g.integers(70, 150, 9)]
    r = []
    for t in range(n):
        im = fond[:, t:t + 270].copy()
        for o, p, v in objets:
            l = o.shape[0]
            x, y = (int((p[k] + v[k] * t) % (m - l)) for k, m in ((0, 270), (1, 480)))
            im[y:y + l, x:x + l] = o
        r.append(im)
    return r


def zoom(graine, n=210):
    im = cv2.resize(scene(np.random.default_rng(graine), 1080, 1920), (810, 1440), interpolation=cv2.INTER_AREA)
    r = []
    for t in range(n):
        s = 3 / (1 + .0015 * t)
        r.append(cv2.warpAffine(im, np.float32([[s, 0, (810 - 270 * s) / 2 + t * .1], [0, s, (1440 - 480 * s) / 2]]), (270, 480), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP))
    return r


def media(id_, **k):
    return {**dict(id=id_, type="photo", auteur="Auteur Démo", licence="CC0", licence_url="https://creativecommons.org/publicdomain/zero/1.0/", source_page="https://example.org/demo", preuve="copie de la page, jeu de démonstration", droits_personnes="sans objet",
                   droits_oeuvres="sans objet", droits_audio="sans objet", lieu="Ajim", preuve_geo="GPS du fichier", gps=[33.722, 10.751], largeur=4000, hauteur=5000, filigrane=False, cout=0), **k}


def fiche(id_, **k):
    return {**dict(id=id_, titre=f"Essai {id_}", format="photo", famille="Pure Photography", public="habitants", concept=f"idée {id_}", legende="Le port, un mardi.", alt="Dessin abstrait de démonstration.", fichiers=[f"{id_}.png"], assets=[f"M-{id_}"], claims=[], script="", etat="IDEA", blocages=[], sources=[], logo="sans", lieu="Ajim"), **k}


def fait(id_, **k):
    return {**dict(id=id_, valeur="Le bac part du port d'Ajim", source="Source de démonstration", url="https://example.org/fait", verifie_le=date.today().isoformat(), valable_jusqu_au="sans échéance", confiance="haute", note="fictif"), **k}


def revue(post, checksum, reviewer="Relectrice Démo", n=9):
    from controles import CRITERES
    return dict(post=post, reviewer=reviewer, date=date.today().isoformat(), checksum=checksum, notes={c: dict(note=n, pourquoi="essai") for c in CRITERES})


def fabriquer(dossier):
    from base import charger, lire, ouvrir, somme
    d = Path(dossier)
    (d / "pilote").mkdir(parents=True, exist_ok=True)
    (d / "donnees").mkdir(exist_ok=True)
    for i, n in enumerate(("D1", "D2-1", "D2-2", "D4")):
        image(d / "pilote" / f"{n}.png", 10 + i)
    video(d / "pilote/D3.mp4", sum((plan(20 + i) for i in range(4)), []))
    video(d / "pilote/D5.mp4", zoom(30))
    P = [fiche("D1", titre="Le port, sans filtre"), fiche("D2", titre="Avant de prendre le bac", format="carrousel", famille="Island Guide", legende="On embarque à Ajim. Regarde les conditions avant de partir.", fichiers=["D2-1.png", "D2-2.png"], claims=["F1"], sources=[dict(titre="Source de démonstration", url="https://example.org/fait", date=date.today().isoformat())]),
         fiche("D3", titre="On embarque", format="reel", famille="Travel Diary", legende="Coupe le moteur, on est arrivés.", fichiers=["D3.mp4"], script="Le quai, puis le départ.", voix=False), fiche("D4", titre="Une plage quelque part", legende="Un coin tranquille."), fiche("D5", titre="Une photo qui zoome", format="reel", famille="Cinematic Island", legende="Quinze secondes de mer.", fichiers=["D5.mp4"], voix=False)]
    M = [media(f"M-D{i}") for i in (1, 2)] + [media("M-D3", type="video"), media("M-D4", auteur=None, licence=None, lieu=None, preuve_geo=None, gps=None, droits_personnes=None), media("M-D5", type="video")]
    J = lambda f, x: (d / f).write_text(json.dumps(x, ensure_ascii=False, indent=1), "utf-8")
    J("pilote/pilote.json", P), J("donnees/medias.json", M), J("donnees/faits-demo.json", [fait("F1")])
    db = ouvrir()
    charger(db, d)
    J("pilote/revues.json", [revue(p["id"], somme(db, lire(db, "post", p["id"]))) for p in P if p["id"] != "D2"])
    return d


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print("Jeu d'essai écrit dans", fabriquer(sys.argv[1]))
