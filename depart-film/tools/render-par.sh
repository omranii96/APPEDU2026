#!/usr/bin/env bash
# Rendu parallèle par tranches, puis concaténation sans réencodage.
# tools/render-par.sh <sortie.mp4> <fps> <sub> <durée> <n_tranches>
set -euo pipefail
OUT=$1; FPS=$2; SUB=$3; DUR=$4; N=$5
mkdir -p out/parts; rm -f out/parts/*.mp4 out/parts/list.txt
STEP=$(python3 -c "print($DUR/$N)")
for i in $(seq 0 $((N-1))); do
  FROM=$(python3 -c "print(round($i*$STEP,6))")
  node render.mjs --html index.html --out out/parts/p$i.mp4 --fps $FPS --sub $SUB --from $FROM --dur $STEP > out/parts/log$i.txt 2>&1 &
done
wait
for i in $(seq 0 $((N-1))); do echo "file 'p$i.mp4'" >> out/parts/list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i out/parts/list.txt -c copy "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
