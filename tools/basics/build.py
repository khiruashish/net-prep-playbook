"""Writes the Basics part (the first tab) of every topic page from the .txt files in this folder.
Run: python3 tools/basics/build.py, then python3 tools/build_site.py

A block for a topic starts with "# paper/unit/topic". The next line is the opening story. Then:
w words   d diagram   @ subtopic   = meaning   ~ daily-life picture   x example
* features   + advantages   - disadvantages   > uses   ! common mistake        (";;" separates items)
A diagram is "LR a > b", "TD a > b", "cycle a > b", "tree root: a, b" or "raw line;line".
"""
import glob, html, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..')
sys.path.insert(0, os.path.join(R, 'tools'))
src = open(os.path.join(R, 'tools', 'build_site.py'), encoding='utf-8').read()
ns = {'re': re, 'html': html}
exec(re.search(r'^STRIP = .*$', src, re.M)[0] + '\n' + re.search(r'^def slug\(.*?(?=^\S)', src, re.S | re.M)[0], ns)
base = lambda h: ns['slug'](h, {})

def text(t):
    """Escape HTML outside code marks."""
    return ''.join(p if p.startswith('`') else re.sub(r'<(?=[\w/<=!-])|<$', '&lt;', p) for p in re.split(r'(`[^`]*`)', t))
items = lambda t: [text(x.strip()) for x in t.split(';;') if x.strip()]
def bullets(t):
    out = []
    for x in items(t):
        m = re.match(r'([^:`]{1,60}): (.+)', x)
        out.append(f'- **{m[1]}:** {m[2]}' if m else '- ' + x)
    return out
q = lambda s: '"' + s.strip().replace('"', "'").replace('<', '#lt;') + '"'
def diagram(d):
    kind, rest = d.split(' ', 1)
    if kind == 'raw': body = [x.strip() for x in rest.split(';')]
    elif kind == 'tree' and ' ; ' in rest:
        head, kids = rest.split(':', 1); body = ['flowchart TD', f'R[{q(head)}]']
        for i, k in enumerate(kids.split(' ; ')):
            a, b = k.split(' - ', 1); body += [f'R --> A{i}[{q(a)}]'] + [f'A{i} --> B{i}{j}[{q(c)}]' for j, c in enumerate(b.split(','))]
    elif kind == 'tree':
        head, kids = rest.split(':', 1); body = ['flowchart TD', f'R[{q(head)}]'] + [f'R --> A{i}[{q(k)}]' for i, k in enumerate(kids.split(', '))]
    else:
        n = rest.split(' > '); body = ['flowchart ' + ('TD' if kind != 'LR' else 'LR')]
        body += [f'N{i}[{q(x)}]' for i, x in enumerate(n)] + [f'N{i} --> N{i+1}' for i in range(len(n) - 1)]
        if kind == 'cycle': body.append(f'N{len(n)-1} --> N0')
    return ['```mermaid', *body, '```', '']

def render(lines, taken):
    o = ['## Basics', '', 'Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.', '', '### The idea in one minute', '', text(lines[0]), '']
    cards = 0
    for l in lines[1:]:
        k, t = l[0], l[2:].strip()
        if k == 'w':
            o += ['### Words you need first', '', '| Word | Meaning |', '|---|---|']
            o += ['| **' + ' | '.join(x.replace('|', '∣') for x in re.split(r' = ', w, maxsplit=1)).replace(' | ', '** | ', 1) + ' |' for w in items(t)] + ['']
        elif k == 'd':
            if not cards: o += ['### The whole picture', '']
            o += diagram(t)
        elif k == '@':
            cards += 1; o += ['### ' + (t if base(t) not in taken else t + ': the basics'), '']
            taken.add(base(o[-2][4:]))
        elif k == '=': o += [text(t), '']
        elif k == '~': o += ['**Picture it:** ' + text(t), '']
        elif k == 'x': o += ['**Example:** ' + text(t), '']
        elif k == '!': o += ['> **Common mistake:** ' + text(t), '']
        elif k in '*+->': o += [{'*': '**Main points**', '+': '**Advantages**', '-': '**Disadvantages and limits**', '>': '**Where it is used**'}[k], ''] + bullets(t) + ['']
        else: raise SystemExit('Unknown line: ' + l)
    return '\n'.join(o), cards

seen, total = set(), 0
for f in sorted(glob.glob(os.path.join(H, '*.txt'))):
    for block in re.split(r'^# ', open(f, encoding='utf-8').read(), flags=re.M)[1:]:
        key, *lines = [l for l in block.split('\n') if l.strip()]
        p, u, t = key.strip().split('/')
        path, = glob.glob(os.path.join(R, f'paper-{p}', f'unit-{u}', f'{t}-*.md')); assert path not in seen, path; seen.add(path)
        s = re.sub(r'^## Basics\n.*?(?=^## )', '', open(path, encoding='utf-8').read(), count=1, flags=re.S | re.M)
        bare = re.sub(r'^```.*?^```', '', s, flags=re.S | re.M)
        body, n = render(lines, {base(h) for h in re.findall(r'^#{1,6} +(.*)$', bare, re.M)}); total += n
        i = s.index('\n## Learn\n') + 1
        open(path, 'w', encoding='utf-8').write(s[:i] + body.rstrip() + '\n\n' + s[i:])
every = {p for p in glob.glob(os.path.join(R, 'paper-*', 'unit-*', '*.md'))}
print(len(seen), 'topics,', total, 'subtopics; topics without basics:', sorted(every - seen))
