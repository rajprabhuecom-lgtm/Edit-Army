# Tamil AI Powerhouse · Session 3 · WhatsApp Automation Setup (10 Dec 2026) → 17 LMS lessons

**Source:** 100-min Zoom recording, 2328×1280, in Drive: https://drive.google.com/file/d/1I65szGMEVE-zhEo67NARtQc45TEYLkEt/view (download it to the path in `plan.json` → `src` before rebuilding). The speaker calls it "session 2" in the recording; it is filed as Session 3, the third recorded session in this course.
**Output:** 17 lessons, 75:38 total, 1920×1080 25 fps H.264, −16 LUFS, in `final/` (+ thumbnails). Course index: `COURSE.md`, `course.json`, `course.csv`. Plan PDF: `Session3_Session_Plan.pdf`.

## Every lesson
Intro sting (3.2 s) → title card → lesson (black margins cropped per layout span, never a face crop; silences > 1 s trimmed; top bar with logo + lesson title; progress bar; callouts with a soft pop) → "Lesson complete / Up next" card.

## Editorial cuts
3:19–3:40 audio set-up, 19:32–21:16 thank-yous and spotlight, 22:10–26:40 Facebook-login logistics, 29:20–30:36 Zoom control fumbling, plus silences. Full list in `report.json`.

## Privacy (new in this session)
Members set up their own WhatsApp numbers live, so personal data was on screen.
- **Cut:** 46:40–47:42 a member's WhatsApp number and SMS code (L08), 48:45–51:40 a VimanaOS login email and PIN-reset code (L09), 71:20–73:40 a Facebook login email and two-step screen (L12), 83:50–84:56 a business address form (L15).
- **Blurred:** every remaining phone number, email and PIN code. Found by OCR of the source every 2 s (tesseract, 2× and 3× upscale), merged into 114 boxes in `plan.json` → `redact`, plus manual boxes for the Google account chooser, the Meta WhatsApp setup page and a Claude reply listing contact details. The engine blurs these source-pixel boxes before cropping (`redact` in `engine/v7-lms-lessons/build.py`).
- **Verified:** every finished lesson was OCR-checked every 1.5 s for the known numbers and any email. The final pass found nothing.

## Rules kept
No callouts on price lines (WhatsApp charges ~15:40–16:40 and 18:29, payment amount ~67:07). No verbatim subtitles: callouts are written from the transcript and screen. `transcript_en.jsonl` is the rough machine English transcript.

## Rebuild
```
python3 engine/v7-lms-lessons/build.py videos/tamil-ai-powerhouse-sessions/session-3-whatsapp-automation-2026-12-10/plan.json <workdir> [lesson numbers]
python3 engine/v7-lms-lessons/export.py videos/tamil-ai-powerhouse-sessions/session-3-whatsapp-automation-2026-12-10/plan.json <workdir>
python3 engine/v7-lms-lessons/session_plan_pdf.py videos/tamil-ai-powerhouse-sessions/session-3-whatsapp-automation-2026-12-10 <out.pdf>
```

## VimanaOS Vault (Prabhuraj Primary → Tamil AI Powerhouse Sessions → Session 3 · WhatsApp Automation Setup)
Uploaded 10 Dec 2026 (public links):
- L01: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/74016e00-888a-4df7-84cd-75d7e90bd162.mp4
- L02: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/e1fe3cdd-f215-4db9-b319-ded6805929f5.mp4
- L03: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/1a413132-63b8-4798-92e0-45ff52ebfdc3.mp4
- L04: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/a6dc349d-3062-4a89-907e-e286a24bff14.mp4
- L05: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/f621869d-1683-47d5-aeaa-5bdaabdb6423.mp4
- L06: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/1379debc-8da3-4be3-b176-c942b818b3ab.mp4
- L07: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/aadb0464-5521-435d-9290-115bd35441ef.mp4
- L08: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/82c8e34d-a84c-460e-ad9f-14939aaffe10.mp4
- L09: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/cc4cd167-64ee-4ba3-ac68-0b7976f66cd7.mp4
- L10: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/ddbf89ea-bac1-4f18-81e9-c93d719015ff.mp4
- L11: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/9944279f-aac7-4e61-b45a-186d73768cd4.mp4
- L12: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/3705499d-546d-4f8d-88c9-157c8775682f.mp4
- L13: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/763b34c3-1e04-4267-bd69-a63620f9df76.mp4
- L14: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/c348f7e3-7a5c-479c-bf6c-8d03cec2315e.mp4
- L15: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/dad243e0-ce64-44b9-ac71-84ce085bb2bd.mp4
- L16: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/2efabe50-cb9b-4209-9286-aab11e6374b7.mp4
- L17: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/06b87f8a-5538-4879-9b68-b196858fc33c.mp4

Session plan PDF: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/346497a8-23b9-4e44-b818-d6bb01bdd45c.pdf
