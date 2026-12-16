#!/usr/bin/env bash
# Export a full-quality master plus a small review copy.
# Usage: export_delivery.sh INPUT.(mp4|mov) OUTDIR [NAME]
#   OUTDIR/NAME_master.mp4  H.264 High, CRF 17, AAC 256k, +faststart   (for uploading)
#   OUTDIR/NAME_review.mp4  H.264 Main, CRF 24, AAC 128k, +faststart   (for chat review, target <= 30 MB)
# Loudness is NOT changed here; run loudnorm_2pass.sh first if the mix is off target.
set -euo pipefail
in="${1:?input}"; dir="${2:?outdir}"; name="${3:-video}"
mkdir -p "$dir"
ffmpeg -v error -y -i "$in" -c:v libx264 -preset medium -crf 17 -profile:v high -pix_fmt yuv420p \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$dir/${name}_master.mp4"
ffmpeg -v error -y -i "$dir/${name}_master.mp4" -c:v libx264 -preset slow -crf 24 -profile:v main -pix_fmt yuv420p \
  -c:a aac -b:a 128k -ar 48000 -movflags +faststart "$dir/${name}_review.mp4"
size_mb() { python3 -c 'import os,sys; print(round(os.path.getsize(sys.argv[1])/1e6,1))' "$1"; }
mb=$(size_mb "$dir/${name}_review.mp4")
if python3 -c 'import sys; sys.exit(0 if float(sys.argv[1]) > 30 else 1)' "$mb"; then
  echo "review copy is ${mb} MB (> 30 MB): re-encoding at CRF 28"
  ffmpeg -v error -y -i "$dir/${name}_master.mp4" -c:v libx264 -preset slow -crf 28 -profile:v main -pix_fmt yuv420p \
    -c:a aac -b:a 128k -ar 48000 -movflags +faststart "$dir/${name}_review.mp4"
  mb=$(size_mb "$dir/${name}_review.mp4")
fi
for f in "$dir/${name}_master.mp4" "$dir/${name}_review.mp4"; do
  echo "== $f  $(size_mb "$f") MB"
  ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,pix_fmt -show_entries format=duration -of compact "$f"
done
echo "review copy: ${mb} MB"
