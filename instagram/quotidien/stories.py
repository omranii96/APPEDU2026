"""Stories du jour (9:16) : la meteo d'aujourd'hui, celle de demain, celle de la semaine et les pharmacies de cette nuit. Ne publie rien (voir ../publier.py story).
python3 stories.py      sortie/AAAA-MM-JJ-stories/meteo.jpg et pharmacies.jpg ; code 1 s'il en manque une
Rien d'important dans les 250 px du haut ni les 300 px du bas : Instagram y pose ses boutons."""
import subprocess, sys, tempfile
from datetime import datetime, timedelta
from pathlib import Path
import collecte as C, modeles as M, sources as Q
from modeles import G, L, N, W, bloc, ciel, date_fr, e, logo, page
ICI = Path(__file__).resolve().parent
PHOTO = (ICI / "photos-libres/c041.jpg", "21% 0/auto 117%"); PHOTO2 = (ICI / "photos-libres/c145.jpg", "44% 0/auto 118%")   # port d'Ajim et marabout de Sidi Ali a Aghir, CC0 : aucun credit a afficher
def meteo(d, jour, titre="Aujourd’hui", photo=None):
    beau = d["ciel"] in ("soleil", "eclaircies")   # une photo de ciel bleu un jour de pluie mentirait : fond uni
    fond = f'<div class=a style="inset:0;background:url(file://{(photo or PHOTO)[0]}) {(photo or PHOTO)[1]}"></div><div class=a style="inset:0;background:linear-gradient(180deg,{W}CC 0,{W}88 44%,{W}00 60%,{N}00 72%,{N}AA 100%)"></div>' if beau else ""
    I = dict(d["infos"]); cases = [(m["nom"], f'{m["temp"]}°') for m in d["moments"]] + [("Vent", I["Vent"].split(",")[0]), ("Coucher", I["Coucher du soleil"])]
    ligne = "".join(f'<div style="flex:1 1 auto"><div style="font-size:33px">{e(a)}</div><div class=b style="font-size:50px;margin-top:6px;white-space:nowrap">{e(b)}</div></div>' for a, b in cases)
    return page(fond + bloc(titre, f"left:72px;top:262px;color:{L};font-size:100px", "t") + bloc(e(date_fr(jour)), f"left:76px;top:372px;color:{L};font-size:42px")
        + bloc(f'{d["max"]}°', f"left:62px;top:470px;color:{L};font-size:330px", "c") + ciel(d["ciel"], 270, "right:76px;top:466px") + bloc(e(M.MOTS[d["ciel"]]), f"left:72px;top:768px;color:{L};font-size:58px", "b")
        + bloc(ligne, f"left:72px;right:72px;top:868px;display:flex;gap:30px;color:{L};border-top:3px solid {L}88;padding-top:22px") + logo("right:72px;top:246px", 140, L)
        + bloc("MET Norway, CC BY 4.0", f"left:20px;bottom:12px;color:{L};font-size:14px;opacity:.75"), N)   # credit impose par la licence, une story n'a pas de legende
def semaine(S, jour):
    lig = "".join(f'<div style="display:grid;grid-template-columns:330px 120px 1fr auto;align-items:center;height:148px;border-top:3px solid {L}44"><div><b class=b style="font-size:46px;line-height:1.1;display:block">{"Aujourd’hui" if i == 0 else e(M.JOURS[d.weekday()].capitalize())}</b><span style="font-size:30px;opacity:.85">{e(date_fr(d).split(" ", 1)[1])}</span></div><div style="position:relative;height:100px">{ciel(c, 100, "left:0;top:0")}</div><span style="font-size:34px;padding-left:14px">{e(M.MOTS[c])}</span><b class=b style="font-size:68px">{t}°</b></div>' for i, (d, c, t) in enumerate(S))
    return page(bloc("La semaine<br>à Djerba", f"left:72px;top:250px;color:{L};font-size:92px", "t") + logo("right:72px;top:246px", 140, L) + bloc(lig, f"left:72px;right:72px;top:490px;color:{L}")
        + bloc("MET Norway, CC BY 4.0", f"left:20px;bottom:12px;color:{L};font-size:14px;opacity:.75"), W)
def pharmacies(d, jour):
    S = [p for p in d["liste"] if p["garde"] == "nuit"][:5]
    croix = f'<svg class=a viewBox="0 0 100 100" style="right:72px;top:272px;width:170px"><path d="M36 6h28v30h30v28H64v30H36V64H6V36h30z" fill="{L}"/></svg>'
    carte = lambda p: f'<div style="background:{L};border-radius:30px;padding:22px 36px 24px;margin-bottom:18px"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:20px"><b class=b style="font-size:46px;line-height:1.1">{e(p["zone"])}</b><b class=b style="font-size:50px;line-height:1.1;color:{W};white-space:nowrap">{e(p["tel"])}</b></div><div style="font-size:33px;line-height:1.25;margin-top:6px">{e(p["nom"])}<br>{e(p["adresse"])}</div></div>'
    return page(bloc("Pharmacies<br>cette nuit", f"left:72px;top:262px;color:{L};font-size:92px", "t") + croix + bloc(f"{e(date_fr(jour))}, de 19 h 30 à 8 h 30", f"left:76px;top:462px;color:{L};font-size:42px")
        + bloc("".join(map(carte, S)), "left:72px;right:72px;top:560px") + bloc("Appelle avant de te déplacer.<br>Urgence médicale : 190 (SAMU)", f"left:72px;top:1506px;width:760px;color:{L};font-size:38px", "b") + logo("right:72px;top:1490px", 130, L), W)
def main():
    j = datetime.now(Q.TUNIS).date(); out = ICI / "sortie" / f"{j}-stories"; out.mkdir(parents=True, exist_ok=True); code = 0
    for f in out.glob("*.jpg"): f.unlink()
    with tempfile.TemporaryDirectory() as t:
        for nom, lire, dessin in (("meteo", Q.meteo, meteo), ("meteo-demain", lambda j: Q.meteo(j + timedelta(days=1)), lambda d, j: meteo(d, j + timedelta(days=1), "Demain", PHOTO2)), ("meteo-semaine", Q.semaine, semaine), ("pharmacies", C.pharmacies, pharmacies)):
            try: Path(t, nom + ".html").write_text(dessin(lire(j), j), "utf-8")
            except Exception as x: code = 1; print("  sautée :", nom, "—", x)
        subprocess.run(["node", str(ICI / "rendu.js"), t, str(out)], check=True)
    print("Stories :", *sorted(map(str, out.glob("*.jpg")))); return code
if __name__ == "__main__": sys.exit(main())
