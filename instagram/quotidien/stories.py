"""Stories du jour (9:16) : la meteo d'aujourd'hui, celle de demain, celle de la semaine et les pharmacies de cette nuit. Ne publie rien (voir ../publier.py story).
python3 stories.py              midi : meteo, meteo-demain, meteo-semaine dans sortie/AAAA-MM-JJ-stories/ ; code 1 s'il en manque une
python3 stories.py pharmacies   18 h : seulement les pharmacies de cette nuit
Rien d'important dans les 250 px du haut ni les 300 px du bas : Instagram y pose ses boutons."""
import subprocess, sys, tempfile
from datetime import datetime, timedelta
from pathlib import Path
import collecte as C, modeles as M, sources as Q
from modeles import bloc, date_fr, e
import style as Y
ICI = Path(__file__).resolve().parent
PHOTO = (ICI / "photos-libres/c041.jpg", "50% 62%"); PHOTO2 = (ICI / "photos-libres/c145.jpg", "50% 60%")   # port d'Ajim et marabout de Sidi Ali a Aghir, CC0 : aucun credit a afficher
MIDI = ("meteo", "meteo-demain", "meteo-semaine")
def credit(c): return ""   # regle du proprietaire, 27/12/2026 : aucun credit sur les images
def meteo(d, jour, titre="Aujourd’hui", photo=None, ailleurs=None):
    """ailleurs : {ville: (ciel, maximum)}, sous Djerba (proprietaire, 29/12/2026)."""
    o = 210 if ailleurs else 0   # la photo laisse la place aux autres villes
    I = dict(d["infos"]); cases = [(m["nom"], f'{m["temp"]}°') for m in d["moments"]] + [("Vent", I["Vent"].split(",")[0]), ("Coucher", I["Coucher du soleil"])]
    ligne = "".join(f'<div style="flex:1 1 auto"><div style="font-size:33px">{e(a)}</div><div style="font-size:48px;font-weight:700;margin-top:4px;white-space:nowrap">{e(b)}</div></div>' for a, b in cases)
    villes = "".join(f'<div style="flex:1"><div style="font-size:38px;font-weight:700">{e(v)}</div><div style="display:flex;align-items:center;gap:10px"><div style="position:relative;width:84px;height:90px">{Y.ciel(c, 84, "left:0;top:0", "#8FA9BA")}</div><b class=k style="font-size:66px">{t}°</b></div></div>' for v, (c, t) in (ailleurs or {}).items())
    return Y.page(Y.dehors(d["ciel"], photo or PHOTO, 850 - o) + bloc(e(titre), f"left:72px;top:{905-o}px;font-size:116px", "g") + bloc(("Djerba, " if o else "") + e(date_fr(jour)), f"left:76px;top:{1028-o}px;font-size:44px")
        + bloc(f'{d["max"]}°', f"left:62px;top:{1110-o}px;font-size:270px;letter-spacing:-.05em", "k") + bloc(e(M.MOTS[d["ciel"]]), f"left:72px;top:{1370-o}px;font-size:56px;font-weight:700")
        + bloc(ligne, f"left:72px;right:72px;top:{1466-o}px;display:flex;gap:26px;border-top:2px solid {Y.N}40;padding-top:20px") + bloc(villes, f"left:72px;right:72px;top:1424px;display:flex;gap:26px;border-top:2px solid {Y.N}40;padding-top:20px") * bool(ailleurs) + Y.logo("right:68px;top:258px", 128) + Y.mascotte(Y.pose_meteo(d["ciel"], d["max"], int(I["Vent"].split()[0])), f"right:60px;top:{1040-o}px;height:426px") + credit(Y.N), Y.I)
