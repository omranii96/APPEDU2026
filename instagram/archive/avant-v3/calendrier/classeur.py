"""Met calendrier.json dans un classeur Excel a filtrer et a valider."""
import json
from datetime import date, timedelta
from pathlib import Path
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
ICI = Path(__file__).parent; C = json.loads((ICI / "calendrier.json").read_text("utf-8")); n = len(C) + 1
F = lambda c: PatternFill("solid", start_color=c, end_color=c); POL = "Arial"; TETE = Font(name=POL, bold=True, color="FFFFFF", size=11)
def feuille(w, titres, larg):
    w.append(titres); w.freeze_panes = "A2"; w.sheet_view.showGridLines = False; w.row_dimensions[1].height = 26
    for c, l in zip(w[1], larg): c.font, c.fill, c.alignment = TETE, F("051F2F"), Alignment(vertical="center"); w.column_dimensions[c.column_letter].width = l
def corps(w, dates, gras=()):
    for r in w.iter_rows(min_row=2):
        for c in r: c.font = Font(name=POL, size=10, bold=c.column in gras); c.alignment = Alignment(vertical="top", wrap_text=True); c.number_format = "ddd dd/mm/yyyy" if c.column in dates else c.number_format
    w.auto_filter.ref = w.dimensions; w.page_setup.orientation = "landscape"; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.sheet_properties.pageSetUpPr.fitToPage = True; w.print_title_rows = "1:1"
wb = Workbook(); m = wb.active; m.title = "Mode d’emploi"; k = wb.create_sheet("Calendrier"); t = wb.create_sheet("À filmer")
feuille(k, ["Date", "Format", "Titre", "Ce qu’on y met", "Ce qu’il faut", "État", "Votre avis", "À vérifier"], [17, 12, 48, 46, 40, 17, 13, 32])
for x in C: k.append([date.fromisoformat(x["date"]), x["format"], x["titre"], x["contenu"], x["besoin"], x["etat"], None, x["note"]])
corps(k, (1,), (3,)); dv = DataValidation(type="list", formula1='"Oui,À changer,Non"', allow_blank=True); k.add_data_validation(dv); dv.add(f"G2:G{n}")
for v, c in (("Carrousel", "FBE9CC"), ("Reel", "D3E8F0"), ("Post", "FCDDD7")): k.conditional_formatting.add(f"B2:B{n}", FormulaRule(formula=[f'$B2="{v}"'], fill=F(c)))
k.conditional_formatting.add(f"F2:F{n}", FormulaRule(formula=['LEFT($F2,4)="Prêt"'], fill=F("D8EFD3")))
feuille(t, ["À envoyer avant le", "Publié le", "Format", "Ce qu’il faut", "Pour", "Reçu ?"], [19, 17, 12, 56, 56, 10])
for x in C:
    if x["etat"] == "À tourner":
        d = date.fromisoformat(x["date"]); av = d if "jour même" in x["contenu"] else d - timedelta(14); t.append([av, d, x["format"], x["besoin"], x["titre"], None])
corps(t, (1, 2), (4,)); dv2 = DataValidation(type="list", formula1='"Oui"', allow_blank=True); t.add_data_validation(dv2); dv2.add(f"F2:F{t.max_row}")
m.sheet_view.showGridLines = False; m.column_dimensions["A"].width = 34; m.column_dimensions["B"].width = 78
L = [("Visit Djerba, 27 décembre 2026 au 31 décembre 2028", None), (None, None),
 ("Rythme", "Mardi : carrousel. Jeudi : Reel. Dimanche : post. Les fêtes et l’éclipse prennent la place la plus proche."), ("En plus, chaque jour", "Le carrousel de midi (météo, vols, pharmacies), préparé automatiquement."), (None, None),
 ("Publications", f"=COUNTA(Calendrier!A2:A{n})"), ("dont carrousels", f'=COUNTIF(Calendrier!B2:B{n},"Carrousel")'), ("dont Reels", f'=COUNTIF(Calendrier!B2:B{n},"Reel")'), ("dont posts", f'=COUNTIF(Calendrier!B2:B{n},"Post")'),
 ("Images ou vidéos déjà faites", f'=COUNTIF(Calendrier!F2:F{n},"Prêt*")'), ("À tourner", f'=COUNTIF(Calendrier!F2:F{n},"À tourner")'), ("Validées par vous", f'=COUNTIF(Calendrier!G2:G{n},"Oui")'), (None, None),
 ("Comment faire", "1. Feuille Calendrier : mettez Oui, À changer ou Non dans « Votre avis »."), (None, "2. Feuille À filmer : la liste des photos et vidéos à m’envoyer, par date limite."), (None, "3. Quand la photo ou la vidéo arrive, le texte définitif et le visuel sont faits, puis relus."), (None, None),
 ("« À tourner »", "L’idée et le titre sont écrits. Il manque la photo ou la vidéo, et donc le texte définitif."), ("Personnes filmées", "Toujours leur accord avant de publier. Pas d’enfant reconnaissable sans l’accord écrit des parents."), ("Fêtes religieuses", "Dates calculées, à confirmer quelques jours avant."), ("Prix, horaires", "À relever sur place juste avant de publier, jamais de mémoire.")]
for r in L: m.append(r)
for r in m.iter_rows():
    r[0].font = Font(name=POL, bold=True, size=11, color="051F2F"); r[1].font = Font(name=POL, size=11)
    for c in r: c.alignment = Alignment(vertical="top", wrap_text=c.column == 2, horizontal="left")
m["A1"].font = Font(name=POL, bold=True, size=18, color="1C6F91")
wb.save(ICI / "calendrier-2026-2028.xlsx")
