"""Writes the Examples part of the topic pages. Run: python3 tools/examples/build.py, then python3 tools/build_site.py"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True
import core, a_boolean, b_arch, c_math, d_os, e_ds, f_db_net, g_net_ai, h_prog, i_se_gfx, j_p1, k_rest
R = os.path.join(H, '..', '..')
def esc(t):
    out = []
    for x in re.split(r'(```.*?```|`[^`]*`)', t, flags=re.S):
        out.append(x if x.startswith('`') else re.sub(r'(?<!\*)\*(?!\*)', '&#42;', x))
    return re.sub(r'\b([Aa]) (?=(8|11|18|8\d)[-× %])', r'\1n ', ''.join(out))
def ans(a):
    b = []; prev = None
    for x in a:
        if x.startswith('|'): b.append('\n' + x + '\n'); continue
        b.append('- ' + esc(x))
    return '\n'.join(b)
n = 0; idx = {}
for page, sets in core.SETS.items():
    path = os.path.join(R, 'paper-' + page + '.md'); s = open(path, encoding='utf-8').read(); s = re.sub(r'\n## Examples\n.*?(?=\n## (?!Examples))', '', s, flags=re.S)
    o = ['## Examples', '', f'Try each one on paper first, then tap **Show the working**. {len(sets)*20} examples in {len(sets)} set{"s" if len(sets) > 1 else ""}. They are original, not from past papers.', '']
    for t, intro, items in sets:
        o += [f'### 20 examples: {t}', '', intro, '']; n += 20
        for i, (q, a) in enumerate(items, 1): o += [f'**{i}.** {esc(q)}', '', '<details><summary>Show the working</summary>', '', ans(a), '', '</details>', '']
    k = next(x for x in ('\n## Exam notes\n', '\n## Practice\n') if x in s)
    s = s.replace(k, '\n' + '\n'.join(o) + k, 1); open(path, 'w', encoding='utf-8').write(s); idx[page] = (s.split('\n')[0][2:], [t for t, *_ in sets])
slug = lambda t: re.sub(r'\s', '-', re.sub(r'[^\w\s-]', '', ('20 examples: ' + t).lower()))
o = ['# Worked examples', '', '[Back to index](README.md)', '', f'{n:,} original examples in {n//20} sets, always 20 in a set. Each one has hidden working. Answers to calculated examples were worked out by code. Answers to "name the idea" examples were written by hand.', '']
for p in '12':
    o += [f'## Paper {p}', '']; u = None
    for page in sorted(k for k in idx if k[0] == p):
        k = int(page.split('/')[1][5:])
        if k != u: o += [f'### Unit {k}', '']; u = k
        o += [f'**{idx[page][0]}**', '', *[f'- [{t}](paper-{page}.md?id=SLUG{page}#{t})' for t in idx[page][1]], '']
txt = '\n'.join(o)
sys.path.insert(0, os.path.join(R, 'tools'))
src = open(os.path.join(R, 'tools', 'build_site.py'), encoding='utf-8').read(); m = re.search(r'^def slug\(.*?(?=^\S)', src, re.S | re.M); import html; ns = {'re': re, 'html': html}; exec(re.search(r'^STRIP = .*$', src, re.M)[0] + '\n' + m[0], ns)
txt = re.sub(r'SLUG([^#]*)#(.*)\)$', lambda m: ns['slug']('20 examples: ' + m[2], {}) + ')', txt, flags=re.M)
open(os.path.join(R, 'examples.md'), 'w', encoding='utf-8').write(txt); print(n, 'examples,', len(idx), 'topics')
