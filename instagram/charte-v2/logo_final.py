"""Logo retenu : flamant rose, soleil jaune. python3 logo_final.py -> logo/logo-rose-*.svg et logo-final.html"""
import charte as C
from logo_couleurs import logo, v
N, W, P = C.NUIT, C.CHAUX, C.PORTE; JAUNE, SABLE, ROSE = "#F6B93B", "#D9B98A", "#EC8273"
CLAIR = v(N, SABLE, P, oiseau=ROSE, corps="#D9614F", bec=N, slogan=N, soleil=JAUNE)
SOMBRE = v(W, SABLE, "#6FA8D6", oiseau="#F2968A", corps="#E0705F", bec=W, slogan=W, soleil=JAUNE)
BLANC = v(W, W, W)
if __name__ == "__main__":
    for n, k in (("clair", CLAIR), ("sombre", SOMBRE), ("blanc", BLANC)): open(f"{C.I}/logo/logo-rose-{n}.svg", "w").write(logo(k))
    B = C.B; pl = lambda n, pos, k, st="right:84px;top:84px;width:190px": C.ph(n, f"position:absolute;inset:{B}px", pos) + logo(k, "position:absolute;" + st)
    couv = C.ph("VDM-P011", f"position:absolute;inset:{B}px", "38% 50%") + f'<div class=m style="position:absolute;left:100px;width:640px;top:110px;font-size:140px;line-height:.92">Où voir les flamants</div>' + logo(CLAIR, "position:absolute;right:84px;top:84px;width:190px")
    met = C.meteo().split("<svg")[0] + logo(BLANC, "position:absolute;right:96px;top:255px;width:210px")
    sem = C.semaine().split("<svg")[0] + logo(CLAIR, "position:absolute;right:88px;top:250px;width:200px")
    rond = lambda d, bg, k: f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{bg};display:grid;place-items:center;flex:none;{"box-shadow:0 0 0 1px #051F2F26" if bg == W else ""}">{logo(k, f"height:{d*.76:.0f}px;margin-top:-{d*.02:.0f}px")}</div>'
    h = f'''<div style="display:grid;grid-template-columns:1fr 1fr;height:860px"><div style="background:{W};display:grid;place-items:center">{logo(CLAIR, "height:720px")}</div><div style="background:{N};display:grid;place-items:center">{logo(SOMBRE, "height:720px")}</div></div>
<div style="padding:60px 70px;display:flex;gap:32px;align-items:flex-start;background:#fff">{C.post(couv, .3)}{C.post(pl("c172", "50% 50%", BLANC, "left:84px;top:84px;width:200px"), .3)}{C.post(met, .211, 1080, 1920)}{C.post(sem, .211, 1080, 1920)}<div style="display:grid;gap:26px;justify-items:center">{rond(210, W, CLAIR)}{rond(110, W, CLAIR)}{rond(56, W, CLAIR)}</div></div>'''
    open(f"{C.I}/logo-final.html", "w").write(f'<!doctype html><meta charset=utf-8><style>{C.CSS} .vue{{flex:none}}</style>{h}')
    open(f"{C.I}/profil.html", "w").write(f'<body style="margin:0;background:{W};width:1080px;height:1080px;display:grid;place-items:center">{logo(CLAIR, "height:800px;margin-top:-20px")}')
