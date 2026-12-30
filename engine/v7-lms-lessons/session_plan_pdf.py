"""Session plan PDF: how a session's lessons were planned, titled and built.
python3 session_plan_pdf.py <video dir> <out.pdf>
Reads from <video dir>: plan.json, course.json, vault_links.json (watch links), report.json (editorial notes):
  report.json = {"session": "Session 1", "recording": "Zoom recording, ...", "cuts": ["..."], "privacy": ["..."], "notes": ["..."]}
One PDF per session goes into that session's Vault folder next to its videos."""
import json, sys, os, subprocess, html
HERE = os.path.dirname(os.path.abspath(__file__)); BRAND = os.path.abspath(os.path.join(HERE, '..', '..', 'brand', 'tamil-ai-powerhouse'))
D = os.path.abspath(sys.argv[1]); out = os.path.abspath(sys.argv[2])
P = json.load(open(f'{D}/plan.json')); C = json.load(open(f'{D}/course.json'))
links = json.load(open(f'{D}/vault_links.json')) if os.path.exists(f'{D}/vault_links.json') else {}
R = json.load(open(f'{D}/report.json')) if os.path.exists(f'{D}/report.json') else {}
e = html.escape
def mmss(s): s = int(round(s)); return f'{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}' if s >= 3600 else f'{s // 60}:{s % 60:02d}'
src = P.get('src_duration', 0); kept_src = sum(L['end'] - L['start'] - sum(b - a for a, b in L['cuts']) for L in P['lessons'])
KIND = {'QUESTION': '#22D3EE', 'ANSWER': '#00C896', 'STEP': '#FFD60A', 'TIP': '#a78bfa', 'KEY': '#00C896', 'DEMO': '#fb923c'}
course = {x['lesson']: x for x in C['lessons']}

rows = ''
for L in P['lessons']:
    w = '<a href="%s">▶ Watch</a>' % e(links[str(L['n'])]) if str(L['n']) in links else ''
    rows += (f"<tr><td class=n>{L['n']:02d}</td><td><b>{e(L['title'])}</b><br><span class=g>{e(L.get('sub', ''))}</span></td>"
             f"<td>{e(course[L['n']]['duration'])}</td><td>{mmss(L['start'])}–{mmss(L['end'])}</td><td>{w}</td></tr>")
cards = []
for L in P['lessons']:
    c = course[L['n']]
    cuts = ''.join(f'<li>{mmss(a)}–{mmss(b)} ({int(b - a)} s)</li>' for a, b in L['cuts']) or '<li>None (only silences trimmed)</li>'
    cos = ''.join(f"<li><span class=k style='background:{KIND.get(x['kind'], '#ddd')}'>{x['kind']}</span> "
                  f"<span class=g>{mmss(x['t'])}</span> {e(x['text'])}{(' <span class=g>· ' + e(x['small']) + '</span>') if x.get('small') else ''}</li>"
                  for x in sorted(L['callouts'], key=lambda x: x['t']))
    link = links.get(str(L['n']))
    cards.append(f"""<div class=card><div class=hd><span class=num>{L['n']:02d}</span><div><div class=t>{e(L['title'])}</div>
<div class=m>{e(c['duration'])} · recording {mmss(L['start'])}–{mmss(L['end'])}{f' · <a href="{e(link)}">▶ Watch</a>' if link else ''}</div></div></div>
<p>{e(L.get('desc', ''))}</p><div class=two><div><h4>On-screen callouts (recording time)</h4><ul>{cos}</ul></div>
<div><h4>Removed inside this lesson</h4><ul>{cuts}</ul></div></div></div>""")

