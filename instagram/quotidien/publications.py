"""Publications Visit Djerba : la photo porte toujours l'image, et sa mise en scene change d'une idee a l'autre."""
import csv, json, re
from pathlib import Path
import modeles as M
from modeles import G, L, N, P, W, logo
def e(t): return re.sub(r" ([?!:;»])", "\u00a0\\1", M.e(t)).replace("« ", "«\u00a0")
ICI = Path(__file__).resolve().parent; PH = ICI / "photos-libres"; C_ = "#FBFAF6"
CSS = f"""@font-face{{font-family:Main;src:url(file://{ICI}/polices/caveat-latin-700-normal.woff2)}}@font-face{{font-family:Ar;src:url(file://{ICI}/polices/alexandria-arabic-wght-normal.woff2);font-weight:100 900}}
.p{{position:absolute;background-size:cover;background-repeat:no-repeat}}.main{{font:700 70px/1.02 Main}}
.et{{font:680 58px/1.34 A;font-stretch:112%;letter-spacing:-.012em;text-wrap:balance}}.et span{{padding:.09em .3em .13em;border-radius:.2em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.so{{font:560 38px/1.4 A;margin-top:18px}}.so span{{padding:.12em .42em .16em;border-radius:.24em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}.ar{{font-family:Ar;direction:rtl}}"""
def lire(): return json.loads((ICI / "donnees" / "publications.json").read_text("utf-8"))
def credits():
    with open(PH / "CREDITS.csv", encoding="utf-8-sig") as f: return {r["fichier"]: r for r in csv.DictReader(f, delimiter=";")}
def page(c, fond=N): return M.page(f"<style>{CSS}</style>{c}", fond).replace("height:1920px", "height:1350px")
def ph(f, st="inset:0", c="50% 50%", z=None): return f'<div class=p style="background-image:url(file://{PH / f});background-position:{c};{f"background-size:{z};" if z else ""}{st}"></div>'
def bl(s, st, cl=""): return f'<div class="a {cl}" style="{st}">{s}</div>'
def et(t, fond=C_, coul=N, px=58, cl=""): return f'<div class="et {cl}" style="font-size:{px}px"><span style="background:{fond};color:{coul}">{e(t)}</span></div>' if t else ""
def so(t, fond=N, coul=L): return f'<div class=so><span style="background:{fond};color:{coul}">{e(t)}</span></div>' if t else ""
def sig(bas=True, x="right", w=88): return logo(f"{x}:52px;{'bottom:48px' if bas else 'top:48px'};filter:drop-shadow(0 1px 7px #051F2F88)", w, L)
COUL = {"or": (G, N), "corail": (P, N), "vague": (W, L), "encre": (N, L), "chaux": (C_, N)}
def c_(s, d="chaux"): return COUL[s.get("coul", d)]
def pl(s): return "top:64px" if s.get("ou") == "haut" else "bottom:64px"
# --- mises en scene ---------------------------------------------------------------------------------------------
def plein(s, i, n): return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl(et(s.get("t"), *c_(s), 78 if i == 0 else 56) + so(s.get("s")), f"left:58px;width:{900 if i == 0 else 840}px;{pl(s)}") + sig(s.get("ou") == "haut", w=112 if i == 0 else 84))
def nu(s, i, n): return page(ph(s["p"], c=s.get("c", "50% 50%")) + sig(w=78))
def polaroid(s, i, n):
    r = (-2.2, 1.6, -1.2, 2.1, -1.7)[i % 5]; f, k = c_(s, "encre")
    return page(f'<div class=a style="left:30px;top:30px;width:1020px;height:1290px;background:{C_};transform:rotate({r}deg);box-shadow:0 14px 50px #0006">{ph(s["p"], "left:28px;right:28px;top:28px;height:1030px", s.get("c", "50% 50%"))}<div class="a main" style="left:48px;right:{170 if i == 0 or i == n - 1 else 48}px;top:1064px;height:210px;display:flex;align-items:center;font-size:{82 if len(s["t"]) < 48 else 68}px;color:{N};text-wrap:balance">{e(s["t"])}</div>' + (logo("right:38px;bottom:38px", 96) if i in (0, n - 1) else "") + "</div>", f)
def carnet(s, i, n):
    if i == 0: return plein(s, 0, n)
    f, k = c_(s, "or")
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl(f'<div class=c style="font-size:150px;line-height:.86">{e(s["h"])}</div><div class=b style="font-size:33px;margin-top:10px">{e(s["lieu"])}</div>', f"left:0;top:64px;background:{f};color:{k};padding:26px 44px 26px 58px;border-radius:0 26px 26px 0")
        + bl(f'<div class=main style="font-size:{70 if len(s["t"]) < 95 else 62}px;color:{N}">{e(s["t"])}</div>', f"left:52px;right:52px;bottom:52px;background:{C_};padding:32px 42px 40px;border-radius:12px;transform:rotate({(-1, .8)[i % 2]}deg);box-shadow:0 10px 34px #0005"))
