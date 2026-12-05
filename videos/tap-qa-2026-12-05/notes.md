# Tamil AI Powerhouse · Live Q&A · 5 Dec 2026 → 14 LMS lessons

**Source:** 92-min Zoom recording, 2704×1516, 25 fps, in Drive: https://drive.google.com/file/d/13HNPNhveFkHrIzq4cY7C6k5hWV1J1c91/view (download it to the path in `plan.json` → `src` before rebuilding).
**Output:** 14 lessons, 74:18 total, 1920×1080 25 fps H.264, −16 LUFS, in `final/` (+ thumbnails). Course index: `COURSE.md`, `course.json`, `course.csv`.
**Drive folder (index sheet, logo, intro):** https://drive.google.com/drive/folders/1oRyId01Aw1hjuBOUNRdMn2OUWxLFUyYq. The MP4s are only in git, because Drive uploads from Claude are capped at 10 MB.

## Every lesson
Intro sting (3.2 s, `brand/tamil-ai-powerhouse/`) → title card → lesson (black margins cropped per layout span, never a face crop; silences > 1 s trimmed to 0.6 s; top bar with logo + lesson title; progress bar; key-point callouts with a soft pop) → "Lesson complete / Up next" card.

## Editorial cuts
Screen-share fumbling and page loading (L02 7:29–9:09), the volunteer search (15:12–18:17), two community-promotion asides inside the WordPress answer (20:01–21:16, 22:59–24:02), the domain-demo loading wait (77:35–78:25), the side greeting (89:00–89:45) and the post-goodbye thank-yous.

## Subtitles
No verbatim burned-in subtitles: Whisper large-v3-turbo produced garbled Tamil script on screen-share audio and its English output repeats or mistranslates lines. Callouts are written from the transcript and the screen instead. `transcript_en.jsonl` is the machine English transcript (rough; for search only).

## Rebuild
```
python3 engine/v7-lms-lessons/build.py videos/tap-qa-2026-12-05/plan.json <workdir> [lesson numbers] [--preview SECONDS]
python3 engine/v7-lms-lessons/export.py videos/tap-qa-2026-12-05/plan.json <workdir>
```
