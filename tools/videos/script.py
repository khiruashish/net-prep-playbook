"""Turns the Basics text of a Paper 2 unit (tools/basics/*.txt) into slides and spoken lines.
speak() writes signs and short forms as words, because the voice cannot read them."""
import glob, os, re, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..')

WORDS = set('''AND OR NOT NAND NOR IN OUT IS IF THEN BY TO ADD PUSH POP SELECT DELETE FROM CREATE INSERT GRANT DROP CHAR KEY WHERE GROUP HAVING COUNT
UPDATE COMMIT ALTER DECIMAL DATE TRUNCATE PRIMARY FOREIGN UNIQUE CHECK DEFAULT INTO SET REVOKE EXPLAIN ORDER SCAN LOOK FIRST FOLLOW NULL RAM ROM RAID LAN WAN MAN
RISC CISC PERT ZIP JADE STRIPS YARN CAP SACK UNIX MINIX TELNET SOLID SIM FAT ACID MUX OWL WAP RAD ARM ACK COCOMO CAT START ARE A I GEO MEO LEO LOOP END'''.split())
SAY = {'SaaS': 'software as a service', 'PaaS': 'platform as a service', 'IaaS': 'infrastructure as a service', 'XOR': 'ex-or', 'XNOR': 'ex-nor', 'CMOS': 'see-moss', 'DRAM': 'dee-ram', 'SRAM': 'ess-ram', 'ASCII': 'askey', 'JPEG': 'jay-peg', 'JSON': 'jason', 'OLAP': 'oh-lap',
       'NoSQL': 'no S Q L', 'NOSQL': 'no S Q L', 'NewSQL': 'new S Q L', 'VARCHAR': 'var-char', 'INT': 'int', 'DBSCAN': 'D B scan', 'SPARQL': 'sparkle', 'CIDR': 'cider', 'MESI': 'messy', 'MYCIN': 'my-sin',
       'ATRANS': 'A-trans', 'MODI': 'moddy', 'MoSCoW': 'moscow', 'PSPACE': 'P space', 'EXPTIME': 'exp time', 'I/O': 'input output', 'TCP/IP': 'T C P, I P', 'OSPF': 'O S P F', 'POP3': 'pop 3', 'IMAP': 'eye-map',
       'Dijkstra': 'Dike-stra', 'Bezier': 'bezzy-ay', 'Euler': 'oiler', 'Eulerian': 'oilerian', 'Boyce-Codd': 'Boyce Cod', 'Codd': 'Cod', "Codd's": "Cod's", 'Huffman': 'Huffman', 'Bresenham': 'Brezen-ham',
       'ifstream': 'I F stream', 'ofstream': 'O F stream', 'cin': 'see-in', 'cout': 'see-out', 'argc': 'arg C', 'argv': 'arg V', 'mod': 'mod', 'vs': 'versus', 'bps': 'bits per second', 'Mbps': 'megabits per second',
       'Hz': 'hertz', 'ns': 'nanoseconds', 'ms': 'milliseconds', 'km': 'kilometres', 'KB': 'kilobytes', 'MB': 'megabytes', 'GB': 'gigabytes', 'gcd': 'G C D', 'chmod': 'ch-mod', 'inode': 'eye-node', 'Inode': 'eye-node', 'inodes': 'eye-nodes',
       'Yacc': 'yack', 'Neo4j': 'Neo 4 J', 'NetLogo': 'Net Logo', 'XPath': 'X path', 'XQuery': 'X query', 'MongoDB': 'Mongo D B', 'DynamoDB': 'Dynamo D B', 'sizeof': 'size of', 'printf': 'print-F', 'scanf': 'scan-F', 'JavaScript': 'Java Script',
       'SAT': 'sat', 'NAT': 'nat', 'HAL': 'hal', 'MAC': 'mack', 'RIP': 'rip', 'SIMD': 'sim-dee', 'DOM': 'dom', 'XII': '12', 'FIFO': 'fye-foe', 'LIFO': 'lye-foe', 'MapReduce': 'map reduce', 'PageRank': 'page rank', 'NameNode': 'name node', 'DataNode': 'data node', 'DataNodes': 'data nodes', 'Wi-Fi': 'why-fye', 'dept': 'department', 'iff': 'if and only if', 'Kruskal': 'Kruskal'}
SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ⁺', '0123456789n+')); SUB = dict(zip('₀₁₂₃₄₅₆₇₈₉', '0123456789'))
NEAT = {}
spec = os.path.join(H, 'say.txt')          # hand-written readings: text => spoken text
if os.path.exists(spec):
    for l in open(spec, encoding='utf-8'):
        if ' => ' in l: a, b = l.rstrip('\n').split(' => ', 1); NEAT[a] = b

def token(w):
    if w in SAY: return SAY[w]
    if w[-2:] == "'s" and w[:-2] in SAY: return SAY[w[:-2]] + "'s"
    m = re.fullmatch(r"([A-Z]{2,})('?s)?", w)
    if m:
        if m[1] in SAY: return SAY[m[1]] + (m[2] or '')
        if m[1] in WORDS: return m[1].lower() + (m[2] or '')
        return ' '.join(m[1]) + ("'s" if m[2] else '')
    m = re.fullmatch(r'([A-Z]{1,4})(\d+)', w)
    if m: return ' '.join(m[1]) + ' ' + m[2]
    return w

def speak(t, key=''):
    t = t.strip()
    if t in NEAT: return NEAT[t]
    u = key[2:4]
    t = t.replace('`', '').replace('"', '').replace('’', "'")
    t = re.sub(r'\b(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?:/(\d+))?', lambda m: ' dot '.join(m.groups()[:4]) + (f' slash {m[5]}' if m[5] else ''), t)
    t = re.sub(r'(?<=\d),(?=\d{3}\b)', '', t)
    t = re.sub(r'₹(\d+(?:\.\d+)?)', lambda m: m[1] + (' rupee' if m[1] == '1' else ' rupees'), t)
    t = t.replace('°C', ' degrees').replace('°', ' degrees')
    t = t.replace('8 × 1', '8 by 1').replace('<b>', 'b in angle brackets').replace('/*', ' ')
    t = re.sub(r'\blog₂', 'log base 2 of ', t)
    t = re.sub(r'C([⁰¹²])', lambda m: 'C ' + SUP[m[1]], t); t = t.replace('X⁺', 'X plus')
    def power(m):
        s = ''.join(SUP[c] for c in m[2]); return m[1] + (' squared' if s == '2' else ' cubed' if s == '3' else f' to the power {s}') + ' '
    t = re.sub(r'(\w|\))([⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ]+)', power, t)
    t = re.sub(r'\^\(?([\w./]+)\)?', r' to the power \1', t)
    t = re.sub(r'[₀-₉]+', lambda m: ' ' + ''.join(SUB[c] for c in m[0]), t)
    t = re.sub(r'\b([OΘΩPfgTV])\(([^()]*(?:\([^()]*\))?[^()]*)\)', r'\1 of \2', t)
    t = re.sub(r'(\w)!(?=[\s,.);]|$)(?!\s*[A-Z])', r'\1 factorial', t)
    arrow = {'01': ' implies ', '04': ' determines ', '08': ' gives '}.get(u, ', then ')
    for a, b in {'→': arrow, '←': ' gets ', '↔': ' if and only if ', '×': ' times ', '÷': ' divided by ', '−': ' minus ', '≤': ' is at most ', '≥': ' is at least ', '≈': ' is about ', '≡': ' is equivalent to ', '⊕': ' ex-or ',
                 '′': ' dash' if u == '08' else ' bar ', '·': ' dot ', '∣': ' given ' if u == '01' else ' or ', '∨': ' or ', '∧': ' and ', '¬': ' not ', '∀': ' for all ', '∃': ' there exists ', '∈': ' belongs to ', '⊆': ' is a subset of ',
                 '∪': ' union ', '∩': ' intersection ', '∅': ' the empty set ', 'ε': ' epsilon ', 'Σ': ' sigma ', 'σ': 'sigma, ', 'π': 'pi, ', '⋈': 'the join sign, ', 'Θ': 'theta', 'Ω': 'omega', 'ö': 'o'}.items(): t = t.replace(a, b)
    t = re.sub(r'(?<=[\w)]) ?== ?(?=\w)', ' equals ', t); t = re.sub(r' ?= ?', ' equals ', t)
    t = re.sub(r'(?<=[\w)]) ?\+ ?(?=[\w(])', ' plus ', t)
    t = re.sub(r'\bC\+\+', 'C plus plus', t); t = re.sub(r'\bB\+', 'B plus', t)
    t = re.sub(r'(?<=\d) - (?=\d)', ' minus ', t)
    t = re.sub(r'(\d+)-(\d+)', r'\1 \2', t)
    t = re.sub(r'\b(\w+(?:\.\d+)?|\)) ?/ ?(?=[\w(])', lambda m: m[0] if m[0].strip('/ ') + '/' and re.match(r'(I|TCP)$', m[1]) else m[1] + (' over ' if re.fullmatch(r'[\d.]+|\w|MTTF|\)', m[1]) else ', '), t)
    t = re.sub(r'(?<![\d.])(?:0[01]+|(?!10+\b)[01]{3,})(?![\d.]*\d|%)', lambda m: ' '.join(m[0]) , t)
    t = re.sub(r'(?<![\w])([\w]+(?:/O|/IP)?|\S+)', lambda m: m[0], t)
    t = re.sub(r"I/O|TCP/IP|[A-Za-z][\w']*(?:-(?:Codd|Fi))?", lambda m: token(m[0]), t)
    t = re.sub(r'\b([A-Z])\.(?=[A-Z]\b)', r'\1 ', t)
    t = re.sub(r'[()\[\]{}]', ', ', t).replace('_', ' ').replace('|', ' ').replace('*', ' star ').replace('#', ' hash ').replace('&', ' and ').replace('…', '.')
    t = t.replace('+', ' plus ').replace('!', '.') if '+' in t else t
    t = re.sub(r'(?<![\d.])\b1 (\w+bytes|\w+seconds|kilometres)\b', lambda m: m[0][:-1], t)
    t = re.sub(r'\s*,(\s*,)+', ',', t); t = re.sub(r'\s+([,.:?!])', r'\1', t); t = re.sub(r'([.:?!;]),', r'\1', t); t = re.sub(r',([.:?!;])', r'\1', t); t = re.sub(r'^[\s,]+', '', t)
    return re.sub(r'\s+', ' ', t).strip()

