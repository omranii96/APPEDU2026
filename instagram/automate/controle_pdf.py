"""Controle les PDF des guides par le web, sans jamais passer par Instagram (un controle par Meta epuise le quota des vrais envois).
  python3 automate/controle_pdf.py"""
import concurrent.futures as cf, json, re, subprocess, sys, time, urllib.request
from pathlib import Path
def pages(d):
    """Ouvert par un vrai lecteur : l'en-tete et la fin d'un fichier ne prouvent rien."""
    r = subprocess.run(["pdfinfo", "-"], input=d, capture_output=True); m = re.search(rb"(?m)^Pages:\s+(\d+)", r.stdout); return int(m[1]) if m and not r.returncode else 0
def lire(u):
    """Trois essais, espaces : le relais refuse les rafales (429), ce n'est pas un PDF en panne."""
    for i in range(3):
        if not (e := essai(u)) or "429" not in e: return e
        time.sleep(6 * (i + 1))
    return e
def essai(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r: d = r.read(); return "" if r.headers["content-type"] == "application/pdf" and d[:5] == b"%PDF-" and pages(d) else "pas un PDF complet"
    except Exception as x: return str(x)[:80]
if __name__ == "__main__":
    U = sorted({g["url"] for g in json.loads((Path(__file__).parent / "donnees.json").read_text("utf-8"))})
    with cf.ThreadPoolExecutor(4) as x: R = [(u.rsplit("/", 1)[1], e) for u, e in zip(U, x.map(lire, U)) if e]
    print(len(U) - len(R), "PDF bons sur", len(U)); [print("NON :", *r) for r in R]; sys.exit(bool(R))
