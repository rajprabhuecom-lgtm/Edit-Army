# Go Natural Nutrition Centre, Erode Bhavani: Meta ad (first edit, 9 Dec 2026)

**Source:** Drive folder "Balaji Manikam". It holds:
- the voiceover, `WhatsApp Audio 2026-12-08 at 11.05.53 AM.mp4` (52.7 s)
- the "Balaji Manickam Script" doc
- the "Balaji manickam bahavani centre assets" subfolder: 12 phone clips of the centre, 9 before/after photos and 4 photos of a coach in a suit

**Output:** `final/balaji_bhavani_meta_ad.mp4` (v2, with before/after photos). v1 without the photos is `final/balaji_bhavani_meta_ad_v1_no_before_after.mp4`. 1080x1920, 30 fps, 45.8 s, loudness −13.9 LUFS, peak −4.3 dBFS.

## Build

The video has no talking head. The voiceover plays over real centre footage:

1. `base.py` (engine v7) lays the client clips on the voiceover timeline:
   - It upscales each 478x850 clip to 1080x1920.
   - It adds a slow push-in or pan to every shot.
   - Shots under the guarantee, offer and CTA lines are blurred, so only the graphic shows there.
2. `plan.py` trims the 14 pauses and places the captions, scenes, effects, SFX and music. Times are in voiceover time.
3. The rest of the chain is v6 (render.js, comp.py, mix.py), then `speed.sh` speeds it up 1.15x.

To rebuild, run these from `/home/user/b`:
1. `python3 plan.py`
2. `python3 base.py`
3. render.js (4 workers)
4. `audio/mix.py`
5. `comp.py`
6. `speed.sh`

## Compliance choices

- **Before/after photos (v2, 10 Dec, at the client's request).** 8 of the client's 9 photos are used, each with its own "not typical, results may vary" line plus a "Real clients • individual results may vary" footer. They appear in two places:
  - "Idhu dhaan real transformation" (~18.5 s): Lokesh G 96→71 kg and the 91.6→71.3 kg card.
  - "1000+ members transformation support" (~26.2–28.9 s): Ravi Kiran, Beema, an unnamed client, Sashikala, Priya and the card with the Herbalife disclaimer stack up under a 1000+ counter. Not used: the skin-results card (c_4652).
  - Meta's personal-health ad policy usually rejects weight-loss before/after images. If the ad is rejected, upload `final/balaji_bhavani_meta_ad_v1_no_before_after.mp4` instead.
- **No B-roll over the money-back guarantee, the "first 10 members" offer or the CTA.** Those lines sit on a blurred centre shot under the guarantee shield, seats graphic and CTA button.
- **No invented numbers.** "5+ years", "1000+ members", "30 days" and "first 10 members" all come from the client's script and voiceover.

## Open questions for the client

1. **Coach Prabha.** The voiceover says "Ivungadhan Coach Prabha", but the folder is named Balaji Manickam and the footage shows a man presenting. The name card says "COACH PRABHA" and does not point at any person. A photo or clip of Coach Prabha would let us put her on screen at 23.6–28.7 s (final time).
2. **"3 days *facial* trial program."** Facial looks like a slip for "fitness". The captions and graphics say "3 DAYS TRIAL PROGRAM FREE". If facial is wrong, the voiceover line needs a re-record.

## Shots to make in Google Flow (optional upgrades)

Two lines have no matching footage. Right now the stairs footage and tick checklist cover them.

| Line (final time) | Prompt |
|---|---|
| "Morning tired illaama ezhundhirukanum" (~15.0–16.6 s) | Vertical 9:16, natural light. A South Indian woman in her 30s wakes up in a simple Tamil Nadu bedroom at sunrise, stretches, smiles, and gets out of bed full of energy. Warm golden window light, handheld, realistic, no text. |
| "Favourite dress confident-ah podanum" (~16.9–18.4 s) | Vertical 9:16. A South Indian woman in her 30s stands in front of a home mirror in a bright saree or salwar. She turns side to side and smiles confidently. Soft daylight, realistic, no text, no body-shaming, no before/after. |

Each shot should be 4–6 s. Once the client sends them, they slot into `BASE` in `plan.py`.

## v3 re-edit (10 Dec): client's rules

1. **Nothing may reveal Herbalife.** I audited every clip and photo:
   - Removed: class shots (Herbalife banner, celebrity poster, TV logo), shake/shelf shots (Herbalife tubs), the door shot, the coach-presenting clip.
   - Photo c_4443: cropped off the footer that names Herbalife.
   - Kept (clean): road + GO NATURAL signboard, assessment room (scale, height rod, counsellor at desk), 8 before/after photos.
2. **More transformations:**
   - 3 cards on "real transformation".
   - 5 cards on "1000+ members".
   - A wall of all 8 on "first healthy body build pannunga".
3. **No stairs footage, no random footage.** Every non-graphic shot now matches its line.
4. **About 60% real / 40% Google Flow.** Seven Flow slots (FLOW-1..7) sit in `BASE` in `plan.py` as placeholders (`'ph'`). When a clip arrives, put it in the work folder's `flow/` and change the slot to `'ai'` with the file name.

## v4 (10 Dec) — stock B-roll fills the 7 Flow slots
No Google Flow needed. Each slot now uses a free Mixkit clip (Mixkit free licence: commercial use, no attribution, no brands visible):
stairs climb → mixkit 28823 · morning, not tired → 31407 · favourite dress, confident → 52278 · energetic → 40881 ·
scale → 24849 · crash-diet tiredness → 44429 · healthy food → 43912. Real client footage and before/after photos unchanged.
Output: `final/balaji_bhavani_meta_ad_v4.mp4` (45.8 s, 1080x1920, −14 LUFS).

## v5 (10 Dec) — real coach footage on the coach line
Only change from v4: the "இவங்க தான் Coach Prabha" line (VO 27.20–30.09) now shows the coach talking to members (client clip v_1105, 9–13 s), instead of the signboard. Handheld drift is tracked so the crop stays steady; the TV logo is masked around his face and the wall posters are blurred, so no brand shows. Output: `final/balaji_bhavani_meta_ad_v5.mp4`.

## v6 (11 Dec) — client's two image swaps
- 0:11 ("NOT JUST A NUMBER", VO 13.00–15.95): desk clip → client's body-composition image as a slow pan from coach to screen.
- 0:27 ("EXCLUSIVE OFFER", VO 33.15–34.60): desk clip → client's wellness-coach image, "Nutrition Club" sign and leaf logo removed.
Image tops softly extended so faces sit below the badges. Nothing else changed. Output: `final/balaji_bhavani_meta_ad_v6.mp4`.
