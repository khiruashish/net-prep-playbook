from core import *
class P:
    def __init__(s, t): s.t = [c for c in t if c not in ' ·']; s.i = 0; s.e = s.sum(); assert s.i == len(s.t), t
    def pk(s): return s.t[s.i] if s.i < len(s.t) else ''
    def sum(s):
        x = [s.prod()]; op = None
        while s.pk() and s.pk() in '+⊕':
            assert op in (None, s.pk()); op = s.pk(); s.i += 1; x.append(s.prod())
        return x[0] if len(x) == 1 else (op, x)
    def prod(s):
        x = []
        while s.pk() and s.pk() not in '+⊕)': x.append(s.fac())
        return x[0] if len(x) == 1 else ('·', x)
    def fac(s):
        c = s.pk(); s.i += 1
        if c == '(': e = s.sum(); assert s.pk() == ')'; s.i += 1
        else: assert c.isalpha() or c in '01', c; e = c
        while s.pk() == '′': s.i += 1; e = ("′", e)
        return e
def ev(e, v):
    if isinstance(e, str): return int(e) if e in '01' else v[e]
    if e[0] == '′': return 1 - ev(e[1], v)
    x = [ev(i, v) for i in e[1]]
    return int(any(x)) if e[0] == '+' else int(all(x)) if e[0] == '·' else sum(x) % 2
def vs(e): return set() if isinstance(e, str) and e in '01' else {e} if isinstance(e, str) else vs(e[1]) if e[0] == '′' else set().union(*map(vs, e[1]))
def tt(e, V): return [ev(e, dict(zip(V, r))) for r in itertools.product((0, 1), repeat=len(V))]
def same(a, b): a, b = P(a).e, P(b).e; V = sorted(vs(a) | vs(b)); return tt(a, V) == tt(b, V)
def show(e, top=True):
    if isinstance(e, str): return e
    if e[0] == '′': return (show(e[1]) if isinstance(e[1], str) else '(' + show(e[1]) + ')') + '′'
    if e[0] == '·': return ''.join('(' + show(i) + ')' if i[0] in '+⊕' else show(i) for i in e[1])
    return f' {e[0]} '.join(show(i) for i in e[1])
def comp(e):
    if isinstance(e, str): return {'0': '1', '1': '0'}.get(e, ('′', e))
    if e[0] == '′': return nn(e[1])
    return ('·' if e[0] == '+' else '+', [comp(i) for i in e[1]])
def nn(e): return e if isinstance(e, str) else comp(e[1]) if e[0] == '′' else (e[0], [nn(i) for i in e[1]])
def dual(e):
    if isinstance(e, str): return {'0': '1', '1': '0'}.get(e, e)
    return ('′', dual(e[1])) if e[0] == '′' else ('·' if e[0] == '+' else '+', [dual(i) for i in e[1]])
BA = '2/unit-01/07-boolean-algebra'
ex = "AB + C;A + BC;A′B + C;(A + B)C;(A + B)′;(AB)′ + C;A ⊕ B;(A ⊕ B)C;AB′ + A′B;(A + B)(B + C);A′B′C;A + B′C;(A + B′)(A′ + C);((A + B)C)′;AB + BC + CA;(A′ + B)C′;A(B + C)′;(AB + C′)′;A ⊕ B ⊕ C;(A + B + C)′ + AB".split(';')
def f():
    r = random.Random(1)
    for x in ex:
        e = P(x).e; V = sorted(vs(e)); v = {k: r.randint(0, 1) for k in V}; steps = []
        def go(e):
            if isinstance(e, str): return v[e]
            k = ev(e, v)
            for i in ([e[1]] if e[0] == '′' else e[1]): go(i)
            if not (e[0] == '′' and isinstance(e[1], str) and 0): steps.append(f'{show(e)} = {k}')
            return k
        go(e); yield f'Find F = {x} when ' + ', '.join(f'{k} = {v[k]}' for k in V) + '.', list(dict.fromkeys(steps[:-1])) + [f'**F = {ev(e, v)}**']
