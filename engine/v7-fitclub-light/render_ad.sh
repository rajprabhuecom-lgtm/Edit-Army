#!/bin/bash
# Full render of one ad: render_ad.sh <plan.py> <ad-id> <out.mp4>
# Work dir: /home/user/w/<ad-id> (needs src.mkv -> keyed joined source, gfx/node_modules -> @fontsource packages)
set -e
E=$(cd "$(dirname "$0")" && pwd); PLAN=$1; AD=$2; OUT=$3
export WD=/home/user/w/$AD SPEED=${SPEED:-1.3}
mkdir -p $WD/ov $WD/prev $WD/gfx
python3 "$PLAN" $AD
cp $E/engine.html $WD/gfx/
rm -f $WD/ov/*.png
for i in 0 1 2; do node $E/render.js $i 3 > $WD/render_$i.log 2>&1 & done; wait
grep -h ERR $WD/render_*.log || true
python3 $E/mix.py > $WD/mix.log 2>&1
python3 $E/comp.py > $WD/comp.log 2>&1
$E/speed.sh "$OUT"
