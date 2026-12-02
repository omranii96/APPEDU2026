#!/usr/bin/env python3
"""Construit l'index de tous les skills disponibles pour skill-router.

Sources lues :
  - ~/.claude/skills            skills actifs (chargés par Claude, appelables avec l'outil Skill),
                                y compris ~/.claude/skills/synced (skills synchronisés depuis claude.ai)
  - <projet>/.claude/skills     skills actifs du projet
  - ~/.claude/skill-library     bibliothèque (non chargée automatiquement ; lire le SKILL.md à la demande)

Sortie : ~/.claude/skill-library/index.json (ou le chemin passé avec --out).
Usage : python3 build_index.py [--project DIR] [--out FICHIER]
"""
import argparse, json, os, re, sys

HOME = os.path.expanduser("~")
SKIP_PARTS = {".git", "node_modules", "evals", "__pycache__"}


def frontmatter(path):
    try:
        raw = open(path, encoding="utf-8", errors="replace").read(20000)
    except OSError:
        return {}
    if not raw.startswith("---"):
        return {"description": first_para(raw)}
    end = raw.find("\n---", 3)
    head = raw[3:end] if end != -1 else ""
    data = {}
    try:
        import yaml  # optionnel
        loaded = yaml.safe_load(head)
        if isinstance(loaded, dict):
            data = loaded
    except Exception:
        for key in ("name", "description"):
            m = re.search(rf"^{key}:\s*(.*)$", head, re.M)
            if m:
                val = m.group(1).strip()
                if val in (">", "|", ">-", "|-"):
                    block = re.search(rf"^{key}:\s*[>|]-?\s*\n((?:[ \t]+.*\n?)+)", head, re.M)
                    val = " ".join(l.strip() for l in block.group(1).splitlines()) if block else ""
                data[key] = val.strip().strip('"').strip("'")
    if not data.get("description"):
        data["description"] = first_para(raw[end + 4:] if end != -1 else raw)
    return data


def first_para(text):
    for para in re.split(r"\n\s*\n", text):
        p = para.strip()
        if p and not p.startswith(("#", "```", "|", "---")):
            return re.sub(r"\s+", " ", p)[:400]
    return ""


def repo_categories(project):
    """Associe chaque dépôt à sa catégorie, d'après install-skills.sh s'il est trouvé."""
    cats = {}
    for cand in (os.path.join(project, "install-skills.sh"), os.path.join(HOME, ".claude", "install-skills.sh")):
        if os.path.exists(cand):
            for m in re.finditer(r'"([a-z]+):([^"|]+)', open(cand, encoding="utf-8").read()):
                cats[m.group(2).strip().replace("/", "__").lower()] = m.group(1)
            break
    return cats


def walk(root, kind, cats, out, seen):
    if not os.path.isdir(root):
        return
    for dirpath, dirnames, files in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_PARTS and not d.startswith(".trash")]
        if "SKILL.md" not in files:
            continue
        path = os.path.join(dirpath, "SKILL.md")
        real = os.path.realpath(path)
        if real in seen:
            continue
        seen.add(real)
        fm = frontmatter(path)
        rel = os.path.relpath(dirpath, root)
        parts = rel.split(os.sep)
        source = parts[0] if kind == "bibliotheque" and len(parts) > 1 else ("claude.ai" if "synced" in parts else kind)
        name = str(fm.get("name") or os.path.basename(dirpath)).strip()
        if kind == "actif" and "synced" in parts and ":" not in name:
            name = f"anthropic-skills:{name}"   # nom à donner à l'outil Skill
        desc = re.sub(r"\s+", " ", str(fm.get("description") or "")).strip()
        out.append({
            "name": name,
            "description": desc[:1200],
            "path": path,
            "kind": kind,
            "source": source.replace("__", "/"),
            "category": cats.get(source.lower(), "") if kind == "bibliotheque" else "",
        })


def walk_plugins(cats, out, seen):
    """Skills des plugins installés ou synchronisés depuis claude.ai : appelables comme <plugin>:<skill>."""
    base = os.path.join(HOME, ".claude", "plugins")
    if not os.path.isdir(base):
        return
    for dirpath, dirnames, files in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in SKIP_PARTS and d != "node_modules"]
        if "plugin.json" in files and os.path.basename(dirpath) == ".claude-plugin":
            root = os.path.dirname(dirpath)
            try:
                pname = json.load(open(os.path.join(dirpath, "plugin.json"))).get("name") or os.path.basename(root)
            except Exception:
                pname = os.path.basename(root)
            before = len(out)
            walk(root, "actif-plugin", cats, out, seen)
            for s in out[before:]:
                s["source"] = pname
                if ":" not in s["name"]:
                    s["name"] = f"{pname}:{s['name']}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=os.getcwd())
    ap.add_argument("--out", default=os.path.join(HOME, ".claude", "skill-library", "index.json"))
    a = ap.parse_args()
    cats = repo_categories(a.project)
    out, seen = [], set()
    walk(os.path.join(a.project, ".claude", "skills"), "actif-projet", cats, out, seen)
    walk(os.path.join(HOME, ".claude", "skills"), "actif", cats, out, seen)
    walk_plugins(cats, out, seen)
    walk(os.path.join(HOME, ".claude", "skill-library"), "bibliotheque", cats, out, seen)
    uniq, keys = [], set()
    for s in out:   # un même skill peut exister en plusieurs copies (cache de plugins, miroirs)
        k = (s["kind"], s["name"], s["description"][:200])
        if k not in keys:
            keys.add(k); uniq.append(s)
    out = uniq
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump({"count": len(out), "skills": out}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False)
    kinds = {}
    for s in out:
        kinds[s["kind"]] = kinds.get(s["kind"], 0) + 1
    print(f"Index : {len(out)} skills -> {a.out}  " + "  ".join(f"{k}={v}" for k, v in sorted(kinds.items())))


if __name__ == "__main__":
    main()
