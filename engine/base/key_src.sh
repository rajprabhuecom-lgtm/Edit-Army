#!/bin/bash
# Key a green-screen clip to a light background: key_src.sh <in.MP4> <bg.png> <out.mkv> [ss] [t]
# KEY_LOOK=interior env: subject lift + key light + light wrap for warm interior plates (engine/base/interior_bg.py).
# KEY_RANGES=ranges.json: only key these frame ranges (others black) - for re-keying just the frames an edit uses.
# Sony vertical shots come in sideways (head to the right) -> transpose=2. Output 1080x1920, 30 fps, PCM audio.
set -e
IN=$1; BG=$2; OUT=$3; SS=${4:-0}; T=${5:-}
TT=""; [ -n "$T" ] && TT="-t $T"
ffmpeg -v error -ss $SS $TT -i "$IN" -vf "transpose=2,scale=1080:1920:flags=lanczos,fps=30" -f rawvideo -pix_fmt rgb24 - \
 | python3 "$(dirname "$0")/greenkey.py" --bg "$BG" ${KEY_LOOK:+--look $KEY_LOOK} ${KEY_RANGES:+--ranges $KEY_RANGES} \
 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -ss $SS $TT -i "$IN" -map 0:v -map 1:a:0 \
   -c:v libx264 -preset fast -crf 14 -pix_fmt yuv420p -c:a pcm_s16le -shortest "$OUT"
