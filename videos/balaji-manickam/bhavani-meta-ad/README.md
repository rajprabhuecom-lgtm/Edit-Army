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
