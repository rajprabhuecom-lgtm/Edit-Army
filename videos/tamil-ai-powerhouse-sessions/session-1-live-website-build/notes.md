# Session 1 · Live Website Build — edit notes

Source: Drive folder 1ily3gu_-wE3I-8jYgWmPIBWw1JKCjWbn, file 1u-sIBvHTVbbcgeZoxnQJOqS6iEmJ4q4- (2200x1080, 25 fps, 137:40).
Result: 16 lessons, 112:31 total. Same v7 engine as Session 2 (intro sting, logo top bar, progress bar, callouts, outro, -16 LUFS).

## What was cut
- 0:00–0:52 note-taker setup; 23:38–34:07 log-in / PIN-reset troubleshooting and Claude plan purchase talk.
- 35:10–35:28 screen showing the agency's member account list (names) — privacy.
- 35:55–37:20 network drop / re-login; 43:56–48:12 one member's guided screen-share; 53:59–55:31 roll call.
- 76:58–78:03 "is my screen visible"; 96:21–96:40 a participant reading out his personal WhatsApp number — privacy.
- Plus dead air (> 1 s, −38 dB) inside every lesson.
- Pricing talk (Claude plan, VimanaOS package) got no callouts.

## Rebuild
    python3 engine/v7-lms-lessons/build.py videos/tamil-ai-powerhouse-sessions/session-1-live-website-build/plan.json <workdir>
    python3 engine/v7-lms-lessons/export.py videos/tamil-ai-powerhouse-sessions/session-1-live-website-build/plan.json <workdir>
    python3 engine/v7-lms-lessons/session_plan_pdf.py videos/tamil-ai-powerhouse-sessions/session-1-live-website-build Session1_Session_Plan.pdf
L13 was re-encoded at CRF 25 to stay under the 100 MB Vault/GitHub limit.

## Vault (Prabhuraj Primary)
Folder: TAMIL AI POWERHOUSE → Tamil AI Powerhouse Sessions → Session 1 · Live Website Build (16 videos + session plan PDF).
All 16 lesson links: vault_links.json.
Session plan PDF: https://myappz-v2.b-cdn.net/agency/64764574-3014-44ca-b24c-92f2d41894e2/sub/2d7ed384-20e3-4556-9fb3-bf8fcca9c262/vault/1610d1ea-280d-4a45-b06a-686766d71e96.pdf
