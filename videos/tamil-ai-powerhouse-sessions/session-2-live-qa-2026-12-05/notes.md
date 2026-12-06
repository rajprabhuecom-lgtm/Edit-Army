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
python3 engine/v7-lms-lessons/build.py videos/tamil-ai-powerhouse-sessions/session-2-live-qa-2026-12-05/plan.json <workdir> [lesson numbers] [--preview SECONDS]
python3 engine/v7-lms-lessons/export.py videos/tamil-ai-powerhouse-sessions/session-2-live-qa-2026-12-05/plan.json <workdir>
```

## VimanaOS Vault (Prabhuraj Primary sub-account)
All 14 lessons uploaded 5 Dec 2026 (public links):
- L01: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/701288ba-33a8-4237-8ea9-56539eb4ab0d.mp4
- L02: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/96775cd0-9659-4caf-81ad-eadf01a518ee.mp4
- L03: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/c25545b2-c85e-447d-a33c-834c08f3a6c5.mp4
- L04: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/2ebe4771-e380-4178-ad57-9244aca4d96f.mp4
- L05: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/c5e7285c-058a-4834-8a9d-2b23fc43ff8f.mp4
- L06: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/996bd711-9cea-43e1-a8bb-4448341ca0c4.mp4
- L07: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/6cab222b-03da-4c55-bd20-cd350a4ebf04.mp4
- L08: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/6680e6db-b426-491b-88d3-f1974b406357.mp4
- L09: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/f4d7afc1-380c-45b4-9b8d-3026ce2660ab.mp4
- L10: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/0d3e3522-809c-4dfb-834d-64746cc98375.mp4
- L11: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/64030a0c-5097-4ba4-aba6-8ac3e8bfb6a8.mp4
- L12: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/01c219a4-ccde-41da-85df-7d51de954a0a.mp4
- L13: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/91e9b2ad-2e7a-4c15-905e-8ff0dba9fce6.mp4
- L14: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/a2ced67a-6fff-4e4f-a3df-4a812a70ae2a.mp4

Lesson guide PDF (Vault): https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/51e5c843-19e4-44de-8671-f223a1724b18.pdf

## Vault folder (6 Dec 2026)
TAMIL AI POWERHOUSE → Tamil AI Powerhouse Sessions → Session 2 · Live Q&A (5 Dec 2026); files renamed "Session 2 · LNN · <title>". The lesson guide PDF above was replaced by the session plan PDF: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/33d98861-d783-4954-a7dc-fa9d688484f7.pdf
