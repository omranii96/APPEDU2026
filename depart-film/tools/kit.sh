#!/usr/bin/env bash
# Découpe les enregistrements bruts (audio/raw) en un kit prêt à placer (audio/kit).
# cut <src> <dst> <début> <durée> <fondu entrée> <fondu sortie>
set -eu
cd "$(dirname "$0")/.."
R=audio/raw K=audio/kit
cut(){ local fo; fo=$(python3 -c "print(max(0,$4-$6))")
  ffmpeg -v error -y -ss "$3" -t "$4" -i "$R/$1" -af "afade=t=in:d=$5,afade=t=out:st=$fo:d=$6" -ar 48000 -ac 2 "$K/$2.wav"; }
cut ding.mp3     ding    0     2.5   0.005 0.6
cut doors.mp3    doors   0     2.9   0.01  0.5
cut click.mp3    click   0.03  0.5   0.003 0.15
cut marker.mp3   marker  0     1.0   0.005 0.3
cut whoosh.mp3   whoosh  0.4   2.6   0.05  0.6     # crête à 1.0 s
cut engine.mp3   engine  0.1   6.5   0.01  1.8
cut wings.mp3    wings   0.9   4.5   0.05  1.5
cut horn.mp3     horn    0.1   3.2   0.02  1.2
cut shutter.mp3  shutter 0     1.1   0.003 0.3
cut camera.mp3   camera  0.15  0.45  0.003 0.12
cut tea.mp3      pour    1.25  2.5   0.08  0.5
cut tea.mp3      clink   0.15  0.9   0.003 0.4
cut tile.mp3     tile    0.1   0.45  0.002 0.15
cut chime.mp3    chime   0     2.3   0.005 0.8
cut sent.mp3     sent    0     0.65  0.002 0.2
cut recv.mp3     recv    0     1.6   0.002 0.6
cut boom.mp3     boom    0     2.8   0.002 1.2
cut pop.mp3      pop     0     0.4   0.002 0.1
cut strings.mp3  strings 0.25  5.2   0.02  1.6
# lits (ambiances)
cut waves.mp3    waves   10    9.5   1.0   2.0
cut wind.mp3     wind    20    6.8   0.4   1.0
cut sand4x4.mp3  sand    2     6.6   0.6   0.9
cut fire.mp3     fire    30    10.6  0.8   1.4
cut bendir.mp3   bendir  0     24.9  0.005 0.35
cut strings.mp3  strings2 9.2  4.7   0.05  1.8
cut wind.mp3     air     60    7.0   1.2   1.6
