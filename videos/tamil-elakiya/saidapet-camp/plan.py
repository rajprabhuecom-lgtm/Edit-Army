"""plan.py OUT.json : cut list, B-roll and captions for the Tamil Elakiya Saidapet camp post (1080x1350).
All times are seconds in the source. Word times come from a CTC speech model run on the audio, not from the captions burned into the source
(those run up to 2 s early and leave words out)."""
import json, sys
SPEED = 1.25
KEEP = [(0.58, 2.14), (2.40, 6.22), (6.39, 9.38), (9.60, 10.18), (10.44, 12.32), (12.52, 20.12), (20.24, 20.70), (21.08, 22.96), (23.66, 25.92),
        (26.74, 33.58), (34.28, 40.12), (40.46, 44.46), (45.30, 47.88), (48.18, 49.64), (50.14, 56.60), (56.74, 61.96)]
segs = []; o = 0.
for a, b in KEEP: d = round((b - a) / SPEED * 30) / 30; segs.append(dict(src=a, t0=round(o, 4), t1=round(o + d, 4))); o += d
TOTAL = round(o, 4)
def at(s):                                             # source second -> output second
    for (a, b), g in zip(KEEP, segs):
        if s < a: return g['t0']
        if s <= b: return min(g['t1'], g['t0'] + (s - a) / SPEED)
    return TOTAL
BROLL = [('confuse', 6.62, 9.60, 'எதை சாப்பிடணும், எதை avoid பண்ணணும்: man between fried food and healthy food'),
         ('camp', 17.16, 20.20, 'Nutrition Consultation Camp நடந்துட்டிருக்கு: visitors walk up to the camp stall'),
         ('meter', 26.74, 29.83, 'Diabetes management: sugar meter and a daily plan being ticked'),
         ('walk', 31.04, 34.00, 'Lifestyle guidance: morning walk in a park'),
         ('basket', 45.94, 47.90, 'Healthy food habits: vegetables and fruits drop into a basket'),
         ('map', 50.14, 51.74, 'நீங்க Saidapet-ல இருக்கீங்களா?: location pin lands on the Saidapet map')]
items = []
for n, a, b, w in BROLL:
    t0, t1 = round(at(a) * 30) / 30, round(at(b) * 30) / 30; items.append(dict(type='clip', clip=n, t0=round(t0, 4), t1=round(t1, 4), frames=round((t1 - t0) * 30), why=w))
# source shot changes and the horizontal centre of each shot (source px) for the 4:5 crop
SHOTS = [(0, 1000), (9.17, 965), (12.57, 840), (15.17, 1300), (17.17, 880), (20.07, 945), (26.33, 950), (29.83, 940), (33.77, 965), (40.07, 960), (42.03, 960),
         (45.17, 960), (47.87, 960), (49.67, 960), (51.73, 960), (56.6, 960)]
