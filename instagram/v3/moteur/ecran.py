"""Écran de validation, sur cet ordinateur seulement. Ne publie rien.
  python3 ecran.py [--port 8330] [--nom "Prénom"] [--dossier CHEMIN_V3]"""
import argparse, html, json, mimetypes, re, secrets, sys, threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse
import etats as E
from base import FICHIER, ICI, RACINE, V3, changer, fichiers, json_ou_vide, lire, liste, masquer, somme, tous
from doublons import VIDEO

POLICE = RACINE / "charte/fonts/fontsource-variable-archivo-6.0.0/package/files/archivo-latin-wdth-normal.woff2"
CHOIX = {"valider": "Validé", "revoir": "À revoir", "refuser": "Refusé"}
NOMS = {"reel": "Reel", "photo": "Photo", "carrousel": "Carrousel", "story": "Story"}
DROITS = {"ok": "vérifié", "accord": "accord donné", "sans objet": "sans objet"}
CSS = """@font-face{font-family:Archivo;src:url(/police);font-weight:100 900;font-stretch:62% 125%}
:root{--papier:#FBFAF6;--encre:#051F2F;--encre-2:#051F2FB8;--trait:#051F2F1F;--trait-2:#051F2F70;--mer:#1C6F91;--or:#DE9623;--creux:#F3F1EA}
*{box-sizing:border-box}body{margin:0;background:var(--papier);color:var(--encre);font:16px/1.55 Archivo,system-ui,sans-serif}
a{color:var(--mer);text-underline-offset:3px}:focus-visible{outline:3px solid var(--mer);outline-offset:2px}
h1{font-size:34px;line-height:1.12;font-weight:600;letter-spacing:-.02em;margin:0 0 8px;text-wrap:balance}h2{font-size:16px;font-weight:600;margin:0 0 8px}
.page{display:grid;grid-template-columns:264px minmax(0,1fr);min-height:100vh}
nav{border-right:1px solid var(--trait);padding:24px 0;position:sticky;top:0;height:100vh;overflow:auto}
nav p{margin:0;padding:0 24px 16px}nav b{font-size:18px;font-weight:600}nav span.c{color:var(--encre-2);font-size:14px;display:block}
nav a{display:grid;grid-template-columns:44px 1fr;gap:4px;padding:8px 24px;color:inherit;text-decoration:none;font-size:14px;line-height:1.35}
nav a:hover{background:var(--creux)}nav a[aria-current]{background:var(--creux);font-weight:600}nav small{font-size:13px;color:var(--encre-2);font-weight:400;display:block}
main{padding:32px 40px 64px;display:grid;grid-template-columns:minmax(260px,400px) minmax(320px,620px);gap:48px;align-content:start}
.vue{position:sticky;top:32px;align-self:start}.bande{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:8px;background:var(--creux)}
.bande img,.bande video{display:block;flex:0 0 100%;width:100%;max-height:78vh;object-fit:contain;scroll-snap-align:start}
.vide{aspect-ratio:4/5;display:grid;place-items:center;text-align:center;padding:32px;background:var(--creux);color:var(--encre-2)}.aide{font-size:14px;color:var(--encre-2);margin:8px 0 0}
section{border-top:1px solid var(--trait);padding:20px 0}.info{color:var(--encre-2);margin:0 0 24px}.legende{white-space:pre-line;font-size:18px;margin:0}
ul{margin:0;padding-left:20px}li{margin:4px 0}.arret{border-top:3px solid var(--or)}
form{border-top:1px solid var(--trait);padding:20px 0 28px}summary{cursor:pointer;color:var(--mer);margin-top:8px;min-height:28px}label{display:block;font-weight:600;margin-bottom:8px}textarea{width:100%;min-height:88px;padding:12px;border:1px solid var(--trait-2);border-radius:4px;background:#fff;color:inherit;font:inherit;resize:vertical}
.choix{display:flex;flex-wrap:wrap;gap:12px;margin-top:16px}button{font:600 16px Archivo,system-ui,sans-serif;min-height:46px;padding:0 22px;border-radius:4px;border:1px solid var(--trait-2);background:var(--papier);color:var(--encre);cursor:pointer}
button:hover{background:var(--creux)}button.oui{background:var(--encre);border-color:var(--encre);color:var(--papier)}button.oui:hover{background:#0d3349}button:disabled{background:var(--creux);border-color:var(--trait);color:var(--encre-2);cursor:not-allowed}
.message{background:var(--creux);padding:12px 16px;margin:0 0 24px}dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 16px}dt{color:var(--encre-2)}dd{margin:0;overflow-wrap:anywhere}.suite{margin-top:24px}
@media(max-width:1020px){main{grid-template-columns:minmax(0,1fr);padding:24px;gap:32px}.vue{position:static;max-width:420px}}
@media(max-width:700px){.page{display:block}nav{position:static;height:auto;max-height:232px;border-right:0;border-bottom:1px solid var(--trait)}main{padding:20px}h1{font-size:28px}.choix button{flex:1 1 100%}}"""
e = lambda t: html.escape(str(t if t is not None else ""))