title = lambda p: re.search(r'^# +(.*)', open(p, encoding='utf-8').read(), re.M)[1].strip()
sys.argv, keep = [sys.argv[0]], sys.argv
def diagrams():
    src = open(os.path.join(R, 'tools/basics/build.py'), encoding='utf-8').read()
    ns = {'re': re}; exec(re.search(r'^q = .*?(?=^def render)', src, re.S | re.M)[0], ns); return ns['diagram']
DIA = diagrams(); sys.argv = keep
items = lambda t: [x.strip() for x in t.split(';;') if x.strip()]

NEXT = r"(?=[.,;:?]|$| b\b| (?:bar|equals|plus|minus|times|over|nand|ex-or|gives|mod)\b| dot,? [bBH]\b| on top| or not| to the (?:power|[nm]\b)| (?:union|intersection|and|or|to|is at most) [bBC]\b| is (?:false|0)\b)"
def sound(t):
    """The line as the voice model gets it. The letter A becomes SHAY (voice.py turns that into the letter's sound), so that it is not read as the word "a"."""
    t = re.sub(r'(?<=ezzy-)ay\b', 'SHAY', t); t = re.sub(r'\b([bc])A\b', r'\1 SHAY', re.sub(r'\bA-(star|trans)\b', r'SHAY \1', re.sub(r'\baB\b', 'SHAY B', re.sub(r'\bAb\b', 'SHAY b', t))))
    t = re.sub(r"\b([A-Z] [A-Z])s\b", r"\1's", t)
    t = re.sub(r'(?<=\b[A-Z] )A\b|(?<=[a-z0-9,] )A\b', 'SHAY', t)
    t = re.sub(r'\bA(?= [A-Z]\b(?!-))(?! (?:D B M S|U R L|T L B|J V M|D T D))', 'SHAY', t)
    return re.sub(r'\b[Aa]\b(?!-)' + NEXT, 'SHAY', t)
