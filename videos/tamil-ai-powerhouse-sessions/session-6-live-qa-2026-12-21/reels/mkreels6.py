import json, os
S = '/tmp/claude-0/s/767102065207/scratchpad/s6/src/'
OUT = '/home/user/Edit-Army/videos/tamil-ai-powerhouse-sessions/session-6-live-qa-2026-12-21/reels/'
CAM = [700, 50, 692, 1232]                 # host speaker view, 9:16
HG, MG = [12, 360, 1084, 612], [1100, 360, 1088, 612]   # gallery: host / member tiles
SCR, HS = [4, 140, 1872, 1052], [1880, 486, 320, 180]   # desktop screen share + host tile
IPAD, HI = [4, 196, 1552, 1010], [1560, 306, 640, 360]  # iPad screen share + host tile
FACE0 = [610, 120, 880, 700]
def cam(a, b, z=(1.0, 1.06), **k): return dict({'in': a, 'out': b, 'mode': 'cam', 'crop': CAM, 'zoom': list(z), 'icrop': FACE0}, **k)
def host_inset(a, b, crop=HS, **k): return dict({'in': a, 'out': b, 'mode': 'inset', 'crop': crop, 'rect': [40, 760, 1000, 562]}, **k)
FACE = [610, 120, 880, 700]
def face(a, b, **k): return cam(a, b, (1.02, 1.1), **k)
def screen(a, b, crop, tile=HS, **k): return dict({'in': a, 'out': b, 'mode': 'screen', 'crop': crop, 'tile': tile}, **k)
def duo(a, b, **k): return dict({'in': a, 'out': b, 'mode': 'duo', 'crop': HG, 'tile': MG}, **k)
def H(t, text, dur=3.0, **k): return dict({'t': t, 'type': 'headline', 'text': text, 'dur': dur}, **k)
def Hr(r, text, dur=3.0, **k): return dict({'r': r, 'type': 'headline', 'text': text, 'dur': dur}, **k)
def Cp(t, text, dur=2.6, **k): return dict({'t': t, 'type': 'caption', 'text': text, 'dur': dur}, **k)
def Card(t, eyebrow, title, rows, dur=6.0, **k): return dict({'t': t, 'type': 'card', 'eyebrow': eyebrow, 'title': title, 'rows': rows, 'dur': dur}, **k)

R = []
def SL(t, x, d=1.6, **k): return dict({'t': t, 'type': 'slam', 'text': x, 'dur': d}, **k)
def E(t, e, d=1.8, **k): return dict({'t': t, 'type': 'emoji', 'e': e, 'dur': d}, **k)
def I(t, items, d=3.2, **k): return dict({'t': t, 'type': 'icons', 'items': items, 'dur': d}, **k)
def CH(t, name, msgs, icon='💬', d=5, **k): return dict({'t': t, 'type': 'chat', 'name': name, 'icon': icon, 'msgs': msgs, 'dur': d}, **k)
def VS(t, l, r, d=4.5, **k): return dict({'t': t, 'type': 'vs', 'left': l, 'right': r, 'dur': d}, **k)
def N(t, to, label, d=2.6, **k): return dict({'t': t, 'type': 'bignum', 'to': to, 'label': label, 'dur': d}, **k)
def ST(t, x, d=1.8, **k): return dict({'t': t, 'type': 'stamp', 'text': x, 'dur': d}, **k)

R.append(dict(id='R01', slug='proactive-ai', title='ChatGPT waits for you. A proactive AI works before you ask.',
 segs=[face(3507, 3521), cam(3256, 3289), cam(3315, 3341)],
 cues=[Hr(0.0, 'CHATGPT JUST *WAITS*', 2.4), VS(3508, ['REACTIVE', 'ChatGPT · Grok · Meta AI wait for your question'], ['PROACTIVE', 'Works *before* you ask']),
       SL(3517, 'THIS ONE _THINKS AHEAD_'),
       SL(3256, 'WHAT IS A *PROACTIVE* AGENT?', 1.8), E(3260, '🤖', 1.6, x=740, y=150), SL(3264, 'REAL EXAMPLE 👇'), SL(3266, 'BEFORE A *CLIENT* MEETING'),
       CH(3270, 'Claude · your assistant', [{'text': '📝 Meeting notes received'}, {'text': '🔌 Connectors: on', 'me': True}, {'text': 'Preparing your brief…'}], '✳️'),
       SL(3283, 'IT WORKS _WHILE YOU DON\'T_', 1.8),
       SL(3315, 'FIRST, IT *OBSERVES*'), I(3320, [['💬', 'What to *talk*'], ['❓', 'What to *ask*'], ['🔎', 'What to *research*']]),
       SL(3332, 'AND THE *MARKET*'), E(3335, '📄', 1.8, x=740, y=150), SL(3336, 'A _COLOURFUL REPORT_, READY', 1.8), SL(3339, 'BEFORE YOU EVEN *ASK*', 1.6)],
 cta={'dur': 4.5}))
