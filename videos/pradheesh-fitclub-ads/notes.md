# Coach Pradheesh: Trichy Fit Club, 3 Meta ads

**Client:** Coach Pradheesh · TM Nutrition, Trichy · **Prepared by:** ProfitSoul · **Brief:** `Trichy-Fit-Club-Meta-Ad-Scripts.pdf` (8 Dec 2026)

## Offer (from the scripts, nothing else)

- Trichy Fit Club: 5 live fitness sessions, Mon–Fri 6–7 PM on Zoom, from home, camera on.
- Day 5: visit the fitness centre with the family for Real Age vs Body Age + family consultation.
- ₹99 for this batch, ₹399 next batch. Bonus after payment: 21-Day Family Tracker. Zoom link comes in the WhatsApp group.
- Landing page: https://challenge.coachpradheesh.in/fitclub · Button: Book Now
- On-screen brand: "Trichy Fit Club"; on-screen name "Coach Pradheesh" only.

## Ads

| Ad | Angle | Hook source |
|---|---|---|
| Ad 1 | January join, February stop | C0074 (hook + "why it failed") |
| Ad 2 | Morning walk from tomorrow | C0075 (hook + alarm "why it failed") |
| Ad 3 | Gym fees paid, never went | C0076 (hook, traffic/time, gym at home, club, body weight) |

Shared body + CTA for all three: C0074 (club, coach with you, Day 5, no sacrifice, ₹99/₹399, link, tracker, WhatsApp, 2027).
Ad 2's script-only lines ("Morning கஷ்டம்னா பரவாயில்ல", "அந்த 'நாளை'-ஐ இன்னைக்கே start பண்ணுங்க") were not recorded, so Ad 2 uses the shared club and CTA.

Each ad: hook 0–6 s → body (why it failed → the club → coach with you → Day 5 → no sacrifice) → CTA (₹99 vs ₹399 → link → tracker + WhatsApp). Target ~35 s.

## Raw footage

Google Drive folder: https://drive.google.com/drive/folders/17_9rnMmRIk-oO330uqGNS3EaL09CZdz5
Sony 4K (3840x2160) H.264, 25 fps, PCM audio. Shot vertically with the camera on its side, so it needs `transpose=2` (90° counter-clockwise). Coach to camera on a **green screen**.

| File | Length | Contents |
|---|---|---|
| C0074.MP4 | 495.3 s (6.1 GB) | Ad 1 hook + why, then every shared body/CTA line, several takes each |
| C0075.MP4 | 94.6 s | Ad 2 hook + "why it failed" (alarm) takes |
| C0076.MP4 | 190 s | Ad 3 hook + "why it failed" (traffic) takes |

Raw files are too big for git (`source/` is not committed).

## Green screen → light background

`engine/base/greenkey.py` (RGB green-dominance keyer + despill) and `engine/base/key_src.sh`.
ffmpeg's YUV `chromakey` was tried first and rejected: it keyed out skin and hair.
v1 used `assets/bg_light.png` (near-plain white): **rejected by the client as "complete white"**. v2 uses `assets/bg_studio.png`,
made by `engine/base/studio_bg.py`: warm studio wall gradient, softbox glow behind the head, warm rim / cool fill, soft window-light bands,
blurred plant on the right, faint light stand on the left, bokeh, vignette, grain.

## Camera-facing takes only (v2, 10 Dec 2026)

v1 was **rejected**: the coach practised each line reading notes on his left before delivering it to camera, and v1 used some of those practice takes.
v2 picks takes from gaze data: `engine/base/gaze.py` (MediaPipe FaceLandmarker, 10 fps) → `gaze/C007x.json`. Eye-look blendshape `eh` ≈ 0 = looking
into the lens, 0.5–0.95 = reading the paper; "reading" = `eh ≥ 0.35` (blinks ignored). Every take in `plan.py` was re-chosen this way.
Where a line only exists with a short glance down, that moment is covered by a FULL-screen scene (face hidden), e.g. the opening "திருச்சில" card,
calendar, FAIL card, days5, zoomgrid, families, Day-5 body age, no-sacrifice, ₹99 card, link card (BOOK NOW button), WhatsApp group, 2027 card.
`plan.py build()` ends with a **gaze audit**: every output frame where the face is visible is checked against the gaze data; runs > 0.15 s are listed
and must be empty before rendering (all three ads pass).
Trade-off: the ₹99, link and WhatsApp lines open on a full-screen card (he glances at the paper there in every take) and then cut to his face.

