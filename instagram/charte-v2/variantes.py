"""Cinq niveaux de marquage sur les memes photos. A : cadre et trois plumes. B : une plume. C : photo pure. D : cadre et flamant. E : flamant seul, sans cadre."""
import os, random, sys
import flamant as F, signature as S, identite as D, charte as C
N, W, R = D.N, D.W, D.R; CO = S.CO; I = os.path.dirname(C.I)
def src(n): return f"{I}/quotidien/photos-libres/{n}.jpg" if n[0] == "c" else f"{I}/v3/mediatheque/{'fichiers/' if n[0] == 'W' else ''}{n}.jpg"
def ph(n, pos, ins="0", z="cover"): return f'<div style="position:absolute;inset:{ins};background:url(file://{src(n)}) {pos}/{z} no-repeat"></div>'
# sujet : fichier, cadrage, cote de l'oiseau, bec, plume claire ou foncee
SUJ = {"plage": ("WM-125", "50% 50%", "right", N, CO), "lagune": ("VDM-P011", "38% 50%", "right", N, CO), "sport": ("WM-078", "50% 50%", "left", N, W), "excursion": ("WM-042", "72% 50%", "left", N, CO), "table": ("WM-481", "50% 50%", "right", N, CO),
       "artisan": ("WM-116", "60% 50%", "right", W, R), "vie locale": ("c059", "50% 60%", "right", W, R), "patrimoine": ("c172", "50% 50%", "left", N, CO), "pratique": ("WM-030", "45% 50%", "right", N, R)}
def une(c, cote, h=108): return S.plume(h, c, f"position:absolute;{cote}:72px;bottom:72px")
def V(k, s):
    n, pos, cote, bec, pc = SUJ[s] if isinstance(s, str) else s
    if k == "A": return ph(n, pos, "40px") + S.envolee()
    if k == "B": return ph(n, pos) + une(pc if pc != W else R, "right")
    if k == "C": return ph(n, pos)
    if k == "D": return ph(n, pos, "44px 60px") + F.oiseau(290, cote, b=bec)
    if k == "F": return ph(n, pos) + ligne(cote, bec, n != "VDM-P011")
    if k == "E": return ph(n, pos) + D.flamant(300, f"{cote}:44px;bottom:-6px", R, R, bec)
def ligne(cote="right", bec=N, oiseau=True, w=190): return (D.flamant(w, f"{cote}:72px;bottom:8px", R, R, bec) if oiseau else "") + f'<div style="position:absolute;left:0;right:0;bottom:0;height:30px;background:{R}"></div>'
def nu(x, k): return f'<div style="flex:none;width:{1080*k:.0f}px;height:{1350*k:.0f}px;overflow:hidden"><div style="width:1080px;height:1350px;transform:scale({k});transform-origin:0 0;position:relative;overflow:hidden;background:{R}">{x}</div></div>'
def html(b, w=1600, h=1000): 
    css = open(f"{C.I}/identite.html").read().split("<style>")[1].split("</style>")[0]
    return f"<!doctype html><meta charset=utf-8><style>{css} body{{margin:0;background:#F7F7F2}}</style><div style='position:relative;width:{w}px;height:{h}px'>{b}</div>"
if __name__ == "__main__":
    T = sys.argv[1]; k = .135
    L = {"A": "A. Cadre et trois plumes", "B": "B. Une plume", "C": "C. Photo pure", "D": "D. Cadre et flamant", "E": "E. Flamant seul", "F": "F. Ligne et petit flamant"}
    open(f"{T}/var.html", "w").write(html("".join(f'<div style="position:absolute;left:60px;top:{18+i*163}px"><b style="position:absolute;left:0;top:60px;width:150px;font-size:20px;line-height:1.25">{L[v]}</b><div style="display:flex;gap:10px;margin-left:165px">{"".join(nu(V(v, s), .114) for s in SUJ)}</div></div>' for i, v in enumerate(L))))
    # test : 3 exemples, puis 6 de la page et 8 autres comptes, 120 px, ordre au hasard
    def g(t, st="font-family:sans-serif;font-weight:700"): return f'<div style="position:absolute;left:60px;right:60px;bottom:90px;color:#fff;font-size:110px;line-height:1;{st}">{t}</div>'
    dis = [ph("VDM-P006", "50% 50%"), ph("WM-153", "50% 50%", "40px").join(['<div style="position:absolute;inset:0;background:#fff"></div>', ""]), ph("WM-104", "50% 50%", "40px").join([f'<div style="position:absolute;inset:0;background:#F2B0BD"></div>', ""]),
           ph("c079", "50% 50%") + '<div style="position:absolute;inset:0;background:linear-gradient(transparent 40%,#000c)"></div>' + g("TOP 5 SOUKS"), ph("c161", "50% 50%"), ph("WM-082", "50% 50%") + '<div style="position:absolute;right:60px;bottom:60px;width:150px;height:150px;border-radius:50%;background:#F08A3C"></div>',
           ph("WM-024", "50% 50%") + g("summer mood", "font-family:cursive"), ph("WMP-006", "50% 50%")]
    noms = list(SUJ); ex, te = [noms[i] for i in (1, 5, 7)], [noms[i] for i in (0, 2, 3, 4, 6, 8)]
    for i, v in enumerate("ABCDEF"):
        it = [(V(v, s), 1) for s in te] + [(d, 0) for d in dis]; random.Random(40 + i).shuffle(it)
        a = "".join(f'<div><b style="font-size:14px">{j+1}</b>{nu(x, 1/9)}</div>' for j, (x, _) in enumerate(it))
        open(f"{T}/t{i+1}.html", "w").write(html(f'<div style="padding:16px"><b>Exemples de la page</b><div style="display:flex;gap:14px;margin:8px 0 22px">{"".join(nu(V(v, s), 1/9) for s in ex)}</div><b>À trier</b><div style="display:grid;grid-template-columns:repeat(7,120px);gap:14px;margin-top:8px">{a}</div></div>', 980, 580))
        print(i + 1, v, [j + 1 for j, (_, o) in enumerate(it) if o])