R.append(dict(id='R02', slug='never-give-ai-these-3-things', title='Never give AI these 3 things.',
 segs=[face(3920, 3944), cam(3897, 3913), face(3944, 3966)],
 cues=[Hr(0.0, 'NEVER GIVE AI *THESE 3*', 2.6),
       Card(3920, 'NEVER GIVE AI', 'These 3 things', [{'icon': '💬', 'text': 'Personal WhatsApp', 'no': True, 't': 3921}, {'icon': '🏦', 'text': 'Bank details & email', 'no': True, 't': 3927}, {'icon': '🔐', 'text': 'Logins & passwords', 'no': True, 't': 3933}], 7),
       SL(3922, 'PERSONAL WHATSAPP? ~OFF~'), SL(3927, 'BANK + EMAIL? ~NEVER~'), SL(3933, 'LOGINS? ~KEEP THEM LOCAL~', 2), ST(3939, '🔒 PRIVATE', 1.8),
       SL(3897, 'AI _GROWS_ YOUR BUSINESS'), E(3900, '📈', 1.6, x=740, y=150), SL(3905, 'BUT PERSONAL DATA?'), SL(3908, 'SET A *LIMIT*'), SL(3913, 'PERSONAL ≠ BUSINESS', 1.4),
       SL(3944, 'PERSONAL = *LIMITS*'), I(3952, [['⚙️', 'Business *connectors*'], ['🤖', 'AI *agents*'], ['📈', 'More *revenue*']]), SL(3958, 'BUSINESS = _USE AI FULLY_', 1.8), SL(3962, 'THAT\'S HOW YOU *GROW*', 1.6)],
 cta={'dur': 4.5}))
R.append(dict(id='R03', slug='every-prompt-needs-3-things', title='Every prompt needs 3 things: context, role, format.',
 segs=[host_inset(1168, 1190), screen(1076, 1100, [300, 140, 1300, 1052]), host_inset(1190, 1204), host_inset(1214, 1230)],
 cues=[Hr(0.0, 'YOUR PROMPT IS MISSING *3 THINGS*', 2.6), SL(1168, 'ALL 3 _MATTER_'),
       I(1172, [['🧭', '*Context*'], ['🎭', 'Role'], ['📋', 'Format']]), SL(1174, '1 · _CONTEXT_ IS THE KEY', 1.8), SL(1184, '2 · *ROLE*'),
       SL(1077, 'ROLE: *30-YEAR* STRATEGIST', 1.8), E(1082, '🧠', 1.6, x=760, y=1230), SL(1084, 'READ EVERY *MARKETING BOOK*', 1.8), SL(1092, 'KNOWS EVERY _TACTIC_', 1.6),
       SL(1191, 'ROLE + _EXPERIENCE_'), SL(1199, 'READ THE *BOOKS*'), SL(1202, '3 · *FORMAT*'),
       Card(1214, 'THE FORMULA', 'Every prompt', [{'icon': '🧭', 'text': 'Context'}, {'icon': '🎭', 'text': 'Role'}, {'icon': '📋', 'text': '*Format*'}], 5),
       ST(1224, '100% MANDATORY', 2)],
 cta={'dur': 4.5}))
R.append(dict(id='R04', slug='your-contacts-are-a-gold-mine', title='Your contacts are a gold mine.',
 segs=[host_inset(2261, 2279), host_inset(2001, 2030), host_inset(2279, 2300)],
 cues=[Hr(0.0, 'YOUR PHONE IS A *GOLD MINE*', 2.6), ST(2266, '💰 GOLD MINE', 1.8), SL(2271, 'IT\'S _CRUCIAL_'), SL(2275, 'THE RIGHT TIME? *NEW YEAR*', 1.8),
       SL(2001, 'HOW TO WRITE IT'), CH(2005, 'WhatsApp', [{'text': 'Hi! Happy New Year 🎉'}, {'text': 'Thank you for trusting us all these years ❤️'}, {'text': 'Thank you so much! 😊', 'me': True}], '💬', 6),
       SL(2015, 'CLOSE _BUSINESS_ CONTACTS'), SL(2020, 'GREAT *RELATIONSHIPS*'), E(2024, '🤝', 1.6, x=760, y=430), SL(2028, 'FIRST MESSAGE = *CARE*', 1.6),
       SL(2279, 'DOING BUSINESS THIS *NEW YEAR*?', 1.8), SL(2283, 'CREATE AN _OFFER_'), E(2285, '🎁', 1.6, x=760, y=430), SL(2287, 'USE *AUTOMATION*', 1.6)],
 cta={'dur': 4.5}))
