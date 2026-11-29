"""Gopi Photography: 7 Meta wedding ads, 45 s each, 1080x1920. Offers/claims come from the ad brief
("Gopi Photography — Wedding Offer & Photography Plan"); package prices are the Nov 4 proposal draft (confirm with Gopi).
Footage: 5 pre-wedding films from Gopi's Drive. Times in 'clips' are source seconds in each film; item times are output seconds.
Run: python3 engine/v7-wedding-ads/build.py videos/gopi-wedding-ads/ads.py [ids] [--prev]"""
D = {'dinesh': [10, 13, 16, 19, 31, 34, 43, 52, 55, 61, 64, 70, 76, 79, 85, 91, 97, 100, 106, 109, 115, 118, 124, 127, 133, 139, 142, 148, 154, 157, 160],
     'nivash': [16, 19, 22, 31, 37, 49, 55, 58, 64, 67, 91, 97, 100, 103, 106, 109, 112, 115, 121, 124, 127, 130, 133],
     'naveen': [22, 25, 28, 31, 34, 40, 46, 49, 52, 64, 67, 82, 91, 94, 100, 112, 118, 121, 160, 166, 181, 184, 196, 199, 202],
     'praveen': [25, 28, 31, 37, 40, 43, 46, 55, 58, 67, 70, 79, 82, 85, 88, 106, 112, 118, 121, 133, 142, 148, 151, 154, 157, 160, 163, 166, 196, 202],
     'vicky': [7, 10, 16, 19, 22, 34, 37, 40, 52, 55, 58, 61, 64, 76, 79, 91, 97, 100, 118, 127, 130, 136, 139, 145, 148, 151, 160, 163, 196, 199]}
RH = [3.0, 2.4, 2.4, 3.0, 2.4, 2.4, 3.0, 3.0, 2.4, 2.4, 3.0, 2.4, 3.0, 2.4, 3.0, 2.4, 3.0, 3.0]  # cut rhythm on a 0.6 s beat (100 bpm)
def one(film, first, n=18):
    L = D[film]; step = len(L) / n; ts = [first] + [L[int(i * step)] for i in range(1, n)] + L[1::2]
    return [(film, t, RH[i % len(RH)]) for i, t in enumerate(ts)]
def mix(firsts, dur=1.8):
    out = [firsts[0] + (3.0,)]; films = list(D); k = 0
    for i in range(1, 9):
        for f in films:
            if (f, D[f][(i * 4 + films.index(f)) % len(D[f])]) != firsts[0][:2]: out.append((f, D[f][(i * 4 + films.index(f) * 3) % len(D[f])], dur if k % 3 else dur + 0.6)); k += 1
    return out
FOOT = '📞 +91 95005 15932 · Theni · Dindigul · Madurai'
def offer(a=31.2, b=38.2, foot='மாசத்துக்கு *10 premium weddings* மட்டும்', eb='YOUR FIRST STEP'):
    return [{'k': 'wipe', 'a': a - .18, 'b': a + .22, 'dir': -1}, {'k': 'offer', 'a': a, 'b': b, 'y': 760, 'foot': foot, 'eb': eb}]
def days(a, b, sub='*Written guarantee* ✓'):
    return [{'k': 'counter', 'a': a, 'b': b, 'n': 15, 'l': 'DAYS', 'y': 800, 'sub': sub}]
SFX_END = [(31.2, 'swoosh'), (31.6, 'pop'), (36.85, 'riser'), (38.4, 'boom'), (38.9, 'pop'), (39.2, 'pop'), (39.7, 'ding'), (40.1, 'pop')]