def autres(j): return {v: X[0] for v, X in Q.ailleurs(j).items()}
def semaine(S, jour):
    lig = "".join(f'<div style="display:grid;grid-template-columns:330px 120px 1fr auto;align-items:center;height:142px;border-top:2px solid {Y.N}30"><div><b style="font-weight:700;font-size:46px;line-height:1.1;display:block">{"Aujourd’hui" if i == 0 else e(M.JOURS[d.weekday()].capitalize())}</b><span style="font-size:32px">{e(date_fr(d).split(" ", 1)[1])}</span></div><div style="position:relative;height:100px">{Y.ciel(c, 100, "left:0;top:0", "#8FA9BA")}</div><span style="font-size:36px;padding-left:14px">{e(M.MOTS[c])}</span><b class=k style="font-size:74px">{t}°</b></div>' for i, (d, c, t) in enumerate(S))
    return Y.page(Y.titre("Toute la semaine,", "à Djerba", 262, 72, Y.N, Y.N, 88, 140, "#D9503F") + Y.logo("right:72px;top:262px", 150, False) + bloc(lig, "left:72px;right:72px;top:545px") + credit(Y.N), Y.I)
def pharmacies(d, jour):
    S = [p for p in d["liste"] if p["garde"] == "nuit"][:5]
    rang = lambda p: Y.ligne(f'<b style="font-weight:700;font-size:50px;line-height:1.1;display:block">{e(p["zone"])}</b><span style="font-size:{35 if len(p["adresse"]) < 38 and len(p["nom"]) < 38 else 29}px;line-height:1.22;display:block;margin-top:4px">{e(p["nom"])}<br>{e(p["adresse"])}</span>', e(p["tel"]), 190, 58)
    return Y.page(Y.titre("", "Pharmacies<br>de cette nuit", 262, 72, s2=116) + bloc(f"{e(date_fr(jour))}, de 19 h 30 à 8 h 30", f"left:74px;top:496px;color:{Y.I};font-size:42px")
        + bloc("".join(map(rang, S)), f"left:72px;right:72px;top:580px;color:{Y.I}") + bloc(f'<span style="color:{Y.J}">Mis à jour tous les jours à 18 h, ici.</span><br>Appelle avant de te déplacer.<br>Urgence médicale : 190 (SAMU)', f"left:72px;top:{1494 if len(S) < 5 else 1544}px;color:{Y.I};font-size:38px;font-weight:600") + (Y.logo("right:72px;top:1536px", 98) if len(S) > 4 else Y.logo("right:72px;top:1460px", 130)), Y.N)
def main(voulues=()):
    voulues = voulues or MIDI
    lu = datetime.now(Q.TUNIS); j = lu.date(); out = ICI / "sortie" / f"{j}-stories"; out.mkdir(parents=True, exist_ok=True); code = 0
    for n in voulues: (out / f"{n}.jpg").unlink(missing_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for nom, lire, dessin in (("meteo", Q.meteo, lambda d, j: meteo(d, j, ailleurs=autres(j))), ("meteo-demain", lambda j: Q.meteo(j + timedelta(days=1)), lambda d, j: meteo(d, j + timedelta(days=1), "Demain", PHOTO2, autres(j + timedelta(days=1)))), ("meteo-semaine", Q.semaine, semaine), ("pharmacies", C.pharmacies, pharmacies)):
            if nom not in voulues: continue
            try: Path(t, nom + ".html").write_text(dessin(lire(j), j), "utf-8")
            except Exception as x: code = 1; print("  sautée :", nom, "—", x)
        subprocess.run(["node", str(ICI / "rendu.js"), t, str(out)], check=True)
    sys.path.append(str(ICI.parent)); from publier import sceller; sceller([out / f"{n}.jpg" for n in voulues], lu); print("Stories :", *[str(f) for n in voulues if (f := out / f"{n}.jpg").exists()]); return code
if __name__ == "__main__":
    if set(sys.argv[1:]) - {*MIDI, "pharmacies"}: sys.exit("nom inconnu : " + " ".join(sys.argv[1:]))
    sys.exit(main(sys.argv[1:]))
