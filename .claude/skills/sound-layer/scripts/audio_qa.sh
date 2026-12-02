#!/usr/bin/env bash
# Contrôle du son, à REGARDER (Claude n'entend pas) : forme d'onde avec les repères des bruitages,
# spectrogramme, sonie. bash audio_qa.sh out/final.mp4 audio/cues.json
set -eu
V="$1"; C="${2:-}"; D="$(dirname "$V")/qa"; mkdir -p "$D"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
# Onde blanche sur fond sombre, graduation grise chaque seconde, une ligne orange par bruitage.
MARKS=$(python3 -c "
import json; d=float('$DUR'); W=1800
c=json.load(open('$C')) if '$C' else []
g=[f'drawbox=x={int(W*s/d)}:y=0:w=1:h=300:color=gray@0.6:t=fill' for s in range(1,int(d)+1)]
m=[f'drawbox=x={max(0,int(W*x[\"t\"]/d)-1)}:y=0:w=3:h=300:color=orange:t=fill' for x in c]
print(','.join(g+m) or 'null')")
ffmpeg -loglevel error -y -i "$V" -filter_complex \
  "[0:a]showwavespic=s=1800x300:colors=white[w];color=c=0x18181b:s=1800x300[bg];[bg][w]overlay=format=auto,$MARKS" \
  -frames:v 1 "$D/qa.png"
ffmpeg -loglevel error -y -i "$V" -lavfi "showspectrumpic=s=1800x400:legend=1" "$D/spectrum.png"
ffmpeg -hide_banner -nostats -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +I:|^ +Peak:" | tail -2
echo "À regarder : $D/qa.png (onde + repères) et $D/spectrum.png"
