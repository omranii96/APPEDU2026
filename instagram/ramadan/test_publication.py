import json, tempfile
from datetime import datetime
from pathlib import Path
from unittest import mock
import publication as X, horaires as H
P, R = X.P, X.R; T = lambda s: datetime.fromisoformat(s).replace(tzinfo=P.TUNIS)
I = ["ramadan-2026-02-19-adhan-1", "ramadan-2026-02-19-adhan-2", "ramadan-2026-02-19-adhan-3"]; C = {i: i[-1] for i in I}
with tempfile.TemporaryDirectory() as t:
    t = Path(t); (t / "confirmation.csv").write_text("evenement;jour;source\nramadan;2026-02-19;Mufti\naid;2026-03-20;Mufti\n"); j = t / "journal.json"
    def suite(heures, echec=None):
        """Publie la suite avec une fausse horloge ; rend les stories parties et les secondes attendues."""
        j.unlink(missing_ok=True); V, A, h = [], [], iter(heures)
        def call(c, **k):
            if k["creation_id"] == echec: raise RuntimeError("Meta 500")
            V.append(k["creation_id"]); return {"id": "m" + k["creation_id"]}
        with mock.patch.object(P, "JOURNAL", j), mock.patch.object(P, "call", call), mock.patch.object(X.time, "sleep", A.append), mock.patch.object(X, "maintenant", lambda: next(h)):
            try: X.enchainer(I, C, T("2026-02-19T18:07"), T("2026-02-19T18:22"))
            except (P.Stop, RuntimeError): V.append("arret")
        return V, A
    a = T("2026-02-19T18:07"); assert suite([a] * 9) == (["1", "2", "3"], []) and list(json.loads(j.read_text())) == I
    assert suite([T("2026-02-19T18:06:40")] + [a] * 9)[1] == [20.0]          # jamais avant l'heure
    assert suite([a] * 9, "1")[0] == ["arret"] and suite([a] * 9, "2")[0] == ["1", "arret"]   # pas de suite sans le debut
    assert suite([a, T("2026-02-19T18:22")] + [a] * 5)[0] == ["arret"]       # trop tard : rien
    assert X.heure_du_maghrib(H.charger(2026), a.date()) == a
    with mock.patch.object(R, "ICI", t), mock.patch.object(R, "rendre", lambda *k, **q: None), mock.patch.object(X, "controle", lambda *k: None), mock.patch.object(P, "JOURNAL", j):
        n = lambda f, h: [p["id"][19:] for p in f(T(h), Path("."), t)]
        assert n(X.midi, "2026-02-19T12:00") == ["imsak-iftar", "mois-houmt-souk", "mois-midoun", "mois-ajim"] and n(X.midi, "2026-02-20T12:00") == ["imsak-iftar"] and n(X.midi, "2026-03-20T12:00") == [] == n(X.midi, "2026-02-18T12:00")
        assert n(X.veille, "2026-02-18T20:00") == ["ramadan-story", "ramadan-post"] and n(X.veille, "2026-03-19T20:00") == ["aid-story", "aid-post"] and n(X.veille, "2026-02-25T20:00") == []
        for h in ("2026-02-19T15:00", "2026-02-19T18:23"):
            j.write_text("{}")
            try: X.adhan(T(h), t, False); raise AssertionError(h)
            except P.Stop: pass
        (t / "confirmation.csv").write_text("evenement;jour;source\n"); assert X.adhan(T("2026-02-19T18:00"), t, True) == 0 and n(X.veille, "2026-02-18T20:00") == []   # sans le Mufti : rien
    with mock.patch.object(P, "journal", lambda: {"ramadan-2027-02-07-ramadan-post": {}}), mock.patch.object(P, "contact", lambda l: l):
        assert "0208P" not in [p["id"] for p in P.annee(T("2027-02-08T15:00"), t)]
