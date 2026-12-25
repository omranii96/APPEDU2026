"""Range les photos téléchargées dans fichiers/ et met à jour les registres. Relançable.
python3 ranger.py DOSSIER_DE_TELECHARGEMENT"""
import csv, hashlib, json, shutil, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent; SRC = Path(sys.argv[1]); DEST = ICI / "fichiers"; DEST.mkdir(exist_ok=True)
# Vu sur planche : quelqu'un de reconnaissable. Pas d'usage ni de copie ici sans son accord.
VISAGES = set("WM-003 WM-055 WM-076 WM-081 WM-090 WM-091 WM-110 WM-111 WM-117 WM-148 WMP-011 WMP-015".split())
VUES = set(json.loads((ICI / "vues.json").read_text("utf-8"))) if (ICI / "vues.json").exists() else set()
R = json.loads((ICI / "media_registry.json").read_text("utf-8")); L = R if isinstance(R, list) else R["medias"]
for r in L:
    f = SRC / f"{r['id']}.jpg"
    if not f.is_file() or r["statut"].startswith("rejete"): continue
    r["sha256"] = hashlib.sha256(f.read_bytes()).hexdigest()
    if r["id"] in VISAGES: r.update(statut="bloque_personne", chemin_local="", motif="personne reconnaissable : accord nécessaire"); (DEST / f.name).unlink(missing_ok=True); continue
    if r["id"] not in VUES: r.update(statut="telecharge_a_regarder", chemin_local=""); (DEST / f.name).unlink(missing_ok=True); continue
    r["chemin_local"] = f"fichiers/{f.name}"; r["statut"] = "telecharge_verifie"
    if not (DEST / f.name).exists(): shutil.copyfile(f, DEST / f.name)
(ICI / "media_registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1) + "\n", "utf-8")
with open(ICI / "media_registry.csv", "w", encoding="utf-8-sig", newline="") as h: w = csv.DictWriter(h, list(L[0]), extrasaction="ignore"); w.writeheader(); w.writerows(L)
M = ICI.parent / "donnees/medias.json"; D = json.loads(M.read_text("utf-8")); S = {r["id"]: r for r in L}
for m in D if isinstance(D, list) else D["medias"]:
    r = S.get(m["id"])
    if r and r["statut"] == "telecharge_verifie": m["fichier"] = m["fichier_local"] = "mediatheque/" + r["chemin_local"]
    elif r: m["fichier_local"] = ""; m.pop("fichier", None); m["droits_personnes"] = r["motif"] if r["statut"] == "bloque_personne" else m.get("droits_personnes")
M.write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", "utf-8")
import collections; print(collections.Counter(r["statut"] for r in L))
