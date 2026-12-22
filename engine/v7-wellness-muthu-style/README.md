# v7-wellness-muthu-style
Coach Muthu ad look (dark-green stage, green-bordered cards, pill chips, 900-weight uppercase captions with keyword colours yellow/green/red) adapted for Kannada + English wellness ads. First used for Coach Madhavi v4.
New scenes: notjust, rows, duo, families, growth, photos (with "results vary" chip), offer, offercard. Overlays: text, badge, lower, cta, flash. Captions pop word by word on their spoken time.
Pipeline: plan.py -> tl4.json; render4.js (4 parallel chunks) -> overlay PNGs; audio4.py (Muthu SFX rules, tech->uplift BGM at -33 LUFS, ducked); comp4.py (face clips + overlays, 1.15x).
All overlays sit below the chin (y >= 870); scenes are full cutaways, never split screens.
