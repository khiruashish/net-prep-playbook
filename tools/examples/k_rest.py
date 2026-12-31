from core import *
import os, re
from c_math import lg, le
H = os.path.dirname(os.path.abspath(__file__))
def flush(h, b): S(h[0], h[1], h[2], [(q, [w, f'**{a}**']) for q, a, w in b])
h = None; b = []
for l in open(H + '/k_theory.txt', encoding='utf-8').read().strip().split('\n'):
    if l[0] == '@':
        if h: flush(h, b)
        h = l[1:].split('|'); b = []
    else: b.append([re.sub(r'<', '&lt;', x) for x in l.split('|')])
flush(h, b)
MR = ['AND', 'ADD', 'LDA', 'STA', 'BUN', 'BSA', 'ISZ']; X4 = lambda v: f'{v & 65535:04X}'; X3 = lambda v: f'{v:03X}'
RR = {0x7800: ('CLA', 'AC becomes 0'), 0x7200: ('CMA', 'every bit of AC is turned over'), 0x7020: ('INC', 'AC grows by 1'), 0x7001: ('HLT', 'the computer stops'), 0x7400: ('CLE', 'E becomes 0'), 0x7004: ('SZA', 'the next instruction is skipped if AC is 0'), 0xF800: ('INP', 'a character comes into AC'), 0xF400: ('OUT', 'a character goes out from AC')}
def f(r):
    if r.random() < .22:
        c = r.choice(list(RR)); return f'What does the instruction {X4(c)} do in the basic computer?', [f'{X4(c)} = {c:016b}'[:29], f'The opcode is 111 and I = {c >> 15}, so it is {"an input-output" if c >> 15 else "a register"} instruction.', f'**{RR[c][0]}**: {RR[c][1]}']
    I = r.randint(0, 1); o = r.randrange(7); a = r.randrange(0x100, 0xF00); p = r.randrange(0x100, 0xF00); ac, m = r.randrange(0x1000), r.randrange(1, 0x1000); pc = r.randrange(0x20, 0x90); ea = p if I else a
    if a == p: return
    q = f'PC = {X3(pc)} and AC = {X4(ac)}. The instruction there is {X4(I << 15 | o << 12 | a)}. ' + (f'M[{X3(a)}] = {X4(p)} and M[{X3(p)}] = {X4(m)}. ' if I else f'M[{X3(a)}] = {X4(m)}. ') + 'What does it do?'
    e = {'AND': f'AC = {X4(ac)} AND {X4(m)} = {X4(ac & m)}', 'ADD': f'AC = {X4(ac)} + {X4(m)} = {X4(ac+m)}', 'LDA': f'AC = {X4(m)}', 'STA': f'M[{X3(ea)}] = {X4(ac)}', 'BUN': f'PC = {X3(ea)}', 'BSA': f'M[{X3(ea)}] = {X4(pc+1)} and PC = {X3(ea+1)}', 'ISZ': f'M[{X3(ea)}] = {X4(m+1)}, and nothing is skipped because it is not 0'}[MR[o]]
    return q, [f'First hexadecimal digit {(I << 3 | o):X} = {(I << 3 | o):04b}: I = {I}, opcode {o:03b} = {MR[o]}', f'I = 1, so it is indirect: the effective address is M[{X3(a)}] = {X3(ea)}' if I else f'I = 0, so it is direct: the effective address is {X3(ea)}', f'**{e}**']
