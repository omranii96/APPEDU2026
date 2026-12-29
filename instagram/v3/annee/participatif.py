"""« Ta photo de Djerba en commentaire » : une publication de 13 h sur cinq (proprietaire, 29/12/2026). Aucun guide n'est promis, donc jamais « Commente MOT » dans la legende.
python3 participatif.py PHOTOS DEST     Ecrit DEST/ID-1.jpg et participatif.csv, lu par publier.py. PHOTOS : packs/photos du depot prive."""
import csv, re, subprocess, sys, tempfile
from html import escape as e
from pathlib import Path
from PIL import Image
ICI = Path(__file__).resolve().parent; RAC = ICI.parents[1]; sys.path.insert(0, str(RAC / "quotidien"))
import style as Y
from style import N, I, J, R
H, T = 1350, "\n\n"; AIDE = "Pas de bouton photo dans tes commentaires ? Envoie-la en message."; ACCORD = "On demande toujours ton accord avant de repartager une photo, et on écrit ton nom."
# id, date, photo, cadrage, mascotte, petit titre, grand titre, anglais, accroche, texte, mots cles, hashtags, texte alternatif
P = [("0106Q", "2027-01-06", "djerba/barques-et-peche/barques-et-peche-01", "30% 60%", "montre", "Ta plus belle photo,", "de Djerba", "Your best photo of Djerba, in the comments", "La nôtre, c’est celle-là. À toi.",
      "Mets ta plus belle photo de Djerba en commentaire : la plage, ta rue, ton village, le port au petit matin. Même un peu floue, même un peu de travers.", "photo de Djerba, plus belle photo de Djerba, souvenirs de vacances, barques de pêche, port de Djerba", "#djerba #tunisie #tunisia #djerbatunisie #photodevoyage", "Barques de pêche à Djerba. Mets ta plus belle photo de Djerba en commentaire."),
     ("0116Q", "2027-01-16", "djerba/barques-et-peche/barques-et-peche-07", "76% 60%", "froid", "Montre-nous Djerba,", "en hiver", "Djerba in winter: your photo in the comments", "Janvier, et la mer est toujours là. Elle a juste gardé son pull.",
      "Mets ta photo de Djerba en hiver en commentaire : une plage vide, un thé au soleil, un ciel de pluie. C’est l’île que peu de gens connaissent.", "Djerba en hiver, photo de Djerba, plage en hiver, vacances d’hiver au soleil, météo à Djerba", "#djerba #tunisie #tunisia #djerbaenhiver #hiverausoleil", "Barque sur la mer à Djerba. Mets ta photo de Djerba en hiver en commentaire."),
     ("0126Q", "2027-01-26", "djerba/archives/archives-03", "50% 40%", "surprise", "Ta photo de Djerba,", "d’avant", "An old photo of Djerba? In the comments", "Il y a forcément un album chez tes parents.",
      "Mets une ancienne photo de Djerba en commentaire : celle des vacances d’enfance, de la maison, du mariage du cousin. Dis-nous l’année et l’endroit, si tu t’en souviens.", "Djerba autrefois, ancienne photo de Djerba, souvenirs d’enfance, Djerbiens à l’étranger, histoire de Djerba", "#djerba #tunisie #tunisia #djerbaautrefois #souvenirs", "Photo ancienne de Djerba : un palmier et une palmeraie. Mets une ancienne photo de Djerba en commentaire."),
     ("0206Q", "2027-02-06", "djerba/couchers-de-soleil/couchers-de-soleil-10", "92% 50%", "coeur", "Ton plus beau coucher,", "de soleil", "Your best Djerba sunset, in the comments", "Le soleil se couche tous les soirs. Et tous les soirs, on sort le téléphone.",
      "Mets ton plus beau coucher de soleil à Djerba en commentaire, et dis-nous où tu étais. Sidi Jmour, le port, la terrasse de ta tante : tout compte.", "coucher de soleil à Djerba, Sidi Jmour, photo de Djerba, plus beaux couchers de soleil, plage de Djerba", "#djerba #tunisie #tunisia #sunset #coucherdesoleil", "Coucher de soleil orange sur la mer à Djerba. Mets ton plus beau coucher de soleil en commentaire.")]
MOIS = {"01": "janvier", "02": "février"}; fr = lambda t: re.sub(r" (?=[?!:;])", "\u00a0", t)
def image(ph, pos, pose, a, b, en):
    p = ICI.parents[1] / "charte-v2/mascotte" / f"{pose}.png"; assert ph.exists() and p.exists(), (ph, p)
    voile = f'<div class=a style="left:0;right:0;top:0;height:860px;background:linear-gradient(#0008,#0009 520px,#0000)"></div><style>.g,.k,div{{text-shadow:0 1px 10px #0009}}</style><div class=a style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(#0000,#0009)"></div>'
    pilule = f'<div class=a style="left:64px;top:372px;background:{J};color:{N};border-radius:60px;text-shadow:none;padding:20px 40px 22px;font-size:58px;font-weight:800;line-height:1;white-space:nowrap;display:flex;align-items:center;gap:22px">en commentaire<svg viewBox="0 0 24 24" style="height:.84em;width:.84em" fill=none stroke="{N}" stroke-width=3.4 stroke-linecap=round stroke-linejoin=round><path d="M12 3v17M5 13l7 7 7-7"/></svg></div>'
    im = Image.open(p); w, h = im.size; larg = min(500, 620 * w / h)
    return Y.page(Y.photo(ph, pos) + voile + Y.bloc(Y.virgule(e(a), R, 78), f"left:64px;top:72px;color:{I};font-size:78px;white-space:nowrap", "g") + Y.bloc(e(b), f"left:62px;top:184px;color:{J};font-size:150px;line-height:1;white-space:nowrap", "k")
        + pilule + Y.bloc(e(en), f"left:68px;top:500px;color:{I};font-size:40px;font-weight:600;text-shadow:0 0 14px {N}") + f'<img class=a src="file://{p}" style="right:36px;bottom:0;width:{larg:.0f}px;filter:drop-shadow(0 6px 22px {N}88)">' + Y.logo("left:64px;bottom:56px;filter:drop-shadow(0 0 14px #051F2F)", 130), N, H)
def main(photos, dest):
    D = Path(dest).resolve(); L = []
    with tempfile.TemporaryDirectory() as t:
        for i, d, ph, pos, pose, a, b, en, acc, txt, cles, tags, alt in P:
            Path(t, f"{i}-1.html").write_text(image(Path(photos).resolve() / f"{ph}.jpg", pos, pose, a, b, en), "utf-8")
            leg = fr(T.join([acc, txt, f"🇬🇧 {en}.", AIDE, ACCORD, f"Djerba en {MOIS[d[5:7]]}, {cles}, visiter Djerba, île de Djerba. Djerba island, Tunisia, travel guide. جربة تونس", tags]))
            assert not re.search(r"(?i)\bcommentez?\b|[—–]", leg) and len(set(tags.split())) == 5 and "en commentaire" in leg, i
            L.append([d, "15:00", i, "Photo", f"{a} {b}, en commentaire", leg, "", 1, "produit", alt, ""])
        subprocess.run(["node", str(RAC / "quotidien/rendu.js"), t, str(D), "1350"], check=True)
    with (ICI / "participatif.csv").open("w", encoding="utf-8", newline="") as h: w = csv.writer(h, delimiter=";"); w.writerow("date heure id format mots_a_l_image legende cadre images statut texte_alternatif remplace".split()); w.writerows(L)
    print(len(L), "publications")
if __name__ == "__main__": main(*sys.argv[1:]) if len(sys.argv) == 3 else sys.exit(__doc__)
