#!/usr/bin/env bash
# Two-pass loudness normalisation to -14 LUFS / -1.5 dBTP, keeping the picture untouched.
# Usage: loudnorm_2pass.sh INPUT OUT
set -euo pipefail
in="${1:?input}"; out="${2:?output}"
I=-14; TP=-1.5; LRA=11
j=$(ffmpeg -hide_banner -nostats -i "$in" -map 0:a:0 -af "loudnorm=I=${I}:TP=${TP}:LRA=${LRA}:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
get() { echo "$j" | python3 -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
mi=$(get input_i); mtp=$(get input_tp); mlra=$(get input_lra); mth=$(get input_thresh); off=$(get target_offset)
ffmpeg -v error -y -i "$in" -map 0:v? -map 0:a:0 -c:v copy \
  -af "loudnorm=I=${I}:TP=${TP}:LRA=${LRA}:measured_I=${mi}:measured_TP=${mtp}:measured_LRA=${mlra}:measured_thresh=${mth}:offset=${off}:linear=true,aresample=48000" \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$out"
echo "measured before: I=${mi} LUFS, TP=${mtp} dBTP"
ffmpeg -hide_banner -nostats -i "$out" -map 0:a:0 -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary:/,$p'