S(BA, 'Finding the value of an expression', 'Put 0 or 1 in place of each letter. Do brackets first, then NOT, then AND, then OR.', f())
law = [('A + 0 = A', 'Identity law', 'OR with 0 changes nothing.'), ('A · 1 = A', 'Identity law', 'AND with 1 changes nothing.'), ('A + 1 = 1', 'Domination (null) law', 'OR with 1 is always 1.'), ('A · 0 = 0', 'Domination (null) law', 'AND with 0 is always 0.'), ('B + B = B', 'Idempotent law', 'The same input twice adds nothing new.'), ('BB = B', 'Idempotent law', 'The same input twice adds nothing new.'), ('C + C′ = 1', 'Complement law', 'One of the two is always 1.'), ('CC′ = 0', 'Complement law', 'One of the two is always 0.'), ('(A′)′ = A', 'Double complement (involution) law', 'Two NOTs cancel.'), ('A + B = B + A', 'Commutative law', 'Only the order changed.'), ('(AB)C = A(BC)', 'Associative law', 'Only the brackets moved.'), ('A(B + C) = AB + AC', 'Distributive law', 'A is shared out over the sum.'), ('A + BC = (A + B)(A + C)', 'Distributive law of OR over AND', 'Ordinary algebra does not have this one.'), ('A + AB = A', 'Absorption law', 'If A is 1, AB does not matter. If A is 0, AB is 0.'), ('A(A + B) = A', 'Absorption law', 'The dual of A + AB = A.'), ('(A + B)′ = A′B′', "De Morgan's first theorem", 'Break the bar, change + to ·.'), ('(AB)′ = A′ + B′', "De Morgan's second theorem", 'Break the bar, change · to +.'), ('A + A′B = A + B', 'Redundant literal rule', 'When A is 0, A′ is 1, so A′B is just B.'), ('AB + AB′ = A', 'Combining (adjacency) law', 'A(B + B′) = A·1. This is what a K-map pair does.'), ('AB + A′C + BC = AB + A′C', 'Consensus theorem', 'BC is already covered, because A is either 1 or 0.')]
for l, *_ in law: assert same(*l.split(' = ')), l
S(BA, 'Name the law', 'Look at what changed from the left side to the right side.', [(f'Which law is this: {l}?', [w, f'**{n}**']) for l, n, w in law])
sm = """AB + AB′ > A(B + B′) take A out > A(1) complement > A identity
A + AB > A(1 + B) take A out > A(1) domination > A identity
A + A′B > (A + A′)(A + B) distributive > 1(A + B) complement > A + B identity
A(A′ + B) > AA′ + AB distributive > 0 + AB complement > AB identity
(A + B)(A + B′) > A + BB′ distributive > A + 0 complement > A identity
ABC + ABC′ + AB′ > AB(C + C′) + AB′ take AB out > AB + AB′ complement > A(B + B′) take A out > A complement
A′B + AB + AB′ > B(A′ + A) + AB′ take B out > B + AB′ complement > B + A redundant literal
A′B′ + A′B + AB > A′(B′ + B) + AB take A′ out > A′ + AB complement > A′ + B redundant literal
AB + A′C + BC > AB + A′C + BC(A + A′) BC·1 > AB + A′C + ABC + A′BC distributive > AB(1 + C) + A′C(1 + B) take out AB and A′C > AB + A′C domination
(A + B)(A + C) > AA + AC + AB + BC distributive > A + AC + AB + BC idempotent > A(1 + C + B) + BC take A out > A + BC domination
(AB)′ + A > A′ + B′ + A De Morgan > 1 + B′ complement > 1 domination
(A + B)′ + B > A′B′ + B De Morgan > A′ + B redundant literal
(A + B)′(A + B) > 0 complement, because X′X = 0
(A′ + B)′ + A′ > AB′ + A′ De Morgan > B′ + A′ redundant literal
A′BC + AB′C + ABC′ + ABC > BC(A′ + A) + AC(B′ + B) + AB(C′ + C) use ABC three times > BC + AC + AB complement
A(B + C) + A′B + BC > AB + AC + A′B + BC distributive > B(A + A′) + AC + BC take B out > B + AC + BC complement > B + AC absorption
(AB′ + C)′ > (AB′)′C′ De Morgan > (A′ + B)C′ De Morgan again > A′C′ + BC′ distributive
AB + (A′ + B′) > AB + (AB)′ De Morgan backwards > 1 complement
A′B′C + A′BC + AB′ > A′C(B′ + B) + AB′ take A′C out > A′C + AB′ complement
(A + B′ + C)(A + B′ + C′) > (A + B′) + CC′ distributive > (A + B′) + 0 complement > A + B′ identity"""
it = []
for l in sm.split('\n'):
    p = l.split(' > '); q = p[0]; out = []
    for s in p[1:]:
        w = s.split(' ')
        for i in range(len(w), 0, -1):
            try: ok = same(q, ' '.join(w[:i]))
            except Exception: ok = False
            if ok and not any(c.islower() for c in ''.join(w[:i])): break
        else: raise SystemExit('bad step ' + l + ' :: ' + s)
        out.append(f"= {' '.join(w[:i])} ({' '.join(w[i:])})")
    it.append((f'Simplify F = {q}.', out[:-1] + ['**' + out[-1].split(' (' + out[-1].split(' (')[-1])[0] + '** (' + out[-1].split(' (')[-1]]))
