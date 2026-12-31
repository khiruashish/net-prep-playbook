#!/usr/bin/env python3
"""Rebuild the menu (assets/nav.js), the search data (assets/search.json) and the
question pages (questions/), which collect the questions of every topic page.

Run it from anywhere after you add, rename or edit a page:
    python3 tools/build_site.py
It needs only Python 3. Change a question in its topic page, never in questions/.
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

# ---- questions/: all practice questions of a unit, in topic order
def practice(path):
    part = re.search(r'^## Practice\n(.*?)(?=^## |\Z)', read(path), re.M | re.S)[1]
    q = re.search(r'^### Questions\n(.*)', part, re.M | re.S)
    return q[1].split('previous-year questions.\n', 1)[-1].strip() if q else ''

os.makedirs('questions', exist_ok=True)
for old in glob.glob('questions/*.md'): os.remove(old)
qgroups, index = [], []
for p, paper in enumerate(papers, 1):
    rows, menu = [], []
    for u in paper['units']:
        out, n = [], 0
        for i, (name, link, count) in enumerate(u['topics'], 1):
            first = n + 1
            def number(m):
                global N
                N += 1
                return f'**Q{N}.**'
            N = n
            body = re.sub(r'^\*\*Q\d+\.\*\*', number, practice(link[1:] + '.md'), flags=re.M).replace('](../../', '](../')
            n = N
            out.append(f'## {i}. {name}\n\n[Read this topic](..{link}.md) before you try questions {first} to {n}.\n\n{body}\n')
        f = f'questions/paper-{p}-unit-{u["n"]:02d}.md'
        with open(f, 'w', encoding='utf-8') as h:
            h.write(f'# Paper {p}, Unit {u["n"]} questions: {u["t"]}\n\n[All question pages](README.md)\n\n'
                    f'{n} original practice questions, topic by topic in syllabus order. They are not previous-year questions. '
                    f'Then take the [25-question unit test](..{u["p"]}.md?id=unit-test).\n\n' + '\n'.join(out))
        rows.append(f'| [{u["n"]}. {u["t"]}]({os.path.basename(f)}) | {len(u["topics"])} | {n} | [25 questions](..{u["p"]}.md?id=unit-test) |')
        menu.append([f'{u["n"]}. {u["t"]}', url(f)])
    qgroups.append([paper['t'], menu])
    index.append(f'## Paper {p}\n\n| Unit | Topics | Questions | Unit test |\n|---|---|---|---|\n' + '\n'.join(rows) + '\n')
with open('questions/README.md', 'w', encoding='utf-8') as h:
    h.write('# Questions by unit and topic\n\nEach page has all practice questions of one unit, topic by topic in syllabus order. '
            'The same questions are on the topic pages, and your answers are shared between the two.\n\n'
            '**From class:** [57 class questions on digital logic, registers and memory](../class-questions.md), with slide numbers.\n\n'
            'For past papers, open [past papers by year](../previous-papers/README.md).\n\n' + '\n'.join(index))

# ---- videos/: one page for each unit lesson, played by assets/lesson.js (data made by tools/videos/script.py)
films, chapters = [json.loads(read(f)) for f in sorted(glob.glob('videos/data/p*.json'))], {}
for v in films:
    v['f'] = f = 'videos/' + ('paper-1-' if v['paper'] == 1 else '') + f'unit-{v["n"]:02d}'; v['len'] = sum(t['min'] for t in v['topics'])
    for i, t in enumerate(v['topics'], 1): chapters[t['p']] = [url(f + '.md'), i, t['min']]
    with open(f + '.md', 'w', encoding='utf-8') as h:
        h.write(f'# Video: Paper {v["paper"]}, Unit {v["n"]}, {v["name"]}\n\n[All videos](README.md)\n\nAbout {v["len"]} minutes, {len(v["topics"])} topics, from zero. Press Play, or choose a topic below.\n\n'
                f'<div class="lesson" data-src="videos/data/p{v["paper"]}-{v["n"]:02d}.json"></div>\n\n'
                '## Topics in this video\n\n' + ''.join(f'{i}. [{t["t"]}](..{url(f + ".md")}.md?topic={i}) {t["min"]} min · [read the page](..{t["p"]}.md)\n' for i, t in enumerate(v['topics'], 1)) +
                '\nYour own device speaks the words, so the voice differs from one device to another. Choose another one under **Voice**. The words come from the **Basics** part of each topic.\n')
with open('videos/README.md', 'w', encoding='utf-8') as h:
    h.write('# Videos\n\nOne video lesson for each unit, topic by topic. Every subtopic is explained from zero, with pictures and captions. Your own device speaks the words.\n\n')
    for p in (1, 2):
        fs = [v for v in films if v['paper'] == p]
        h.write(f'## Paper {p}\n\n| Unit | Topics | Length |\n|---|---|---|\n' + ''.join(f'| [{v["n"]}. {v["name"]}]({v["f"][7:]}.md) | {len(v["topics"])} | about {v["len"]} min |\n' for v in fs) + f'\nTogether about {sum(v["len"] for v in fs) / 60:.1f} hours.\n\n')
    h.write('## For a better voice\n\n- Open the site in **Chrome**, **Edge** or **Safari**.\n- Under **Voice**, try the ones that say Indian English first.\n- On a computer, the voices marked "Natural" in Edge are often the smoothest.\n- No voice on your device? The lesson still plays, with captions to read.\n')

def group(*pages):
    return [[t or title(p), url(p)] for p, t in pages]

years = [(f, None) for f in sorted(glob.glob('previous-papers/20[0-9][0-9].md'), reverse=True)]
years = [(f, os.path.basename(f)[:4]) for f, _ in years]
def when(f):
    m = [i for i, w in enumerate(('june', 'july', 'september', 'november', 'december')) if os.path.basename(f).startswith(w)][0]
    return (int(re.search(r'\d{4}', f)[0]), m, f)
drills = [(f, title(f).split(': practice')[0]) for f in sorted(glob.glob('previous-papers/practice/*.md'), key=when, reverse=True)]
official = [(f, title(f).split(':')[0].replace(' Computer Science', '')) for f in sorted(glob.glob('previous-papers/*-paper-[0-9].md'), key=lambda f: (-int(re.search(r'\d{4}', f)[0]), f[-4]))]

sections = [
    {'t': 'Questions', 'g': [['', group(('questions/README.md', 'All question pages'), ('class-questions.md', 'Class questions: digital logic'))]] + qgroups},
    {'t': 'Tests', 'g': [['', group(('mock-tests/README.md', 'All tests'), ('mock-tests/mock-test-1.md', 'Mock test 1'), ('mock-tests/mock-test-2.md', 'Mock test 2'), ('mock-tests/mock-test-3.md', 'Mock test 3: Paper 2 only'))]]},
    {'t': 'Past papers', 'g': [
        ['', group(('previous-papers/README.md', 'Papers and official links'), ('previous-papers/most-asked-topics.md', 'Most asked topics'))],
        ['Year by year', group(*years)],
        ['Practice papers', group(*drills)],
        ['Explained answers', group(*official)]]},
    {'t': 'Revise', 'g': [['', group(('revision/formula-sheet.md', 'Formula sheet'), ('revision/important-facts.md', 'Important facts'))]]},
    {'t': 'Plan', 'g': [['', group(('examples.md', 'Worked examples'), ('exam-guide.md', 'Exam guide'), ('study-plan.md', 'Study plan'), ('syllabus/README.md', 'Syllabus'), ('progress-tracker.md', 'Tracker to print'))]]},
]
sections.insert(0, {'t': 'Videos', 'g': [['', group(('videos/README.md', 'All videos'))]] + [[f'Paper {p}', [[f'{v["n"]}. {v["name"]}', '/' + v['f']] for v in films if v['paper'] == p]] for p in (1, 2)]})
with open('assets/nav.js', 'w', encoding='utf-8') as f:
    f.write('// Made by tools/build_site.py. Do not edit by hand.\nwindow.NAV = ' + json.dumps({'papers': papers, 'sections': sections, 'videos': chapters}, ensure_ascii=False, separators=(',', ':')) + ';\n')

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
    if page.startswith(('/questions/paper-', '/previous-papers/practice/', '/previous-papers/20')): continue  # copies of questions that are in the topic pages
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
            if cur[3] in ('Basics', 'Examples'): cur[4] = cur[4][:220]  # keeps the search file small
            if cur[4] or not cur[1]: entries.append(cur)
        lv, h = len(m[1]), m[2]
        if lv == 2: part = plain(h)
        cur = [head, '' if lv == 1 else plain(h), page + ('' if lv == 1 else '?id=' + slug(h, seen)), '' if lv < 3 else part, []]
        if lv == 1: slug(h, seen)
with open('assets/search.json', 'w', encoding='utf-8') as f:
    json.dump(entries, f, ensure_ascii=False, separators=(',', ':'))
print(len(pages), 'pages in the menu,', len(entries), 'search entries,', os.path.getsize('assets/search.json') // 1024, 'KB')
