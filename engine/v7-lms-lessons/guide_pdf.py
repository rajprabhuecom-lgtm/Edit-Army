"""Branded lesson guide PDF: python3 guide_pdf.py <course.json> <out.pdf> [links.json]
links.json (optional): {"1": "https://...", ...} watch links per lesson number."""
import json, sys, os, subprocess, html
HERE = os.path.dirname(os.path.abspath(__file__)); BRAND = os.path.abspath(os.path.join(HERE, '..', '..', 'brand', 'tamil-ai-powerhouse'))
c = json.load(open(sys.argv[1])); out = os.path.abspath(sys.argv[2]); links = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
e = html.escape
cards = []
for x in c['lessons']:
    pts = ''.join(f'<li>{e(k)}</li>' for k in x['key_points'])
    link = links.get(str(x['lesson']))
    watch = f'<a class=w href="{e(link)}">▶ Watch lesson</a>' if link else ''
    cards.append(f'''<div class=card><div class=hd><span class=n>{x['lesson']:02d}</span><div><div class=t>{e(x['title'])}</div>
    <div class=m>{e(x['duration'])} · from the recording at {e(x['source_in'])}–{e(x['source_out'])} {watch}</div></div></div>
    <p class=d>{e(x['description'])}</p><ul>{pts}</ul></div>''')
doc = f'''<!doctype html><html><head><meta charset=utf-8><link rel=stylesheet href="file://{BRAND}/brand.css"><style>
@page{{size:A4;margin:14mm 13mm}} body{{font-family:Mont,sans-serif;color:#111;margin:0;font-size:10.5pt}}
.top{{background:#080A0D;color:#fff;border-radius:14px;padding:18px 22px;display:flex;align-items:center;gap:18px;margin-bottom:14px}}
.top img{{height:58px}} .top h1{{margin:0;font-weight:900;font-size:19pt}} .top .s{{color:#9fb0c0;font-weight:700;margin-top:4px}}
.sum{{display:flex;gap:10px;margin:0 0 12px}} .sum div{{background:#eefaf6;border:1px solid #bfeedd;border-radius:10px;padding:8px 12px;font-weight:700}}
.card{{border:1px solid #e2e6ea;border-radius:12px;padding:10px 14px;margin:0 0 9px;break-inside:avoid}}
.hd{{display:flex;gap:12px;align-items:flex-start}} .n{{background:#FFD60A;font-weight:900;border-radius:8px;padding:4px 8px;font-size:12pt}}
.t{{font-weight:900;font-size:12pt}} .m{{color:#5b6773;font-weight:700;font-size:9pt;margin-top:2px}}
.w{{color:#00a37a;text-decoration:none;margin-left:6px}} .d{{margin:6px 0 4px}} ul{{margin:0;padding-left:18px}} li{{margin:1px 0}}
.foot{{color:#5b6773;font-size:8.5pt;margin-top:8px}}</style></head><body>
<div class=top><img src="file://{BRAND}/logo_full.png"><div><h1>{e(c['course'])}</h1><div class=s>Lesson guide · watch in order, or jump to the question you need</div></div></div>
<div class=sum><div>{c['lesson_count']} lessons</div><div>{e(c['total_duration'])} total</div><div>Key points listed under each lesson</div></div>
{''.join(cards)}<div class=foot>தமிழில் AI கற்போம் · Tamil AI Powerhouse community</div></body></html>'''
tmp = out + '.html'; open(tmp, 'w').write(doc)
js = f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});const p=await b.newPage();await p.goto('file://{tmp}');await p.evaluate(()=>document.fonts.ready);await p.pdf({{path:'{out}',format:'A4',printBackground:true,margin:{{top:'14mm',bottom:'14mm',left:'13mm',right:'13mm'}}}});await b.close()}})()"
subprocess.run(['node', '-e', js], check=True, env={**os.environ, 'NODE_PATH': '/opt/node22/lib/node_modules'}); os.remove(tmp); print('wrote', out)
