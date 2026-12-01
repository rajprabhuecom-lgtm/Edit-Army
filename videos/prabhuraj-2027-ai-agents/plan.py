"""Prabhuraj: "3 changes every business owner must prepare for in 2027" (AI agents). Selfie talking head, Tamil + English.
Source VID_20261201_032856_157_bsl.mp4 (1080x1920, 30 fps, 2:59). Engine v6-vertical-aurora (+ v6.3 AI scene set in scenes.js).
Rules (client feedback): never zoom/crop to the face; natural frame or wide head+shoulders card; lots of motion graphics;
end on CTA-only once he stops talking; 1.3x. All times are SOURCE seconds. Run: EDIT_W=/home/user/p python3 plan.py"""
import sys, os
os.environ.setdefault('EDIT_W', '/home/user/p')
sys.path.insert(0, '/home/user/Edit-Army/engine/v6-vertical-aurora')
from planlib import Plan, build

SEGS = [(0.32, 6.714), (7.149, 8.961), (9.434, 9.989), (10.382, 17.358), (17.687, 18.778), (19.048, 21.8), (22.081, 23.252),
        (23.593, 25.015), (25.285, 25.516), (25.809, 26.434), (26.976, 27.457), (27.818, 31.015), (32.171, 33.918), (34.315, 36.137),
        (36.427, 39.246), (39.625, 39.902), (40.176, 41.34), (41.666, 42.845), (43.2, 45.915), (46.326, 49.149), (49.428, 49.634),
        (50.109, 50.851), (51.176, 54.668), (55.05, 57.614), (57.898, 59.325), (59.731, 60.893), (61.238, 64.477), (64.779, 69.611),
        (70.078, 74.163), (75.129, 78.445), (78.843, 80.487), (80.819, 82.266), (82.698, 84.576), (84.883, 88.473), (89.024, 92.844),
        (93.203, 95.274), (95.612, 97.632), (97.963, 101.362), (101.692, 102.434), (102.748, 103.651), (103.933, 110.076),
        (110.468, 114.343), (114.693, 117.711), (118.081, 124.251), (124.537, 129.165), (130.337, 134.6), (134.868, 135.616),
        (136.486, 138.966), (139.245, 148.418), (148.686, 153.189), (153.5, 157.782), (158.066, 159.925), (160.282, 161.47),
        (161.827, 164.122), (164.437, 166.195), (166.531, 168.315), (168.597, 171.443), (171.893, 174.089), (174.401, 175.563),
        (175.834, 182.6)]   # last segment runs past the source end (178.9 s) -> held frame under the CTA-only end scene
P = Plan(SEGS, pre=0.05, post=0.07)

CW = {'z': 0.86, 'fdy': 100}                      # wide head+shoulders card (natural scale, never a face crop)
CARD = [(7.0, 10.1), (32.0, 34.0), (41.5, 46.0), (51.0, 54.8), (61.1, 64.6), (80.7, 88.6), (114.5, 129.3), (148.5, 160.0)]
GFX = [(2.78, 6.75, 'sc_2027'), (17.687, 21.85, 'sc_three'), (27.818, 31.05, 'sc_replace'), (55.05, 59.36, 'sc_report'),
       (89.024, 92.9, 'sc_scale'), (93.203, 101.4, 'sc_volume'), (136.486, 148.45, 'sc_ops'), (166.531, 174.1, 'sc_disrupt'),
       (178.25, 182.6, 'sc_save')]
LAY = [(a - .1, b + .1, 'nat', {'z': (1.0, 1.035) if i % 2 == 0 else (1.035, 1.0)}) for i, (a, b) in enumerate(SEGS)]
LAY += [(a, b, 'cardhi', CW) for a, b in CARD] + [(a, b, 'gfx', {}) for a, b, _ in GFX]
FX = [(0.3, 1.8, {'spot': 0.7}), (110.47, 110.8, {'zb': 0.8}), (130.34, 130.6, {'gl': 1.0}), (69.08, 69.35, {'zb': 0.8})]
for a, b, _ in GFX:
    FX.append((a, a + .01, {'wh': 1.0}))
    if b < 178: FX.append((b, b + .01, {'wh': -1.0}))
SHATTER = [27.818]