S('2/unit-02/06-basic-computer-organization', 'Decoding and running one instruction', 'All numbers are hexadecimal. Bit 15 is I, bits 14 to 12 are the opcode, and the rest is the address. Opcodes 0 to 6 are AND, ADD, LDA, STA, BUN, BSA and ISZ.', gen(200, f))
def f(r):
    o = r.randrange(0x100, 0x500, 0x10); k = r.choice(['add', 'sub', 'dbl']); a, b = r.randint(20, 99), r.randint(1, 60)
    P = {'add': ['LDA X', 'ADD Y', 'STA Z', 'HLT'], 'sub': ['LDA Y', 'CMA', 'INC', 'ADD X', 'STA Z', 'HLT'], 'dbl': ['LDA X', 'ADD X', 'ADD Y', 'STA Z', 'HLT']}[k]; n = len(P); sy = {'X': o+n, 'Y': o+n+1, 'Z': o+n+2}; L = P + [f'X, DEC {a}', f'Y, DEC {b}', 'Z, DEC 0']
    ops = {'LDA': 2, 'ADD': 1, 'STA': 3}; fx = {'HLT': '7001', 'CMA': '7200', 'INC': '7020'}; mc = [fx.get(x) or f'{ops[x[:3]]}{X3(sy[x[4]])}' for x in P]; v = {'add': a+b, 'sub': a-b, 'dbl': 2*a+b}[k]; w = {'add': 'X + Y', 'sub': 'X − Y, because CMA and INC make −Y in 2’s complement', 'dbl': '2X + Y'}[k]
    return f'Assemble this program and say what it leaves in Z.\n\n```text\nORG {X3(o)}\n' + '\n'.join(L) + '\nEND\n```', ['Pass 1, symbol table: ' + seq(f'{s} = {X3(t)}' for s, t in sy.items()), 'Pass 2, machine code: ' + seq(f'{X3(o+i)}: {c}' for i, c in enumerate(mc)), f'It finds {w}.', f'**Z = {num(v)}**']
S('2/unit-02/07-assembly-and-microprogrammed-control', 'Two passes of the assembler', 'ORG gives the first address in hexadecimal. Each line takes one word. DEC gives a decimal number. LDA = 2, ADD = 1, STA = 3, CMA = 7200, INC = 7020, HLT = 7001.', gen(201, f))
def f(r):
    p = [r.randint(-5, 9) for _ in range(3)]; t = lambda q: '(' + seq(fr(i) for i in q) + ')'; x, y, z = p; k = r.randrange(5)
    if k == 0: d = [r.randint(-5, 6) for _ in range(3)]; return f'Translate {t(p)} by {t(d)}.', ['Add the numbers one by one.', f'**{t([a+c for a, c in zip(p, d)])}**']
    if k == 1: s = [r.choice([2, 3, F(1, 2), 4]) for _ in range(3)]; return f'Scale {t(p)} by {t(s)} about the origin.', ['Multiply the numbers one by one.', f'**{t([a*c for a, c in zip(p, s)])}**']
    if k == 2: a = r.choice('xyz'); g = r.choice([90, 180]); q, w = {('z', 90): ((-y, x, z), '(−y, x, z)'), ('x', 90): ((x, -z, y), '(x, −z, y)'), ('y', 90): ((z, y, -x), '(z, y, −x)'), ('z', 180): ((-x, -y, z), '(−x, −y, z)'), ('x', 180): ((x, -y, -z), '(x, −y, −z)'), ('y', 180): ((-x, y, -z), '(−x, y, −z)')}[a, g]; return f'Rotate {t(p)} by {g}° about the {a}-axis (right-handed, anticlockwise).', [f'The {a} value stays. (x, y, z) → {w}', f'**{t(q)}**']
    if k == 3: a = r.choice(['xy', 'yz', 'zx']); q = {'xy': (x, y, -z), 'yz': (-x, y, z), 'zx': (x, -y, z)}[a]; return f'Reflect {t(p)} in the {a}-plane.', [f'Only the {({"xy": "z", "yz": "x", "zx": "y"})[a]} value changes its sign.', f'**{t(q)}**']
    d = r.randint(1, 6); z = d*r.randint(2, 5); return f'The eye is at the origin and the screen is the plane z = {d}. Where does the point {t((x, y, z))} appear (perspective)?', [f'Multiply x and y by d ÷ z = {d} ÷ {z} = {fr(F(d, z))}', f'**({fr(F(x*d, z))}, {fr(F(y*d, z))})** on the screen']
