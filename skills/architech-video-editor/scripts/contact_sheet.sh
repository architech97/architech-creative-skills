#!/usr/bin/env bash
# Contact sheet for visual QA.
# Usage: contact_sheet.sh INPUT.mp4 OUT.jpg [FPS] [COLS] [ROWS]
#   FPS  frames per second to sample (default 1)
#   COLS x ROWS tiles per sheet (default 6x4); extra frames spill into OUT_2.jpg, OUT_3.jpg ...
set -euo pipefail
in="${1:?input video}"; out="${2:?output jpg}"; fps="${3:-1}"; cols="${4:-6}"; rows="${5:-4}"
pat="${out%.jpg}_%d.jpg"
ffmpeg -v error -y -i "$in" -vf "fps=${fps},scale=270:-2,drawtext=text='%{pts\\:hms}':x=6:y=6:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=${cols}x${rows}:padding=4:margin=4" -q:v 3 "$pat"
ls -la "${out%.jpg}"_*.jpg
