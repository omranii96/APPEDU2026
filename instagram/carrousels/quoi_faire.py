"""Carrousel « Quoi faire à Djerba ? » (proprietaire, 30/12/2026). Une liste par theme, la photo d'abord, notre charte.
Adresses deja verifiees : fetes/guides/soir.py et SOIR-SOURCES.md, guides/contenu.py. Ni prix ni telephone.
Usage : python3 carrousels/quoi_faire.py DOSSIER_PHOTOS SORTIE"""
import subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent / "quotidien"))
import style as Y
from modeles import bloc, e
N, I, J, R = Y.N, Y.I, Y.J, Y.R
CSS = f"""<style>.v{{font:700 25px/1 A;font-stretch:118%;letter-spacing:.08em;text-transform:uppercase;border-radius:9px;padding:11px 0 12px;width:186px;white-space:nowrap;text-align:center;color:{N};flex:none}}
.r{{display:flex;align-items:center;gap:26px;border-top:1.5px solid {I}38}}.r:first-child{{border:0}}.x{{font:640 38px/1.1 A;color:{I}}}.o{{font:500 28px/1.15 A;color:{I}D0;margin-left:auto;text-align:right;white-space:nowrap}}.a,div{{text-shadow:0 1px 9px #051F2F88}}.v{{text-shadow:none}}</style>"""
def fond(f, cadre, haut):
    """La photo reste nette jusqu'a « haut », puis elle passe floue et bleu nuit sous la liste : jamais un aplat."""
    return (Y.photo(f, cadre) + f'<div class=a style="inset:0;overflow:hidden;-webkit-mask-image:linear-gradient(#0000 {haut-150}px,#000 {haut+40}px)"><div class=a style="inset:-60px;background:url(file://{f}) {cadre}/cover;filter:blur(22px) saturate(1.5)"></div></div>'
        f'<div class=a style="inset:0;background:linear-gradient({N}8C,{N}00 190px,{N}00 {haut-190}px,{N}B0 {haut+30}px,{N}CC)"></div>')
def titre(a, b, y, z=104): return bloc(f'<div class=g style="font-size:62px;color:{I}">{e(a)}</div><div class=k style="font-size:{z}px;color:{J};margin-top:2px">{e(b)}</div>', f"left:64px;right:40px;top:{y}px")
def liste(L, y, h, coul=None):
    def r(l):
        g = f'<span class=v style="background:{l[0][1]}">{e(l[0][0])}</span>' if isinstance(l[0], tuple) else ""
        return f'<div class=r style="height:{h}px">{g}<span class=x>{e(l[1] if g else l[0])}</span><span class=o>{e(l[-1])}</span></div>'
    return bloc("".join(map(r, L)), f"left:64px;right:64px;top:{y}px")
V, G, B, S = ("Voir", J), ("Goûter", R), ("Bouger", I), ("Vivre", J)
def pages(P):
    p = lambda n: P / n.rsplit("-", 1)[0] / f"{n}.jpg"; logo = Y.logo("right:56px;top:52px", 92)
    def pg(n, cadre, haut, corps, l=logo): return Y.page(CSS + fond(p(n), cadre, haut) + corps + l, N, 1350)
    return {
     1: Y.page(CSS + Y.photo(p("bateau-pirate-06"), "24% 50%") + f'<div class=a style="inset:0;background:linear-gradient({N}30,{N}00 40%,{N}00 58%,{N}D0 92%)"></div>' + titre("Quoi faire", "À DJERBA ?", 1010, 158) + Y.logo("left:465px;top:64px", 150), N, 1350),
     2: pg("djerbahood-05", "50% 60%", 480, titre("À faire", "UNE FOIS ICI", 360) + liste([(V, "La criée au poisson", "Houmt Souk, 9 h"), (V, "Les fresques", "Djerbahood"), (V, "Les potiers", "Guellala"), (V, "Le coucher du soleil", "Sidi Jmour"), (G, "Une brik", "Fatroucha"), (G, "Une glace maison", "Fresco"), (B, "À cheval sur l’eau", "la lagune"), (S, "Un matin au souk", "lundi, jeudi")], 560, 91)),
     3: pg("table-djerbienne-02", "50% 0", 620, titre("Passe", "À TABLE", 505) + liste([("Essofra", "cuisine de famille"), ("Dar Hassine", "couscous, poisson grillé"), ("Baccar", "tunisien, depuis 1957"), ("Haroun", "sur le port"), ("Dar Dhiafa", "dans un patio"), ("Dreams", "la mer à Guellala")], 720, 92), Y.logo("left:64px;top:52px", 100)),
     4: pg("table-djerbienne-07", "50% 40%", 700, titre("Un café,", "UN THÉ", 585) + liste([("Gaïa", "café et tiramisu"), ("La Diva", "desserts, en famille"), ("Chichkhan", "thé à la menthe"), ("Finesse de l’île", "gâteaux tunisiens"), ("Fresco", "glaces maison")], 800, 94)),
     5: pg("couchers-de-soleil-04", "78% 50%", 640, titre("Et", "LE SOIR ?", 525) + liste([("La Tavla", "un toit-terrasse"), ("Sunset Beach", "face à la mer"), ("Irish Pub", "les matchs"), ("Vega", "dîner, puis danser"), ("Boléro", "chanteurs tunisiens"), ("L’Agora", "un film")], 740, 90), Y.logo("left:64px;top:52px", 100, False)),
     6: pg("bateau-pirate-03", "50% 0", 640, titre("Tu as", "LA BOUGEOTTE ?", 525, 92) + liste([(("En mer", I), "Catamaran, bateau pirate", ""), (("En mer", I), "Jet-ski, parachute, paddle", ""), (("En mer", I), "Kitesurf, plongée", ""), (("À terre", R), "Cheval, dromadaire, calèche", ""), (("À terre", R), "Quad, buggy", ""), (("Au calme", J), "Atelier poterie, cours de cuisine", "")], 740, 90)),
     7: Y.page(CSS + Y.photo(p("plages-01"), "35% 50%") + f'<div class=a style="inset:0;background:linear-gradient({N}30,{N}00 40%,{N}00 50%,{N}D0 90%)"></div>' + titre("Tu commences", "PAR QUOI ?", 985, 142) + bloc("Enregistre pour ton séjour.", f"left:66px;top:1236px;font:560 38px/1 A;color:{I}") + Y.logo("left:64px;top:52px", 120), N, 1350)}
if __name__ == "__main__":
    P, O = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); O.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for n, h in pages(P).items(): Path(t, f"quoi-faire-{n}.html").write_text(h, encoding="utf-8")
        subprocess.run(["node", str(ICI.parent / "quotidien/rendu.js"), t, str(O), "1350"], check=True)