BACK = {v.lower(): k for k, v in SAY.items() if k in """XOR XNOR CMOS DRAM SRAM ASCII JPEG JSON OLAP NoSQL NewSQL VARCHAR DBSCAN SPARQL CIDR MESI MYCIN MODI MoSCoW IMAP Dijkstra Bezier Euler Eulerian
 Boyce-Codd Codd Codd's Bresenham ifstream ofstream cin cout argc argv chmod inode inodes Yacc printf scanf MAC NAT HAL RIP SAT SIMD DOM FIFO LIFO Wi-Fi""".split() or k == 'NOSQL' and 0}
BACK.update({'inode': 'inode', 's-ram': 'SRAM', 'd-ram': 'DRAM'})
def caption(t):
    """The line as the captions show it: normal spelling in place of the readings made for the voice."""
    t = re.sub(r"(?<![\w-])(" + '|'.join(map(re.escape, sorted(BACK, key=len, reverse=True))) + r")(?![\w-])", lambda m: BACK[m[1].lower()], t, flags=re.I)
    t = re.sub(r'\b[A-Z](?: [A-Z])+\b', lambda m: m[0].replace(' ', ''), t)
    t = re.sub(r'\b[B-Z](?: \d)\b', lambda m: m[0].replace(' ', ''), t).replace('UGC net', 'UGC NET')
    t = re.sub(r'\b([A-Z]{2,})\'s\b(?= (?:that|work|leave|share|are|do|can|and|in|with|on|have)\b|[.,:])', r'\1s', t)
    return re.sub(r'\b[01](?: [01]){2,}\b', lambda m: m[0].replace(' ', ''), t)
PIC = {}
for l in open(os.path.join(H, 'pictures.txt'), encoding='utf-8'):
    if l[0] != '#' and l.strip(): a, c, f, say = l.rstrip('\n').split('|'); PIC[a, c] = (f.split(), say)
USED = set()
def with_pictures(key, ls):
    out, todo = [], None
    for l in ls:
        if todo and l[0] in '@+->!d': out.append(todo); todo = None
        out.append(l)
        if l[0] == '@' and (key[2:], l[2:].strip()) in PIC: USED.add((key[2:], l[2:].strip())); todo = 'P ' + l[2:].strip()
    return out + ([todo] if todo else [])