def ul(xs): return '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>' if xs else ''
doc = f'''<!doctype html><html><head><meta charset=utf-8><link rel=stylesheet href="file://{BRAND}/brand.css"><style>
body{{font-family:Mont,sans-serif;color:#111;margin:0;font-size:10pt;line-height:1.35}} a{{color:#00a37a;text-decoration:none;font-weight:700}}
.top{{background:#080A0D;color:#fff;border-radius:14px;padding:18px 22px;display:flex;align-items:center;gap:18px;margin-bottom:12px}}
.top img{{height:58px}} .top h1{{margin:0;font-weight:900;font-size:18pt}} .top .s{{color:#9fb0c0;font-weight:700;margin-top:4px}}
.sum{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}} .sum div{{background:#eefaf6;border:1px solid #bfeedd;border-radius:10px;padding:7px 11px;font-weight:700}}
h2{{font-weight:900;font-size:13pt;margin:16px 0 6px;border-left:5px solid #00C896;padding-left:8px;break-after:avoid}} h4{{margin:4px 0 2px;font-size:9.5pt}}
.flow{{display:flex;gap:6px;align-items:stretch;margin:6px 0}} .flow div{{flex:1;border:1px solid #e2e6ea;border-radius:10px;padding:7px 8px;font-size:8.8pt}}
.flow b{{display:block;font-size:9.5pt}} table{{width:100%;border-collapse:collapse;font-size:9pt}} td,th{{border-bottom:1px solid #e8ebee;padding:5px 4px;text-align:left;vertical-align:top}}
th{{background:#f4f6f8}} .n,.num{{font-weight:900}} .g{{color:#5b6773}} ul{{margin:2px 0;padding-left:16px}} li{{margin:1px 0}}
.card{{border:1px solid #e2e6ea;border-radius:12px;padding:9px 13px;margin:0 0 8px;break-inside:avoid}} .hd{{display:flex;gap:10px}}
.num{{background:#FFD60A;border-radius:8px;padding:3px 8px;font-size:12pt;height:fit-content}} .t{{font-weight:900;font-size:11.5pt}} .m{{color:#5b6773;font-weight:700;font-size:8.8pt}}
.card p{{margin:5px 0}} .two{{display:grid;grid-template-columns:2fr 1fr;gap:12px;font-size:8.8pt}} .k{{font-size:7pt;font-weight:900;border-radius:4px;padding:0 4px;color:#080A0D}}
.pb{{break-before:page}} .foot{{color:#5b6773;font-size:8.5pt;margin-top:8px}}</style></head><body>
<div class=top><img src="file://{BRAND}/logo_full.png"><div><h1>{e(C['course'])}</h1><div class=s>Session plan · how the lessons were planned, titled and built</div></div></div>
<div class=sum><div>{C['lesson_count']} lesson videos</div><div>{e(C['total_duration'])} of lessons</div><div>from a {mmss(src)} recording</div><div>{mmss(src - kept_src)} cut out + silences shortened</div><div>1920×1080 · 25 fps · −16 LUFS</div></div>

<h2>1 · The recording</h2><p>{e(R.get('recording', ''))}</p>

<h2>2 · How the lessons were planned</h2><ul>
<li><b>Listen and read first.</b> The whole recording was transcribed and checked against one screenshot per minute, so every lesson boundary sits where the topic on screen and in speech actually changes.</li>
<li><b>One lesson = one job.</b> Each lesson answers one question or teaches one step, so members can jump straight to what they need. Step-by-step parts are numbered (Step 1, Step 2 …) and live builds are numbered in order.</li>
<li><b>Titles say the outcome.</b> Every title tells the learner what they will be able to do or know after watching; the subtitle under it gives the context.</li>
<li><b>Keep the teaching, remove the waiting.</b> Only dead air, logistics and off-topic moments are removed. Nothing a member needs to follow along is cut, and nothing is added that was not said or shown.</li>
<li><b>Callouts from what was really said.</b> Key points, steps, tips and member questions are written from the transcript and the screen. No invented numbers, results or claims; no callouts over prices.</li></ul>

<h2>3 · How every lesson video is built</h2><div class=flow>
<div><b>① Intro sting · 3.2 s</b>Tamil AI Powerhouse logo animation with its own sound</div>
<div><b>② Title card · 3 s</b>Lesson number, title, subtitle, session label and length</div>
<div><b>③ The lesson</b>Clean recording, black borders cropped (never a face-only zoom), silences over 1 s shortened, voice levelled to −16 LUFS</div>
<div><b>④ Outro · 3.5 s</b>"Lesson complete" + the next lesson's title</div></div>
<p>During the lesson: a top bar with the community logo and the lesson title stays on screen, a progress bar shows how far in you are, and animated callouts (with a soft pop sound) appear at the moment each point is made:
<span class=k style="background:#00C896">KEY</span> key point · <span class=k style="background:#FFD60A">STEP</span> do this now · <span class=k style="background:#a78bfa">TIP</span> tip · <span class=k style="background:#22D3EE">QUESTION</span> member question · <span class=k style="background:#fb923c">DEMO</span> example on screen.</p>

<h2>4 · What was removed and why</h2>{ul(R.get('cuts', []))}
{('<h4>Privacy</h4>' + ul(R.get('privacy', []))) if R.get('privacy') else ''}{ul(R.get('notes', []))}

<h2 class=pb>5 · Lesson list</h2><table><tr><th>#</th><th>Lesson title</th><th>Length</th><th>From the recording</th><th></th></tr>{rows}</table>

<h2 class=pb>6 · Lesson by lesson</h2>{''.join(cards)}
<div class=foot>தமிழில் AI கற்போம் · Tamil AI Powerhouse community · Edited with the EDITING ARMY v7 LMS lesson engine</div></body></html>'''
tmp = out + '.html'; open(tmp, 'w').write(doc)
js = (f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});const p=await b.newPage();"
      f"await p.goto('file://{tmp}');await p.evaluate(()=>document.fonts.ready);await p.pdf({{path:'{out}',format:'A4',printBackground:true,"
      "displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style=\"font-size:7pt;color:#888;width:100%;text-align:center\"><span class=pageNumber></span> / <span class=totalPages></span></div>',"
      "margin:{top:'13mm',bottom:'15mm',left:'12mm',right:'12mm'}});await b.close()})()")
subprocess.run(['node', '-e', js], check=True, env={**os.environ, 'NODE_PATH': '/opt/node22/lib/node_modules'}); os.remove(tmp); print('wrote', out)