R.append(dict(id='R06', slug='370-contacts-loyalty-programme', title='He had 370 contacts doing nothing. Here is what we built, live.',
 segs=[screen(516, 540, [4, 300, 1300, 860]), screen(540, 580, [4, 300, 1300, 860])],
 cues=[Hr(0.0, '*370* CONTACTS DOING NOTHING?', 2.6), N(519, 370, 'CONTACTS · ONE *WHATSAPP* EACH', 2.6, y=1150),
       SL(523, 'MESSAGE _ALL OF THEM_'), SL(527, 'INVITE TO A *LOYALTY* PROGRAMME', 1.8), SL(533, 'CUSTOMERS _BUY FIRST_'),
       SL(540, 'JOINED? THEY *REFER*'), I(544, [['🎁', 'A *gift*'], ['📘', 'Free *e-book*'], ['🔁', 'Loyalty *loop*']], 3.6), SL(552, 'GIVE AN _E-BOOK_'),
       SL(558, 'SHARE *VALUE*, NOT ADS'), E(562, '🔁', 1.6, x=760, y=1230), SL(568, 'CLOSE THE _LOYALTY LOOP_', 1.8), ST(575, '⭐ MOST IMPORTANT', 1.8)],
 cta={'dur': 4.5}))
R.append(dict(id='R07', slug='new-year-pongal-whatsapp-campaigns', title='WhatsApp campaigns for New Year and Pongal, from one prompt.',
 segs=[host_inset(1275, 1292), host_inset(1229, 1270), host_inset(1292, 1303)],
 cues=[Hr(0.0, 'NEW YEAR + PONGAL *WHATSAPP* IDEAS', 2.6), E(1276, '🎉', 1.6, x=760, y=430), SL(1278, 'RECONNECT _AFTER A JOB_', 1.8), SL(1286, 'PRE-SUMMER *CHECK-UP*', 1.8),
       SL(1229, 'ALL FROM *ONE PROMPT*'), SL(1234, 'FOR YOUR _CONTACT GROUP_'),
       Card(1240, 'IDEA 1', 'Partners club', [{'icon': '🤝', 'text': 'Open a *club*'}, {'icon': '📝', 'text': 'Day 0: *thank-you* note'}, {'icon': '📄', 'text': 'Day 2: *rate card*'}], 6),
       CH(1256, 'WhatsApp', [{'text': 'Day 0 · Thank you for being with us 🙏'}, {'text': 'Day 2 · Here is our new rate card 📄'}], '💬', 4.5),
       SL(1264, 'SIMPLE. _PERSONAL._', 1.4), SL(1292, 'IDEA 4: *REFERRAL REWARD*', 1.8), E(1296, '🎁', 1.6, x=760, y=430)],
 cta={'dur': 4.5}))
R.append(dict(id='R08', slug='dont-blast-your-whatsapp-list', title="Don't send WhatsApp messages to your whole list at once.",
 segs=[host_inset(1389, 1404), host_inset(1304, 1330), host_inset(1338, 1365)],
 cues=[VS(1389, ["DON'T", 'Message the *whole list* at once'], ['DO', '10 → 15 → 20 a day'], 4.2),
       SL(1392, 'DAY 1: *10*', 1.2), SL(1394, 'DAY 2: *15*', 1.2), SL(1396, 'DAY 3: *20*', 1.4), SL(1400, 'TILL THE _WHOLE GROUP_', 1.6),
       SL(1304, 'DO THIS *FIRST*'), SL(1308, 'CREATE _WHATSAPP TEMPLATES_', 1.8), E(1310, '✍️', 1.6, x=760, y=430), SL(1312, 'REVIEW THEM *YOURSELF*'),
       SL(1321, 'PICK THE _BEST_'), SL(1326, 'AI WRITES *PERSONALLY*', 1.6),
       SL(1338, 'ADD *EMPATHY*'), I(1341, [['❤️', '*Empathy*'], ['🤗', 'Care'], ['✅', 'Meta *approval*']], 3.6), SL(1350, 'CUSTOMERS _FEEL CARED FOR_', 1.8),
       SL(1354, 'MAKE IT *BETTER*'), ST(1359, '✅ META APPROVED', 1.8), SL(1362, 'THEN _AUTOMATE_', 1.4)],
 cta={'dur': 4.5}))