# captions: groups of (word, source second, highlight)
C = [[('வணக்கம்', .68, 0), ('Saidapet', 1.12, 1), ('மக்களே!', 1.66, 0)],
     [('Diabetes', 2.48, 1), ('இருக்கிறதுனால', 3.02, 0)], [('food', 3.70, 0), ('habits-ல', 3.94, 0), ('நிறைய', 4.48, 0)], [('restrictions', 4.84, 1), ('follow', 5.36, 0), ('பண்றீங்களா?', 5.62, 0)],
     [('என்ன', 6.46, 0), ('சாப்பிடணும்,', 6.70, 1)], [('எதை', 7.34, 0), ('avoid', 7.56, 1), ('பண்ணணும்னு', 7.86, 0)], [('confusion-ஆ', 8.26, 1), ('இருக்கா?', 8.76, 0)],
     [('அப்போ', 9.66, 0), ('இந்த', 10.52, 0), ('information', 10.84, 0)], [('உங்களுக்குத்தான்!', 11.72, 1)],
     [('New', 12.58, 0), ('Life', 13.10, 0), ('Nutritions-ல', 13.48, 0)], [('FREE', 14.64, 1), ('Diabetes', 15.34, 0), ('Awareness', 16.08, 0)],
     [('&', 16.84, 0), ('Nutrition', 17.44, 0), ('Consultation', 18.02, 0)], [('Camp', 18.76, 1), ('நடந்துட்டிருக்கு', 19.22, 0)],
     [('Hi,', 20.28, 0), ('நான்', 21.16, 0)], [('Coach', 21.68, 0), ('Tamil Ilakkiya', 22.12, 1)], [('5+', 23.72, 1), ('years', 24.54, 1), ('experience-ஓட', 24.94, 0)],
     [('Diabetes', 26.84, 0), ('management-க்கு', 27.44, 1)], [('suitable-ஆன', 28.48, 0), ('personalized', 29.34, 1)], [('nutrition', 30.12, 0), ('and', 30.82, 0), ('lifestyle', 31.04, 1)],
     [('guidance', 31.56, 0), ('provide', 32.08, 0), ('பண்ணி', 32.48, 0)], [('support', 32.84, 1), ('பண்றேன்', 33.22, 0)],
     [('Special', 34.32, 0), ('Anniversary', 35.00, 1), ('Offer!', 35.68, 1)], [('3 Days-க்கு', 36.90, 1), ('மட்டும்', 37.62, 0)], [('FREE', 38.12, 1), ('Trial', 38.46, 1), ('Offer', 38.86, 0), ('available!', 39.36, 0)],
     [('இந்த', 40.54, 0), ('offer', 40.86, 0)], [('first', 41.54, 0), ('10', 42.14, 1), ('members-க்கு', 42.38, 1)], [('மட்டும்தான்', 42.92, 0), ('available', 43.90, 0)],
     [('Healthy', 45.36, 1), ('food', 45.76, 0), ('habits', 46.02, 0)], [('and', 46.40, 0), ('lifestyle', 46.56, 0), ('changes பற்றின', 46.94, 0)], [('useful', 48.26, 0), ('guidance-உம்', 48.74, 1), ('கிடைக்கும்', 49.26, 0)],
     [('நீங்க', 50.24, 0), ('Saidapet-ல', 50.48, 1), ('இருக்கீங்களா?', 51.05, 0)], [('அப்போ', 52.24, 0), ('இந்த', 52.70, 0)], [('special', 52.94, 1), ('offer-ஐ', 53.40, 1), ('miss பண்ணாம', 53.80, 0)],
     [('கீழ', 54.88, 0), ('இருக்கிற', 55.18, 0), ('link-ஐ', 55.54, 1)], [('click', 55.92, 1), ('பண்ணி', 56.20, 0)],
     [('New', 56.82, 0), ('Life', 57.08, 0), ('Nutritions-ஓட', 57.34, 0)], [('healthy', 58.28, 0), ('lifestyle', 58.72, 0), ('journey-ஐ', 59.22, 0)], [('இன்னைக்கே', 59.84, 1), ('start', 60.28, 1), ('பண்ணுங்க!', 60.56, 0)]]
caps = []
for i, g in enumerate(C):
    t0 = at(g[0][1]) - .04; t1 = at(C[i + 1][0][1]) - .04 if i + 1 < len(C) else TOTAL; caps.append(dict(t0=round(max(0, t0), 3), t1=round(min(t1, at(g[-1][1]) + 1.5) if i + 1 < len(C) else t1, 3), words=[[w, round(at(s), 3), h] for w, s, h in g]))
# overlays that sit on the picture, away from the face: name tag, offer chips, call to action
over = [dict(type='name', t0=at(21.68), t1=at(25.9)), dict(type='offer', t0=at(34.4), t1=at(40.12), cues=[at(34.4), at(36.9), at(38.12)]), dict(type='seats', t0=at(41.5), t1=at(44.46), cues=[at(42.14)]),
        dict(type='cta', t0=at(54.88), t1=TOTAL, cues=[at(55.92)])]
ov = lambda t: any(i['t0'] - .05 <= t < i['t1'] for i in items)
zooms = [at(s) for s in (2.40, 4.84, 9.60, 10.84, 11.72, 13.48, 21.08, 23.66, 35.0, 36.9, 38.12, 41.54, 42.14, 43.9, 52.24, 53.8, 54.88, 57.0, 58.28, 59.84)]
tl = dict(speed=SPEED, total=TOTAL, segs=segs, items=items, over=over, captions=caps, shots=SHOTS, zooms=[round(z, 3) for z in zooms if not ov(z)])
json.dump(tl, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print(TOTAL, [(i['clip'], i['t0'], i['frames']) for i in items], f"B-roll {sum(i['frames'] for i in items) / 30 / TOTAL:.0%}")
