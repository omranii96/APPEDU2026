"""python3 guides/pdf_seuls.py SORTIE MOT ...   remplace seulement la derniere page (« À savoir, avant de partir », sans photo) des PDF francais dont les photos d'origine ne sont plus sur la machine. Les autres pages restent identiques. Ne publie rien."""
import re, sys, tempfile
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
import fabrique as B
def main(out, mots):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); L = {g["mot"]: g for g in B.L}; plat = lambda p: re.sub(r"\s+", "", p.extract_text())
    for m in mots:
        g = L[m]; f = B.ICI / "pdf" / f"Visit-Djerba-{m}.pdf"; W = PdfWriter(clone_from=str(f)); n = len(W.pages); vide = []
        with tempfile.TemporaryDirectory() as t:
            # meme fabrication que pdf(), limitee a la derniere page
            garde = B.couverture, B.apercu, B.etape; B.couverture = B.apercu = B.etape = lambda *a, **k: B.page("", B.N)
            try: assert B.pdf(None, g, Path(t, "x.pdf"), t) == n, (m, n)
            finally: B.couverture, B.apercu, B.etape = garde
            R = PdfReader(str(Path(t, "x.pdf"))); neuf = R.pages[-1]; vieux = W.pages[-1]; a, b = plat(vieux), plat(neuf); assert "Contacte-nouspourréserver" in a and "Uneinfoachangé" in b, m
            corps = lambda x: re.split("Activité,tableoudésert|Uneinfoachangé", x)[0]; corps(a) == corps(b) or print(m, "corps different\n ", corps(a), "\n ", corps(b))
            for k in ("/Contents", "/Resources", "/Annots"):
                if k in vieux: del vieux[k]
                if k in neuf: vieux[NameObject(k)] = neuf.raw_get(k).clone(W)
            vieux.pop("/StructParents", None); W.write(str(out / f.name))
        print(m, n)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2:])