def regrouper(L):
    """Une seule ligne par problème, avec tous les médias concernés."""
    G = {}
    for t in L:
        m = re.match(r"Média (\S+) : (.+)", t, re.S)
        G.setdefault(m[2] if m else t, []).extend([m[1]] if m else [])
    return [f"{'Médias' if len(v) > 1 else 'Média'} {', '.join(v)} : {t}" if v else t for t, v in G.items()]


class Atelier:
    """Garde la base, les blocages du moment et les décisions."""

    def __init__(self, dossier=V3, base=FICHIER, decisions=ICI / "decisions.json", nom="Propriétaire du compte"):
        self.dossier, self.base, self.decisions, self.nom = Path(dossier), base, Path(decisions), nom
        self.verrou, self.jeton, self.vu, self.db = threading.RLock(), secrets.token_urlsafe(16), None, None

    def rafraichir(self):
        F = [*(self.dossier / "donnees").glob("*.json"), *(self.dossier / "pilote").glob("*.json")]
        trace = sorted((str(f), f.stat().st_mtime_ns) for f in F)
        if trace != self.vu:
            if self.db:
                self.db.close()
            self.db, self.revues = E.preparer(self.base, self.dossier, self.decisions)
            self.vu = trace

    def constats(self, id_):
        return E.controler(self.db, id_, "APPROVED", None, self.revues)

    def decision(self, id_):
        return next((d for d in reversed(json_ou_vide(self.decisions)) if d["id"] == id_), None)

    def decider(self, id_, choix, note=""):
        """Enregistre le choix. Rend un message d'erreur, ou None si c'est fait."""
        p = lire(self.db, "post", id_)
        if not p or choix not in CHOIX:
            return "Choix inconnu."
        note = note.strip()
        if choix == "revoir" and not note:
            return "Écris en une phrase ce qu'il faut revoir."
        C = self.constats(id_)
        if choix == "valider":
            B = [x for x in C if x["bloque"]] or E.progresser(self.db, id_, revues=self.revues)
            if not B and lire(self.db, "post", id_)["etat"] == "VALIDATION_PENDING":
                try:
                    E.avancer(self.db, id_, self.nom, revues=self.revues)
                except E.Refus as x:
                    B = x.motifs
            if B:
                return "Impossible de valider. " + " ".join(x["motif"] for x in B)
        elif p["etat"] in ("APPROVED", "EXPORTED"):
            changer(self.db, "post", id_, etat="VALIDATION_PENDING", validation=None)
        H = json_ou_vide(self.decisions)
        H.append(dict(id=id_, choix=choix, note=masquer(note), par=self.nom, le=datetime.now(timezone.utc).isoformat(timespec="seconds"), checksum=somme(self.db, lire(self.db, "post", id_)), points_vus=[x["motif"] for x in C if not x["bloque"]]))
        t = self.decisions.with_suffix(".tmp")
        t.write_text(json.dumps(H, ensure_ascii=False, indent=1) + "\n", "utf-8")
        t.replace(self.decisions)

    def statut(self, p):
        d = self.decision(p["id"])
        if d and d["choix"] != "valider":
            return CHOIX[d["choix"]]
        if p["etat"] in ("APPROVED", "EXPORTED"):
            return "Validé"
        if d:
            return "Modifié, à revalider"
        return "Prêt à valider" if p["etat"] == "VALIDATION_PENDING" else "Bloqué"

    def page(self, id_=None, message="", brouillon=""):
        P = tous(self.db, "post")
        tete = f"<!doctype html><html lang=fr><meta charset=utf-8><meta name=viewport content='width=device-width'><title>Visit Djerba, à valider</title><style>{CSS}</style><body><div class=page>"
        if not P:
            return tete + "<nav></nav><main><div><h1>Rien à valider pour l'instant</h1><p>Les contenus apparaîtront ici dès que le fichier pilote/pilote.json existera. Recharge la page ensuite.</p></div></main></div>"
        ids = [p["id"] for p in P]
        p = P[ids.index(id_) if id_ in ids else 0]
        S = {x["id"]: self.statut(x) for x in P}
        n = lambda s: sum(v == s for v in S.values())
        nav = f"<nav aria-label='Contenus'><p><b>Visit Djerba</b><span class=c>{len(P)} contenus, {n('Prêt à valider')} à valider, {n('Validé')} validés</span></p>" + "".join(
            f"<a href='/?id={quote(x['id'])}'{' aria-current=page' if x is p else ''}><span>{e(x['id'])}</span><span>{e(x['titre'])}<small>{S[x['id']]}</small></span></a>" for x in P) + "</nav>"
        C = self.constats(p["id"])
        B, R = (regrouper([x["motif"] for x in C if x["bloque"] is b]) for b in (True, False))
        vue = ""
        for i, f in enumerate(fichiers(p)):
            if f.is_file():
                u = f"/media/{quote(p['id'])}/{i}"
                vue += f"<video src='{u}' controls playsinline preload=metadata></video>" if f.suffix.lower() in VIDEO else f"<img src='{u}' alt='{e(p['alt'])}'>"
        nb = vue.count("src=")
        vue = f"<div class=bande tabindex=0 role=group aria-label='Aperçu'>{vue}</div>" + (f"<p class=aide>{nb} images. Fais défiler vers la droite.</p>" if nb > 1 else "") if vue else "<div class=vide>Pas encore d'image ou de vidéo finale.</div>"
        ul = lambda L: "<ul>" + "".join(f"<li>{x}</li>" for x in L) + "</ul>" if L else ""
        bloc = lambda t, c, k="": f"<section class='{k}'><h2>{t}</h2>{c}</section>" if c else ""
        lien = lambda t, u: f"<a href='{e(u)}' target=_blank rel='noopener noreferrer'>{e(t)}</a>" if re.match(r"https?://", str(u or "")) else e(t)
        droits = ""
        for a in filter(None, (lire(self.db, "asset", i) for i in liste(p["assets"]))):
            etat = lambda k: e(DROITS.get(str(a[k]).lower(), a[k]) if a[k] else "à vérifier")
            droits += f"<dl><dt>Média</dt><dd>{lien(a['id'], a['source_page'])}</dd><dt>Auteur</dt><dd>{e(a['auteur'] or 'inconnu')}</dd><dt>Licence</dt><dd>{lien(a['licence'] or 'inconnue', a['licence_url'])}</dd><dt>Lieu</dt><dd>{e(a['lieu'] or 'inconnu')}</dd><dt>Personnes</dt><dd>{etat('droits_personnes')}</dd><dt>Œuvres</dt><dd>{etat('droits_oeuvres')}</dd></dl><br>"
        sources = [lien(s.get("titre") or s.get("url"), s.get("url")) + (f", {e(s['date'])}" if s.get("date") else "") for s in liste(p["sources"]) if isinstance(s, dict)]
        sources += [f"{e(c['valeur'])}<br>{lien(c['source'] or 'source inconnue', c['url'])}, vérifié le {e(c['verifie_le'] or '?')}" for c in filter(None, (lire(self.db, "claim", i) for i in liste(p["claims"])))]
        plus, idee = p["autres"] or {}, lire(self.db, "concept", str(p["concept"]))
        d, i = self.decision(p["id"]), ids.index(p["id"])
        dit = f"<p class=message>{CHOIX[d['choix']]} par {e(d['par'])} le {e(d['le'][8:10] + '/' + d['le'][5:7] + '/' + d['le'][:4])}.{' ' + e(d['note']) if d['note'] else ''}</p>" if d and not message else ""
        return (tete + nav + f"<main><div class=vue>{vue}</div><div>" + (f"<p class=message role=status>{e(message)}</p>" if message else "") + dit
                + f"<h1>{e(p['titre'])}</h1><p class=info>{e(NOMS.get(p['format'], p['format']))}, pour {e(p['public'] or 'un public à préciser')}</p>"
                + bloc("Légende", f"<p class=legende>{e(p['legende'])}</p>" if p["legende"] else "<p style='margin:0'>Pas de légende.</p>")
                + bloc("Ce qui empêche de valider", ul([e(x) for x in B]), "arret") + bloc("À regarder avant de décider", ul([e(x) for x in R[:5]]) + (f"<details><summary>Voir les {len(R) - 5} autres points</summary>{ul([e(x) for x in R[5:]])}</details>" if len(R) > 5 else ""))
                + bloc("À savoir", f"<p style='margin:0'>{e(plus.get('a_savoir'))}</p>" if plus.get("a_savoir") else "")
                + f"<form method=post action='/decider'><input type=hidden name=jeton value='{self.jeton}'><input type=hidden name=id value='{e(p['id'])}'><label for=note>Ta remarque</label><textarea id=note name=note aria-describedby=aide>{e(brouillon)}</textarea><p class=aide id=aide>Obligatoire seulement pour « À revoir ».</p>"
                + f"<div class=choix><button class=oui name=choix value=valider{' disabled' if B else ''}>Valider</button><button name=choix value=revoir>À revoir</button><button name=choix value=refuser>Refuser</button></div>"
                + ("<p class=aide>« Valider » s'ouvrira quand ce qui bloque sera réglé.</p>" if B else "<p class=aide>Valider ne publie rien.</p>") + "</form>"
                + bloc("L'idée", f"<p style='margin:0'>{e(idee['angle'] if idee else p['concept'])}{'<br>' + e(p['promesse']) if p['promesse'] else ''}</p>" if p["concept"] else "")
                + bloc("Déroulé", f"<p class=legende style='font-size:16px'>{e(p['script'] if isinstance(p['script'], str) else json.dumps(p['script'], ensure_ascii=False))}</p>" if p["script"] else "")
                + bloc("Description pour les personnes malvoyantes", f"<p style='margin:0'>{e(p['alt'])}</p>" if p["alt"] else "") + bloc("Sources", ul(sources) if sources else "<p style='margin:0'>Aucune source indiquée.</p>") + bloc("Droits des images", droits or "<p style='margin:0'>Aucun média dans le registre.</p>")
                + (f"<p class=suite><a href='/?id={quote(ids[i + 1])}'>Contenu suivant</a></p>" if i + 1 < len(ids) else "") + "</div></main></div>")


