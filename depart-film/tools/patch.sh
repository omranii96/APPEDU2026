#!/usr/bin/env bash
# Re-rend [A, B) en N tranches parallèles et remplace ce passage dans la vidéo source.
# tools/patch.sh <source.mp4> <sortie.mp4> <A> <B> <N>
set -euo pipefail
SRC=$1; OUT=$2; A=$3; B=$4; N=$5
D=out/patch; mkdir -p $D; rm -f $D/*
STEP=$(python3 -c "print(($B-$A)/$N)")
for i in $(seq 0 $((N-1))); do
  FROM=$(python3 -c "print(round($A+$i*$STEP,6))")
  node render.mjs --html index.html --out $D/p$i.mp4 --fps 60 --sub 2 --from $FROM --dur $STEP > $D/log$i.txt 2>&1 &
done
wait
for i in $(seq 0 $((N-1))); do echo "file 'p$i.mp4'" >> $D/list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i $D/list.txt -c copy $D/mid.mp4
ffmpeg -y -loglevel error -i "$SRC" -i $D/mid.mp4 -filter_complex \
 "[0:v]trim=0:$A,setpts=PTS-STARTPTS[a];[0:v]trim=$B,setpts=PTS-STARTPTS[c];[a][1:v][c]concat=n=3:v=1[v]" \
 -map "[v]" -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -r 60 "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
