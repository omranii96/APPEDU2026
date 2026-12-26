"""Six stories du reveillon : UN lieu par story, jamais deux. python3 stories.py SORTIE (rien n'est publie).
Textes confirmes par le proprietaire le 26/12/2026 ; aucun prix. Rien d'important dans les 250 px du haut ni les 300 px du bas."""
import subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parents[1] / "quotidien")); sys.dont_write_bytecode = True
import style as Y
from modeles import bloc
# fichier, scene, nom, taille, programme (heure, quoi), invites, telephone
L = [("1-radisson-blu-palace", 1, "Radisson<br>Blu Palace", 140, [("20 h", "Dîner"), ("22 h 30", "Concert"), ("Minuit", "DJ")], "Stanbeat Full Band, DJ Raf et DJ Mahdouch", "99 24 25 19"),
 ("2-grand-casino", 2, "Grand<br>Casino", 188, [("20 h", "Dîner de gala")], "Sarrah Smida & Cadence Band,<br>Chahinez et DJ HEN-TN", "75 757 537"),
 ("3-sidi-mansour", 3, "Sidi<br>Mansour", 166, [("19 h 30", "Dîner de gala")], "Mohsen Howess, Zaydboun, Mariem Jerbi,<br>Ayoub Hamza, Wassim Marweni, Liba Show", "75 745 555"),
 ("4-djerba-castille", 4, "Djerba<br>Castille", 170, [("19 h", "Grande soirée")], "Abdallah Kriden, Mira,<br>Hatem Abid et Aymen Rebai", "93 991 891"),
 ("5-el-fondouk", 5, "El<br>Fondouk", 170, [("21 h", "Dîner")], "« Étoiles & Rêves », à Houmt Souk", "28 988 276"),
 ("6-dar-el-bhar", 6, "Dar<br>El Bhar", 186, [("19 h", "Dîner et animations")], "« Cap sur 2027 »", "75 757 350")]
def story(scene, nom, t, prog, inv, tel):
    p = "".join(f'<div style="margin-right:54px"><div class=k style="font-size:{92 if len(prog) == 1 else 78}px;color:{Y.J}">{h}</div><div style="font-size:42px;font-weight:600;margin-top:8px">{q}</div></div>' for h, q in prog)
    return Y.page(f'<img class=a src="file://{scene}" style="inset:0;width:1080px;height:1920px">'
        + f'<div class=a style="inset:0;background:linear-gradient({Y.N}99,{Y.N}59 24%,{Y.N}00 42%),linear-gradient({Y.N}00 54%,{Y.N}9E 68%,{Y.N}D9 84%)"></div>'
        + bloc("Réveillon, le 31", f"left:68px;top:262px;font-size:76px;color:{Y.I}", "g") + bloc(nom, f"left:62px;top:356px;font-size:{t}px;color:{Y.I};line-height:.9", "k") + Y.logo("right:68px;top:258px", 128)
        + f'<div class=a style="left:68px;right:68px;bottom:312px;color:{Y.I}"><div style="display:flex">{p}</div><div style="font-size:42px;line-height:1.28;margin-top:26px">{inv}</div><div style="display:flex;align-items:baseline;justify-content:space-between;border-top:2px solid {Y.I}55;margin-top:30px;padding-top:24px"><span style="font-size:42px">Réserve ta table</span><b style="font-size:58px;font-weight:700;white-space:nowrap">+216 {tel}</b></div></div>', Y.N)
if __name__ == "__main__":
    out = Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["node", str(ICI / "scenes.js"), d], check=True)
        for f, s, *x in L: Path(d, f + ".html").write_text(story(f"{d}/{s}.png", *x), "utf-8")
        subprocess.run(["node", str(ICI.parents[1] / "quotidien/rendu.js"), d, str(out)], check=True)
