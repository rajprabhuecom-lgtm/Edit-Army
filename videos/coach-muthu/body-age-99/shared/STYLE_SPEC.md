# Coach Muthu, ₹99 Family Body Age Check: shared style spec (all 3 ads)

Client: Coach Muthu, Jey Nutrition Centre, Guduvanchery. Scripts PDF by ProfitSoul (Dec 2026).
Every ad thread follows this file. Repo rules in `CLAUDE.md` and `docs/b-roll-*.md` still apply.

## Where everything is

| What | Where |
|---|---|
| Raw takes (4K HEVC MOV, 30 fps, portrait via rotation tag) | User's PC: `C:\Users\HP\Downloads\IMG_3392.MOV`, `IMG_3393.MOV`, `IMG_3394.MOV` |
| Stageable parts (stream copy, 65 s each, under 400 MB) | `C:\Users\HP\Downloads\coach_muthu_work\IMG_339x_part0.mov`, `_part1.mov` |
| 16 kHz mono audio | same folder, `IMG_339x_16k.wav` |
| Take to ad mapping | IMG_3392 = Ad 1 Body Age, IMG_3393 = Ad 2 Coach's IT story, IMG_3394 = Ad 3 Whole Family (checked from the first 25 s of each) |
| First-25 s transcripts | `/mnt/project-files/coach-muthu/transcripts/` (full transcripts: each ad thread makes its own) |
| Reference ads (2), contact sheets, SFX event maps | `/mnt/project-files/coach-muthu/shared/reference/` |
| Scripts PDF | `/mnt/project-files/coach-muthu/shared/scripts/coach-muthu-3-ad-scripts.pdf` |
| Before/after photos (6) | `/mnt/project-files/coach-muthu/shared/transformation-images/` (Drive folder has 7) |
| Drive delivery folder | My Drive > For Client's editing > Coach Muthu (`1yi7pdWwC8nZajUEKKygTRLK4IHJcJNW-`) |

