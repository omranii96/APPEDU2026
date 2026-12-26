"""Le logo d'origine, trait pour trait, en aplats de couleur. python3 logo_couleurs.py -> logo/*.svg et logo-couleurs.html"""
import charte as C
O, NUIT, CHAUX, PORTE, ROSE, ARGILE = C.O, C.NUIT, C.CHAUX, C.PORTE, C.ROSE, C.ARGILE
G = dict(oiseau=[0], bec=[1, 16, 17], corps=[15], vague=[2], palmier=[3], nom=range(4, 15), soleil=[18, 20], ile=[19], sable=[21], slogan=range(24, 38), traits=[22, 23, 38, 39, 40])
BB = (min(o["bb"][0] for o in O) - 14, min(o["bb"][1] for o in O) - 14, max(o["bb"][2] for o in O) + 14, max(o["bb"][3] for o in O) + 14)
def logo(k, st="", bb=BB):
    q = {i: k.get(g, k["base"]) for g, I in G.items() for i in I}
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bb[0]} {bb[1]} {bb[2]-bb[0]} {bb[3]-bb[1]}" style="{st}">' + "".join(f'<path fill-rule="evenodd" fill="{q[i]}"{f' stroke="{q[i]}" stroke-width="1.6"' if i in (1, 16, 17) else ""} d="{o["d"]}"/>' for i, o in enumerate(O)) + "</svg>"
def v(base, terre, eau, oiseau=None, corps=None, bec=None, slogan=None, soleil=None): return dict(base=base, ile=terre, soleil=soleil or terre, sable=terre, traits=terre, slogan=slogan or terre, bec=bec or terre, vague=eau, corps=corps or eau, oiseau=oiseau or base)
OR = "#C8963E"
V = [("1-or-mat", "Or mat", "Vos couleurs actuelles, sans les dégradés", CHAUX, v(NUIT, OR, PORTE, slogan="#946614")),
     ("2-argile", "Argile", "La terre de Guellala à la place de l’or", CHAUX, v(NUIT, ARGILE, PORTE)),
     ("3-flamant-rose", "Flamant rose", "L’oiseau prend enfin sa vraie couleur", CHAUX, v(NUIT, "#D9B98A", PORTE, oiseau="#EC8273", corps="#D9614F", bec=NUIT, slogan=NUIT, soleil="#EC8273")),
     ("4-nuit-et-or", "Nuit et or", "Le plus haut de gamme", NUIT, v(CHAUX, "#D9AE63", "#6FA8D6")),
     ("5-nuit-et-rose", "Nuit et rose", "Doux et moderne", NUIT, v(CHAUX, ROSE, "#6FA8D6")),
     ("6-une-couleur", "Une seule couleur", "Le plus sobre, posé sur les photos", PORTE, v(CHAUX, CHAUX, CHAUX))]
if __name__ == "__main__":
    for f, _, _, _, k in V: open(f"{C.I}/logo/logo-{f}.svg", "w").write(logo(k))
    t = "".join(f'<div><div style="background:{bg};height:540px;display:grid;place-items:center;{"box-shadow:inset 0 0 0 1px #051F2F26" if bg == CHAUX else ""}">{logo(k, "height:440px")}</div><h3 class=m>{n[0]}. {a}</h3><p>{b}</p></div>' for n, a, b, bg, k in V)
    open(f"{C.I}/logo-couleurs.html", "w").write(f'<!doctype html><meta charset=utf-8><style>{C.CSS} body{{background:#fff}}</style><section style="height:1560px"><h2 class=m style="top:60px">Le même logo, six jeux de couleurs</h2><div style="position:absolute;left:92px;right:92px;top:190px;display:grid;grid-template-columns:repeat(3,1fr);gap:34px 30px">{t}</div></section>')
