#!/usr/bin/env bash
# Generic media QA helper. Requires FFmpeg and FFprobe.
# Usage: bash qa_media.sh final.mp4
set -euo pipefail
FILE="${1:?usage: qa_media.sh final.mp4}"
command -v ffprobe >/dev/null || { echo "ffprobe is required; use imageio-ffmpeg or provide a wrapper" >&2; exit 2; }
command -v ffmpeg >/dev/null || { echo "ffmpeg is required" >&2; exit 2; }

echo "== metadata =="
ffprobe -v error -show_entries format=duration,size:stream=index,codec_name,codec_type,width,height,r_frame_rate,pix_fmt,sample_rate,channels,bit_rate -of json "$FILE"

echo "== decode =="
ffmpeg -v error -i "$FILE" -f null -

echo "== loudness and true peak =="
ffmpeg -hide_banner -i "$FILE" -af 'ebur128=peak=true' -f null - 2>&1 | tail -18

echo "QA decode completed"