S(BA, 'Simplifying step by step', 'Take one step at a time and name the law. Every step here was checked with a truth table.', it)
dm = "A + B;AB;A′ + B;A′B′;AB + C;(A + B)C;A′B + C;AB′ + A′B;A + BC′;(A + B′)(A′ + C);ABC;A′ + B′ + C;AB + CD;(A + B)(C + D);A(B + C′);A + B(C + D);A′BC + D;(A + B′)C + D′;AB′C + A′C′;(AB + C)D′".split(';')
it = []
for x in dm:
    e = P(x).e; c = comp(e); s = show(c); assert same(s, f'({x})′')
    n = 'It is a sum, so its parts are joined by · after the bar is broken.' if e[0] == '+' else 'It is a product, so its parts are joined by + after the bar is broken.'
    b = [show(i) for i in e[1]]; mid = (' + ' if e[0] == '·' else ' · ').join(f'({i})′' if len(i) > 1 else i + '′' for i in b)
    it.append((f'Find the complement of {x}.', [n, f'({x})′ = {mid}'] + ([f'**= {s}**'] if mid.replace(' · ', '') != s else [f'**Answer: {s}**'])))
S(BA, 'De Morgan: finding the complement', 'Break the bar, change the sign (+ becomes ·, · becomes +), and complement each part. Keep brackets round sums.', it)
du = "A + 0;A · 1;A + A′;A(B + C);A + BC;AB + A′C;(A + B)(A′ + C);A + AB;A′B′ + 1;(A + B + C)′;AB + BC + CA;A(B + 0);(A + 1)B;ABC + D;(A + B)(C + D);A′ + B′C;(AB)′;A + B + C′;(A + B′)C + A′B;AB′ + CD′".split(';')
it = []
for x in du:
    e = P(x).e; d = dual(e); s = show(d); V = sorted(vs(e)); assert [1 - i for i in tt(e, V)][::-1] == tt(P(s).e, V)
    sd = tt(P(s).e, V) == tt(e, V)
    it.append((f'Write the dual of {x}.', ['Swap + with · and 0 with 1. Do not touch the letters or their bars.', f'**{s}**'] + (['This is the same function as the one we started with, so it is **self-dual**.'] if sd else [])))
S(BA, 'Writing the dual', 'The dual changes only the signs and the constants. The complement also changes the letters.', it)
def mt(i, V): return ''.join(c + ('' if i >> (len(V) - 1 - k) & 1 else '′') for k, c in enumerate(V))
def Mt(i, V): return '(' + ' + '.join(c + ('′' if i >> (len(V) - 1 - k) & 1 else '') for k, c in enumerate(V)) + ')'
def f(r):
    n = r.choice([2, 3, 3, 3]); V = 'ABC'[:n]; k = r.randint(2, 5 if n == 3 else 3); m = sorted(r.sample(range(2**n), k)); M = [i for i in range(2**n) if i not in m]
    assert tt(P(' + '.join(mt(i, V) for i in m)).e, V) == tt(P(''.join(Mt(i, V) for i in M)).e, V) if len(vs(P(''.join(Mt(i, V) for i in M)).e)) == n else 1
    return f'F({seq(V)}) is 1 in rows {seq(m)} of its truth table. Write the sum of products and the product of sums.', [f'Rows with 1: Σm({seq(m)}). In a minterm, 1 gives the letter and 0 gives the letter with a bar.', f'**SOP = {" + ".join(mt(i, V) for i in m)}**', f'Rows with 0: ΠM({seq(M)}). In a maxterm it is the other way round.', f'**POS = {"".join(Mt(i, V) for i in M)}**']
