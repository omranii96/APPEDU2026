#!/usr/bin/env bash
# Contrôles visuels et sonores d'une vidéo rendue, pour que Claude REGARDE son travail.
# bash qa.sh out/final.mp4 [instant_action_rapide_en_s]
set -eu
V="$1"; AT="${2:-}"; D="$(dirname "$V")/qa"; mkdir -p "$D"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
rows() { awk -v d="$DUR" -v r="$1" -v c="$2" 'BEGIN{n=int(d*r+0.999); x=int((n+c-1)/c); if(x<1)x=1; if(x>12)x=12; print x}'; }
ffmpeg -loglevel error -y -i "$V" -vf "fps=2,scale=270:-1,tile=6x$(rows 2 6)" -frames:v 1 "$D/contact.png"   # 2 images/s
ffmpeg -loglevel error -y -i "$V" -vf "fps=1,scale=360:-1,tile=5x$(rows 1 5)" -frames:v 1 "$D/phone.png"     # lisibilité téléphone
[ -n "$AT" ] && ffmpeg -loglevel error -y -ss "$(awk -v a="$AT" 'BEGIN{s=a-0.1; if(s<0)s=0; printf "%.3f", s}')" -i "$V" -vf "scale=320:-1,tile=12x1" -frames:v 1 "$D/strip.png"
ffmpeg -loglevel error -y -stream_loop 1 -i "$V" -c copy "$D/loop_check.mp4"
if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$V" | grep -q .; then
  ffmpeg -loglevel error -y -i "$V" -filter_complex "showwavespic=s=1600x240:split_channels=0" -frames:v 1 "$D/wave.png"
  ffmpeg -loglevel error -y -i "$V" -lavfi "showspectrumpic=s=1600x400:legend=1" "$D/spectrum.png"
  ffmpeg -hide_banner -nostats -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 | sed 's/^ */loudness /'
else
  echo "pas de piste audio"
fi
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt -show_entries format=duration -of compact "$V"
echo "Images à regarder : $D/contact.png $D/phone.png ${AT:+$D/strip.png} ${D}/wave.png ${D}/spectrum.png"