R.append(dict(id='R09', slug='5425-contacts-sorted-by-claude', title='5,425 phone contacts, sorted into 16 business groups by Claude.',
 segs=[screen(1826, 1846, [380, 180, 1300, 900]), screen(1749, 1772, [380, 180, 1300, 900]), screen(1846, 1880, [380, 180, 1300, 900]), screen(1885, 1900, [380, 180, 1300, 900])],
 cues=[Hr(0.0, '*5,425* CONTACTS. ONE PROMPT.', 2.4), N(1827, 5425, 'CONTACTS · SORTED BY *CLAUDE*', 3, y=1150), SL(1836, 'ALL _ALREADY ADDED_'),
       SL(1749, 'ONE *QUESTION* TO CLAUDE', 1.8), CH(1752, 'Claude', [{'text': 'How many contacts are in VimanaOS?', 'me': True}, {'text': 'Which groups? Which CRM?', 'me': True}], '✳️', 4.5),
       SL(1771, 'GIVE ME _ALL DETAILS_', 1.4),
       SL(1847, 'INTO THE *CRM*'), N(1859, 16, 'CONTACT *GROUPS*', 2.6, y=1150), SL(1863, 'STEEL · METAL · _TRADING_', 1.8),
       SL(1877, 'UP TO *500* PER FILE', 1.6), SL(1885, 'NO BUSINESS KEYWORD? ~OUT~', 1.8), SL(1893, 'ONLY _BUSINESS_ CONTACTS', 1.8)],
 cta={'dur': 4.5}))
R.append(dict(id='R10', slug='inside-the-lms', title='Inside our LMS: weekly lessons and ready-made AI skills.',
 segs=[screen(2518, 2537, [4, 300, 1552, 900], HI), screen(2482, 2500, [4, 300, 1552, 900], HI), screen(2675, 2705, [4, 300, 1552, 900], HI)],
 cues=[Hr(0.0, 'INSIDE OUR *AI* COMMUNITY', 2.4), SL(2518, 'WEEK 3: _CONTACTS + CRM_', 1.8), SL(2524, 'EVERY WEEK = *TASKS*'), SL(2528, 'UPLOAD _CONTACTS_'), SL(2530, 'ADD THE *POSTER* SKILL', 1.6), SL(2534, 'LESSON 5 → _RESOURCES_', 1.6),
       I(2482, [['📚', 'Weekly *lessons*'], ['🧩', 'AI *skills*'], ['🎥', 'Live *Q&A*']], 3.8), SL(2490, 'LOG IN TO _THE MEMBER SITE_', 1.8),
       SL(2675, 'THEN IN CLAUDE: *PLUGINS*', 1.8), E(2680, '🧩', 1.6, x=760, y=1230), SL(2688, '_UPLOAD_ THE SKILL', 1.6), SL(2703, 'DONE ✅', 1.4)],
 cta={'dur': 4.5}))
R.append(dict(id='R11', slug='connect-your-domain-safely', title='Already have a website? Connect your domain without breaking it.',
 segs=[duo(3039, 3050), duo(2914, 2950), duo(2998, 3025)],
 cues=[Hr(0.0, 'DON\'T *BREAK* YOUR WEBSITE', 2.4), SL(3042, 'WHAT TO ~DELETE~, WHAT TO _ADD_', 2), SL(3047, 'CLAUDE *GUIDES* YOU', 1.6),
       SL(2914, 'WATCH _CLOSELY_'), SL(2920, 'CONNECTING A *DOMAIN*'), SL(2922, 'ALREADY HAVE A _WEBSITE_?', 1.8),
       Card(2929, 'DNS', 'Two records', [{'icon': '🔗', 'text': '*CNAME*'}, {'icon': '🅰️', 'text': '*A* record'}], 4.5),
       SL(2942, 'OLD SITE CONNECTED?'), ST(2947, '⚠️ CHANGE FIRST', 1.8),
       SL(2998, 'TAKE A *SCREENSHOT*'), E(3002, '📸', 1.6, x=760, y=1230), SL(3010, 'OF YOUR _DNS PAGE_', 1.6), SL(3018, 'SHOW IT TO *CLAUDE*', 1.6), SL(3020, 'CONNECT TO _VIMANAOS_', 1.8)],
 cta={'dur': 4.5}))