S(BA, 'From a truth table to SOP and POS', 'SOP uses the rows where F is 1. POS uses the rows where F is 0. Row 5 of a three-letter table means A = 1, B = 0, C = 1.', gen(3, f))
cn = "A;B′;C;AB;A′C;BC′;A + B;A′ + C;AB + C;A + BC;A′B + C;AB′ + BC;A ⊕ B;(A + B)C;A′B′ + C′;B + AC;(A + B)(B + C);A′C + AB;A ⊕ B ⊕ C;AB + BC + CA".split(';')
it = []
for x in cn:
    t = tt(P(x).e, 'ABC'); m = [i for i in range(8) if t[i]]
    it.append((f'Write F(A, B, C) = {x} as a sum of minterms.', [f'F is 1 for ABC = {seq(format(i, "03b") for i in m)}.', f'Read these as decimal numbers: {seq(m)}.', f'**F = Σm({seq(m)})**, so F = ΠM({seq(i for i in range(8) if i not in m)})']))
S(BA, 'Writing an expression as minterms', 'Find every row where the expression is 1. A missing letter can be 0 or 1, so it gives both rows.', it)
eq = [('A + AB', 'A'), ('A + B', 'AB'), ('A + A′B', 'A + B'), ('(A + B)′', 'A′ + B′'), ('(AB)′', 'A′ + B′'), ('A(B + C)', 'AB + C'), ('A + BC', '(A + B)(A + C)'), ('AB + A′C + BC', 'AB + A′C'), ('A ⊕ B', 'AB′ + A′B'), ('(A ⊕ B)′', 'AB + A′B′'), ('A′B′', '(AB)′'), ('A + B + C', 'A + (B + C)'), ('A ⊕ B ⊕ C', 'A + B + C'), ('A(A + B)', 'A'), ('(A + B)(A′ + C)', 'AC + A′B'), ('AB + C', '(A + C)(B + C)'), ('A′ + AB', 'A′ + B'), ('A ⊕ 1', 'A′'), ('AB′ + B', 'A'), ('(A′ + B′)′', 'AB')]
it = []
for a, b in eq:
    x, y = P(a).e, P(b).e; V = sorted(vs(x) | vs(y)); bad = [r for r in itertools.product((0, 1), repeat=len(V)) if ev(x, dict(zip(V, r))) != ev(y, dict(zip(V, r)))]
    if bad: r = dict(zip(V, bad[0])); w = ['Try ' + ', '.join(f'{k} = {i}' for k, i in r.items()) + '.', f'Left side = {ev(x, r)}, right side = {ev(y, r)}. One difference is enough.', '**Not equal**']
    else: w = [f'Left side for rows 0 to {2**len(V)-1}: {seq(tt(x, V), " ")}', f'Right side: {seq(tt(y, V), " ")}', '**Equal**, because every row matches']
    it.append((f'Is {a} equal to {b}?', w))
S(BA, 'Are the two expressions equal?', 'Compare all rows. To prove "not equal", one row is enough.', it)
G = '2/unit-02/01-logic-gates-and-boolean-algebra'
g = {'AND': lambda x: int(all(x)), 'OR': lambda x: int(any(x)), 'NAND': lambda x: 1 - int(all(x)), 'NOR': lambda x: 1 - int(any(x)), 'XOR': lambda x: sum(x) % 2, 'XNOR': lambda x: 1 - sum(x) % 2}
why = {'AND': 'AND gives 1 only when all inputs are 1.', 'OR': 'OR gives 1 when any input is 1.', 'NAND': 'NAND is AND turned over: 0 only when all inputs are 1.', 'NOR': 'NOR is OR turned over: 1 only when all inputs are 0.', 'XOR': 'XOR gives 1 when the number of 1s is odd.', 'XNOR': 'Here XNOR is XOR turned over: 1 when the number of 1s is even.'}
def f(r):
    k = r.choice(list(g)); x = [r.randint(0, 1) for _ in range(r.choice([2, 2, 3, 4]))]
    return f'What is the output of a {len(x)}-input {k} gate for inputs {seq(x)}?', [why[k], f'Number of 1s: {sum(x)}. Number of 0s: {len(x)-sum(x)}.', f'**Output = {g[k](x)}**']