def serveur(atelier, port=8330):
    class Page(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def rendre(self, code, corps, genre="text/html; charset=utf-8", **plus):
            corps = corps.encode() if isinstance(corps, str) else corps
            self.send_response(code)
            for k, v in {"Content-Type": genre, "Content-Length": len(corps), "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff", "Referrer-Policy": "no-referrer",
                         "Content-Security-Policy": "default-src 'none'; img-src 'self'; media-src 'self'; font-src 'self'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'", **{k.replace("_", "-"): v for k, v in plus.items()}}.items():
                self.send_header(k, str(v))
            self.end_headers()
            self.wfile.write(corps)

        def local(self):
            """Refuse une page web extérieure qui viserait ce serveur."""
            bon = self.headers.get("Host") in (f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}")
            if not bon:
                self.rendre(403, "Accès refusé.")
            return bon

        def do_GET(self):
            if not self.local():
                return
            u, q = urlparse(self.path), {}
            q = parse_qs(u.query)
            if u.path == "/police" and POLICE.is_file():
                return self.rendre(200, POLICE.read_bytes(), "font/woff2")
            with atelier.verrou:
                atelier.rafraichir()
                if u.path == "/":
                    return self.rendre(200, atelier.page(q.get("id", [None])[0], CHOIX[q["fait"][0]] + ", c'est enregistré." if q.get("fait", [""])[0] in CHOIX else ""))
                m = re.fullmatch(r"/media/([^/]+)/(\d+)", u.path)
                p = lire(atelier.db, "post", __import__("urllib.parse").parse.unquote(m[1])) if m else None
                F = fichiers(p) if p else []
            if not m or int(m[2]) >= len(F) or not F[int(m[2])].is_file():
                return self.rendre(404, "Introuvable.")
            f = F[int(m[2])]
            genre = mimetypes.guess_type(f.name)[0] or ""
            if not genre.startswith(("image/", "video/")) or genre == "image/svg+xml":
                return self.rendre(404, "Introuvable.")
            donnees, plage = f.read_bytes(), re.fullmatch(r"bytes=(\d+)-(\d*)", self.headers.get("Range") or "")
            if plage and int(plage[1]) < len(donnees):
                a, b = int(plage[1]), min(int(plage[2] or len(donnees) - 1), len(donnees) - 1)
                return self.rendre(206, donnees[a:b + 1], genre, Content_Range=f"bytes {a}-{b}/{len(donnees)}", Accept_Ranges="bytes")
            self.rendre(200, donnees, genre, Accept_Ranges="bytes")

        def do_POST(self):
            if not self.local():
                return
            n = int(self.headers.get("Content-Length") or 0)
            q = {k: v[0] for k, v in parse_qs(self.rfile.read(min(n, 100_000)).decode("utf-8", "replace")).items()}
            if self.path != "/decider" or not secrets.compare_digest(q.get("jeton", "").encode(), atelier.jeton.encode()):
                return self.rendre(403, "Page expirée. Recharge-la, puis recommence.")
            with atelier.verrou:
                atelier.rafraichir()
                erreur = atelier.decider(q.get("id"), q.get("choix"), q.get("note", ""))
                if erreur:
                    return self.rendre(409, atelier.page(q.get("id"), erreur, q.get("note", "")))
            self.rendre(303, "", Location=f"/?id={quote(q['id'])}&fait={q['choix']}")

    return ThreadingHTTPServer(("127.0.0.1", port), Page)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--port", type=int, default=8330)
    a.add_argument("--nom", default="Propriétaire du compte")
    a.add_argument("--dossier", default=V3)
    a = a.parse_args()
    propre = Path(a.dossier).resolve() == V3
    at = Atelier(a.dossier, FICHIER if propre else ":memory:", (ICI if propre else Path(a.dossier)) / "decisions.json", a.nom)
    print("Contrôle des contenus en cours, cela peut prendre une minute.", flush=True)
    at.rafraichir()
    for x in tous(at.db, "post"):
        at.constats(x["id"])  # garde en mémoire les comparaisons longues
    s = serveur(at, a.port)
    print(f"Ouvre http://127.0.0.1:{a.port} (Ctrl+C pour arrêter)", flush=True)
    try:
        s.serve_forever()
    except KeyboardInterrupt:
        sys.exit()
