"""Controle redactionnel : une publication qui echoue n'est pas rendue. Ce sont des garde-fous, pas un juge du bon gout."""
import json, re, sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from PIL import Image
ICI = Path(__file__).resolve().parent
OBJECTIFS = "découvrir informer sourire rêver apprendre souvenir bon-plan séjour participer converser partager enregistrer artisan fierté revenir".split()
CRITERES = "naturel chaleur originalite utilite pertinence engagement authenticite".split()
# Phrases refusees par le proprietaire du compte, et leurs proches cousines.
REFUSEES = """Une barque, et toute la mer pour elle|Les jarres attendent dehors, comme des voisines|Une lettre qui pousse comme une plante|Bois, pierre, chaux. C’est tout|Le bleu qui reçoit le courrier|Un palmier, des nuages, personne|Le soleil s’en va|Deux mains, et la forme arrive|Le bleu, d’un coup|Une cour à l’ombre|Et les jarres, restées là|Deux couleurs, et tout est dit|Une jarre percée, une bougie, et le mur devient un ciel""".split("|")
MOTIFS = [(r"\bcomme (des|une?|la|le) (voisine|plante|ciel|poème|promesse|caresse|rêve|secret|souffle)", "métaphore forcée"),
    (r"^(Une?|Le|La|Les|Deux|Trois|Des) [^.!?…]{2,40}, et [^.!?]{2,40}\.$", "légende contemplative « X, et Y. »"),
    (r"(C’est tout|tout est dit|rien d’autre|, personne)\.", "chute minimaliste"),
    (r"\b(écrin|joyau|havre de paix|carte postale|paradisiaque|incontournable|authentique|dépaysement|perle de|hors du temps|magie|enchant|sublime|niché)", "cliché touristique"),
    (r"\b(murmure|danse avec|caresse|silence|éternel|s’endort|respire)", "poésie de brochure"),
    (r"\b(vous (pouvez|allez|serez|trouverez)|nous vous|venez découvrir|n’hésitez pas|votre séjour)", "ton institutionnel")]
VERBE = re.compile(r"\b(c’est|t’|j’|on|tu|il|elle|ils|elles|ça|qui|viens|garde|demande|montre|regarde|dis|raconte|envoie|avoue|attends|prends|bienvenue|bonne chance|besoin|direction|poste|défi|chez nous)\b|\?|…$", re.I)
def norme(s): return re.sub(r"[^\wàâçéèêëîïôûùüœ ]", "", s.lower()).strip()
def textes(p): return [x for s in p["slides"] for x in [s.get("t"), s.get("s"), *s.get("lignes", []), *[b[1] for b in s.get("bulles", [])]] if x]
def photos(p): return [f for s in p["slides"] for f in (s["p"] if isinstance(s["p"], list) else [s["p"]])]
def empreinte(f):
    a = list(Image.open(f).convert("L").resize((17, 16), Image.LANCZOS).tobytes()); return sum((a[r * 17 + c] > a[r * 17 + c + 1]) << (r * 16 + c) for r in range(16) for c in range(16))
def controler(P, dossier, credits):
    """Rend {id: [problemes]} pour tout le lot."""
    R = {p["id"]: [] for p in P}; vues, accroches, H = {}, [], {}
    for p in P:
        E = R[p["id"]].append; T = textes(p)
        if p.get("objectif") not in OBJECTIFS: E("aucun objectif clair")
        for c in CRITERES:
            n = p.get("notes", {}).get(c)
            if n is None: E(f"note absente : {c}")
            elif n < 8 and c in ("naturel", "chaleur"): E(f"{c} à {n}/10 : à retravailler")
        for t in T + [p["legende"]]:
            for r in REFUSEES:
                if SequenceMatcher(None, norme(t), norme(r)).ratio() > .72: E(f"trop proche d’une phrase refusée : « {t} »")
            if p["langue"] == "fr":
                for m, nom in MOTIFS:
                    if re.search(m, t, re.I): E(f"{nom} : « {t} »")
        if p["langue"] == "fr":
            for s in p["slides"]:
                if s.get("t") and s["m"] not in ("mot", "vraifaux", "quiz") and not VERBE.search((s["t"] + " " + (s.get("s") or "")).strip()): E(f"décrit au lieu de parler : « {s['t']} »")
            if not re.search(r"\b(tu|toi|ton|ta|tes|t’|viens|on)\b", " ".join(T + [p["legende"]]), re.I): E("ne s’adresse à personne")
        q = sum("?" in (s.get("t") or "") + (s.get("s") or "") for s in p["slides"] if s["m"] != "quiz")
        if len(p["slides"]) > 3 and q > len(p["slides"]) / 2: E(f"trop de questions ({q} images sur {len(p['slides'])})")
        if len(p["legende"]) > 2000: E("légende trop longue")
        if re.search(r"\b\d{2,}\b", " ".join(T)) and not p.get("faits"): E("un chiffre sans source")
        for f in photos(p):
            if f not in credits: E(f"photo sans crédit : {f}"); continue
            if not (dossier / f).exists(): E(f"photo absente : {f}"); continue
            if f in vues: E(f"photo déjà utilisée par « {vues[f]} » : {f}")
            vues[f] = p["id"]; h = H.setdefault(f, empreinte(dossier / f))
            for g, k in H.items():
                if g != f and bin(h ^ k).count("1") < 40: E(f"photo presque identique à {g} : {f}")
        a = norme(p["slides"][0].get("t") or p["legende"].split("\n")[0])
        for i, b in accroches:
            if SequenceMatcher(None, a, b).ratio() > .75: E(f"accroche trop proche de « {i} »")
        accroches.append((p["id"], a))
    for i, a in enumerate(P[1:], 1):
        if a["format"] == P[i - 1]["format"]: R[a["id"]].append(f"même format que la précédente ({a['format']})")
    for f, n in Counter(p["format"] for p in P).items():
        if n > max(2, len(P) // 5): R[[p for p in P if p["format"] == f][-1]["id"]].append(f"format « {f} » utilisé {n} fois")
    return R
def main():
    import publications as B
    P = B.lire(); R = controler(P, B.PH, B.credits()); n = 0
    for i, x in R.items():
        for e in dict.fromkeys(x): n += 1; print(f"{i} : {e}")
    print(f"{len(P)} publications, {len({f for p in P for f in photos(p)})} photos, {n} problème(s)"); return 1 if n else 0
if __name__ == "__main__": sys.exit(main())