def liste(s, i, n):
    if i == 0: return plein(s, 0, n)
    f, k = c_(s, "chaux"); num = f'<div class=c style="font-size:330px;line-height:.74;color:{L};text-shadow:0 4px 30px #051F2F99">{i}</div>' if s.get("num", True) else ""
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl(num, "left:52px;top:66px") + bl(f'<div class=b style="font-size:52px;line-height:1.14;text-wrap:balance">{e(s["t"])}</div>' + (f'<div style="font-size:37px;margin-top:16px;line-height:1.28">{e(s["s"])}</div>' if s.get("s") else ""), f"left:0;right:0;bottom:0;background:{f};color:{k};padding:42px 58px 52px;border-radius:44px 44px 0 0") + sig(False))
def vraifaux(s, i, n):
    if "v" not in s: return plein(s, i, n)
    f = {"VRAI": W, "FAUX": P, "VA SAVOIR": G}[s["v"]]
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl(et("« " + s["t"] + " »", C_, N, 62), "left:58px;width:880px;top:64px")
        + bl(f'<div class=t style="font-size:{104 if len(s["v"]) < 6 else 78}px;border:9px solid {f};color:{f};background:{C_};border-radius:20px;padding:8px 34px 16px;display:inline-block;transform:rotate(-5deg);margin-bottom:26px">{s["v"]}</div>' + et(s["s"], N, L, 46), "left:58px;width:850px;bottom:64px") + sig())
def quiz(s, i, n):
    if "choix" not in s: return plein(s, i, n)
    ch = "".join(f'<div class=b style="background:{C_};color:{N};border-radius:60px;padding:17px 34px 19px 20px;font-size:41px;line-height:1.1;display:flex;align-items:center;gap:22px;margin-top:16px;width:fit-content"><b style="background:{G};border-radius:50%;width:62px;height:62px;display:grid;place-items:center;flex:none">{"ABC"[j]}</b>{e(x)}</div>' for j, x in enumerate(s["choix"]))
    return page(ph(s["p"], c=s.get("c", "50% 50%"), z=s.get("z")) + bl(et(s["t"], N, L, 62), "left:58px;width:800px;top:64px") + bl(ch, "left:58px;bottom:60px") + sig())
def mot(s, i, n):
    if i == 0: return plein(s, 0, n)
    f, k = c_(s, "corail"); t = s["t"]; px = min(430, 1980 // max(4, len(t)))
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl(f'<div class=c style="font-size:{px}px;line-height:.86;{"color:" + N if s.get("fonce") else "color:" + L + ";text-shadow:0 3px 34px #051F2FB0,0 0 5px #051F2F55"}">{e(t)}</div>' + f'<div style="margin-top:26px">{et(s["s"], f, k, 46)}</div>', f"left:54px;width:{880 if s.get('ou') != 'haut' else 960}px;{'top:58px' if s.get('ou') == 'haut' else 'bottom:60px'}") + sig(s.get("ou") == "haut"))
def bulles(s, i, n):
    b = "".join(f'<div style="display:flex;justify-content:{"flex-end" if q == "toi" else "flex-start"};margin-top:16px"><div style="background:{W if q == "toi" else C_};color:{L if q == "toi" else N};border-radius:42px;border-bottom-{"right" if q == "toi" else "left"}-radius:10px;padding:20px 34px 23px;font-size:44px;line-height:1.22;max-width:720px;font-weight:560">{e(x)}</div></div>' for q, x in s["bulles"])
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + (bl(et(s["t"], G, N, 70), "left:58px;width:900px;top:60px") if s.get("t") else "") + bl(f'<div class=b style="font-size:32px;background:{N};color:{L};border-radius:30px;padding:8px 26px 10px;width:fit-content;margin-bottom:4px">{e(s["qui"])}</div>{b}', "left:52px;right:52px;" + ("top:60px" if s.get("ou") == "haut" else "bottom:60px")) + ("" if s.get("t") else sig(s.get("ou") == "haut")))
def duel(s, i, n):
    A, B = s["p"]; c = s.get("c", ["50% 50%"] * 2); a, b = s["lignes"]
    bad = lambda x, st, f, k: bl(f'<span class=t style="font-size:54px;margin-right:18px">{x[0]}</span><span class=b style="font-size:46px">{e(x[1:])}</span>', f"{st};background:{f};color:{k};border-radius:60px;padding:12px 38px 17px 32px")
    return page(ph(A, "left:0;right:0;top:0;height:669px", c[0]) + ph(B, "left:0;right:0;bottom:0;height:669px", c[1]) + bad("A" + a, "left:52px;top:52px", G, N) + bad("B" + b, "left:52px;bottom:52px", P, N)
        + (bl(et(s["t"], C_, N, 60), "left:58px;right:58px;top:675px;transform:translateY(-50%);text-align:center") if s.get("t") else "") + sig(), C_)
