#!/usr/bin/env bash
# Rendu parallèle : découpe le film en N segments (frontières sur des images entières), puis concatène.
# scripts/render_par.sh OUT.mp4 DUREE [N=4] [SUB=2] [QUERY]
set -euo pipefail
OUT=$1; DUR=$2; N=${3:-4}; SUB=${4:-2}; Q=${5:-}; FPS=60
TMP=$(dirname "$OUT")/parts_$(basename "$OUT" .mp4); rm -rf "$TMP"; mkdir -p "$TMP"
FR=$(python3 -c "print(round($DUR*$FPS))"); per=$(( (FR + N - 1) / N )); PIDS=()
for i in $(seq 0 $((N-1))); do
  a=$(( i*per )); b=$(( (i+1)*per )); [ $b -gt $FR ] && b=$FR; [ $a -ge $b ] && continue
  from=$(python3 -c "print($a/$FPS)"); d=$(python3 -c "print(($b-$a)/$FPS)")
  node scripts/render.mjs --html index.html --out "$TMP/p$i.mp4" --fps $FPS --sub $SUB --from $from --dur $d --jpeg 93 --query "$Q" > "$TMP/log$i.txt" 2>&1 &
  PIDS+=($!)
done
for p in "${PIDS[@]}"; do wait "$p" || { echo "segment en échec, voir $TMP/log*.txt"; exit 1; }; done
ls "$TMP"/p*.mp4 | sort -V | sed "s|.*/|file '|; s|$|'|" > "$TMP/list.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$TMP/list.txt" -c copy "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