ADS = [
 {'id': 'ad1_15day_delivery', 'clips': one('dinesh', 16), 'end': {'foot': FOOT},
  'items': [{'k': 'hook', 'a': 0.1, 'b': 3.0, 'lines': ['கல்யாண photos-க்கு', '*2 மாசம்* காத்திருக்கணுமா?'], 'y': 1010},
            {'k': 'title', 'a': 3.0, 'b': 7.7, 'eb': 'GOPI PHOTOGRAPHY', 'lines': ['Wedding Films', '*Delivered in 15 Days*'], 'y': 270, 'fs': 84},
            {'k': 'cap', 'a': 3.3, 'b': 7.7, 'v': '*15 நாள்ல* உங்க கையில ✓', 'y': 1330},
            {'k': 'compare', 'a': 7.8, 'b': 15.5, 'y': 1010, 'v': [['மற்ற studios', '1–2 MONTHS', 100], ['Gopi Photography', '15 DAYS', 25]]},
            *days(15.6, 22.1),
            {'k': 'card', 'a': 22.2, 'b': 31.1, 'y': 990, 'eb': 'IN YOUR HANDS IN 15 DAYS', 'rows': [['📸', 'Candid + traditional *photos*'], ['🎬', 'Cinematic *highlight film*'], ['📖', 'Premium *album* proof']], 'step': 1.6},
            *offer()],
  'sfx': [(0.05, 'hit'), (3.0, 'swoosh'), (7.8, 'swoosh'), (9.4, 'pop'), (15.6, 'whoosh'), (16.9, 'ding'), (22.2, 'swoosh'), (22.9, 'pop'), (24.5, 'pop'), (26.1, 'pop')] + SFX_END},

 {'id': 'ad2_one_moment', 'clips': one('nivash', 19), 'end': {'foot': FOOT},
  'items': [{'k': 'hook', 'a': 0.1, 'b': 3.0, 'lines': ['இந்த *ஒரு நொடிக்காக*', 'தான் கல்யாணமே'], 'y': 1010},
            {'k': 'title', 'a': 3.0, 'b': 5.9, 'lines': ['Every Glance.'], 'y': 1150, 'fs': 110},
            {'k': 'title', 'a': 6.0, 'b': 8.9, 'lines': ['*Every Smile.*'], 'y': 1150, 'fs': 110},
            {'k': 'title', 'a': 9.0, 'b': 12.5, 'lines': ['Every Promise.'], 'y': 1150, 'fs': 110},
            {'k': 'cap', 'a': 12.6, 'b': 18.5, 'v': 'அந்த நொடி *திரும்ப வராது*', 'y': 1260, 'fs': 58},
            {'k': 'title', 'a': 12.6, 'b': 18.5, 'eb': 'GOPI PHOTOGRAPHY', 'lines': ['Your Wedding,', '*Told Like a Film*'], 'y': 270, 'fs': 88},
            {'k': 'card', 'a': 18.6, 'b': 25.1, 'y': 990, 'eb': 'WE CAPTURE IT ALL', 'rows': [['📸', '*Candid* + traditional'], ['🎬', 'Cinematic *highlight film*'], ['📖', 'Premium *album*']], 'step': 1.2},
            *days(25.2, 31.1, '15 நாள்ல உங்க கையில — *written guarantee*'), *offer()],
  'sfx': [(0.05, 'hit'), (3.0, 'whoosh'), (6.0, 'whoosh'), (9.0, 'whoosh'), (12.6, 'swoosh'), (18.6, 'swoosh'), (19.3, 'pop'), (20.5, 'pop'), (21.7, 'pop'), (25.2, 'whoosh'), (26.5, 'ding')] + SFX_END},

 {'id': 'ad3_love_story_movie', 'clips': one('naveen', 64), 'end': {'foot': FOOT}, 'mood': 'pulse',
  'items': [{'k': 'viewfinder', 'a': 3.0, 'b': 25.1, 'bar': 150},
            {'k': 'hook', 'a': 0.1, 'b': 3.0, 'lines': ['இது wedding video இல்ல —', 'உங்க *love story*-யோட movie'], 'y': 1010, 'fs': 80},
            {'k': 'title', 'a': 3.2, 'b': 8.9, 'eb': 'A GOPI PHOTOGRAPHY FILM', 'lines': ['Your', '*Love Story*'], 'y': 1080, 'fs': 130},
            {'k': 'cap', 'a': 9.0, 'b': 13.1, 'v': 'Coverage இல்ல — *short-film* style storytelling', 'y': 1300, 'fs': 46},
            {'k': 'card', 'a': 13.2, 'b': 25.1, 'y': 900, 'eb': 'SHOT LIKE CINEMA', 'rows': [['🎞️', '*Short-film* style story'], ['🚁', 'Licensed *drone* coverage'], ['🎥', '*Cinematic* cameras'], ['✂️', '*In-house* editing team']], 'step': 2.2},
            *days(25.2, 31.1, 'உங்க movie — *15 நாள்ல* ready'), *offer()],
  'sfx': [(0.05, 'hit'), (3.0, 'swoosh'), (3.3, 'type'), (9.0, 'pop'), (13.2, 'swoosh'), (13.9, 'pop'), (16.1, 'pop'), (18.3, 'pop'), (20.5, 'pop'), (25.2, 'whoosh'), (26.5, 'ding')] + SFX_END},

 {'id': 'ad4_parents_pride', 'clips': one('praveen', 37), 'end': {'foot': FOOT},
  'items': [{'k': 'hook', 'a': 0.1, 'b': 3.0, 'lines': ['அப்பா அம்மா *பெருமைப்படுற*', 'மாதிரி ஒரு wedding film'], 'y': 1010, 'fs': 80},
            {'k': 'title', 'a': 3.0, 'b': 7.7, 'eb': 'GOPI PHOTOGRAPHY · THENI', 'lines': ['A Film Your Family', '*Will Be Proud Of*'], 'y': 270, 'fs': 78},
            {'k': 'cap', 'a': 3.3, 'b': 7.7, 'v': 'உங்க பிள்ளைங்க கல்யாணம் — *வாழ்நாள் நினைவு*', 'y': 1320, 'fs': 46},
            {'k': 'card', 'a': 7.8, 'b': 19.1, 'y': 900, 'eb': 'WHY FAMILIES TRUST GOPI', 'rows': [['📅', 'Shooting weddings *since 2020*'], ['🎉', '*10–20 events* every month'], ['✂️', '*Own* editing & album team'], ['📝', '15-day delivery *in writing*']], 'step': 2.2},
            *days(19.2, 25.1, 'Contract-லயே எழுதி தர்றோம் — *15 நாள்*'),
            {'k': 'steps', 'a': 25.2, 'b': 31.1, 'y': 900, 'eb': 'SIMPLE FOR YOUR FAMILY', 'step': 1.2, 'v': [['Free consultation', 'date check + written quote'], ['Wedding days', 'photo, video & drone crew'], ['15 days', 'photos, film & album proof']]},
            *offer(foot='தேனி · திண்டுக்கல் · மதுரை *families-க்காக*')],
  'sfx': [(0.05, 'hit'), (3.0, 'swoosh'), (7.8, 'swoosh'), (8.5, 'pop'), (10.7, 'pop'), (12.9, 'pop'), (15.1, 'pop'), (19.2, 'whoosh'), (20.5, 'ding'), (25.2, 'swoosh'), (25.6, 'pop'), (26.8, 'pop'), (28.0, 'pop')] + SFX_END},

 {'id': 'ad5_royal_package', 'clips': one('vicky', 19), 'end': {'foot': FOOT, 'line': '*ROYAL* · MOST CHOSEN PACKAGE'},
  'items': [{'k': 'hook', 'a': 0.1, 'b': 3.0, 'lines': ['உங்க கல்யாணம் —', 'ஒரு *movie* மாதிரி'], 'y': 1010},
            {'k': 'title', 'a': 3.0, 'b': 7.7, 'eb': 'GOPI PHOTOGRAPHY PRESENTS', 'lines': ['The Royal', '*Wedding Package*'], 'y': 1060, 'fs': 100},
            {'k': 'package', 'a': 7.8, 'b': 24.5, 'y': 640, 'eb': 'MOST FAMILIES CHOOSE', 'name': 'Royal', 'price': 2.25,
             'rows': [['📸', '*Candid* + traditional coverage'], ['🎬', 'Highlight *film* + premium album'], ['💑', '*Pre-wedding* cinematic shoot'], ['🚁', 'Licensed *drone* coverage'], ['🗓️', '*Two-day* event coverage']]},
            *days(24.6, 31.1, 'எல்லாமே *15 நாள்ல* — written guarantee'), *offer(foot='Free *written quote* for your wedding')],
  'sfx': [(0.05, 'hit'), (3.0, 'swoosh'), (7.8, 'swoosh'), (8.3, 'cash'), (9.0, 'pop'), (9.55, 'pop'), (10.1, 'pop'), (10.65, 'pop'), (11.2, 'pop'), (24.6, 'whoosh'), (25.9, 'ding')] + SFX_END},

 {'id': 'ad6_only_10_weddings', 'clips': mix([('praveen', 37)], 1.8), 'end': {'foot': FOOT, 'btn': 'CHECK YOUR DATE'}, 'mood': 'pulse',
  'items': [{'k': 'hook', 'a': 0.1, 'b': 3.0, 'lines': ['மாசத்துக்கு *10 premium*', 'weddings மட்டும்'], 'y': 1010},
            {'k': 'title', 'a': 3.0, 'b': 7.7, 'eb': 'GOPI PHOTOGRAPHY', 'lines': ['Only 10 Premium', '*Weddings a Month*'], 'y': 270, 'fs': 84},
            {'k': 'cap', 'a': 3.3, 'b': 7.7, 'v': 'உங்க date *free-ஆ* இருக்கா?', 'y': 1330, 'fs': 58},
            {'k': 'calendar', 'a': 7.8, 'b': 17.9, 'y': 800, 'eb': 'PREMIUM WEDDINGS · PER MONTH', 'foot': 'Dates *fill fast* — உங்க date check பண்ணுங்க'},
            {'k': 'card', 'a': 18.0, 'b': 25.1, 'y': 990, 'eb': 'WHY ONLY 10?', 'title': 'ஒவ்வொரு wedding-க்கும் *full attention*', 'tfs': 48, 'rows': [['✂️', '*Own* editing & album team'], ['🚁', 'Licensed *drone* + cinema cameras']], 'step': 1.8},
            *days(25.2, 31.1), *offer(foot='உங்க date *free-ஆ* னு check பண்ணுவோம்', eb='CHECK YOUR DATE')],
  'sfx': [(0.05, 'hit'), (3.0, 'swoosh'), (7.8, 'swoosh')] + [(8.4 + i * .28, 'tick') for i in range(10)] + [(11.3, 'ding'), (18.0, 'swoosh'), (19.0, 'pop'), (20.8, 'pop'), (25.2, 'whoosh'), (26.5, 'ding')] + SFX_END},

 {'id': 'ad7_three_steps', 'clips': mix([('dinesh', 16)], 2.4), 'end': {'foot': FOOT},
  'items': [{'k': 'hook', 'a': 0.1, 'b': 3.0, 'lines': ['உங்க கல்யாணம், *film* மாதிரி —', 'வெறும் *3 steps*-ல'], 'y': 1010, 'fs': 82},
            {'k': 'title', 'a': 3.0, 'b': 7.7, 'eb': 'GOPI PHOTOGRAPHY', 'lines': ['From First Call', '*To Film in Hand*'], 'y': 270, 'fs': 84},
            {'k': 'steps', 'a': 7.8, 'b': 19.1, 'y': 880, 'step': 3.0, 'v': [['Free Wedding Story Consultation', 'date check · events · written quote'], ['We film your wedding', 'photo, video & licensed drone crew'], ['Delivered in 15 days', 'photos · highlight film · album proof']]},
            *days(19.2, 25.1),
            {'k': 'card', 'a': 25.2, 'b': 31.1, 'y': 990, 'eb': 'ALL DONE IN-HOUSE', 'rows': [['✂️', '*Own* editing team'], ['📖', '*Own* album design team'], ['🚫', 'Nothing *outsourced*']], 'step': 1.2},
            *offer()],
  'sfx': [(0.05, 'hit'), (3.0, 'swoosh'), (7.8, 'swoosh'), (8.2, 'pop'), (11.2, 'pop'), (14.2, 'pop'), (14.6, 'ding'), (19.2, 'whoosh'), (20.5, 'ding'), (25.2, 'swoosh'), (25.9, 'pop'), (27.1, 'pop'), (28.3, 'pop')] + SFX_END},
]
