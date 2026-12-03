#!/usr/bin/env python3
"""Repères sonores mesurés dans le code des scènes (constantes TAP_*, CHECK, ORDER, SHUT, débuts de ressorts).
python3 scripts/cues.py [--cut15] > audio/cues.json"""
import json, sys
K = 'audio/kit/'
C = []
def c(t, f, db, tag, note): C.append({"t": round(t, 3), "file": K + f + '.wav', "db": db, "tag": tag, "note": note})
c(0.55, 'ping', -2, 'land', "épingle sur l'écran (accroche)")
c(1.72, 'whoosh', -5, 'move', "plongée à travers l'écran")
c(5.6, 'ping', -13, 'appear', 'route dorée')
c(6.65, 'whoosh', -7, 'move', 'poussée vers Djerba')
for i in range(3): c(7.25 + i * 0.08, 'pop', -12 - 2 * (i > 0), 'appear', f'carte {i+1}')
c(8.85, 'tap', -4, 'appear', 'TAP_SAHARA'); c(8.92, 'whoosh', -10, 'move', 'carte plein écran')
for t, n in [(10.15, 'TAP_D1'), (10.5, 'TAP_D2'), (11.0, 'TAP_PLUS1'), (11.3, 'TAP_PLUS2')]: c(t, 'tap', -7, 'appear', n)
c(11.95, 'tap', -3, 'appear', 'TAP_BTN')
c(12.35, 'whoosh', -6, 'cut', 'volet paiement (WIPE0)')
c(14.15, 'terminal', -5, 'land', 'carte sans contact')
c(15.0, 'chime', -4, 'appear', 'CHECK réservation confirmée (moment fort)')
c(16.0, 'paper', -4, 'move', 'le billet se plie')
c(16.85, 'whoosh', -8, 'move', "l'épingle tombe")
c(16.9, 'waves', -21, 'appear', 'mer de Djerba (nappe)')
c(17.3, 'ping', -4, 'land', "épingle sur l'hôtel (moment fort)")
c(18.55, 'pop', -10, 'appear', 'le 4x4 sort')
c(18.95, 'ping', -13, 'appear', 'tracé GPS')
c(19.6, 'engine', -15, 'move', 'départ du 4x4 (nappe moteur)')
c(24.75, 'ping', -4, 'appear', 'notification « chauffeur arrivé » (moment fort)')
c(27.42, 'door', -4, 'land', 'la portière se ferme (moment fort)')
c(27.62, 'whoosh', -6, 'cut', 'zoom dans le liseré doré')
c(28.3, 'engine2', -17, 'move', 'route (nappe moteur)')
c(30.0, 'wind', -21, 'appear', 'vent du désert (nappe)')
c(32.55, 'whoosh', -12, 'move', 'la boussole devient soleil')
c(34.35, 'ping', -8, 'land', "l'épingle se plante")
c(34.62, 'pop', -10, 'appear', 'le palmier pousse')
c(36.2, 'whoosh', -5, 'cut', 'volet flotte')
for i, t in enumerate([36.75, 37.45, 38.15, 38.85, 39.55]): c(t, 'pop', -9, 'appear', f'véhicule {i+1}')
c(40.3, 'paper', -6, 'appear', 'la feuille monte')
c(41.75, 'whoosh', -7, 'move', 'ORDER : tout se range')
for i in range(4): c(42.2 + i * 0.12, 'tap', -11, 'appear', f'étape {i+1}')
c(44.0, 'whoosh', -9, 'cut', 'iris souvenirs')
c(45.05, 'shutter', -3, 'cut', 'obturateur (moment fort)')
c(45.6, 'paper', -11, 'appear', 'tirages')
c(47.6, 'ping', -9, 'appear', 'partage')
c(48.15, 'pop', -13, 'appear', 'cœurs')
c(49.4, 'whoosh', -8, 'cut', 'volet carnet'); c(49.75, 'paper', -6, 'move', 'le carnet s’ouvre')
for i, t in enumerate([50.35, 50.6, 50.85, 51.1]): c(t + 0.08, 'stamp', -6, 'land', f'tampon {i+1}')
for i in range(4): c(51.5 + i * 0.18, 'ping', -15, 'appear', f'nouvelle épingle {i+1}')
c(52.85, 'whoosh', -6, 'cut', 'petite planète')
c(54.4, 'whoosh', -12, 'move', 'le fil écrit la signature')
c(55.67, 'ping', -5, 'land', "l'épingle se pose (moment fort)")
c(55.85, 'pop', -12, 'appear', 'appel à l’action')
c(58.0, 'whoosh', -6, 'move', "l'épingle s'envole (boucle)")
if '--cut15' in sys.argv:   # même montage que EDIT15 dans index.html : on garde les repères des passages retenus
    EDIT15 = [[0, 3.4], [19.3, 21.8], [26.0, 28.0], [32.5, 34.9], [54.3, 59.0]]
    out, acc = [], 0.0
    for a, b in EDIT15:
        for q in C:
            if a <= q['t'] < b: out.append(dict(q, t=round(q['t'] - a + acc, 3)))
        if acc > 0: out.append({"t": round(acc, 3), "file": K + 'whoosh.wav', "db": -10, "tag": "cut", "note": f"coupe du montage → {a} s"})
        acc += b - a
    # nappes coupées : on rejoue la nappe au début du passage où elle s'entend
    out += [{"t": 7.9, "file": K + 'wind.wav', "db": -22, "tag": "appear", "note": "désert (nappe)"}]
    C = [dict(q, file=q['file'].replace('audio/kit/', 'audio/kit15/')) for q in sorted(out, key=lambda q: q['t'])]   # copies téléchargées pour cette vidéo
json.dump(C, sys.stdout, ensure_ascii=False, indent=1)
