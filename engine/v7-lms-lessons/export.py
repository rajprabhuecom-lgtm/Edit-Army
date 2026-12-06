"""LMS export: python3 export.py <plan.json> <workdir>  ->  course.json, course.csv, COURSE.md next to plan.json"""
import json, os, sys, csv
P = json.load(open(sys.argv[1])); W = sys.argv[2]; D = os.path.dirname(os.path.abspath(sys.argv[1]))
man = json.load(open(os.path.join(W, 'manifest.json')))
def mmss(s): s = int(round(s)); return f'{s // 60}:{s % 60:02d}'
lessons = []
for L in P['lessons']:
    m = man.get(str(L['n']))
    if not m: continue
    lessons.append({'lesson': L['n'], 'title': L['title'], 'subtitle': L.get('sub', ''), 'description': L.get('desc', ''),
                    'file': m['file'], 'thumbnail': m['thumbnail'], 'duration': mmss(m['duration_s']), 'duration_s': m['duration_s'],
                    'source_in': mmss(L['start']), 'source_out': mmss(L['end']), 'key_points': m['callouts']})
course = {'course': P['course'], 'source_video': P.get('drive_source', ''), 'lesson_count': len(lessons),
          'total_duration': mmss(sum(x['duration_s'] for x in lessons)), 'lessons': lessons}
json.dump(course, open(os.path.join(D, 'course.json'), 'w'), indent=1, ensure_ascii=False)
with open(os.path.join(D, 'course.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['lesson', 'title', 'description', 'duration', 'file', 'thumbnail', 'source_in', 'source_out', 'key_points'])
    for x in lessons: w.writerow([x['lesson'], x['title'], x['description'], x['duration'], x['file'], x['thumbnail'], x['source_in'], x['source_out'], ' | '.join(x['key_points'])])
md = [f"# {P['course']}", '', f"{len(lessons)} lessons · {course['total_duration']} total · cut from the full {mmss(P.get('src_duration', 5514.6))} recording", '',
      '| # | Lesson | Length | From the recording |', '|---|---|---|---|']
md += [f"| {x['lesson']:02d} | **{x['title']}**<br>{x['description']} | {x['duration']} | {x['source_in']}–{x['source_out']} |" for x in lessons]
md += ['', '## Key points per lesson', '']
for x in lessons: md += [f"### {x['lesson']:02d}. {x['title']}", ''] + [f'- {k}' for k in x['key_points']] + ['']
open(os.path.join(D, 'COURSE.md'), 'w').write('\n'.join(md))
print('exported', len(lessons), 'lessons,', course['total_duration'])
