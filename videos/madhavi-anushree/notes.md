# Coach Madhavi, Anushree Wellness Center (Yelahanka) - New Year ad

- Raw clips + script: Drive folder 1P1M5ksWrE0i6x5tOQm5CXdeODVCitppC (11 clips, Kannada + English).
- v2 (21 Dec 2026): voice sync, noisereduce denoise, idle cuts, 1.15x speed.
- v3 (22 Dec 2026), client feedback on v2: text over her face, same clip shown top and bottom
  (split layout), editing pattern not liked, wanted proper B-roll and more effects.
  - Classic full-screen face only, no split. Captions at y>=1300, lower third at y>=980 (chin ~y780).
  - Engine: engine/v6-wellness-classic (9 scenes). Timeline: timeline.json (plan time, before 1.15x).
  - Zoom punch per cut, slow push, white flash in/out of B-roll, SFX per cue, BGM ducked to voice.
  - Before/after photos from v1 left out (Meta health-ad policy). Numbers on screen are only the
    ones she says (9 years, families). No B-roll over the CTA line.
- Renders (not in git): /mnt/project-files/madhavi-anushree/madhavi_anushree_ad_v3.mp4 (78.5 s).

## v3_ba (22 Dec): v3 + before/after photos
- Photos from the client's before-after.zip (files 1,12,22,29,27 of 31; women's composites with no baked numbers or third-party watermarks).
- Two `beforeafter` windows (plan time): 56.5-62.7 ("ಕೇವಲ weight loss... healthy habits") and 69.2-72.45 ("consistency and the right support"). "*Results vary from person to person" always on.
- Scripts take env vars: TL (timeline), OV (overlay dir), MIX (mix path). Timeline: timeline_ba.json.