Device limits (user's PC via device tools): one call runs 180 s max, background processes die
when the call ends, 2 cores. Staging: 400 MB per file, 500 MB per call. So stage the `_part` files
one at a time, then do all heavy work in the container. HuggingFace is blocked; transcribe with
sherpa-onnx + Whisper large-v3 int8 from the sherpa-onnx GitHub release (`whisper_tx.py` here).
It is slow on 4 cores (~6 min per 25 s chunk) and stops at 6 tokens/s on dense Tamil: use
10-15 s chunks cut at silences, or raise `max_tokens_per_second`. Whisper loops ("die die die")
on prompter/music stretches: treat those as cut candidates. Takes contain repeated lines
(retakes after the prompter): keep the cleanest one.
Wardrobe on these takes is a cream shirt (not the black tees in the PDF); frames checked show
the coach alone, so confirm whether Vijimuthu is on camera in IMG_3394 before planning Ad 3.

## Prabhuraj's rules (answers, Dec 21 2026)

- SFX: copy the reference ads' SFX pattern 100%. Editing pattern: follow loosely.
- Animation is the top priority. "Very, very important." Highly animated, never a static stretch.
- Keep only on-camera coach speech. The teleprompter's audio is recorded in the takes: cut every
  stretch where the prompter is talking or the coach is silent/reading.
- Coach may skip, reorder or reword script lines. Use what he actually says, not the PDF.
- Captions: English + Tamil, Alex Amos style (see below).
- Before/after photos are OK.
- Deliver each ad in its thread and in the Drive folder, with a short delivery note.

## Compliance (never break)

- Never fake proof, results, customers or testimonials. Never invent numbers.
- Only numbers the coach says or the script states: ₹99, 15 min scan, 20 min one-to-one,
  21-day re-check, 18 years in IT, 16 kg (Ad 2, his own story).
- No B-roll over the price, guarantee or CTA lines. Coach stays on screen there; graphics may
  sit beside/below him (price tag, CTA pill), not cover him.
- No Herbalife branding anywhere. Meta health-ad caution: no "cure", no disease claims, no
  "you are fat/old" attacks on the viewer; "body age" is a scan reading, not a diagnosis.
- Before/after photos: only the real ones from the folder, labelled as a client's own result
  only if the coach says so; no added kg numbers on them unless spoken.

## SFX pattern (measured from both reference ads)

Measured events (seconds) are in `ref1_sfx_events.json` / `ref2_sfx_events.json`.
The regular low hits every ~1.07 s in ref2 are the BGM kick, not SFX. The rule set:

| Moment | SFX (engine `sfx()` name) | Level |
|---|---|---|
| 0.0 s, the hook frame | low boom: `hit` (+ `thud` layered) | loud |
| Each transition (zoom-blur, whip, light leak, B-roll in/out) | `whoosh` (short ones `swipe`) | mid |
| Each keyword caption / graphic pop-in | `ding` (bell-like, ~6-8 kHz) or `pop`, alternate so it never repeats 3x | mid-low |
| Stacked items (badges, bonus list, 3 bullets) | paired `pop`/`ding` 0.1-0.4 s apart, one per item | mid-low |
| Big reveal / section change (every ~10-15 s) | `hit` | loud |
| ₹99 price appears | `cash` | mid |
| 1.5 s before CTA | `riser` (engine places it 1.55 s early) | mid |
| Into CTA / end card | `whoosh` | mid |
| "Click / book" button press | `tick` | low |

Density: 25-30 SFX per 55 s in the references, so aim for 18-22 in a 35-40 s ad
(one every 1.5-3 s). Keep `engine/base/audio/mix.py` levels.

## BGM

Continuous upbeat corporate/electronic bed under the voice, ~112-117 BPM, section change
around 16 s and 20 s in ref1. Use engine `bgm` mood `uplift` (or `tech`), ~115 BPM,
-33 LUFS, sidechain-ducked under the voice, as `mix.py` does. Licence-free (procedural) only.
Voice at -14 LUFS (two-pass loudnorm), then `speed.sh` 1.2x if the cut runs long.

## Look (from the reference contact sheets)

- Captions (Alex Amos style): 1-3 words at a time, centered lower third, bold condensed caps.
  Small white lead-in line above a big yellow (#FFD400) keyword line; black stroke/shadow.
  English line + Tamil line (Tamil in Noto Sans Tamil Bold, white, smaller). Keyword pops scale
  0.8 -> 1.08 -> 1.0 in 120 ms with a `ding`/`pop`.
- Graphics: 3D-ish gold number cards ("₹99", "15 MIN", "21 DAYS"), green check / red cross
  badges, profile card pop-in (coach name + "Jey Nutrition Centre"), yellow-bar name
  lower-third, animated bar/line chart for "body age vs real age", floating price tag.
- Transitions: zoom-blur, whip pan, light leak. Punch-in zooms (100% -> 112%) on emphasis
  words, at least every 3-4 s so the frame never sits still.
- CTA end: "Click the link below" pill with animated cursor, red "BOOK NOW" pill, button that
  turns to "Booked ✓", address card "Opposite SRM School, Nellikuppam Road", phone
  +91 93459 21931. Optional landing-page screen mock (login.vimanaos.com/site/body-age-reset-rs-99).
- Format: 1080x1920, 30 fps (or 60 if the engine scene needs it), H.264 high, AAC 48 k.

## Offer facts (from the scripts PDF; use only if spoken or as on-screen support for spoken lines)

₹99 Family Body Age Check: body age scan for the whole family (~15 min) + 20 min one-to-one
with Coach Muthu. Bonus 1 Family Body Age Report Card. Bonus 2 7-Day Family Plate Plan (Tamil
home food). Bonus 3 free re-check after 21 days. Shared CTA: "Just ₹99 தான். இப்பவே கீழ
இருக்குற link-ஐ click பண்ணி appointment-ஐ book பண்ணுங்க. நம்ம wellness center location —
Opposite to SRM School, Nellikuppam Road."

## Per-ad pipeline

1. Stage that take's two `_part` files, concat in the container.
2. Transcript: reuse `/mnt/project-files/coach-muthu/transcripts/` (word timing: re-run on the
   kept chunks if needed). Mark coach speech vs prompter voice (prompter audio is a different,
   thinner voice/off-axis; check by ear + energy and against the script).
3. Cut list: keep the best take of each line, drop prompter stretches, retakes, dead air.
4. Plan (copy `engine/v3-lead-quality/plan.py`), B-roll per `docs/b-roll-framework.md`,
   SFX per the table above, captions EN + TA.
5. Render (`engine/base/gfx/render.py`), mix, comp, speed. QA on stills, then one encode.
6. Deliver: `/mnt/project-files/coach-muthu/ad-N/` + Drive folder, delivery note.
   Final MP4s stay out of git; commit plan, cues, notes.
