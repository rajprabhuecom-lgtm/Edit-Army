# Session 7 · AI Content Machine (29 Dec 2026): editing notes

- Source: Zoom recording, 2:15:44, 3694×1920 (Drive `video1934488640.mp4`). Cut into 12 lessons, 97:12 in total, plus a 71 s "00 · What was done" overview.
- New engine scenes used here for the first time: `learn` (What you'll learn card), `recap` (Key takeaways card) and `flow` (animated step diagram). L06 and L11 are member Q&A/demos and have no learn/recap cards.
- Privacy: OCR at 1280 px every 2 s, a 2× upscaled pass on every frame where the screen changed, and a full-resolution pass every 3 s from 35:28 on. Nine blur boxes (members' Google/Claude account emails, two business emails). The finished L05, L06, L07, L09, L10, L11 and L12 were OCR-checked again: no email or mobile number is readable.
- L01, L02 and L09–L12 are re-encoded at CRF 30 (`-tune stillimage`) to stay small; screen text stays sharp.
- Vault: staged uploads started timing out (HTTP 504) for L10 onwards; those files went up with the resumable (TUS) route, so their links are player links (iframe.mediadelivery.net) rather than CDN mp4 links.
- Render lesson by lesson (`build.py … <n>`). Never run two `build.py` jobs on the same work dir: two jobs writing the same files corrupted L09/L10 once.