def hublot(s, i, n):
    if i: return plein(s, i, n)
    return page(f'<div class=a style="left:150px;top:44px;width:780px;height:1000px;border-radius:380px;background:#E9E6DD;box-shadow:inset 0 0 0 3px #d3cec1,0 8px 30px #0001"></div>' + ph(s["p"], "left:206px;top:100px;width:668px;height:888px;border-radius:330px;box-shadow:inset 0 0 60px #0009", s.get("c", "50% 50%"), s.get("z")) + bl(f'<div class=t style="font-size:72px">{e(s["t"])}</div>', f"left:58px;right:190px;bottom:62px;color:{N}") + logo("right:52px;bottom:52px", 112), "#F6F3EB")
def ticket(s, i, n):
    if "lignes" not in s: return plein(s, i, n)
    l = "".join(f'<div style="display:flex;justify-content:space-between;gap:24px;padding:15px 0;border-bottom:3px dotted {N}55"><span>{e(x)}</span><b>0,000</b></div>' for x in s["lignes"])
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl(f'<div class=b style="font-size:40px;text-align:center;margin-bottom:16px">{e(s["t"])}</div><div style="font-size:35px;line-height:1.24">{l}</div><div class=b style="display:flex;justify-content:space-between;font-size:62px;margin-top:20px"><span>TOTAL</span><span>0,000 DT</span></div><div style="text-align:center;font-size:34px;margin-top:10px">{e(s["s"])}</div>', f"left:150px;right:150px;top:90px;background:{C_};color:{N};padding:46px 46px 62px;transform:rotate(-1.6deg);filter:drop-shadow(0 14px 34px #0007);clip-path:polygon(0 0,100% 0,100% calc(100% - 22px)," + ",".join(f"{100 - j * 2.5}% {'100%' if j % 2 else 'calc(100% - 22px)'}" for j in range(1, 40)) + ",0 calc(100% - 22px))") + sig())
def viseur(s, i, n):
    co = "".join(f'<div class=a style="width:120px;height:120px;{x}"></div>' for x in (f"left:60px;top:60px;border-left:9px solid {L};border-top:9px solid {L}", f"right:60px;top:60px;border-right:9px solid {L};border-top:9px solid {L}", f"left:60px;bottom:60px;border-left:9px solid {L};border-bottom:9px solid {L}", f"right:60px;bottom:60px;border-right:9px solid {L};border-bottom:9px solid {L}"))
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + co + bl(et(s["t"], *c_(s, "corail"), 74 if i == 0 else 60) + so(s.get("s")), f"left:110px;width:800px;{'top:120px' if s.get('ou') == 'haut' else 'bottom:120px'}") + sig(s.get("ou") == "haut", w=84).replace("right:52px", "right:96px").replace("bottom:48px", "bottom:96px").replace("top:48px", "top:96px"))
def lampe(s, i, n):
    x, y, r = s.get("spot", [50, 40, 46]); return page(ph(s["p"], c=s.get("c", "50% 50%")) + f'<div class=a style="inset:0;background:radial-gradient(circle at {x}% {y}%,#0000 {r - 14}%,#051F2FD0 {r + 8}%,#051F2FF5 {r + 34}%)"></div>' + bl(f'<div class=main style="color:{G if i == 0 else L};font-size:{104 if i == 0 else 76}px">{e(s["t"])}</div>', f"left:62px;width:840px;{pl(s)}") + sig(s.get("ou") == "haut"))
def une(s, i, n):
    if i: return plein(s, i, n)
    return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl("ERRIADH", f"left:54px;bottom:282px;text-shadow:0 3px 30px #051F2FAA;font-size:300px;color:{G};line-height:.8", "c") + bl(et(s["t"], *c_(s), 74), "left:58px;width:880px;bottom:64px") + sig(w=100))
def arabe(s, i, n): return page(ph(s["p"], c=s.get("c", "50% 50%")) + bl(et(s["t"], *c_(s, "or"), 80, "ar") + f'<div class="so ar" style="font-size:42px;line-height:1.7;margin-top:26px"><span style="background:{N};color:{L}">{e(s["s"])}</span></div>', f"right:58px;left:120px;{pl(s)};direction:rtl") + sig(s.get("ou") == "haut", "left", 100))
FORMES = {f.__name__: f for f in (plein, nu, polaroid, carnet, liste, vraifaux, quiz, mot, bulles, duel, hublot, ticket, viseur, lampe, une, arabe)}
def images(p): return [FORMES[s["m"]](s, i, len(p["slides"])) for i, s in enumerate(p["slides"])]
def legende(p):
    C = credits(); F = list(dict.fromkeys(f for s in p["slides"] for f in (s["p"] if isinstance(s["p"], list) else [s["p"]]))); A = list(dict.fromkeys(C[f]["auteur et licence"] for f in F))
    sa = {a.split("(")[-1].rstrip(")") for a in A if "BY-SA" in a}
    cr = {"en": "Photos: ", "tn": "Photos : "}.get(p["langue"], "Photos : ") + ", ".join(A) + ", via Wikimedia Commons" + (". Images modified (crop, text)." if p["langue"] == "en" else ". Recadrées, texte ajouté.")
    if sa: cr += (" Slides made from CC BY-SA photos are shared under the same licence." if p["langue"] == "en" else " Les images issues de photos CC BY-SA sont partagées sous la même licence.")
    return p["legende"] + "\n\n" + cr
