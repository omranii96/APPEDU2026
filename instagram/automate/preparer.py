"""Ecrit donnees.json (mots, textes et adresse de chaque PDF) et textes.mjs (reponses courtes ; il faut alors relancer installer.py) pour l'automate Cloudflare. A relancer apres tout changement de guide, PDF deja commite.
  python3 automate/preparer.py"""
import json, re, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parent))
import envois as E
PAS_SERVIS = {"NOCOST"}   # jsDelivr refuse ce PDF (28/12/2026 : depot de plus de 50 Mo) ; a retirer quand les PDF seront servis autrement
VERSION_SURE = {"ONEDAY": "785fba6016d9bc39cdf4c302f7e0e6d1b3eac77f"}   # 29/12/2026 : jsDelivr refuse la derniere version (429, 403) ; celle-ci, meme texte, repond. A retirer quand la derniere repond 200
def adresse(mot, url): return re.sub(r"@[0-9a-f]{40}/", f"@{VERSION_SURE[mot]}/", url) if mot in VERSION_SURE else url
def donnees():
    L = json.loads(E.GUIDES.read_text("utf-8")); R = []
    for g, m in [(g, g["mot"]) for g in L] + [(g, m) for g in L for m in g.get("aussi", [])]:   # meme ordre que envois.guides
        R.append({"cle": "".join(E.mots(m)), "mot": m, "reponse": g["reponse"], "phrase": E.TEXTES["pdf"][m], "url": E.piece(g), **({"fin": g["fin"]} if g.get("fin") else {})})
    G = E.guides()
    return R + [{"cle": g["cle"], "mot": g["mot"], "langue": "en", "fr": g["fr"], "reponse": g["reponse"], "phrase": g["phrase"], "url": adresse(g["mot"], E.piece(g)), **({"fin": g["fin"]} if g.get("fin") else {})} for g in E.guides_anglais(G) if g["mot"] not in PAS_SERVIS]   # guides/guides-en.json absent : rien
CLES = ("envoye", "ecrit", "rate", "inviter", "confirmer", "toujours_pas", "patienter", "perime", "emojis", "en")
def textes(): return "// Ecrit par preparer.py depuis fetes/guides/reponses.json, ne pas modifier ici.\nexport default " + json.dumps({k: E.TEXTES[k] for k in CLES}, ensure_ascii=False, indent=1) + ";\n"
if __name__ == "__main__":
    E.guides(); R = donnees(); assert all("cdn.jsdelivr.net" in g["url"] for g in R), "PDF pas encore commité"
    (ICI / "donnees.json").write_text(json.dumps(R, ensure_ascii=False, indent=0) + "\n", "utf-8"); (ICI / "textes.mjs").write_text(textes(), "utf-8"); print(len(R), "mots")
