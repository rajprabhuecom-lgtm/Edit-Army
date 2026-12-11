# Coach Maheswari — New Year Meta ad (Amirtham Wellness Center, Trichy)

Source: Drive folder "Coach Maheswari" (voice-over audio, script doc, 21 client photos). 46.5 s, 1080x1920, 30 fps, −14 LUFS.

**Look (engine v8 "editorial", deliberately different from the Balaji/v7 ad):** cream paper cards, coral/gold/mint palette,
Playfair italic headlines, Baloo Thambi 2 Tamil karaoke captions (active word on a coral pill, gold keywords, dark-on-cream on
paper scenes), coral diagonal wipe transitions, top progress bar, warm film grade + grain on B-roll.

**BGM:** original groove composed in code (`engine/v8-editorial-ad/groove.py`: 102 bpm dembow-style drums, snaps, marimba hook).
No samples or third-party music, so no copyright claims. Mixed ~21 dB under the voice and side-chain ducked further.

**Pauses cut:** 0.4–0.9, 10.05–10.52, 20.50–21.16, 31.55–32.10, 40.82–41.45 s of the VO.

## Build
```
python3 plan.py           # seq.json, gfx/timeline.json, cues.json (in /home/user/m)
python3 base.py           # picture track
for w in 0 1 2 3; do node render.js $w 4 & done; wait
python3 audio/mix.py      # voice chain + original BGM + SFX
ffmpeg -i base.mp4 -framerate 30 -i ov/%05d.png -i audio/mix.wav -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" -map "[v]" -map 2:a ...
```

## Compliance
- Offer (36–41 s) and CTA (41–46 s) use graphics only, with no B-roll.
- Before/after photos are the client's own; their "results not typical" text is kept, and a footer is added on the photo wall and end card.
- Weight-gain photos (37→55 kg, 36→53.5 kg) and the sugar-level photo were left out: off-message for a weight-loss ad / medical claim.
- Every number is from the script (3+ years, 500+ persons, first 10 members, 3 days free).
- Stock B-roll: Mixkit free licence (see broll_plan.csv). Nothing branded.
