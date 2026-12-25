#!/usr/bin/env python3
"""Cherche les skills les plus pertinents pour une demande, dans l'index de skill-router.

Usage :
  python3 find_skills.py "mots clés de la demande, en français et en anglais" [-n 12] [--actifs]

Le classement combine : correspondance des mots (nom du skill compté 3 fois, description 1 fois),
traduction des termes métier français courants vers l'anglais, et un léger bonus pour les skills
actifs (appelables directement avec l'outil Skill) et pour ceux recommandés dans
references/choix-par-domaine.md.
"""
import argparse, json, math, os, re, sys, unicodedata

HOME = os.path.expanduser("~")
INDEX = os.path.join(HOME, ".claude", "skill-library", "index.json")
HERE = os.path.dirname(os.path.abspath(__file__))
PICKS = os.path.join(HERE, "..", "references", "choix-par-domaine.md")

SYN = {
    "presentation": "presentation slides deck pptx keynote", "diapo": "slides deck pptx", "diaporama": "slides deck pptx",
    "video": "video film reel motion render", "demo": "demo walkthrough video screencast", "film": "video film",
    "animation": "animation motion transition gsap", "animer": "animate animation motion",
    "diagramme": "diagram drawio mermaid flowchart", "schema": "diagram flowchart architecture", "processus": "process bpmn workflow",
    "cartographie": "map mapping diagram", "logigramme": "flowchart bpmn",
    "formation": "training course curriculum lesson learning", "cours": "course lesson curriculum", "pedagogique": "instructional learning curriculum",
    "atelier": "workshop facilitation", "animation-atelier": "workshop facilitation",
    "incident": "incident itil outage itsm", "changement": "change management cab itil", "probleme": "problem rca root cause itil",
    "itsm": "itsm itil servicenow service desk incident", "esm": "esm service management servicenow hrsd", "ticket": "ticket jira issue servicenow",
    "servicedesk": "service desk itsm jsm", "sla": "sla service level", "cmdb": "cmdb servicenow configuration",
    "projet": "project management plan pmo", "planning": "plan schedule roadmap gantt timeline", "feuille de route": "roadmap",
    "risque": "risk raid register", "risques": "risk raid", "partie prenante": "stakeholder", "parties prenantes": "stakeholder",
    "budget": "budget cost finance", "comite": "steering committee executive report", "copil": "steering committee status report",
    "rapport": "report status summary", "compte rendu": "meeting minutes notes summary", "reunion": "meeting minutes agenda",
    "conduite du changement": "change management adoption adkar", "adoption": "adoption change management",
    "tableau de bord": "dashboard kpi metrics", "indicateur": "kpi metric", "analyse": "analysis analyze", "donnees": "data dataset",
    "graphique": "chart graph visualization", "excel": "excel xlsx spreadsheet", "tableur": "spreadsheet xlsx",
    "maquette": "mockup wireframe prototype design", "site": "website web landing page", "site web": "website landing page frontend",
    "interface": "ui interface frontend", "ergonomie": "ux usability", "accessibilite": "accessibility a11y wcag",
    "charte": "brand guidelines design system", "marque": "brand", "couleur": "color palette", "typographie": "typography font",
    "image": "image illustration generate", "illustration": "illustration image", "logo": "logo brand identity",
    "3d": "3d blender mesh model", "modelisation": "modeling mesh blender", "rendu": "render rendering",
    "eclairage": "lighting hdri", "texture": "texture pbr material", "objet": "object asset prop",
    "voix": "voice tts speech narration", "voix off": "voiceover narration tts", "transcription": "transcription transcribe whisper speech-to-text",
    "audio": "audio sound music", "podcast": "podcast audio",
    "redaction": "writing copywriting", "rediger": "write writing draft", "courriel": "email", "mail": "email",
    "traduction": "translation translate i18n", "juridique": "legal contract", "contrat": "contract legal",
    "recrutement": "recruiting hiring hr", "rh": "hr human resources", "achat": "procurement purchasing vendor",
    "fournisseur": "vendor supplier procurement", "appel d'offres": "rfp tender", "devis": "quote proposal",
    "bourse": "stock market trading", "trading": "trading market stock", "finance": "finance financial",
    "automatiser": "automate automation workflow", "automatisation": "automation workflow integration",
    "prompt": "prompt improve", "recherche": "research search", "veille": "research monitoring news",
    "document": "document docx report", "word": "docx word document", "pdf": "pdf", "note": "notes memo document",
    "persona": "persona user research", "parcours": "journey map user journey", "entretien": "interview user research",
    "test utilisateur": "usability testing", "prd": "prd product requirements", "user story": "user story agile",
    "sprint": "sprint agile scrum", "agile": "agile scrum kanban", "retrospective": "retrospective retro",
    "code": "code programming", "bug": "bug debug fix", "securite": "security audit",
}
STOP = set("le la les un une des de du d l et ou a au aux en pour par sur avec dans ce cette ces mon ma mes ton ta tes son sa ses "
           "je tu il elle nous vous ils elles me te se moi qui que quoi dont est sont etre avoir fais faire fait veux voudrais "
           "the a an of to for and or in on with by is are be my your this that it please".split())


