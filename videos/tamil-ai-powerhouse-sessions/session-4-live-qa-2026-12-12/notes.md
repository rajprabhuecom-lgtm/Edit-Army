# Tamil AI Powerhouse · Session 4 · Live Q&A (12 Dec 2026) → 12 LMS lessons

**Source:** 52-min Zoom recording, 1920×1080, in Drive: https://drive.google.com/file/d/1OZ-OhdvUxtbZh7EgxzETmBHmiZJQzHWt/view (download it to the path in `plan.json` → `src` before rebuilding).
**Output:** 12 lessons, 46:10 total, 1920×1080 25 fps H.264, −16 LUFS, in `final/` (+ thumbnails). Course index: `COURSE.md`, `course.json`, `course.csv`. Plan PDF: `Session4_Session_Plan.pdf`.

## Every lesson
Intro sting (3.2 s) → title card → lesson (black margins cropped per layout span, never a face crop; silences > 1 s trimmed; top bar with logo + lesson title; progress bar; callouts with a soft pop) → "Lesson complete / Up next" card.

## Editorial cuts
3:08–4:05 waiting for members, 21:02–22:01 a side talk about programme pricing and adverts, 26:25–27:20 a confused stretch while a site loaded, 41:53–42:25 repeated "okay", plus silences. See `report.json`.

## Privacy
OCR scan of the source every 2 s (tesseract, 3× upscale) → 19 blur boxes in `plan.json` → `redact`, including manual boxes over a member's website preview that shows a business phone number (L06). Blurred: a member's connected WhatsApp number (L02), number strings on VimanaOS screens (L07), the website preview (L06) and an email typed at a login screen (L10). Every finished lesson was OCR-checked every 1.5 s; the final pass found nothing.

## Upload note
L06 is encoded at CRF 30 (`-tune stillimage`, 27 MB) because the Vault upload gateway cuts off at about 60 s and uploads ran at 0.4–0.7 MB/s that evening. On-screen text stays sharp.

## Rebuild
```
python3 engine/v7-lms-lessons/build.py videos/tamil-ai-powerhouse-sessions/session-4-live-qa-2026-12-12/plan.json <workdir> [lesson numbers]
python3 engine/v7-lms-lessons/export.py videos/tamil-ai-powerhouse-sessions/session-4-live-qa-2026-12-12/plan.json <workdir>
python3 engine/v7-lms-lessons/session_plan_pdf.py videos/tamil-ai-powerhouse-sessions/session-4-live-qa-2026-12-12 <out.pdf>
```

## VimanaOS Vault (Prabhuraj Primary → Tamil AI Powerhouse Sessions → Session 4 · Live Q&A (12 Dec 2026))
Uploaded 12 Dec 2026 (public links):
- L01: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/0d392b82-767d-4c3f-8b5d-3dcbe9c7ae78.mp4
- L02: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/12ad6b93-061b-447b-8bc7-4c94d1311967.mp4
- L03: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/b33a6508-e994-4f04-8fbf-37df7661ff46.mp4
- L04: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/5300045b-19e2-4f9e-b6f2-c0980bff3a6f.mp4
- L05: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/491877b7-6123-4491-a0c2-0cdc9d947073.mp4
- L06: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/18c28cdc-5f3d-4bcd-a76f-9ef654469d43.mp4
- L07: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/426687c4-c0cd-439d-9755-ae3192cb20fd.mp4
- L08: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/038f0ca6-f102-453b-913f-a4d9c3a80324.mp4
- L09: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/37e556c4-78b2-47b9-baf0-56450ddeba7e.mp4
- L10: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/2477d4df-834a-4bcb-84b5-42eaf75e4c29.mp4
- L11: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/e846aece-fb69-43eb-bece-5c6edc21d740.mp4
- L12: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/d830390e-d300-4234-94b3-b3990843a2e9.mp4

Session plan PDF: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/fa4862e5-c422-40cf-8e9f-0b568ee72e53.pdf
