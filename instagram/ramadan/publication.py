"""Publie le Ramadan sur @visitedjerba. Sans --apply : simulation.
  python3 publication.py midi   MEDIAS [--apply]   12 h : iftar du soir et imsak du lendemain ; le 1er jour, aussi les trois tableaux du mois
  python3 publication.py adhan  MEDIAS [--apply]   a lancer 30 a 80 min avant le maghrib : prepare tout, attend l'heure exacte, publie les trois stories a la suite
  python3 publication.py veille MEDIAS [--apply]   20 h, la veille du Ramadan ou de l'Aid, seulement si confirmation.csv est rempli
MEDIAS : packs/photos/djerba/mosquees du depot prive. Regles du proprietaire (30/12/2026) : l'adhan commence obligatoirement par le debut.
La story 2 ne part que si la 1 est en ligne, la 3 que si la 2 l'est. Jamais avant l'heure, jamais plus de RETARD minutes apres. Jamais deux fois : journal.json.
Codes : 0 rien a signaler, 1 a signaler."""
import argparse, json, shutil, subprocess, sys, tempfile, time
from datetime import datetime, timedelta
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path[:0] = [str(ICI), str(ICI.parent)]
import film as F, horaires as H, publier as P, ramadan as R
RETARD, AVANT = 15, 90   # minutes autour du maghrib
LEGENDES = {"ramadan": "Ramadan mabrouk ! C'est confirmé, le premier jour, c'est demain, {jour}.\n\nQu'il soit doux pour toi et pour les tiens. Chaque jour à midi, tu trouveras l'heure de l'iftar et de l'imsak à Djerba dans nos stories.\n\nTu le passes sur l'île cette année, ou loin de la famille ?\n\n#djerba #djerbaladouce #ramadan #ramadanmubarak #tunisie",
            "aid": "Aïd mabrouk ! C'est confirmé, l'Aïd el-Fitr, c'est demain, {jour}.\n\nBeaucoup de joie, de gâteaux et de retrouvailles, à Djerba et partout où tu es.\n\nTu le fêtes avec qui ?\n\n#djerba #djerbaladouce #aidmabrouk #eidmubarak #tunisie"}
def maintenant(): return datetime.now(P.TUNIS)
def controle(d, premier):
    """Compare l'officiel au calcul du jour. Un ecart inexplique bloque ; un site en panne ne bloque pas, l'officiel suffit."""
    try: H.releve(d, premier)
    except OSError as x: print("AlAdhan injoignable, horaire officiel garde :", x)
def heure_du_maghrib(T, d): return datetime.combine(d, datetime.strptime(R.heure_adhan(T, d), "%H:%M").time(), P.TUNIS)
def element(i, f, legende="", alt=""): return dict(id=i, format="Photo" if legende else "Story", legende=legende, fichiers=[f], alt=alt)
def midi(now, M, S):
    J = R.du_jour(now.date())
    if J[0] != "jour": return []
    if not 11 <= now.hour < 15: raise P.Stop("la story de midi part entre 11 h et 15 h")
    d = now.date(); _, p, T, _ = J; controle(d, p); X = {"imsak-iftar": R.midi(M, T, p, d)}
    if d == p: X |= {f"mois-{v.lower().replace(' ', '-')}": R.mois(M, T, p, v) for v in H.AFFICHEES}
    R.rendre(X, S); return [element(f"ramadan-{d}-{n}", S / f"{n}.jpg") for n in X]
def veille(now, M, S):
    d = now.date(); J = R.du_jour(d); quoi = "ramadan" if J[0] == "annonce" else "aid" if J[0] == "jour" and J[3] else None
    if not quoi: return []
    if not 19 <= now.hour < 24: raise P.Stop("l'annonce part a 20 h")
    jour = d + timedelta(days=1); R.rendre({f"{quoi}-story": R.annonce(M, jour, quoi=quoi)}, S); R.rendre({f"{quoi}-post": R.annonce(M, jour, False, 1350, quoi)}, S, 1350)
    return [element(f"ramadan-{d}-{quoi}-story", S / f"{quoi}-story.jpg"), element(f"ramadan-{d}-{quoi}-post", S / f"{quoi}-post.jpg", LEGENDES[quoi].format(jour=R.date_fr(jour)), f"Visit Djerba, {'Ramadan' if quoi == 'ramadan' else 'Aïd'} mabrouk, une mosquée de Djerba")]
