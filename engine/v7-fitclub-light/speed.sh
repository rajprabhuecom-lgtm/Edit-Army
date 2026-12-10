#!/bin/bash
# Speed up the composite and normalise loudness: WD=<workdir> SPEED=1.3 speed.sh <out.mp4>
set -e
cd "$WD"; S=${SPEED:-1.3}; OUT=$1
ffmpeg -v error -y -i comp_1x.mkv -vn -af atempo=$S -ar 48000 asp.wav
J=$(ffmpeg -i asp.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
LN="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
ffmpeg -v error -y -i comp_1x.mkv -i asp.wav -filter_complex "[0:v]setpts=PTS/$S[v];[1:a]$LN,aresample=48000[a]" -map "[v]" -map "[a]" -r 30 \
 -c:v libx264 -preset medium -crf 18 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 "$OUT"
ffmpeg -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep -E "I:|Peak"