S(G, 'Gate outputs', 'One sentence per gate is enough to answer all of these.', gen(5, f))
def f(r):
    a, b, c = [r.choice(list(g)) for _ in range(3)]; x = [r.randint(0, 1) for _ in range(4)]; p, q = g[a](x[:2]), g[b](x[2:])
    return f'A and B go into {"an" if a[0] in "AOX" else "a"} {a} gate. C and D go into {"an" if b[0] in "AOX" else "a"} {b} gate. The two results go into {"an" if c[0] in "AOX" else "a"} {c} gate. Find the output for ABCD = {seq(x, "")}.', [f'{a}({x[0]}, {x[1]}) = {p}', f'{b}({x[2]}, {x[3]}) = {q}', f'{c}({p}, {q}) = **{g[c]([p, q])}**']
S(G, 'Tracing a three-gate circuit', 'Work from left to right and write the value on each wire.', gen(6, f))
def f(r):
    n = r.choice([4, 6, 8]); k = r.choice(list(g)); a, b = r.getrandbits(n), r.getrandbits(n); A, B = format(a, f'0{n}b'), format(b, f'0{n}b'); R = ''.join(str(g[k]([int(i), int(j)])) for i, j in zip(A, B))
    return f'Find {A} {k} {B}, bit by bit.', [why[k].replace('Here ', ''), f'`{A}`', f'`{B}`', f'**`{R}`**']
S(G, 'Gates on whole binary numbers', 'Line the two numbers up. Each column is a separate gate.', gen(7, f))
na = {"A′": "(AA)′", "AB": "((AB)′)′", "A + B": "(A′B′)′", "AB + CD": "((AB)′(CD)′)′", "A + BC": "(A′(BC)′)′", "AB + C": "((AB)′C′)′", "A′ + B": "(AB′)′", "AB′": "((AB′)′)′", "A′B": "((A′B)′)′", "AB′ + A′B": "((AB′)′(A′B)′)′", "AB + A′B′": "((AB)′(A′B′)′)′", "ABC": "((ABC)′)′", "A + B + C": "(A′B′C′)′", "A′B′": "((A′B′)′)′", "A′ + B′": "(AB)′", "AB + BC": "((AB)′(BC)′)′", "AB + BC + CA": "((AB)′(BC)′(CA)′)′", "A′C + BC′": "((A′C)′(BC′)′)′", "ABC + D": "((ABC)′D′)′", "A(B + C)": "((AB)′(AC)′)′"}
def cnt(e, S_):  # gates, NAND with shared parts
    if isinstance(e, str): return
    assert e[0] == '′'; x = e[1]; S_.add(show(e))
    for i in (x[1] if not isinstance(x, str) and x[0] == '·' else [x]): cnt(i, S_)
it = []
for a, b in na.items():
    assert same(a, b); s = set(); cnt(P(b).e, s)
    it.append((f'Build F = {a} with NAND gates only.', ['Put two bars over F, then break the inner one with De Morgan.' if len(a) > 2 else 'Join both inputs of one NAND together.', f'**F = {b}**', f'Each bar is one NAND gate: **{len(s)} gate{"s" if len(s) > 1 else ""}** when NOT is also made from a NAND and equal parts are shared.']))
S(G, 'Building with NAND gates only', 'NAND can make every other gate. This two-bar method always works, though a cleverer circuit can sometimes use fewer gates (XOR needs only 4).', it)
K = '2/unit-02/02-k-maps-and-combinational-circuits'
def primes(m, n):
    cur = {(i, 0) for i in m}; P_ = set()
    while cur:
        nx = set(); used = set()
        for a, d in cur:
            for b in range(n):
                k = 1 << b
                if not d & k and (a ^ k, d) in cur: nx.add((a & ~k, d | k)); used.add((a, d)); used.add((a ^ k, d))
        P_ |= cur - used; cur = nx
    return P_