def adhan(now, S, apply):
    d = now.date(); J = R.du_jour(d)
    if J[0] != "jour": print("Rien à publier maintenant."); return 0
    _, p, T, _ = J; t = heure_du_maghrib(T, d); I = [f"ramadan-{d}-adhan-{k}" for k in (1, 2, 3)]; fin = t + timedelta(minutes=RETARD); reste = [i for i in I if i not in P.journal()]
    if not reste: print("DÉJÀ PUBLIÉ ", d); return 0
    if not t - timedelta(minutes=AVANT) <= now < fin: raise P.Stop(f"l'adhan part à {t:%H:%M}, pas maintenant")
    controle(d, p); base = P.rapatrier([f"adhan-{k}.mp4" for k in (1, 2, 3)], "ramadan", "ramadan/films.sha256"); R.rendre({"calque": R.maghrib(T, p, d)}, S, png=True); F.jour(base, S / "calque.png", S)
    if not apply: print(f"SIMULATION  {t:%H:%M}", reste, [f"{(S / f'maghrib-{k}.mp4').stat().st_size / 1e6:.0f} Mo" for k in (1, 2, 3)]); return 0
    P.arret(); D = P.DIFF / f"ramadan-{d}"; C = {}
    try:
        with P.verrou(120):
            for i in reste: C[i] = P.reprendre(i)   # coupure : Meta dit ce qui est deja parti ; dans le doute, tout s'arrete
            if [i for i in I if P.journal().get(i, {}).get("a_confirmer") == []]: raise P.Stop("une story de l'adhan est partie mais n'est pas visible : on n'envoie pas la suite")
            reste = [i for i in reste if i not in P.journal()]; preparer(reste, C, D, S, d)
        return enchainer(reste, C, t, fin)
    finally: shutil.rmtree(D, ignore_errors=True); P.pousser(f"Journal ramadan-{d}")
def preparer(reste, C, D, S, d):
    """Televerse ce qui manque, attend que Meta soit pret, puis reserve et pousse : une coupure laisse une trace."""
    if neuf := [i for i in reste if not C[i]]:
        D.mkdir(parents=True, exist_ok=True)
        for i in neuf: shutil.copy(S / f"maghrib-{i[-1]}.mp4", D / f"{i}.mp4")
        sha = P.pousser(f"Diffusion ramadan-{d}")
        for i in neuf:
            u = P.BRUT.format(sha=sha, f=f"ramadan-{d}/{i}.mp4")
            if not any(P.url_exists(u) or time.sleep(3) for _ in range(6)): raise P.Stop("fichier pas encore lisible : " + u)
            C[i] = P.conteneur(dict(format="Story"), [u])
    for i in reste: P.wait_ready(C[i], tries=60, pause=8); reserver(i, C[i])
    P.pousser(f"Envoi ramadan-{d}")
def reserver(i, c): P.reserver(i, a=maintenant().isoformat(timespec="seconds"), sommes=[], format="Story", legende="", conteneur=c)
def enchainer(I, C, t, fin):
    """Dans l'ordre, sans trou. Un echec arrete la suite : jamais la fin de l'adhan sans son debut."""
    while (s := (t - maintenant()).total_seconds()) > 0: time.sleep(min(s, 30))
    with P.verrou(60):
        for i in I:
            P.arret()
            if maintenant() >= fin: raise P.Stop("trop tard après le maghrib, on n'envoie pas la suite")
            reserver(i, C[i]); m = P.call(f"{P.ACCOUNT}/media_publish", post=True, creation_id=C[i])["id"]
            try: P.noter(i, m, {})
            except OSError:   # le lien n'a pas pu etre lu : la story est deja au journal, la suite de l'adhan n'attend pas
                if i not in P.journal(): raise
            print("PUBLIÉ ", i)
    return 0
def main():
    a = argparse.ArgumentParser(); a.add_argument("quoi", choices=["midi", "adhan", "veille"]); a.add_argument("medias"); a.add_argument("--apply", action="store_true"); a.add_argument("--now", help="simulation seulement"); a.add_argument("--sortie", help="garder les images ici"); a = a.parse_args()
    if a.now and a.apply: sys.exit("--now est réservé à la simulation")
    now = datetime.fromisoformat(a.now).replace(tzinfo=P.TUNIS) if a.now else maintenant(); S = Path(a.sortie or tempfile.mkdtemp()).resolve(); M = Path(a.medias).resolve(); S.mkdir(parents=True, exist_ok=True)
    try: return adhan(now, S, a.apply) if a.quoi == "adhan" else P.lancer((midi if a.quoi == "midi" else veille)(now, M, S), now, a.apply)
    except (P.Stop, ValueError, RuntimeError, OSError, subprocess.CalledProcessError) as x: print("ARRÊT :", x); return 1
if __name__ == "__main__": sys.exit(main())