R.append(dict(id='R12', slug='inside-a-live-qa', title='This is what a Tamil AI Powerhouse Q&A looks like.',
 segs=[cam(4202, 4215), cam(302, 312), screen(1028, 1036, [300, 140, 1300, 1052]), screen(1143, 1156, [300, 140, 1300, 1052]),
       screen(1826, 1842, [380, 180, 1300, 900]), cam(2786, 2800), duo(3001, 3012)],
 cues=[Hr(0.0, 'THIS IS A *LIVE* AI CLASS', 2.4), SL(4206, 'LET\'S _GROW TOGETHER_'), SL(4210, 'A BIG *PROFITABLE* VENTURE', 1.6),
       SL(302, 'MEMBERS JOIN *LIVE*'), E(305, '👋', 1.4, x=740, y=150), SL(1028, 'SHARE YOUR _SCREEN_', 1.4), SL(1032, 'SPEAK YOUR *PROMPT*', 1.4),
       SL(1143, 'WE BUILD IT _WITH YOU_', 1.8), SL(1150, 'TOP 5 IDEAS, *LIVE*', 1.6), N(1830, 5425, 'CONTACTS SORTED · *LIVE*', 2.6, y=1150),
       SL(2787, 'EVERY MEMBER GETS _ANSWERS_', 1.8), SL(2794, 'NO QUESTION TOO *SMALL*', 1.6), SL(3002, 'STEP BY STEP', 1.4), SL(3008, '_EVERY WEEK_', 1.4)],
 cta={'dur': 4.5}))
R.append(dict(id='R13', slug='ai-video-with-your-face-and-voice', title='Next Thursday: AI videos with your own face and voice.',
 segs=[cam(3150, 3172), cam(3142, 3150)],
 cues=[Hr(0.0, 'AI VIDEOS WITH *YOUR FACE*', 2.4), SL(3153, 'PROPER _VIDEO FORMAT_', 1.6), E(3155, '🎬', 1.4, x=740, y=150), SL(3156, 'YOUR *FACE*', 1.2), SL(3158, 'YOUR _VOICE_', 1.2), SL(3161, 'EDITED *WITH AI*', 1.6),
       SL(3166, 'ALL IN THE _NEXT SESSION_', 1.8), ST(3170, '⏰ THIS THURSDAY', 2), SL(3142, 'TAKE IT TO THE *NEXT LEVEL*', 1.8), SL(3146, 'WITH _THESE PROGRAMMES_', 1.6)],
 cta={'dur': 4.5, 'sub': 'Join before Thursday · Link in bio'}))
R.append(dict(id='R14', slug='who-fixes-apps-built-by-ai', title='If AI builds your app, who fixes it? AI does.',
 segs=[cam(3765, 3778), cam(3966, 3990), cam(3993, 4021)],
 cues=[Hr(0.0, 'IF AI BUILDS IT, *WHO FIXES IT?*', 2.6), SL(3770, 'A MEMBER ASKED 👇', 1.4),
       SL(3966, 'BUILT WITH *AI*'), SL(3969, 'ERRORS ~LATER~?'), ST(3974, '100% AI', 1.6), SL(3977, 'BUILT WITH AI → _FIXED WITH AI_', 2), SL(3982, 'SCARY? *AT FIRST*'), SL(3986, 'IT\'S _ALREADY HERE_', 1.6),
       SL(3993, 'THE *CALCULATOR* RULE', 1.8), E(3996, '🧮', 1.6, x=740, y=150), SL(3999, 'NOBODY ~INVENTS~ ONE', 1.8), SL(4004, 'YOU JUST _USE IT_', 1.6), SL(4012, 'SAME WITH *AI*', 1.6), SL(4017, 'FOR YOUR _BUSINESS_', 1.6)],
 cta={'dur': 4.5}))

plan = json.load(open('/home/user/Edit-Army/videos/tamil-ai-powerhouse-sessions/session-6-live-qa-2026-12-21/plan.json'))
os.makedirs(OUT, exist_ok=True)
P = {'src': S + 'session.mp4', 'src16k': S + 'audio16k.wav', 'sil': '/tmp/claude-0/s/767102065207/scratchpad/reels/sil.json',
     'redact': plan['redact'] + [[3289, 3315, 0, 0, 2200, 1334]] * 0, 'reels': R}
json.dump(P, open(OUT + 'reels.json', 'w'), indent=1, ensure_ascii=False)
print(len(R), 'reels', [round(sum(s['out'] - s['in'] for s in r['segs'])) for r in R])