def wipes():
    out = []
    for i, (a, b, _) in enumerate(GFX):
        if a != 27.818: out.append({'k': 'wipe', 'a': a - .16, 'b': a + .2, 'dir': 1 if i % 2 == 0 else -1, 'z': 60})
        if b < 178: out.append({'k': 'wipe', 'a': b - .16, 'b': b + .2, 'dir': -1 if i % 2 == 0 else 1, 'z': 60})
    return out

G = 'glass'; T = 'pill'; K = 'kin'; CAP = 1460; CB = 1730   # CAP: caption over the shirt (natural frame); CB: caption inside the card
ITEMS = [
 # ===== HOOK =====
 {'k': K, 'a': 0.33, 'b': 2.76, 'v': '3 THINGS IN 2027', 'y': 70, 'fs': 120, 'c': '#FFD60A', 'mode': 'drop'},
 {'k': 'words', 'a': 0.33, 'b': 2.76, 'y': CAP - 40, 'w': [['IF', 0.4, 0], ['YOU', 0.68, 0], ['KNOW', 1.0, 1], ['THIS', 1.38, 0], ['…', 1.74, 0]]},
 {'k': 'sc_2027', 'a': 2.78, 'b': 6.75},
 # ===== WHY CONFIDENT =====
 {'k': K, 'a': 7.16, 'b': 10.05, 'v': 'WHY SO|CONFIDENT? 🤔', 'y': 150, 'fs': 140, 'mode': 'pop'},
 {'k': T, 'a': 7.16, 'b': 10.0, 'v': 'நான் *confident*-ஆ சொல்றேன்', 'y': CB},
 {'k': K, 'a': 10.39, 'b': 17.38, 'v': 'AI DEVELOPMENTS 🤖', 'y': 60, 'fs': 110, 'c': '#2EE59D'},
 {'k': G, 'a': 11.3, 'b': 17.38, 'y': 1380, 'rows': [{'ic': '⚡', 'lb': 'AI is *moving fast*', 'at': 11.4, 'on': 11.8}, {'ic': '🏢', 'lb': 'Running in *MY* business', 'at': 13.3, 'on': 14.0}]},
 {'k': 'tpill', 'a': 15.1, 'b': 17.38, 'v': '✅ TESTED, NOT THEORY', 'y': 330},
 # ===== 3 POINTS PREVIEW =====
 {'k': 'sc_three', 'a': 17.687, 'b': 21.85, 'at': [17.8, 18.4, 19.43]},
 {'k': K, 'a': 22.09, 'b': 23.27, 'v': 'WATCH TILL END ▶', 'y': 80, 'fs': 120, 'c': '#FFD60A', 'mode': 'pop'},
 {'k': 'tpill', 'a': 22.09, 'b': 23.27, 'v': '▶ WATCH FULLY', 'y': 330, 'prog': 1},
 # ===== FOLLOW (face kept) =====
 {'k': K, 'a': 23.6, 'b': 26.45, 'v': 'MORE LIKE THIS?', 'y': 80, 'fs': 120},
 {'k': 'followpill', 'a': 23.9, 'b': 26.45, 'v': 'Prabhuraj', 'y': 1440},
 # ===== POINT 1: DIGITAL MARKETING =====
 {'k': 'slam', 'a': 26.98, 'b': 27.8, 'v': 'POINT 01', 'y': 90, 'fs': 200},
 {'k': 'flash', 'a': 27.818, 'b': 28.1, 'c': '#FF3B30', 'o': .5},
 {'k': 'sc_replace', 'a': 27.84, 'b': 31.05, 'x': 1.2},
 {'k': G, 'a': 32.2, 'b': 33.95, 'y': 150, 'eb': 'POINT 01', 'title': 'NO DIGITAL<br>MARKETING NEEDED', 'rows': [{'ic': '📣', 'lb': 'Digital marketing', 'on': 32.6, 'off': True, 'start': True, 'strike': 33.0, 'at': 32.3}]},
 {'k': T, 'a': 32.2, 'b': 33.92, 'v': 'Digital marketing *தேவையில்ல*', 'y': CB},
 {'k': K, 'a': 34.32, 'b': 39.25, 'v': 'MARKETERS? AGENCIES?', 'y': 70, 'fs': 100},
 {'k': 'tiles', 'a': 34.4, 'b': 41.36, 'y': 1360, 'h': 300, 'v': [{'e': '🧑‍💻', 'n': 'Marketer', 'at': 34.6, 'mark': 'x', 'xat': 40.48}, {'e': '🏢', 'n': 'Agency', 'at': 36.9, 'mark': 'x', 'xat': 40.84}]},
 {'k': 'slam', 'a': 40.18, 'b': 41.36, 'v': 'IRRELEVANT', 'y': 90, 'fs': 170, 'c': '#FF5C5C'},
 {'k': G, 'a': 41.7, 'b': 45.95, 'y': 120, 'eb': 'THE REPLACEMENT', 'title': '*AI AGENTS* 🤖', 'rows': [{'ic': '🛠️', 'lb': 'We *implement* it', 'at': 43.3, 'on': 43.8}, {'ic': '🏢', 'lb': 'For *your* business', 'at': 44.6, 'on': 45.1}]},
 {'k': T, 'a': 41.7, 'b': 45.9, 'v': '*AI AGENTS* for your business', 'y': CB},
 {'k': K, 'a': 46.33, 'b': 50.86, 'v': 'EVERY BUSINESS|OWNER: KNOW THIS', 'y': 60, 'fs': 100, 'c': '#FFD60A'},
 {'k': T, 'a': 46.33, 'b': 49.15, 'v': 'Next *important* point', 'y': CAP},
 {'k': 'vs', 'a': 51.2, 'b': 54.7, 'y': 170, 'ra': 52.98, 'l': {'h': "DON'T", 'rows': ['Go to a marketer']}, 'r': {'h': 'DO', 'rows': ['Create an *AI agent*']}},
 {'k': T, 'a': 51.2, 'b': 54.66, 'v': 'Run *Meta Ads* without a marketer', 'y': CB},
 {'k': 'sc_report', 'a': 55.05, 'b': 59.36},
 {'k': K, 'a': 59.74, 'b': 60.9, 'v': 'THIS IS THE CHANGE ⚡', 'y': 80, 'fs': 110, 'c': '#2EE59D', 'mode': 'pop'},
 {'k': G, 'a': 61.25, 'b': 64.5, 'y': 160, 'eb': 'AFTER 2027', 'rows': [{'ic': '📣', 'lb': 'Digital marketing', 'at': 61.3, 'strike': 62.4, 'kind': 'x', 'on': 62.4}, {'ic': '🤖', 'lb': '*AI agent* marketing', 'at': 63.0, 'on': 63.6}]},
 {'k': T, 'a': 61.25, 'b': 64.47, 'v': 'After *2027* →', 'y': CB},
 {'k': 'words', 'a': 64.79, 'b': 69.05, 'y': CAP - 60, 'w': [['AI', 65.5, 0], ['AGENTS', 65.78, 1], ['MARKETING', 66.36, 0]]},
 {'k': 'tpill', 'a': 66.7, 'b': 69.05, 'v': '📝 NOTE THIS TERM', 'y': 330},
 {'k': K, 'a': 64.79, 'b': 69.05, 'v': 'AI AGENT|MARKETING', 'y': 50, 'fs': 120, 'c': '#2EE59D'},
 # ===== POINT 2: AI SEARCH =====
 {'k': 'slam', 'a': 69.08, 'b': 70.07, 'v': 'POINT 02', 'y': 90, 'fs': 200},
 {'k': K, 'a': 70.09, 'b': 74.18, 'v': 'AI SEARCH 🔎', 'y': 70, 'fs': 140, 'c': '#2EE59D', 'mode': 'drop'},
 {'k': T, 'a': 70.09, 'b': 74.16, 'v': 'AI searches-ல உங்க *business*', 'y': CAP},
 {'k': 'slam', 'a': 75.13, 'b': 80.5, 'v': 'VOLUME GAME', 'y': 90, 'fs': 160, 'c': '#FFD60A'},
 {'k': T, 'a': 75.13, 'b': 78.44, 'v': 'What *volume game*? 🤔', 'y': CAP},
 {'k': T, 'a': 78.85, 'b': 80.49, 'v': 'Before → *high-quality* content', 'y': CAP},
 {'k': G, 'a': 80.83, 'b': 88.5, 'y': 150, 'eb': 'BEFORE', 'title': 'QUALITY WON', 'rows': [{'ic': '🔎', 'lb': 'Google / AI *search*', 'at': 81.0, 'on': 82.7}, {'ic': '💎', 'lb': '*High-quality* content', 'at': 85.0, 'on': 86.6}, {'ic': '⏳', 'lb': 'But now…', 'kind': 'none', 'at': 88.0}]},
 {'k': T, 'a': 80.83, 'b': 88.47, 'v': 'Earlier: *quality* only', 'y': CB},
 {'k': 'sc_scale', 'a': 89.024, 'b': 92.9},
 {'k': 'sc_volume', 'a': 93.203, 'b': 101.4, 'q': 'best business near me…'},
 {'k': K, 'a': 101.7, 'b': 110.1, 'v': 'AI SEARCH = AI AGENT', 'y': 70, 'fs': 110, 'c': '#2EE59D'},
 {'k': G, 'a': 103.95, 'b': 110.1, 'y': 1380, 'rows': [{'ic': '🔎', 'lb': 'Win *AI searches*', 'at': 104.0, 'on': 105.0}, {'ic': '🤖', 'lb': 'Build an *AI agent*', 'at': 106.6, 'on': 107.5}]},
 # ===== POINT 3: OPERATIONS =====
 {'k': 'slam', 'a': 110.47, 'b': 114.35, 'v': 'POINT 03', 'y': 70, 'fs': 200},
 {'k': 'words', 'a': 110.93, 'b': 114.35, 'y': CAP - 60, 'w': [['YOUR', 111.97, 0], ['OPERATIONS', 112.55, 1]]},
 {'k': 'flash', 'a': 110.47, 'b': 110.75, 'c': '#2EE59D', 'o': .5},
 {'k': G, 'a': 114.7, 'b': 129.2, 'y': 110, 'eb': 'TODAY YOU CHECK MANUALLY', 'rows': [
   {'ic': '👥', 'lb': 'Staff *handovers*?', 'at': 115.0}, {'ic': '🎯', 'lb': 'Sales *target* hit?', 'at': 118.5},
   {'ic': '📝', 'lb': 'Manual analysis', 'at': 121.1, 'kind': 'x', 'on': 122.0, 'strike': 122.0}, {'ic': '📊', 'lb': 'Software data', 'at': 125.6, 'kind': 'x', 'on': 128.0, 'strike': 128.0}]},
 {'k': T, 'a': 114.7, 'b': 117.7, 'v': 'Staff-ஓட *handover*?', 'y': CB},
 {'k': T, 'a': 118.09, 'b': 124.25, 'v': 'Sales *target* achieve ஆச்சா?', 'y': CB},
 {'k': T, 'a': 124.55, 'b': 129.16, 'v': 'Manual-ஆ *analysis* 😩', 'y': CB},
 {'k': K, 'a': 130.35, 'b': 135.62, 'v': 'AI AGENTS|REPLACE OPERATIONS', 'y': 50, 'fs': 110, 'c': '#FFD60A', 'mode': 'drop'},
 {'k': T, 'a': 130.35, 'b': 135.6, 'v': '*AI agents* take over ⚙️', 'y': CAP},
 {'k': 'sc_ops', 'a': 136.486, 'b': 148.45, 'tr': 144.9},
 {'k': G, 'a': 148.7, 'b': 159.95, 'y': 130, 'eb': 'AI AGENTS IN OPERATIONS', 'rows': [
   {'ic': '📊', 'lb': 'Data → *operations*', 'at': 149.2, 'on': 150.4}, {'ic': '🔁', 'lb': 'Clients *come back*', 'at': 154.1, 'on': 155.5}, {'ic': '⚙️', 'lb': 'Runs *every day*', 'at': 158.3, 'on': 159.0}]},
 {'k': T, 'a': 148.7, 'b': 153.19, 'v': 'Data-வ *operations*-க்கு', 'y': CB},
 {'k': T, 'a': 153.5, 'b': 159.92, 'v': 'Clients-ஐ *திரும்ப* கொண்டு வரும்', 'y': CB},
 # ===== CLOSE =====
 {'k': K, 'a': 160.29, 'b': 164.13, 'v': 'GET READY 🚀', 'y': 80, 'fs': 160, 'c': '#2EE59D', 'mode': 'drop'},
 {'k': T, 'a': 160.29, 'b': 164.12, 'v': 'உங்க business-ஐ *ready* பண்ணுங்க', 'y': CAP},
 {'k': K, 'a': 164.44, 'b': 166.5, 'v': 'PREPARE FOR 2027', 'y': 80, 'fs': 130, 'c': '#FFD60A', 'mode': 'pop'},
 {'k': 'sc_disrupt', 'a': 166.531, 'b': 174.1, 'adv': 171.9},
 {'k': 'words', 'a': 174.41, 'b': 178.25, 'y': 120, 'w': [['SAVE', 175.26, 1], ['THIS', 175.5, 0], ['&', 175.9, 0], ['START', 176.27, 0], ['IMPLEMENTING', 176.6, 1]]},
 {'k': G, 'a': 175.85, 'b': 178.25, 'y': 1380, 'h': 300, 'body': {'k': 'btn', 'v': '🔖 SAVE THIS', 'at': 175.9}},
 {'k': 'sc_save', 'a': 178.25, 'b': 182.6},
] + wipes()
SFX = [(0.33, 'hit'), (1.0, 'pop'), (2.78, 'swoosh'), (2.9, 'boom'), (3.7, 'whoosh'), (4.4, 'riser'), (4.4, 'cash'), (4.8, 'ding'), (6.75, 'swoosh'),
       (7.16, 'pop'), (10.39, 'whoosh'), (11.8, 'toggle'), (14.0, 'toggle'), (15.1, 'pop'),
       (17.69, 'swoosh'), (17.8, 'whoosh'), (18.4, 'whoosh'), (19.43, 'thud'), (21.85, 'swoosh'), (22.09, 'pop'), (23.6, 'pop'), (25.1, 'click'), (25.2, 'ding'),
       (26.98, 'hit'), (27.818, 'glass'), (27.818, 'riser'), (29.0, 'thud'), (29.4, 'whoosh'), (30.0, 'hit'), (31.05, 'swoosh'),
       (32.6, 'toggle'), (33.0, 'thud'), (34.32, 'whoosh'), (34.6, 'pop'), (36.9, 'pop'), (40.18, 'boom'), (40.48, 'thud'), (40.84, 'thud'),
       (41.7, 'swoosh'), (43.8, 'toggle'), (45.1, 'toggle'), (46.33, 'whoosh'), (51.2, 'swoosh'), (52.98, 'pop'),
       (55.05, 'swoosh'), (55.65, 'ding'), (56.6, 'type'), (57.0, 'pop'), (57.3, 'pop'), (57.6, 'pop'), (57.9, 'pop'), (59.36, 'swoosh'), (59.74, 'hit'),
       (61.25, 'whoosh'), (62.4, 'thud'), (63.6, 'toggle'), (65.5, 'pop'), (66.7, 'pop'), (69.08, 'hit'), (70.09, 'whoosh'),
       (75.13, 'boom'), (80.83, 'swoosh'), (82.7, 'toggle'), (86.6, 'toggle'), (89.024, 'swoosh'), (89.6, 'thud'), (90.8, 'ding'), (92.9, 'swoosh'),
       (93.203, 'swoosh'), (93.5, 'type'), (94.1, 'whoosh'), (95.0, 'whoosh'), (96.0, 'riser'), (96.2, 'cash'), (101.4, 'swoosh'),
       (101.7, 'pop'), (105.0, 'toggle'), (107.5, 'toggle'), (110.47, 'hit'), (114.7, 'swoosh'), (115.0, 'pop'), (118.5, 'pop'), (122.0, 'thud'), (128.0, 'thud'),
       (130.34, 'glitch'), (130.4, 'boom'), (136.486, 'swoosh'), (138.0, 'ding'), (138.4, 'ding'), (138.8, 'ding'), (139.2, 'ding'), (144.9, 'hit'), (148.45, 'swoosh'),
       (150.4, 'toggle'), (155.5, 'toggle'), (159.0, 'toggle'), (160.29, 'whoosh'), (164.44, 'hit'), (166.531, 'glitch'), (166.6, 'boom'), (171.9, 'pop'),
       (174.41, 'pop'), (175.26, 'pop'), (175.9, 'pop'), (176.6, 'riser'), (178.25, 'swoosh'), (178.35, 'boom'), (178.9, 'pop'), (179.8, 'ding')]
MUSIC = [(0.0, 27.0, 'pulse'), (27.0, 70.0, 'tech'), (70.0, 110.4, 'pulse'), (110.4, 160.2, 'tech'), (160.2, 166.5, 'dark'), (166.5, 182.6, 'uplift')]

if __name__ == '__main__':
    build(P, LAY, [], FX, ITEMS, SFX, MUSIC, SHATTER)
