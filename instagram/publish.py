"""Publie sur Instagram les entrées de calendar.json arrivées à l'heure.

  python3 publish.py            simulation, ne publie rien
  python3 publish.py --apply    publie

Aucun jeton ici : le proxy de l'environnement l'ajoute aux appels vers graph.facebook.com.
Anti-doublon : une légende déjà présente sur le compte n'est jamais republiée.
Codes de sortie : 0 rien à signaler, 1 au moins un échec ou un média manquant.
"""
import argparse, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
API = "https://graph.facebook.com/v26.0"
ACCOUNT = "17841425193223119"
MEDIA_URL = "https://raw.githubusercontent.com/omranii96/APPEDU2026/{branch}/instagram/media/"
PARIS = ZoneInfo("Europe/Paris")
LATE = timedelta(hours=6)  # au-delà, la publication est abandonnée plutôt que publiée en retard


def call(path, **params):
    """GET sans paramètre `post`, POST avec."""
    post = params.pop("post", False)
    data = urllib.parse.urlencode(params)
    url = f"{API}/{path}" + ("" if post else f"?{data}")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data.encode() if post else None), timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Meta {e.code} : {e.read().decode(errors='replace')[:400]}") from e


def url_exists(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as r:
            return r.status == 200
    except urllib.error.HTTPError:
        return False


def due(posts, now):
    for p in posts:
        at = datetime.fromisoformat(f"{p['date']}T{p['time']}").replace(tzinfo=PARIS)
        if at <= now < at + LATE:
            yield p


def files_for(post, folder):
    if post["format"] == "REELS":
        return [f.name for f in [folder / f"{post['id']}.mp4"] if f.exists()]
    found = [f for f in folder.glob(f"{post['id']}-*.jpg") if re.fullmatch(r"\d+-\d+\.jpg", f.name)]
    return [f.name for f in sorted(found, key=lambda f: int(f.stem.split("-")[1]))]


def norm(text):
    return " ".join((text or "").split())


def wait_ready(cid, tries=40, pause=6):
    for _ in range(tries):
        s = call(cid, fields="status_code,status")
        if s["status_code"] == "FINISHED":
            return
        if s["status_code"] != "IN_PROGRESS":
            raise RuntimeError(f"média refusé : {s.get('status')}")
        time.sleep(pause)
    raise RuntimeError("Meta n'a pas fini de traiter le média")


def publish(post, urls):
    if post["format"] == "REELS":
        cid = call(f"{ACCOUNT}/media", post=True, media_type="REELS", video_url=urls[0], caption=post["caption"],
                   trial_params=json.dumps({"graduation_strategy": "SS_PERFORMANCE"}))["id"]   # toujours un Reel de test (proprietaire)
    else:
        kids = [call(f"{ACCOUNT}/media", post=True, image_url=u, is_carousel_item="true")["id"] for u in urls]
        for k in kids:
            wait_ready(k)
        cid = call(f"{ACCOUNT}/media", post=True, media_type="CAROUSEL", children=",".join(kids), caption=post["caption"])["id"]
    wait_ready(cid)
    # Jamais relancé ici : en cas de coupure, le prochain passage vérifie d'abord le compte.
    mid = call(f"{ACCOUNT}/media_publish", post=True, creation_id=cid)["id"]
    return call(mid, fields="permalink")["permalink"]


def run(posts, now, apply, branch, folder=HERE / "media"):
    todo, failed = list(due(posts, now)), False
    if not todo:
        print("Rien à publier maintenant.")
        return 0
    online = {norm(m.get("caption")) for m in call(f"{ACCOUNT}/media", fields="caption", limit=50)["data"]}
    for p in todo:
        name = f"{p['id']} {p['title']}"
        if norm(p["caption"]) in online:
            print(f"DÉJÀ PUBLIÉ  {name}")
            continue
        files = files_for(p, folder)
        if not files or (p["format"] == "CAROUSEL" and not 2 <= len(files) <= 10):
            print(f"MÉDIA MANQUANT  {name} ({len(files)} fichier(s))")
            failed = True
            continue
        urls = [MEDIA_URL.format(branch=branch) + f for f in files]
        absent = [u for u in urls if not url_exists(u)]
        if absent:
            print(f"PAS EN LIGNE  {name} : {absent}")
            failed = True
        elif not apply:
            print(f"SIMULATION  {name} : {files}")
        else:
            try:
                print(f"PUBLIÉ  {name} : {publish(p, urls)}")
            except Exception as e:  # une publication en échec ne bloque pas les autres
                print(f"ÉCHEC  {name} : {e}")
                failed = True
    return int(failed)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--apply", action="store_true")
    a.add_argument("--now", help="simuler une date, ex. 2027-01-04T12:35 (sans --apply)")
    a.add_argument("--branch", default="claude/optimistic-goodall-tpvlyd")
    o = a.parse_args()
    if o.now and o.apply:
        a.error("--now est réservé à la simulation")
    if o.apply:
        a.error("ancien outil, sans les protections : tout envoi passe par publier.py")
    now = datetime.fromisoformat(o.now).replace(tzinfo=PARIS) if o.now else datetime.now(PARIS)
    sys.exit(run(json.loads((HERE / "calendar.json").read_text()), now, o.apply, o.branch))