## v4 (12 Dec 2026): client review fixes

- Removed practice repeats: Day 5 now starts on the second "அஞ்சாவது நாள்" (C0074 336.65); Ad 2 alarm line on the second "காலைல alarm" (C0075 64.60); Ad 3 hook on the real "திருச்சியில்" (C0076 32.55; 30.97-31.75 is a practice word whose tail was the stray "a" sound).
- Studio voice: mix.py VOICE=studio (denoise, mud cut, presence, exciter + air, compression, de-ess).
- BGM: client track (Drive, saved as assets/bgm_client.mp3), from 1:00, looped on the beat (32 beats = 30.37 s) with crossfades, 1-4 kHz pocket cut for the voice, -29 LUFS, ducked under the voice, mixed after the 1.3x speed-up so it plays at its natural tempo. Render: BGM_FILE=... BGM_SS=60 BGM_LOOP=30.37 GRADE=warm render_ad.sh.
- Lengths: 54.2 s (Ad 1), 53.4 s (Ad 2), 54.9 s (Ad 3); -14 LUFS.
- v5 balance (14 Dec): softer voice chain (no exciter), BGM_LUFS=-21 (client asked three times for slightly less BGM), VOICE_GAIN=-2, light 1.8:1 ducking: music about 8 dB under the voice.

## v3 (12 Dec 2026): sharp cut edges, warm interior, colour grade

- Client asked for colour grading, a background like their reference (warm room: arched niches, downlights, shallow focus) and every word sharp at the cut (Ad 3 "Trichy" was clipped).
- Backdrop: `assets/bg_interior.png` from `engine/base/interior_bg.py`; keyed with `KEY_LOOK=interior` (subject lift, key light on the head, light wrap) and only the frames the ads use (`KEY_RANGES`).
- Grade: `GRADE=warm` in comp.py (warm curves, +7% contrast, +8% saturation, vignette).
- Cuts: `speech_runs` follows a word across a take edge to its true onset/decay and pads only over silence. Where a practice repeat runs straight into the real line, the start is a verified hard start (`HARD_STARTS`, each checked by transcribing the clip): 135.90, 236.90, 283.80, 489.80 (C0074), 31.45 (C0076). Final ads transcribed end to end: no clipped or repeated words.
- Lengths: 54.8 s (Ad 1), 54.9 s (Ad 2), 56.0 s (Ad 3).

## Edit decisions

- Best take per line picked from Whisper large-v3 word timings (`transcripts/*_win.json`, transcribed in short windows; whole-file passes hallucinated on the noisy stretches). Every cut is then tightened against the audio and pauses inside a take are removed (`plan.py`, `speech_runs`).
- Captions follow what the coach actually says, not the script, where they differ (e.g. Ad 2 "கவலையே படாதீங்க", Ad 3 "ஒன்னுமே பிரச்சனை இல்ல" in place of "நீங்க தனியா இல்ல").
- False starts removed: the doubled "ஆனா" before "next batch-க்கு ₹399", "இந்த இந்த" before "2027", "நீங்க உங்க" before "வீட்டுல இருந்தே".
- Speed 1.3×, no face-only zooms (only a 1.05 whole-frame alternate on jump cuts), CTA-only end card after the last line.
- Price lines (₹99 / ₹399) and the CTA show the face with on-face graphics (ticket, button, bonus chips) wherever he looks at the camera; the short glance moments are covered by text cards that repeat the spoken offer (no unrelated B-roll).
- Length (v2): 53.4 s (Ad 1, Ad 2) and 54.9 s (Ad 3) at 1.3×. The script planned 35 s; the recorded delivery is longer. Cutting to 35 s would mean dropping whole beats (e.g. coach-with-you or Day 5).
- The WhatsApp group screen shows a masked placeholder Zoom link (illustration).
- `zoomgrid` is an illustration of the Zoom format (emoji tiles), not real members.

## Render

```
# once: key + join the clips (engine/base/key_src.sh), see /home/user/w layout in engine/v7-fitclub-light/render_ad.sh
engine/v7-fitclub-light/render_ad.sh videos/pradheesh-fitclub-ads/plan.py ad1 out.mp4
```