S('2/unit-03/09-3-d-graphics', '3-D transformations and projection', 'In a rotation about an axis, the value on that axis stays the same.', gen(202, f))
TM = {'unary +1': ({('q0', '1'): ('q0', '1', 'R'), ('q0', 'B'): ('qf', '1', 'R')}, lambda r: '1'*r.randint(1, 5), 'It adds one 1 at the end.'), 'flip': ({('q0', '0'): ('q0', '1', 'R'), ('q0', '1'): ('q0', '0', 'R'), ('q0', 'B'): ('qf', 'B', 'R')}, lambda r: format(r.randrange(2, 31), 'b'), 'It turns over every bit.'), 'even': ({('q0', '1'): ('q1', '1', 'R'), ('q1', '1'): ('q0', '1', 'R'), ('q0', 'B'): ('qf', 'B', 'R')}, lambda r: '1'*r.randint(1, 6), 'It accepts an even number of 1s.'), 'inc': ({('q0', '0'): ('q0', '0', 'R'), ('q0', '1'): ('q0', '1', 'R'), ('q0', 'B'): ('q1', 'B', 'L'), ('q1', '1'): ('q1', '0', 'L'), ('q1', '0'): ('qf', '1', 'R'), ('q1', 'B'): ('qf', '1', 'R')}, lambda r: format(r.randrange(2, 16), 'b'), 'It adds 1 to a binary number.')}
def f(r):
    k = r.choice(list(TM)); d, g, w = TM[k]; s = g(r); T = dict(enumerate(s)); q, p, n = 'q0', 0, 0; o = []; bl = lambda x: 'blank' if x == 'B' else x
    def cf(): lo = min([p]+[i for i in T if T[i] != 'B']); hi = max([p]+[i for i in T if T[i] != 'B']); return ''.join((f'[{q}]' if i == p else '')+('␣' if T.get(i, 'B') == 'B' else T[i]) for i in range(lo, hi+1))
    o.append(cf())
    while (q, T.get(p, 'B')) in d: q, c, m = d[q, T.get(p, 'B')]; T[p] = c; p += 1 if m == 'R' else -1; n += 1; o.append(cf())
    out = ''.join(T[i] for i in sorted(T)).strip('B'); return f'A Turing machine starts in q0 on the first letter of {s}, and qf is the final state. Its rules are: ' + '; '.join(f'{a}, {bl(c)} → {x}, {bl(y)}, {z}' for (a, c), (x, y, z) in d.items()) + '. What happens?', [' ⊢ '.join(o), w, f'**{"Accepted" if q == "qf" else "Rejected: there is no rule, so it stops in " + q}** after {n} steps, tape: {out}']
S('2/unit-08/04-turing-machines', 'Running a Turing machine', 'The state in brackets stands just before the letter that is being read. Each rule says: state, letter read → new state, letter written, move. ␣ is a blank.', gen(203, f))
def f(r):
    k = r.randrange(4)
    if k == 0:
        a, b, c = [r.randint(2, 9) for _ in range(3)]; m = r.choice(['a+b*c', 'a*b+c', '(a+b)*c']); q = m.replace('a', str(a)).replace('b', str(b)).replace('c', str(c)).replace('*', ' × ').replace('+', ' + ')
        s = {'a+b*c': [f'T.val = {b} × {c} = {b*c}', f'E.val = {a} + {b*c}'], 'a*b+c': [f'T.val = {a} × {b} = {a*b}', f'E.val = {a*b} + {c}'], '(a+b)*c': [f'In the brackets, E.val = {a} + {b} = {a+b}, and F.val gets this value', f'T.val = {a+b} × {c}']}[m]; return f'E → E + T, T → T × F, F → (E) or a digit, and each val is found from the children. Find the value at the root for {q}.', s + [f'**{eval(m, dict(a=a, b=b, c=c))}**, a synthesised attribute']
    if k == 1:
        s = format(r.randrange(4, 63), 'b'); v = 0; o = []
        for i, c in enumerate(s): o.append(f'{"L.val = " + c if not i else f"{v} × 2 + {c} = {v*2+int(c)}"}'); v = v*2+int(c)
        return f'L → L B {{L.val = 2 × L₁.val + B.val}}, L → B, B → 0 or 1. Find L.val for {s}.', ['Read the bits from left to right.'] + o + [f'**{v}**']
    if k == 2:
        V = r.sample('abcxyz', 3); T = [r.choice(['int', 'float', 'char']) for _ in range(3)]; rk = {'char': 0, 'int': 1, 'float': 2}; up = lambda p, q: max(p, q, 'int', key=lambda t: rk[t]); t1 = up(T[1], T[2]); return f'In C, {V[0]} is {T[0]}, {V[1]} is {T[1]} and {V[2]} is {T[2]}. What is the type of {V[1]} + {V[2]}, and is {V[0]} = {V[1]} + {V[2]}; allowed?', ['char becomes int before adding, and int becomes float if the other one is float.', f'{T[1]} + {T[2]} gives **{t1}**', f'**Allowed**. ' + ('No change is needed.' if T[0] == t1 else f'The result is changed from {t1} to {T[0]}' + (', and part of the value may be lost.' if rk[T[0]] < rk[t1] else '.'))]
    P_, a, n = r.choice([('A → B C', 'B.x = A.x', 1), ('A → B C', 'B.x = C.y', 0), ('A → B C', 'C.x = B.y', 1), ('A → B C D', 'C.x = D.y', 0), ('A → B C D', 'D.x = B.y + C.y', 1), ('A → B C', 'A.s = B.s + C.s', 2), ('A → B C D', 'B.x = D.s', 0), ('A → B', 'A.s = B.s', 2), ('A → B C D', 'D.x = A.x', 1)]); return f'In {P_} there is the rule {a}. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?', [['It uses a sibling on the right.', 'It uses only the parent or a sibling on the left.', 'The parent’s value is found from the children.'][n], '**' + ['Inherited, and not allowed', 'Inherited, and allowed', 'Synthesised, and allowed'][n] + '**']