def fold(t):
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def tokens(t):
    return [w for w in re.findall(r"[a-z0-9][a-z0-9+#.-]*", fold(t)) if w not in STOP and len(w) > 1]


def expand(query):
    q = fold(query)
    extra = []
    for k, v in SYN.items():
        if re.search(r"(?<![a-z])" + re.escape(fold(k)) + r"s?(?![a-z])", q):
            extra.append(v)
    return tokens(q + " " + " ".join(extra))


def picked_names():
    try:
        text = open(PICKS, encoding="utf-8").read()
    except OSError:
        return set()
    return set(re.findall(r"`([a-zA-Z0-9:_.-]+)`", text))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("-n", type=int, default=12)
    ap.add_argument("--actifs", action="store_true", help="seulement les skills actifs")
    ap.add_argument("--index", default=INDEX)
    a = ap.parse_args()
    if not os.path.exists(a.index):
        sys.exit("Index absent : lancer scripts/setup.sh (ou build_index.py) d'abord.")
    skills = json.load(open(a.index, encoding="utf-8"))["skills"]
    if a.actifs:
        skills = [s for s in skills if s["kind"] != "bibliotheque"]
    q = expand(a.query)
    if not q:
        sys.exit("Requête vide.")
    docs = []
    for s in skills:
        name_t = tokens(s["name"].replace("-", " ").replace(":", " ").replace("_", " "))
        desc_t = tokens(s["description"]) + tokens(s.get("category", "")) + tokens(s.get("source", "").replace("/", " "))
        docs.append((s, name_t, desc_t))
    N = len(docs)
    df = {}
    for _, nt, dt in docs:
        for w in set(nt) | set(dt):
            df[w] = df.get(w, 0) + 1
    avg = sum(len(dt) for _, _, dt in docs) / max(N, 1)
    picks = picked_names()
    qset = list(dict.fromkeys(q))
    results = []
    for s, nt, dt in docs:
        score = 0.0
        for w in qset:
            if w not in df:
                continue
            idf = math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5))
            tf = dt.count(w) + 3 * nt.count(w)
            if tf:
                score += idf * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * len(dt) / avg))
        if score <= 0:
            continue
        if s["kind"] != "bibliotheque":
            score *= 1.25
        short = s["name"].split(":")[-1]
        if s["name"] in picks or short in picks:
            score *= 1.4
        results.append((score, s))
    results.sort(key=lambda r: -r[0])
    for score, s in results[: a.n]:
        how = "Skill tool" if s["kind"] != "bibliotheque" else "lire le SKILL.md"
        print(f"{score:6.2f}  {s['name']}  [{s['kind']} · {s['source']} · {how}]")
        print(f"        {s['path']}")
        print(f"        {s['description'][:220]}")
    if not results:
        print("Aucun skill trouvé : reformuler avec d'autres mots (anglais compris).")


if __name__ == "__main__":
    main()