def cells(p, n): return {i for i in range(2**n) if i & ~p[1] == p[0]}
def term(p, V): n = len(V); return ''.join(c + ('' if p[0] >> (n-1-k) & 1 else '′') for k, c in enumerate(V) if not p[1] >> (n-1-k) & 1) or '1'
def mini(m, d, V):
    n = len(V); pr = sorted((p for p in primes(set(m) | set(d), n) if cells(p, n) & set(m)), key=lambda p: -bin(p[1]).count('1')); best = []
    for k in range(1, len(pr) + 1):
        for c in itertools.combinations(pr, k):
            if set(m) <= set().union(*(cells(p, n) for p in c)): best.append((sum(n - bin(p[1]).count('1') for p in c), c))
        if best: break
    lo = min(b[0] for b in best); return pr, [b[1] for b in best if b[0] == lo]
def km(n, dc):
    V = 'ABCD'[:n]
    def f(r):
        x = r.sample(range(2**n), r.randint(3, 6) if n == 3 else r.randint(5, 10)); d = sorted(x[:r.randint(1, 3)]) if dc else []; m = sorted(set(x) - set(d)); pr, b = mini(m, d, V)
        if not m or len(b[0]) > 4 or term(b[0][0], V) == '1' or all(p[1] == 0 for p in b[0]): return
        out = []
        for p in b[0]: c = sorted(cells(p, n)); w = {1: 'Single cell', 2: 'Pair', 4: 'Group of 4', 8: 'Group of 8'}[len(c)]; out.append(f'{w} ({seq(c)}) gives {term(p, V)}')
        s = ' + '.join(term(p, V) for p in b[0]); t = tt(P(s).e, V); 
        assert all(ev(P(s).e, {c: i >> (n-1-k) & 1 for k, c in enumerate(V)}) == (i in m) for i in range(2**n) if i not in d)
        return f'Simplify F({seq(V)}) = Σm({seq(m)})' + (f' with don’t-cares d({seq(d)})' if d else '') + '.', out + [f'**F = {s}**' + (' (another answer of the same size is also correct)' if len(b) > 1 else '')]
    return f
S(K, 'Three-variable K-maps', 'Column order is 00, 01, 11, 10. Make groups of 8, 4, 2 or 1, as large as possible. The letters that do not change stay.', gen(8, km(3, 0)))
S(K, 'Four-variable K-maps', 'Look for groups of 8, then 4, then 2. The edges touch each other, and so do the four corners (0, 2, 8, 10).', gen(9, km(4, 0)))
S(K, 'K-maps with don’t-cares', 'Use a don’t-care cell only when it makes a group bigger. You need not cover it.', gen(10, km(4, 1)))
def f(r):
    n = r.choice([2, 3]); V = 'ABC'[:n]; I = [r.randint(0, 1) for _ in range(2**n)]; s = r.randrange(2**n); m = [i for i in range(2**n) if I[i]]
    if not m or len(m) == 2**n: return
    return f'{"An" if n == 3 else "A"} {2**n}×1 multiplexer has data inputs I₀ to I{sub(2**n-1)} = {seq(I)}. The select lines are {seq(V)} = {seq(format(s, f"0{n}b"))}. Find the output, and the function it makes.', [f'{format(s, f"0{n}b")} in binary is {s}, so input I{sub(s)} is passed on.', f'**Output = {I[s]}**', f'The inputs tied to 1 are {seq(m)}, so **F = Σm({seq(m)})**']
S(K, 'Multiplexer outputs and functions', 'The select lines are a binary number that picks one data input. The inputs tied to 1 are the minterms.', gen(11, f))
def f(r):
    n = 4; a, b, c = r.randrange(16), r.randrange(16), r.randint(0, 1); out = []; k = c
    for i in range(4):
        x, y = a >> i & 1, b >> i & 1; t = x + y + k; out.append(f'Bit {i}: {x} + {y} + carry {k} = {t}, so sum {t % 2}, carry {t // 2}'); k = t // 2
    return f'A 4-bit ripple-carry adder gets A = {a:04b}, B = {b:04b} and carry-in {c}. Find the sum and the carry-out.', out + [f'**Sum = {(a+b+c) % 16:04b}, carry-out = {k}** (check: {a} + {b} + {c} = {a+b+c})']
