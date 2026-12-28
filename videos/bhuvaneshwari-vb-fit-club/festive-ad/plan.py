"""plan.py OUT.json : cut list, scenes and captions for the Bhuvaneshwari (VB FIT CLUB) festive season ad, 1080x1920.
All times are seconds in the source. Word times come from a CTC speech model. Captions are Tanglish, as in the client's script, but follow
what she says on camera: she rewords the script, so the script text word for word would not match her voice."""
import json, sys
SPEED = 1.2
KEEP = [(2.02, 5.10), (5.42, 7.80), (8.10, 10.33), (10.56, 13.33), (13.56, 16.36), (16.60, 18.98), (19.24, 21.70), (21.98, 23.36), (23.56, 26.20), (26.42, 29.14),
        (29.44, 32.30), (33.22, 34.26), (34.48, 35.82), (36.02, 38.20), (38.46, 40.52), (40.78, 43.68), (44.16, 45.28), (45.76, 47.95)]
END = 2.4                                              # end card, seconds
segs = []; o = 0.
for a, b in KEEP: d = round((b - a) / SPEED * 30) / 30; segs.append(dict(src=a, t0=round(o, 4), t1=round(o + d, 4))); o += d
TALK = round(o, 4); TOTAL = round(o + END, 4)
def at(s):                                             # source second -> output second
    for (a, b), g in zip(KEEP, segs):
        if s < a: return g['t0']
        if s <= b: return min(g['t1'], g['t0'] + (s - a) / SPEED)
    return TALK
SCENES = [('later', 8.90, 13.33, 'goal fix panreenga, aana start panna mattum postpone: calendar turns 2024, 2025, 2026 and the goal is stamped LATER each time'),
          ('steps', 15.10, 18.98, 'fitness goal-a nokki oru step eduthu veinga: climbing the steps towards the GOAL flag'),
          ('consult', 21.98, 26.20, '14 years-ah people-ku, right eating habit, nutrition: her own consultation footage'),
          ('photos', 26.42, 32.30, 'healthy-a fit-a ideal weight-la irukkuradhu: before / after photos supplied by the client')]
items = []
for n, a, b, w in SCENES:
    t0, t1 = round(at(a) * 30) / 30, round(at(b) * 30) / 30; items.append(dict(clip=n, t0=round(t0, 4), t1=round(t1, 4), frames=round((t1 - t0) * 30), why=w))
