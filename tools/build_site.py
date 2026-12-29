#!/usr/bin/env python3
"""Rebuild the menu (assets/nav.js) and the search data (assets/search.json).

Run it from anywhere after you add, rename or edit a page:
    python3 tools/build_site.py
It needs only Python 3 and changes no Markdown file.
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
read = lambda p: open(p, encoding='utf-8').read()
title = lambda p: re.search(r'^# +(.*)', read(p), re.M)[1].strip()
url = lambda p: '/' + p[:-3]

papers = []
for p in (1, 2):
    units = []
    for f in sorted(glob.glob(f'paper-{p}/[0-9][0-9]-*.md')):
        n = int(os.path.basename(f)[:2])
        topics = []
        for t in sorted(glob.glob(f'paper-{p}/unit-{n:02d}/*.md')):
            topics.append([title(t), url(t), len(re.findall(r'^\*\*Q\d+\.\*\*', read(t), re.M))])
        units.append({'n': n, 't': re.sub(r'^Unit \d+: ', '', title(f)), 'p': url(f), 'topics': topics})
    papers.append({'t': f'Paper {p}', 'p': f'/paper-{p}/README', 'units': units})

def group(*pages):
    return [[t or title(p), url(p)] for p, t in pages]

sessions = [(f, None) for f in glob.glob('previous-papers/sessions/*.md')]
def when(f):
    y = int(re.search(r'\d{4}', f)[0])
    m = [i for i, w in enumerate(('june', 'july', 'september', 'november', 'december')) if w in f.split('/')[-1]][0]
    return (y, m, f)
sessions = [(f, title(f).split(':')[0]) for f, _ in sorted(sessions, key=lambda x: when(x[0]), reverse=True)]
official = [(f, title(f).split(':')[0].replace(' Computer Science', '')) for f in sorted(glob.glob('previous-papers/*-paper-[0-9].md'), key=lambda f: (-int(re.search(r'\d{4}', f)[0]), f[-4]))]

sections = [
    {'t': 'Tests', 'g': [['', group(('mock-tests/README.md', 'All tests'), ('mock-tests/mock-test-1.md', 'Mock test 1'), ('mock-tests/mock-test-2.md', 'Mock test 2'), ('mock-tests/mock-test-3.md', 'Mock test 3: Paper 2 only'))]]},
    {'t': 'Past papers', 'g': [
        ['', group(('previous-papers/README.md', 'Papers and official links'), ('previous-papers/most-asked-topics.md', 'Most asked topics'), ('previous-papers/questions-by-lesson.md', 'Questions by topic'))],
        ['Explained answers', group(*official)],
        ['Question to topic, by session', group(*sessions)]]},
    {'t': 'Revise', 'g': [['', group(('revision/formula-sheet.md', 'Formula sheet'), ('revision/important-facts.md', 'Important facts'))]]},
    {'t': 'Plan', 'g': [['', group(('exam-guide.md', 'Exam guide'), ('study-plan.md', 'Study plan'), ('syllabus/README.md', 'Syllabus'), ('progress-tracker.md', 'Tracker to print'))]]},
]
with open('assets/nav.js', 'w', encoding='utf-8') as f:
    f.write('// Made by tools/build_site.py. Do not edit by hand.\nwindow.NAV = ' + json.dumps({'papers': papers, 'sections': sections}, ensure_ascii=False, separators=(',', ':')) + ';\n')

# ---- search: one entry for each heading, with the same ids that the site gives its headings
STRIP = re.compile('[\u2000-\u206f\u2e00-\u2e7f\\\\\'!"#$%&()*+,./:;<=>?@\\[\\]^`{|}~]')
def slug(s, seen):
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = html.escape(s, quote=True).replace('&#x27;', '&#39;')
    s = re.sub(r'[*`]', '', s).replace('\\', '').strip()
    s = re.sub(r'[A-Z]+', lambda m: m[0].lower(), s)
    s = re.sub(r'-+', '-', re.sub(r'\s', '-', STRIP.sub('', s)))
    s = re.sub(r'^(\d)', r'_\1', s)
    seen[s] = seen.get(s, -1) + 1
    return s + (f'-{seen[s]}' if seen[s] else '')

def plain(t):
    t = re.sub(r'```mermaid.*?```', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>|^\|[-| :]+\|$', ' ', t, flags=re.M)
    t = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', t)
    return re.sub(r'\s+', ' ', re.sub(r'[*`|#>]|\\(?=\W)', ' ', t)).strip()

entries = []
pages = [u['p'] for q in papers for u in q['units']] + [t[1] for q in papers for u in q['units'] for t in u['topics']]
pages += [x[1] for s in sections for g in s['g'] for x in g[1]]
for page in pages:
    if '/sessions/' in page or page.endswith('questions-by-lesson'): continue
    seen, fence, cur, part = {}, False, None, ''
    head = title(page[1:] + '.md')
    for line in read(page[1:] + '.md').split('\n') + ['# end']:
        if line.startswith('```'): fence = not fence
        m = None if fence else re.match(r'(#{1,6}) +(.*)', line)
        if not m:
            if cur: cur[4].append(line)
            continue
        if cur:
            cur[4] = plain('\n'.join(cur[4]))
            if cur[4] or not cur[1]: entries.append(cur)
        lv, h = len(m[1]), m[2]
        if lv == 2: part = plain(h)
        cur = [head, '' if lv == 1 else plain(h), page + ('' if lv == 1 else '?id=' + slug(h, seen)), '' if lv < 3 else part, []]
        if lv == 1: slug(h, seen)
with open('assets/search.json', 'w', encoding='utf-8') as f:
    json.dump(entries, f, ensure_ascii=False, separators=(',', ':'))
print(len(pages), 'pages in the menu,', len(entries), 'search entries,', os.path.getsize('assets/search.json') // 1024, 'KB')
