# v8-tuition-split

Coach Muthu split-screen format in blue and violet, with the speaker cut out onto a new study-room background and 3D animated B-roll made from the script. The client's own footage is used once: repeating it was rejected in review. First used in `videos/fahmi-tuition/ad-1`.

Run order (30 fps, 1080x1920):

1. `python3 videos/<id>/plan.py tl.json`: cuts, captions, scenes.
2. `matte_rvm.py`, then `matte_refine.py`: speaker cut-out. `background.html`: screenshot it for the new background.
3. `node render.js tl.json OVERLAYS K N`: transparent overlay PNGs, one process per worker K of N. Set `ENGINE` to a folder holding `engine.html` and its fonts in `node_modules`.
4. `python3.13 broll3d.py SCENE B3D/SCENE FRAMES K N`: 3D clips (`pip install bpy`, CPU only, about 6 to 10 s a frame on 4 cores). Scenes: `exam`, `classroom`, `batch` (split), `coaching`, `care` (full). Use them as `sc('footage', ..., clip='exam')`. Render every frame: `comp.py` can fill gaps with optical flow, but moving hands and ears smear.
5. `B3D=folder python3 comp.py tl.json FG.mkv BG.png BROLL.mp4 OVERLAYS OUT K N`: writes `OUT/pK.mp4`.
6. `python3 audio.py tl.json SOURCE.mp4 WORK`: voice clean-up, music, SFX, mastered near -14 LUFS.
7. Join with `ffmpeg -f concat -safe 0` and mux the mix.

Scenes: `rank`, `classes`, `years`, `rows`, `results`, `discount`, `footage`. Overlays: `badge`, `cta`, `endcard`.

`results` shows centum as "100/100" (a mark). Do not turn it into a counter: that reads as a count of students nobody claimed. The end card text is written for this client, so edit it for the next one.