C = [[('Indha', 2.10, 0), ('festive', 2.32, 1), ('season-la', 2.78, 1), ('irundhu', 3.10, 0)], [('change', 3.44, 1), ('aaganum-nu', 3.72, 0)], [('wait', 4.06, 1), ('pannittu', 4.30, 0), ('irukkeengala?', 4.58, 0)],
     [('Unga', 5.52, 0), ('fitness', 5.80, 1), ('goal-ah', 6.24, 1)], [('innikke', 6.54, 0), ('start', 6.98, 1), ('pannunga!', 7.30, 0)],
     [('Ovvoru', 8.20, 0), ('varushamum', 8.60, 1)], [('goal', 9.08, 1), ('fix', 9.34, 0), ('panreenga…', 9.62, 0)],
     [('aana', 10.64, 0), ('adha', 10.85, 0), ('start', 11.02, 1), ('panna', 11.32, 0)], [('mattum', 11.60, 0), ('postpone', 11.92, 1)], [('pannittu', 12.44, 0), ('irukkeenga!', 12.84, 0)],
     [('Indha', 13.64, 0), ('time', 13.98, 0), ('resolution', 14.32, 1)], [('edukkuradhoda', 14.90, 0), ('mattum', 15.44, 0), ('illaama,', 15.80, 0)],
     [('unga', 16.66, 0), ('fitness', 16.92, 1), ('goal-ai', 17.30, 1), ('nokki', 17.62, 0)], [('oru', 17.92, 0), ('step', 18.08, 1), ('eduthu', 18.36, 0), ('veinga!', 18.62, 0)],
     [('Hi,', 19.30, 0), ('naan', 19.62, 0)], [('Bhuvaneshwari', 19.88, 1), ('Vinodh', 20.40, 1)], [('VB', 20.74, 1), ('FIT', 21.06, 1), ('CLUB-la', 21.28, 1)],
     [('14', 22.02, 1), ('years-ah', 22.40, 1), ('people-ku', 22.78, 0)], [('right', 23.62, 0), ('eating', 23.88, 1), ('habit', 24.22, 1), ('moolamaavum,', 24.50, 0)], [('nutrition', 25.08, 1), ('moolamaavum', 25.60, 0)],
     [('eppadi', 26.48, 0), ('healthy-ah,', 26.86, 1), ('fit-ah', 27.40, 1)], [('ideal', 28.02, 0), ('weight-la', 28.36, 1), ('irukkuradhu-nu', 28.66, 0)], [('personalise', 29.50, 1), ('panni', 30.04, 0)],
     [('step-by-step', 30.38, 1), ('guidance', 31.04, 1)], [('kuduthuttu', 31.62, 0), ('irukken', 31.94, 0)],
     [('Indha', 33.30, 0), ('New', 33.55, 1), ('Year-kulla', 33.80, 1)], [('ungaloda', 34.54, 0), ('fitness', 34.96, 1), ('journey-ah', 35.38, 0)], [('engaloda', 36.08, 0), ('VB', 36.52, 1), ('FIT', 36.70, 1), ('CLUB-oda', 36.92, 1)], [('start', 37.44, 1), ('pannunga!', 37.72, 0)],
     [('Keezha', 38.52, 0), ('irukkura', 38.76, 0), ('link-la', 39.04, 1)], [('register', 39.52, 1), ('pannikkonga!', 39.96, 0)], [('Online,', 40.90, 1), ('offline', 41.48, 1), ('registration', 41.96, 0)], [('complete', 42.64, 1), ('pannikkonga!', 43.02, 0)],
     [('Yosichitte', 44.24, 1), ('illaama,', 44.80, 0)], [('unga', 45.84, 0), ('health-ai', 46.12, 1), ('nokki', 46.55, 0)], [('oru', 46.94, 0), ('step', 47.10, 1), ('eduthu', 47.36, 0), ('veinga!', 47.60, 0)]]
caps = []
for i, g in enumerate(C):
    t0 = max(0, at(g[0][1]) - .04); t1 = at(C[i + 1][0][1]) - .04 if i + 1 < len(C) else TALK
    caps.append(dict(t0=round(t0, 3), t1=round(t1, 3), words=[[w, round(at(s), 3), h] for w, s, h in g]))
over = [dict(type='head', t0=0, t1=round(at(8.70), 3)), dict(type='name', t0=round(at(19.62), 3), t1=round(at(21.70), 3)), dict(type='years', t0=round(at(22.02), 3), t1=round(at(26.20), 3)),
        dict(type='newyear', t0=round(at(33.30), 3), t1=round(at(38.20), 3)), dict(type='cta', t0=round(at(38.52), 3), t1=TALK), dict(type='offer', t0=round(at(40.90), 3), t1=TALK), dict(type='end', t0=TALK, t1=TOTAL)]
inside = lambda t: any(i['t0'] - .05 <= t < i['t1'] for i in items)
zooms = [at(s) for s in (3.44, 5.42, 6.98, 8.10, 13.56, 14.32, 19.24, 20.74, 33.22, 34.48, 36.02, 37.44, 38.46, 39.52, 40.78, 42.64, 44.16, 45.76, 47.10)]
tl = dict(speed=SPEED, total=TOTAL, talk=TALK, segs=segs, items=items, over=over, captions=caps, zooms=[round(z, 3) for z in zooms if not inside(z)], consult=[[5.0, 35, 1.0, .42], [19.3, 65, 1.0, .5]], flash=[round(at(s), 3) for s in (5.42, 33.22, 38.46)])
json.dump(tl, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print(TALK, TOTAL, [(i['clip'], i['t0'], i['frames']) for i in items], f"cutaways {sum(i['frames'] for i in items) / 30 / TOTAL:.0%}")
