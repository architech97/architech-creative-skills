#!/usr/bin/env bash
# Loudness report (EBU R128). Target for social video: about -14 LUFS integrated, true peak <= -1 dBTP.
# Usage: loudness_check.sh INPUT.(mp4|wav|...)
set -euo pipefail
in="${1:?input}"
ffmpeg -hide_banner -nostats -i "$in" -map 0:a:0 -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary:/,$p'
