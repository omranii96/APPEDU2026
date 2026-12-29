"""python3 test_ramadan.py (sans reseau)"""
import copy, tempfile
from datetime import date, timedelta
from pathlib import Path
import film as F, horaires as H, ramadan as R
def refuse(f, *a, x=ValueError):
    try: f(*a)
    except x as y: return str(y)
    raise AssertionError("aurait du refuser")
D = lambda m, j: date(2026, m, j)
T = H.charger(2026)   # valeurs relues sur le PDF de l'INM
assert T["Houmt Souk"][D(2, 19)] == ("05:23", "18:07") and T["Midoun"][D(2, 19)] == ("05:23", "18:06") and T["Ajim"][D(3, 20)] == ("04:48", "18:31") and len(T) == 5
assert abs(H.coucher(date(2027, 2, 8)) - H.minutes("17:54")) <= 2   # api.aladhan.com
def abime(v, d, x): Z = copy.deepcopy(T); Z[v][d] = x; return Z
assert "coucher" in refuse(H.controler, abime("Midoun", D(2, 23), ("05:18", "17:58")))   # trop tot : le pire cas
assert "saut" in refuse(H.controler, abime("Ajim", D(2, 23), ("05:30", "18:11")))
Z = copy.deepcopy(T); del Z["Ajim"]; assert "absente" in refuse(H.controler, Z)
Z = copy.deepcopy(T); del Z["Ajim"][D(3, 1)]; refuse(H.controler, Z)
page = lambda v: f"رمضان 2026\nمدينة {H.VILLES[v][0]}\n" + "\n".join(f"\u202b{int(f[:2])} {int(f[3:])} {int(i[:2])} {int(i[3:])} {d.month} {d.day} الخميس {k+1}" for k, (d, (i, f)) in enumerate(sorted(T[v].items())))
s = "\f".join(["رمضان\nمدينة مدنين\n18 10 5 23 2 19 الخميس 1"] + [page(v) for v in H.VILLES])
assert H.lire_texte(s, 2026) == T and "2027" in refuse(H.lire_texte, s, 2027)
page27 = lambda u: (b'<a href="/f/2027-01/imsakia%20Tunis%201448.pdf"><a href="/f/2027-01/imsakia%20Medenine%201448.pdf">', u)
assert H.lien_pdf(2027, page27).endswith("Medenine%201448.pdf")
refuse(H.lien_pdf, 2027, lambda u: (b'<a href="/f/2026-02/imsakia%20Medenine%201447.pdf">', u), x=H.PasPublie)   # l'an dernier ne passe pas
refuse(H.lien_pdf, 2027, lambda u: (b"", "https://www.meteo.tn/fr/not-found"), x=H.PasPublie); refuse(H.charger, 2031, x=H.PasPublie)
H.comparer(D(2, 19), "Ajim", ("05:24", "18:07"), {"imsak": "05:24", "maghrib": "18:05"}); assert "humain" in refuse(H.comparer, D(2, 19), "Ajim", ("05:24", "18:17"), {"imsak": "05:24", "maghrib": "18:05"})
al = H.aladhan; H.aladhan = lambda d, v: {"hegire": "x", "imsak": "05:33", "fajr": "05:43", "maghrib": "17:54"}
r = H.releve(date(2031, 2, 8))["localites"]["Ajim"]; assert r["statut"].startswith("calcule") and r["fajr"] != r["imsak"]; H.aladhan = al
vrai = R.ICI
with tempfile.TemporaryDirectory() as t:
    R.ICI = Path(t); c = Path(t, "confirmation.csv"); C = lambda *l: c.write_text("evenement;jour;source\n" + "\n".join(l))
    C(); assert R.du_jour(D(2, 18)) == (None,); C("ramadan;2026-02-19;"); assert R.du_jour(D(2, 18)) == (None,)   # sans source : rien
    P = "ramadan;2026-02-19;Mufti"; C(P); assert R.du_jour(D(2, 18)) == ("annonce", D(2, 19)) and R.du_jour(D(2, 17)) == (None,) and R.du_jour(D(3, 19))[0] == "jour"
    assert "Aid" in refuse(R.du_jour, D(3, 20)); C(P, "aid;2026-03-20;Mufti"); assert R.du_jour(D(3, 19))[3] and R.du_jour(D(3, 20)) == (None,)
    C(P, "aid;2026-03-21;Mufti"); assert not R.du_jour(D(3, 19))[3] and R.du_jour(D(3, 20))[3] and R.du_jour(D(3, 21)) == (None,)
    C(P, "aid;2026-03-25;Mufti"); refuse(R.du_jour, D(3, 1)); C("ramadan;2026-02-20;Mufti"); assert "officiel" in refuse(lambda: (C("ramadan;2026-02-20;Mufti", "aid;2026-03-22;Mufti"), R.du_jour(D(3, 21))))
R.ICI = vrai; p = D(2, 19)
x = R.midi(".", T, p, p); assert "18:07" in x and "05:22" in x and "18:06" in x and "EXEMPLE" not in x and "Imsak demain" in x
assert "Imsak demain" not in R.midi(".", T, p, D(3, 19)) and "EXEMPLE" in R.midi(".", T, p, p, True)
for v in H.AFFICHEES: assert all(i in R.mois(".", T, p, v) and f in R.mois(".", T, p, v) for i, f in T[v].values())
assert R.heure_adhan(T, D(2, 21)) == "18:09" and "mascotte" not in R.maghrib(T, p, p) and "Saha ftourkom" in R.maghrib(T, p, p) and "Chahya tayba" in R.maghrib(T, p, D(2, 20))
assert F.PARTIES[0][0] == 0 and all(b - a < 60 for a, b in F.PARTIES) and all(a[1] == b[0] for a, b in zip(F.PARTIES, F.PARTIES[1:])) and all("/djerba/" in q[0] for Q in F.PLANS for q in Q)
assert F.TETE >= .5 and F.PARTIES[0][1] + F.TETE < 60   # l'adhan commence toujours par son debut
import test_publication
print("ok")
