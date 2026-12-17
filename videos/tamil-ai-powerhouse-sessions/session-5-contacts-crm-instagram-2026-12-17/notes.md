# Tamil AI Powerhouse · Session 5 · Contacts, CRM & Instagram Posters (17 Dec 2026) → 16 LMS lessons

**Source:** 95-min Zoom recording, 2406×1200, in Drive: https://drive.google.com/file/d/1wi5ZeJNjdXljnkyZEyybCKOsceG0XLW6/view (download it to the path in `plan.json` → `src` before rebuilding).
**Output:** 16 lessons, 88:10 total, 1920×1080 25 fps H.264, −16 LUFS, in `final/` (+ thumbnails). Course index: `COURSE.md`, `course.json`, `course.csv`. Plan PDF: `Session5_Session_Plan.pdf`.

## Every lesson
Intro sting (3.2 s) → title card → lesson (black margins cropped per layout span, never a face crop; silences > 1 s trimmed; top bar with logo + lesson title; progress bar; callouts) → "Lesson complete / Up next" card.

## Editorial cuts
Waiting at the start, a phone-connecting gap, a document-loading wait, a "type R in chat" roll call, members' login screens, a pause between topics, a stretch of numbers read out, plus silences. See `report.json`.

## Privacy
OCR scan of the source every 2 s → blur boxes in `plan.json` → `redact`, plus manual boxes for the phone's favourites list (L02) and a Chrome history dropdown with a client's email (L09). Blurred: the host's emails, SIM numbers and favourites on the phone screen (L02), customer phone-number lists (L05, L06), a login code, a client email and a WhatsApp business number (L09). The poster CTA "WhatsApp 2027 → 86818 61790" is the host's own public offer and stays visible. Every finished lesson was OCR-checked every 1.5 s; the final pass found nothing readable.

## Upload note
L08 and L13 are encoded at CRF 30 (`-tune stillimage`) to stay under the Vault's 100 MB video limit.

## Rebuild
```
python3 engine/v7-lms-lessons/build.py videos/tamil-ai-powerhouse-sessions/session-5-contacts-crm-instagram-2026-12-17/plan.json <workdir> [lesson numbers]
python3 engine/v7-lms-lessons/export.py videos/tamil-ai-powerhouse-sessions/session-5-contacts-crm-instagram-2026-12-17/plan.json <workdir>
python3 engine/v7-lms-lessons/session_plan_pdf.py videos/tamil-ai-powerhouse-sessions/session-5-contacts-crm-instagram-2026-12-17 <out.pdf>
```

## VimanaOS Vault (Prabhuraj Primary → Tamil AI Powerhouse Sessions → Session 5 · Contacts, CRM & Instagram Posters (17 Dec 2026))
Uploaded 17 Dec 2026 (public links):
- L01: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/0bcb2d97-21c5-4242-b076-369d4ecbd690.mp4
- L02: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/d2450e0f-538e-4b7d-91bd-995c4f25c25a.mp4
- L03: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/09c75115-dc50-44a7-bf34-a409da79cb70.mp4
- L04: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/adef28cd-09a3-4458-b88c-d6f92d4b7a78.mp4
- L05: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/292bb0ac-1f73-4bfa-a006-e8c732378ff4.mp4
- L06: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/463def89-d2d6-428f-a9c7-600a0461a23d.mp4
- L07: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/3d631c1b-5c00-4017-8efa-768ea77308e2.mp4
- L08: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/7350a806-2ad3-4c40-bc79-637941b566b3.mp4
- L09: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/95022815-84c3-4838-80ac-64bba8646ec2.mp4
- L10: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/6a129259-9189-4f0c-bda0-a6a63337ebc0.mp4
- L11: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/5b4e76da-5e18-432c-b9ec-aa53cb297e43.mp4
- L12: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/51dba1f4-a31f-4531-b10e-33d61136538c.mp4
- L13: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/fd9a8d2a-9a42-49e2-82a7-19df56ed5a40.mp4
- L14: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/ca06068d-fdc5-452b-a1f8-effdd9dea60c.mp4
- L15: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/2b76577c-2ec4-41bf-a20c-cd1e54487305.mp4
- L16: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/58e42038-d54e-467c-8cab-2cad02e80d36.mp4

Session plan PDF: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/0cb1b74f-fb0d-4924-b551-a501acf70cf8.pdf
