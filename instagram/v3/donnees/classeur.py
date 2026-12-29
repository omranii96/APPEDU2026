"""Assemble le classeur de contenu pour le propriétaire : python3 classeur.py SORTIE.xlsx"""
import re, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
ICI = Path(__file__).parent; lire = lambda f: [l.split("|") for l in (ICI / f).read_text("utf-8").splitlines() if l and l[0] != "#"]
P, L, H = lire("publications-101.txt"), lire("lieux-textes.txt"), lire("accroches-fr-en.txt")
def court(slides, legende):
    """Première image, puis la question de fin."""
    q = re.split(r"(?<=[.!?])\s+", legende.strip())[-1]; return slides.split(" / ")[0] + ("\n" + q if q.endswith("?") and q != slides.split(" / ")[0] else "")
pub = [[int(n), r, f, t, "\n".join(f"{i}. {x}" for i, x in enumerate(s.split(" / "), 1)), l, court(s, l), e] for n, r, f, t, s, l, e in P]
def fiche(c): ty, nom, sec, acc, a, b, d, q, rep, quand, etat = c[:-1] + [""] * (11 - len(c)) + c[-1:]; return [ty, nom, sec, acc, "\n".join(x for x in (a, b, d) if x), q, rep, quand, etat]
T = ["Type", "Nom", "Secteur", "Accroche (version courte)", "Texte des images", "Question posée", "Réponse", "Quand", "État"]; LT = (14, 26, 22, 38, 62, 34, 48, 20, 26)
sel = lambda *t: [fiche(c) for c in L if c[0] in t]
W = Workbook(); W.remove(W.active)
F = [("101 publications", ["N°", "Rubrique", "Format", "Titre", "Texte de chaque image", "Légende", "Version courte", "État"], pub, (6, 13, 18, 28, 70, 60, 42, 22)),
     ("Hôtels", T, sel("Hôtel"), LT), ("Plages", T, sel("Plage"), LT), ("Bars et beach bars", T, sel("Bar de plage", "Bar", "Club"), LT), ("Lieux, sorties, plats", T, sel("Lieu", "Excursion", "Table"), LT),
     ("200 accroches FR-EN", ["N°", "Famille", "Accroche", "Hook", "À respecter"], [[int(h[0]), *h[1:]] for h in H], (6, 26, 62, 62, 56))]
for nom, tete, rows, larg in F:
    s = W.create_sheet(nom); s.append(tete); [s.append(r) for r in rows]; s.freeze_panes = "E2" if nom[0] == "1" else "C2"; s.auto_filter.ref = s.dimensions; s.sheet_view.showGridLines = False
    for i, x in enumerate(larg): s.column_dimensions["ABCDEFGHI"[i]].width = x
    for row in s.iter_rows():
        un = row[0].row == 1
        for c in row:
            c.font = Font(name="Arial", size=10, bold=un, color="F7F7F2" if un else "051F2F"); c.alignment = Alignment(wrap_text=True, vertical="center" if un else "top")
            c.border = Border(bottom=Side(style="thin", color="D9DEE1"))
            if un: c.fill = PatternFill("solid", fgColor="051F2F")
            elif c.column_letter == ("D" if nom != "200 accroches FR-EN" else "C"): c.font = Font(name="Arial", size=10, bold=True, color="051F2F")
        if not un:   # hauteur calculée : sans elle, certains tableurs coupent le texte
            s.row_dimensions[row[0].row].height = min(409, 8 + 13.5 * max(sum(max(1, -(-len(z) // max(1, int(w * 1.02)))) for z in str(c.value or "").split("\n")) for c, w in zip(row, larg)))
            e = row[-1]
            if nom != "200 accroches FR-EN" and e.value != "prêt": e.fill = PatternFill("solid", fgColor="FBE6BE")
    s.row_dimensions[1].height = 24; s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0; s.sheet_properties.pageSetUpPr.fitToPage = True; s.print_title_rows = "1:1"
W.save(sys.argv[1]); print({s.title: s.max_row - 1 for s in W})