S(K, 'Ripple-carry adder, bit by bit', 'Each full adder adds two bits and the carry from the right.', gen(12, f))
FF = '2/unit-02/03-flip-flops-and-sequential-circuits'
def f(r):
    t = r.choice(['SR', 'JK', 'D', 'T']); q0 = q = r.randint(0, 1); out = []; ins = []
    for i in range(4):
        x = (r.randint(0, 1), r.randint(0, 1)) if len(t) == 2 else (r.randint(0, 1),)
        if t == 'SR' and x == (1, 1): x = (0, 0)
        old = q
        if t == 'D': q = x[0]; w = 'copies D'
        elif t == 'T': q ^= x[0]; w = 'toggles' if x[0] else 'holds'
        else: q, w = {(0, 0): (q, 'holds'), (0, 1): (0, 'resets'), (1, 0): (1, 'sets'), (1, 1): (1 - q, 'toggles')}[x]
        ins.append(seq(x, '')); out.append(f'Pulse {i+1}: {t} = {ins[-1]}, {w}, Q goes {old} → {q}')
    a = 'An' if t == 'SR' else 'A'
    return f'{a} {t} flip-flop starts at Q = {q0}. The inputs {t} at four clock pulses are {seq(ins)}. Find Q after each pulse.', out + [f'**Q ends at {q}**']
S(FF, 'Following a flip-flop', 'Use the characteristic table: hold, reset, set, toggle. In JK, 11 toggles. In SR, 11 is not allowed.', gen(13, f))
def f(r):
    N = r.randint(3, 200); n = (N - 1).bit_length(); k = r.randint(0, 2)
    if k == 0: return f'How many flip-flops does a mod-{N} binary counter need, and how many states are left unused?', [f'We need 2ⁿ ≥ {N}.', f'2{sup(n-1)} = {2**(n-1)} is too small. 2{sup(n)} = {2**n} is enough.', f'**{n} flip-flops**, and {2**n} − {N} = **{2**n-N} unused states**']
    m = r.randint(3, 8); f0 = r.choice([1, 2, 4, 8, 12, 16]) * 1000
    if k == 1: return f'An {m}-bit ripple counter gets a {num(f0)} kHz clock. What is the frequency at its last output?'.replace('An 8', 'An 8').replace('An ' + str(m) + '-', ('An ' if m == 8 else 'A ') + str(m) + '-'), ['Every flip-flop divides the frequency by 2.', f'{num(f0)} ÷ 2{sup(m)} = {num(f0)} ÷ {2**m}', f'**{num(F(f0, 2**m), 3)} kHz**']
    s, p = r.randrange(2**m), r.randint(5, 400); return f'A {m}-bit up counter shows {s}. What does it show after {p} pulses?'.replace('A 8', 'An 8'), [f'It counts from 0 to {2**m-1} and starts again, so work mod {2**m}.', f'({s} + {p}) mod {2**m} = {s+p} mod {2**m}', f'**{(s+p) % 2**m}**']
S(FF, 'Counters', 'n flip-flops give 2ⁿ states. After the last state the counter goes back to 0.', gen(14, f))
def f(r):
    t = r.choice(['right', 'left', 'ring', 'Johnson']); x = format(r.randrange(1, 15), '04b'); a = x; out = []; ins = format(r.randrange(8), '03b')
    for i in range(3):
        n = ins[i] + a[:3] if t == 'right' else a[1:] + ins[i] if t == 'left' else a[3] + a[:3] if t == 'ring' else str(1 - int(a[3])) + a[:3]; out.append(f'Pulse {i+1}: {a} → {n}'); a = n
    q = f'A 4-bit shift register holds {x} and shifts {t}. The serial input bits are {seq(ins)}. What does it hold after 3 pulses?' if t in ('right', 'left') else f'A 4-bit {t} counter holds {x} and shifts right. What does it hold after 3 pulses?'
    w = {'right': 'The new bit enters on the left.', 'left': 'The new bit enters on the right.', 'ring': 'The last bit goes back to the front.', 'Johnson': 'The last bit is turned over, then goes to the front.'}[t]
    return q, [w] + out + [f'**{a}**']
S(FF, 'Shift registers, ring and Johnson counters', 'Write the four bits again after each pulse. Do not try it in your head.', gen(15, f))