S('2/unit-08/07-semantic-analysis', 'Attributes and types', 'Going up the tree is synthesised. Coming from the parent or a sibling is inherited.', gen(204, f))
en = "p → q; p|q#p → q; q|p#p → q; ¬q|¬p#p → q; ¬p|¬q#p ∨ q; ¬p|q#p → q; q → r|p → r#p ∧ q|p#p ∨ q|p#p ∨ q; p → r; q → r|r#p ↔ q; ¬p|¬q#p → q; r → q|p → r#p; ¬p|q#¬(p ∧ q); p|¬q#p → (q → r); p; q|r#p → q; r → s; p ∨ r|q ∨ s#p ∨ q; ¬q ∨ r|p ∨ r#p → q|¬p → ¬q#¬(p ∨ q)|¬p#p → r; q → r|(p ∧ q) → r#(p ∧ q) → r|p → r".split('#')
nmr = ['Modus ponens', 'Affirming the consequent (a mistake)', 'Modus tollens', 'Denying the antecedent (a mistake)', 'Disjunctive syllogism', 'Hypothetical syllogism', 'Simplification', '', 'Proof by cases', '', '', 'Anything follows from facts that contradict each other', '', '', 'Constructive dilemma', 'Resolution', '', '', '', '']
it = []
for s, n in zip(en, nmr):
    p, c = s.split('|'); p = p.split('; '); V = [x for x in 'pqrs' if x in s]; bad = [w for w in itertools.product((True, False), repeat=len(V)) if all(le(lg(x), dict(zip(V, w))) for x in p) and not le(lg(c), dict(zip(V, w)))]
    assert not (bad and n and 'mistake' not in n) and not (not bad and 'mistake' in n)
    it.append((f'We know: {"; ".join(p)}. Does {c} follow?', ([n + '.'] if n else []) + (['**No.** All that we know is true, but the conclusion is false, when ' + ', '.join(f'{a} is {"true" if b else "false"}' for a, b in zip(V, bad[0])) + '.'] if bad else ['In every case where all that we know is true, the conclusion is also true.', '**Yes, it follows**'])))
K3 = '2/unit-10/03-knowledge-representation'
S(K3, 'Does the conclusion follow?', 'Look for one case where all the known facts are true and the conclusion is false. If there is none, it follows.', it)
def pt(s):
    t = re.findall(r'\w+|[(),]', s); i = 0
    def g():
        nonlocal i
        n = t[i]; i += 1
        if i < len(t) and t[i] == '(':
            a = []
            while t[i] != ')': i += 1; a.append(g())
            i += 1; return (n, a)
        return n
    return g()
