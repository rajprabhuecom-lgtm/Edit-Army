# Tamil AI Powerhouse · Session 6 · Live Q&A (21 Dec 2026) → 10 LMS lessons + overview

**Source:** 70-min Zoom recording, 2200×1334, in Drive: https://drive.google.com/file/d/1WdyTMcQG6bDSVeiyTtLFmeAA9JrkInNH/view (also in the Vault folder "Session 6 Q&A"). Download it to the path in `plan.json` → `src` before rebuilding.
**Output:** 10 lessons, 54:34 total, 1920×1080 25 fps H.264, −16 LUFS, in `final/` (+ thumbnails), plus `final/L00_what-was-done.mp4` (64 s overview). Course index: `COURSE.md`, `course.json`, `course.csv`. Plan PDF: `Session6_Session_Plan.pdf`.

## Every lesson
Intro sting (3.2 s) → title card → lesson (black margins cropped per layout span, never a face crop; silences > 1 s trimmed; top bar with logo + lesson title; progress bar; callouts) → "Lesson complete / Up next" card.

## Overview video (new)
`engine/v7-lms-lessons/overview.py` builds "00 · What was done": intro sting, cover with totals, the lesson list with a frame from each lesson, how every lesson is built, what was cut, what was blurred, close. It reads `plan.json`, `manifest.json`, `report.json` and `final/`.

## Editorial cuts
Waiting at the start, members' login trouble and screen-share setup, waits while members opened files, a microphone mix-up, pauses between members, a run of repeated "so", plus silences. See `report.json`.

## Privacy
OCR scan of the source every 2 s, plus a targeted search every 1.5 s for the member's business number, → 6 blur boxes in `plan.json` → `redact`. Blurred: customer numbers on VimanaOS lead cards (L02), the member's business number inside Claude-written WhatsApp templates (L03, L04), an iPad WhatsApp chat list (L07). Every finished lesson was OCR-checked every 1.5 s; the final pass found nothing readable (L07 needed a larger box and a second render).

## Upload note
L09 is encoded at CRF 30 (`-tune stillimage`) to stay under the Vault's 100 MB video limit.

## Rebuild
```
python3 engine/v7-lms-lessons/build.py videos/tamil-ai-powerhouse-sessions/session-6-live-qa-2026-12-21/plan.json <workdir> [lesson numbers]
python3 engine/v7-lms-lessons/export.py videos/tamil-ai-powerhouse-sessions/session-6-live-qa-2026-12-21/plan.json <workdir>
python3 engine/v7-lms-lessons/session_plan_pdf.py videos/tamil-ai-powerhouse-sessions/session-6-live-qa-2026-12-21 <out.pdf>
python3 engine/v7-lms-lessons/overview.py videos/tamil-ai-powerhouse-sessions/session-6-live-qa-2026-12-21 videos/tamil-ai-powerhouse-sessions/session-6-live-qa-2026-12-21/final/L00_what-was-done.mp4 --title "Session 6 · Live Q&A (21 Dec 2026)"
```

## VimanaOS Vault (Prabhuraj Primary → Tamil AI Powerhouse Sessions → Session 6 Q&A)
Uploaded 21 Dec 2026 (public links):
- 00 What was done: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/48d40a5d-79d1-4faa-87c9-bc078a0e0021.mp4
- L01: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/f6db3dec-4594-4765-bd21-625ade9fc539.mp4
- L02: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/8aa63cc6-e1ad-4683-b97f-03a4f197186e.mp4
- L03: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/b7ffd6f8-3799-42bf-8de0-421a8a298563.mp4
- L04: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/59136564-a9de-422f-9e8a-bd92ecf2eb1c.mp4
- L05: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/3c0009e0-ecc5-44f0-b47e-260f44745df4.mp4
- L06: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/decfcc19-cae8-400e-b90c-df41d6c55af2.mp4
- L07: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/b736186f-b6de-4491-ba61-bc86996ee500.mp4
- L08: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/1194cc19-3645-41a3-b66a-004320c1a611.mp4
- L09: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/c70e1e24-d92d-4f51-8f1c-715507e1c38a.mp4
- L10: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/27e47521-3d26-4ba6-9838-87ef67b29656.mp4

Session plan PDF: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/501eed5e-884b-4a0b-b0b0-d1d527be8f50.pdf
