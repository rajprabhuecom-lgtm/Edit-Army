# Tamil AI Powerhouse Sessions

Every recorded community session has its own folder here. The layout mirrors the Vault (Prabhuraj Primary → TAMIL AI POWERHOUSE → Tamil AI Powerhouse Sessions → Session N):

| Folder | Session | Lessons | Vault folder |
|---|---|---|---|
| `session-1-live-website-build/` | Session 1 · Live Website Build | 16 · 112:31 | Session 1 · Live Website Build |
| `session-2-live-qa-2026-12-05/` | Session 2 · Live Q&A (5 Dec 2026) | 14 · 74:18 | Session 2 · Live Q&A (5 Dec 2026) |
| `session-3-whatsapp-automation-2026-12-10/` | Session 3 · WhatsApp Automation Setup (10 Dec 2026) | 17 · 75:38 | Session 3 · WhatsApp Automation Setup |
| `session-4-live-qa-2026-12-12/` | Session 4 · Live Q&A (12 Dec 2026) | 12 · 46:10 | Session 4 · Live Q&A (12 Dec 2026) |
| `session-5-contacts-crm-instagram-2026-12-17/` | Session 5 · Contacts, CRM & Instagram Posters (17 Dec 2026) | 16 · 88:10 | Session 5 · Contacts, CRM & Instagram Posters (17 Dec 2026) |
| `session-6-live-qa-2026-12-21/` | Session 6 · Live Q&A (21 Dec 2026) | 10 · 54:34 (+ overview) | Session 6 Q&A |
| `session-7-content-machine-2026-12-29/` | Session 7 · AI Content Machine (29 Dec 2026) | 12 · 97:12 (+ overview) | Session 7 · AI Content Machine |

Each session folder holds: `plan.json` (lesson cuts, titles, callouts), `report.json` (what was removed and why), `final/` (lesson MP4s + thumbnails), `course.json/csv`, `COURSE.md`, `vault_links.json`, `SessionN_Session_Plan.pdf` and `notes.md`.

## Organising rule for every new session
1. Repo: `videos/tamil-ai-powerhouse-sessions/session-<n>-<short-name>/`.
2. Vault: a `Session <n> · <name>` folder inside **Tamil AI Powerhouse Sessions**, holding only that session's lesson videos and its session plan PDF.
3. File names: `Session <n> · L<NN> · <lesson title>.mp4` and `Session <n> · 00 · Session Plan (...).pdf`, built with `engine/v7-lms-lessons/session_plan_pdf.py <session folder> <out.pdf>`.
4. Privacy: if members' phone numbers, emails, codes or addresses appear on screen, cut the login/verification parts and blur the rest with `plan.json` → `redact` (source-pixel boxes), then OCR-check the finished lessons (see Session 3 `notes.md`).