sw = lambda e: e if isinstance(e, str) else e[0]+'('+seq(map(sw, e[1]))+')'; iv = lambda e: isinstance(e, str) and e in 'xyzuvw'
def sb(e, s): return (sb(s[e], s) if e in s else e) if isinstance(e, str) else (e[0], [sb(a, s) for a in e[1]])
def oc(v, e): return v == e if isinstance(e, str) else any(oc(v, a) for a in e[1])
def un(a, b, s):
    a, b = sb(a, s), sb(b, s)
    if a == b: return s, ''
    if iv(b) and not iv(a): a, b = b, a
    if iv(a): return (None, f'{a} would have to stand for {sw(b)}, which has {a} inside it (occurs check).') if oc(a, b) else ({**s, a: b}, '')
    if isinstance(a, str) or isinstance(b, str) or a[0] != b[0] or len(a[1]) != len(b[1]): return None, f'{sw(a)} and {sw(b)} are different, and neither is a variable.'
    for p, q in zip(a[1], b[1]):
        s, w = un(p, q, s)
        if s is None: return s, w
    return s, ''
us = "P(x), P(Asha)#Likes(x, Tea), Likes(Ravi, y)#P(x, x), P(A, B)#P(x, y), P(y, A)#Knows(John, x), Knows(y, Mother(y))#P(x), P(F(x))#P(F(x), y), P(F(A), B)#Q(x, G(x)), Q(A, y)#P(x), Q(x)#P(x, A), P(B, y)#P(A, x), P(B, y)#P(x, F(y)), P(G(z), F(A))#Older(Father(y), y), Older(Father(x), John)#P(x, y, z), P(A, x, y)#P(F(x), x), P(y, A)#P(x, F(x)), P(y, y)#P(x), P(x)#P(F(G(x))), P(F(y))#R(x, B), R(A, x)#P(A, y, F(y)), P(z, z, u)".split('#')
it = []
for l in us:
    d = i = 0
    for i, c in enumerate(l):
        d += (c == '(')-(c == ')')
        if c == ',' and not d: break
    a, b2 = pt(l[:i]), pt(l[i+1:]); s, w = un(a, b2, {})
    it.append((f'Unify {sw(a)} and {sw(b2)}.', ([w, '**They cannot be unified**'] if s is None else [('Use ' + seq(f'{k} = {sw(sb(k, s))}' for k in s)) if s else 'They are already the same, so nothing has to change.', f'**Both become {sw(sb(a, s))}**'])))
    assert s is None or sb(a, s) == sb(b2, s)
S(K3, 'Unification', 'Small letters x, y, z, u are variables. Words with a capital letter are fixed. A variable gets the same value everywhere.', it)
def f(r):
    n = r.choice([3, 3, 4]); B = 'ABCD'[:n]
    def rs():
        x = list(B); r.shuffle(x); S_ = []
        for c in x:
            if S_ and r.random() < .55: r.choice(S_).append(c)
            else: S_.append([c])
        return tuple(sorted(tuple(s) for s in S_))
    a, g = rs(), rs()
    if a == g: return
    q = [(a, [])]; seen = {a}
    while q:
        s, p = q.pop(0)
        if s == g: break
        for i, t in enumerate(s):
            rest = [u for j, u in enumerate(s) if j != i]; c = t[-1]; low = t[:-1]; o = ([low] if low else [])
            mv = ([(rest+o+[(c,)], ('T', c, low[-1], ''))] if low else []) + [([v for v in rest+o if v != u]+[u+(c,)], ('S', c, low[-1] if low else '', u[-1])) for u in rest]
            for z, m in mv:
                z = tuple(sorted(z))
                if z not in seen: seen.add(z); q.append((z, p+[m]))
    if not 2 <= len(p) <= 5: return
    d = lambda s: '; '.join(' on '.join(t[::-1]) + ' on the table' for t in s); o = []
    for k, c, fr_, to in p: o += [f'Unstack({c}, {fr_})' if fr_ else f'Pickup({c})', f'Stack({c}, {to})' if k == 'S' else f'Putdown({c})']
    return f'Start: {d(a)}. Goal: {d(g)}. Find a shortest plan.', ['One arm moves one clear block at a time.'] + [f'{x}, then {y}' for x, y in zip(o[::2], o[1::2])] + [f'**{len(o)} actions**, that is {len(p)} moves']
S('2/unit-10/04-planning', 'Plans in the blocks world', 'Pickup takes a block from the table, and Unstack takes it from another block. Each plan is a shortest one, found by searching all states. Another plan of the same length may also be correct.', gen(206, f))