def unit(n):
    text = ''.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(R, 'tools/basics/p2*.txt'))))
    blocks = [b for b in re.split(r'^# ', text, flags=re.M)[1:] if b.startswith(f'2/{n:02d}/')]
    head, = glob.glob(os.path.join(R, f'paper-2/{n:02d}-*.md')); name = re.sub(r'^Unit \d+: ', '', title(head))
    segs, slides, topics = [], [], []
    def seg(t, gap=.35): segs.append({'say': t if re.search(r'[.?!]$', t) else t.rstrip(',:') + '.', 'gap': gap}); return len(segs) - 1
    def slide(**k): slides.append(k); return k
    slide(kind='unit', topic=0, head=name, n=n, seg=seg(f'U G C net, paper 2. Unit {n}: {speak(name)}. This video explains every subtopic from zero, in {len(blocks)} topics.', .9), list=None)
    for i, b in enumerate(blocks, 1):
        key, *ls = [l for l in b.split('\n') if l.strip()]; key = key.strip(); S = lambda t: speak(t, key)
        page, = glob.glob(os.path.join(R, f'paper-2/unit-{n:02d}/{key[-2:]}-*.md')); tt = title(page)
        topics.append({'t': tt, 'p': '/' + os.path.relpath(page, R)[:-3], 'seg': len(segs)})
        slide(kind='topic', topic=i, head=tt, story=ls[0], seg=seg(f'Topic {i}. {S(tt)}', .6), seg2=seg(S(ls[0]), .7))
        cur = None; head_ = tt
        for l in with_pictures(key, ls[1:]):
            k, t = l[0], l[2:].strip()
            if k == 'w':
                first = seg('First, some words that you will need.')
                ws = [w.split(' = ', 1) for w in items(t)]
                slide(kind='card', topic=i, head='Words you need first', hs=first, blocks=[{'k': 'w', 'items': [{'t': a, 'd': d, 'seg': seg(f'{S(a)}: {S(d)}')} for a, d in ws]}])
            elif k == 'd':
                kind, rest = t.split(' ', 1); src = '\n'.join(DIA(t)[1:-2]); lead = 'Here is the whole picture' if cur is None else 'Look at the picture'
                if kind in ('LR', 'TD', 'cycle'): say = lead + ': ' + ', then '.join(S(x) for x in rest.split(' > ')) + (', and round again' if kind == 'cycle' else '')
                elif kind == 'tree': a, c = rest.split(':', 1); say = f'{lead}. {S(a)}: ' + S(re.sub(r' - ', ': ', c.replace(' ; ', '. ')))
                else: say = lead + ('' if cur is None else ' for a moment')
                slide(kind='dia', topic=i, head=head_ if cur else 'The whole picture', src=src, seg=seg(say, .8 if kind != 'raw' else 4.5)); 
                if cur: cur = slide(kind='card', topic=i, head=head_, hs=None, blocks=[])
            elif k == 'P':
                f, say = PIC[key[2:], t]; slide(kind='pic', topic=i, head=t, files=f, seg=seg(say, 1.5)); cur = slide(kind='card', topic=i, head=head_, hs=None, blocks=[])
            elif k == '@':
                head_ = t; cur = slide(kind='card', topic=i, head=t, hs=seg(S(t), .35), blocks=[])
            else:
                its = items(t) if k in '*+->' else [t]; many = len(its) > 1
                lead = {'=': '', '~': 'Picture it like this. ', 'x': 'For example: ', '!': 'A common mistake. ', '*': 'The main points. ' if many else '', '+': 'The advantages: ' if many else 'The advantage: ', '-': 'The limits: ' if many else 'The limit: ', '>': 'Where it helps: '}[k]
                cur['blocks'].append({'k': k, 'items': [{'t': x, 'seg': seg((lead if j == 0 else '') + S(x), .3 if j < len(its) - 1 else .5)} for j, x in enumerate(its)]})
        last = i == len(blocks)
        segs[-1]['gap'] = 1.1
    slides[0]['list'] = [t['t'] for t in topics]
    slide(kind='end', topic=len(blocks), head=name, seg=seg(f'That is the whole of unit {n}. Now open each topic in the playbook, read the Learn tab, and try the practice questions. Good luck!', 1.5))
    slides = [s for s in slides if s['kind'] != 'card' or s['blocks'] or s['hs'] is not None]
    return {'n': n, 'name': name, 'topics': topics, 'slides': slides, 'segs': segs}

if __name__ == '__main__':
    for n in map(int, sys.argv[1:] or range(1, 11)):
        for s in unit(n)['segs']: print(s['say'], *(['   |', caption(s['say'])] if caption(s['say']) != s['say'] else []))
    if len(sys.argv) == 1: print('pictures without a place:', set(PIC) - USED, file=sys.stderr)
    miss = [f for v in PIC.values() for f in v[0] if not os.path.exists(os.path.join(R, 'assets/diagrams', f + '.svg'))]
    if miss: print('no such drawing:', miss, file=sys.stderr)
