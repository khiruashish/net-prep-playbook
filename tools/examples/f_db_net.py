from core import *
N4 = '2/unit-04/04-normalisation'
def clo(X, Fd, tr=None):
    X = set(X); ch = True
    while ch:
        ch = False
        for l, r_ in Fd:
            if set(l) <= X and not set(r_) <= X: X |= set(r_); ch = True; tr is not None and tr.append(f'{l} → {r_} gives {"".join(sorted(X))}')
    return X
def rfd(r):
    U = 'ABCDE'[:r.choice([4, 5])]; Fd = []
    for _ in range(r.randint(3, 4)):
        l = ''.join(sorted(r.sample(U, r.choice([1, 1, 2])))); x = r.choice([c for c in U if c not in l]); Fd.append((l, x))
    return (U, sorted(set(Fd))) if len({l for l, _ in Fd}) == len(Fd) else None
def keys(U, Fd):
    K = []
    for k in range(1, len(U)+1):
        for s in itertools.combinations(U, k):
            if clo(s, Fd) == set(U) and not any(set(x) <= set(s) for x in K): K.append(''.join(s))
    return K
fd = lambda Fd: seq(f'{a} → {b}' for a, b in Fd)
def f(r):
    g = rfd(r)
    if not g: return
    U, Fd = g; X = ''.join(sorted(r.sample(U, r.choice([1, 2])))); t = []; c = clo(X, Fd, t); return (f'R({seq(U)}) has {fd(Fd)}. Find the closure of {X}.', [f'Start with {X}.'] + t + [f'**{X}⁺ = {"".join(sorted(c))}**', f'{X} determines everything, so it is a super key.' if c == set(U) else f'{X} is not a super key, because {seq(sorted(set(U)-c))} {"is" if len(set(U)-c) == 1 else "are"} missing.']) if t else None
S(N4, 'Attribute closure', 'Start with the given letters. Use any rule whose left side you already have. Stop when nothing new comes.', gen(110, f))
def f(r):
    g = rfd(r)
    if not g: return
    U, Fd = g; K = keys(U, Fd); R_ = {b for _, b in Fd}; must = [c for c in U if c not in R_]; return f'R({seq(U)}) has {fd(Fd)}. Find all candidate keys.', ['Never on a right side, so in every key: ' + (seq(must) or 'none')] + [f'{k}⁺ = {"".join(U)}, and no smaller part of it works' if len(k) > 1 else f'{k}⁺ = {"".join(U)}' for k in K] + [f'**Candidate key{"s" if len(K) > 1 else ""}: {seq(K)}**']
S(N4, 'Finding candidate keys', 'Letters that are never on a right side must be in every key. Begin with them and add as few as possible.', gen(111, f))
def nf(U, Fd):
    K = keys(U, Fd); P_ = set(''.join(K)); b = [(l, a) for l, a in Fd if clo(l, Fd) != set(U)]; b3 = [(l, a) for l, a in b if a not in P_]
    part = [(''.join(s), a) for k in K for n in range(1, len(k)) for s in itertools.combinations(k, n) for a in sorted(clo(s, Fd)-set(s)) if a not in P_]
    return K, P_, b, b3, part
def f(r):
    g = rfd(r)
    if not g: return
    U, Fd = g; K, P_, b, b3, part = nf(U, Fd); v = '1NF' if part else '2NF' if b3 else '3NF' if b else 'BCNF'; f.c[v] = f.c.get(v, 0)
    if f.c[v] >= {'1NF': 7, '2NF': 5, '3NF': 4, 'BCNF': 4}[v]: return
    f.c[v] += 1
    return f'R({seq(U)}) has {fd(Fd)}. What is its highest normal form?', [f'Candidate keys: {seq(K)}. Prime attributes: {seq(sorted(P_))}'] + ([f'{part[0][0]} is only part of a key, but it determines the non-prime {part[0][1]}. This partial dependency breaks 2NF.'] if part else ['No non-prime attribute depends on only a part of a key, so 2NF holds.'] + ([f'In {b3[0][0]} → {b3[0][1]}, the left side is not a super key and {b3[0][1]} is not prime. This breaks 3NF.'] if b3 else [f'In {b[0][0]} → {b[0][1]}, the left side is not a super key, but {b[0][1]} is prime. So 3NF holds and BCNF does not.'] if b else ['Every left side is a super key.'])) + [f'**{v}**']
f.c = {}
S(N4, 'Highest normal form', 'Find the keys first. Then test 2NF, 3NF and BCNF in that order.', gen(112, f))
T5 = '2/unit-04/05-transactions-and-concurrency'
def f(r):
    n = r.choice([2, 3]); ops = [(r.randint(1, n), r.choice('RW'), r.choice('XY')) for _ in range(r.randint(5, 7))]
    if len({o[0] for o in ops}) < n or any(a == b for a, b in zip(ops, ops[1:])): return
    E = {}
    for i, a in enumerate(ops):
        for b in ops[i+1:]:
            if a[0] != b[0] and a[2] == b[2] and 'W' in (a[1], b[1]): E.setdefault((a[0], b[0]), f'{a[1]}{sub(a[0])}({a[2]}) before {b[1]}{sub(b[0])}({b[2]})')
    od = [p for p in itertools.permutations(range(1, n+1)) if all(p.index(a) < p.index(b) for a, b in E)]
    if not E: return
    return f'Is this schedule conflict serialisable? {", ".join(f"{b}{sub(a)}({c})" for a, b, c in ops)}', [f'T{sub(a)} → T{sub(b)}, because of {w}' for (a, b), w in E.items()] + ([f'There is no cycle. **Yes**, same as {" or ".join(" then ".join(f"T{sub(x)}" for x in p) for p in od)}'] if od else ['The arrows make a cycle. **No**'])
S(T5, 'Conflict serialisability', 'Two steps conflict when they are from different transactions, on the same item, and at least one is a write. Draw an arrow from the earlier to the later.', gen(113, f))
Q6 = '2/unit-04/06-query-processing-and-optimization'
def f(r):
    k = r.randrange(3); B = r.choice([512, 1024, 2048, 4096])
    if k == 0:
        K, P_ = r.choice([4, 6, 8, 9, 10, 12]), r.choice([4, 6, 8]); n = (B+K)//(K+P_); return f'A disk block has {B} bytes. A key takes {K} bytes and a block pointer {P_} bytes. What is the largest order (number of children) of a B⁺ tree internal node?', ['n pointers and n − 1 keys must fit.', f'{P_}n + {K}(n − 1) ≤ {B}', f'n ≤ {B+K} ÷ {K+P_} = {num(F(B+K, K+P_))}', f'**n = {n}**']
    N_, R_ = r.choice([10000, 20000, 50000, 100000]), r.choice([50, 100, 128, 200]); bf = B//R_; bl = -(-N_//bf)
    if k == 1: return f'A file has {num(N_)} records of {R_} bytes in blocks of {B} bytes. Records are not split. How many blocks does it need, and how many block reads does a binary search need?', [f'Records in a block = ⌊{B} ÷ {R_}⌋ = {bf}', f'Blocks = ⌈{num(N_)} ÷ {bf}⌉ = **{num(bl)}**', f'⌈log₂ {num(bl)}⌉ = **{math.ceil(math.log2(bl))} reads**']
    e = r.choice([10, 12, 15, 16, 20]); fo = B//e; o = []; b = bl; l = 0
    while b > 1: x = -(-b//fo); o.append(f'Level {l+1}: ⌈{num(b)} ÷ {fo}⌉ = {num(x)} block{"s" if x > 1 else ""}'); b = x; l += 1
    return f'A sorted file has {num(bl)} blocks. Each index entry takes {e} bytes and a block has {B} bytes. How many levels does a multilevel sparse index need, and how many block reads find a record?', [f'Entries in a block = {fo}'] + o + [f'**{l} level{"s" if l > 1 else ""}**, and {l} + 1 = **{l+1} reads**']
S(Q6, 'B⁺ tree order and index size', 'Always find first how many entries fit in one block.', gen(114, f))
W8 = '2/unit-04/08-data-warehousing-and-mining'
def f(r):
    I = ['bread', 'milk', 'tea', 'eggs']; T_ = [sorted(r.sample(I, r.randint(2, 3)), key=I.index) for _ in range(5)]; a, b = r.sample(I, 2); n = sum(a in t for t in T_); m = sum(b in t for t in T_); c = sum(a in t and b in t for t in T_)
    if not c: return
    l = F(c, n)/F(m, 5); return f'Five bills: {"; ".join(seq(t) for t in T_)}. Find the support, confidence and lift of {a} → {b}.', [f'Support = bills with both ÷ all = {c}/5 = **{num(F(c*100, 5))}%**', f'Confidence = both ÷ bills with {a} = {c}/{n} = **{num(F(c*100, n))}%**', f'Lift = confidence ÷ support of {b} = {num(F(c, n))} ÷ {num(F(m, 5))} = **{num(l)}**', 'Lift above 1: they are bought together more than by chance.' if l > 1 else 'Lift is 1: there is no link.' if l == 1 else 'Lift below 1: they are bought together less than by chance.']
S(W8, 'Support, confidence and lift', 'Count the bills. Support uses all bills. Confidence uses only the bills with the left item.', gen(115, f))
def f(r):
    p = sorted(r.sample(range(1, 40), 6)); c = [F(x) for x in r.sample(p, 2)]; o = []; s0 = seq(map(num, c))
    for i in range(9):
        g = [[], []]
        for x in p:
            d = [abs(x-y) for y in c]
            if d[0] == d[1]: return
            g[d[1] < d[0]].append(x)
        n = [F(sum(y), len(y)) for y in g]; o.append(f'Round {i+1}: {st(g[0])} and {st(g[1])}, new means {seq(map(num, n))}')
        if n == c: break
        c = n
    return (f'Group {seq(p)} into 2 clusters by k-means, starting with means {s0}.', o + ['The means do not change any more.', f'**{st(g[0])} and {st(g[1])}**']) if i > 0 else None
S(W8, 'k-means clustering', 'Give each point to the nearest mean, find the new means, and repeat until nothing changes.', gen(116, f))
C1 = '2/unit-08/01-theory-of-computation-basics'
def f(r):
    k = r.randrange(5); n, m = r.randint(2, 7), r.choice([2, 3])
    if k == 0: return f'How many strings of length {n} are there over an alphabet of {m} letters?', [f'Each place has {m} choices.', f'{m}{sup(n)} = **{m**n}**']
    if k == 1: t = (m**(n+1)-1)//(m-1); return f'How many strings of length at most {n} are there over {m} letters? Count the empty string too.', [' + '.join(str(m**i) for i in range(n+1)), f'**{t}**']
    w = r.choice(['abc', 'aab', 'aba', 'abab', 'abcd', 'aaaa', 'abca', 'aabb', 'computer'])
    if k == 2: s = {w[i:j] for i in range(len(w)) for j in range(i+1, len(w)+1)}; return f'How many different non-empty substrings does {w} have?', [f'With all letters different there would be n(n + 1)/2 = {len(w)*(len(w)+1)//2}.', ('They are: ' + seq(sorted(s, key=lambda x: (len(x), x)))) if len(s) < 16 else 'All its letters are different, so nothing repeats.', f'**{len(s)}**']
    if k == 3: return f'List all prefixes of {w[:5]}, and say how many are proper.', [seq(['ε'] + [w[:5][:i] for i in range(1, len(w[:5])+1)]), f'**{len(w[:5])+1} prefixes**. All except {w[:5]} itself are proper: **{len(w[:5])}**']
    A_ = r.sample(['a', 'ab', 'b', 'ba', 'aa', 'ε'], 2); B_ = r.sample(['a', 'ab', 'b', 'ba', 'aa', 'ε'], 2); p = {(x+y).replace('ε', '') or 'ε' for x in A_ for y in B_}; return f'L₁ = {{{seq(A_)}}} and L₂ = {{{seq(B_)}}}. Find L₁L₂.', ['Join each string of L₁ to each string of L₂. ε adds nothing.', f'**{{{seq(sorted(p, key=lambda x: (len(x.replace("ε", "")), x)))}}}**, {len(p)} strings']
S(C1, 'Strings and languages', 'ε is the empty string. Its length is 0.', gen(117, f))
RL = '2/unit-08/02-regular-languages'
import re
rx = [('strings that start with a', 'a(a+b)*', 'a[ab]*'), ('strings that end with b', '(a+b)*b', '[ab]*b'), ('strings that contain ab', '(a+b)*ab(a+b)*', '[ab]*ab[ab]*'), ('strings that start and end with a', 'a + a(a+b)*a', 'a|a[ab]*a'), ('strings of even length', '((a+b)(a+b))*', '([ab][ab])*'), ('strings of odd length', '(a+b)((a+b)(a+b))*', '[ab]([ab][ab])*'), ('strings with an even number of a’s', '(b + ab*a)*', '(b|ab*a)*'), ('strings with exactly one a', 'b*ab*', 'b*ab*'), ('strings with at least two a’s', '(a+b)*a(a+b)*a(a+b)*', '[ab]*a[ab]*a[ab]*'), ('strings with at most one a', 'b* + b*ab*', 'b*|b*ab*'), ('strings that do not contain ab', 'b*a*', 'b*a*'), ('strings that do not contain aa', '(b + ab)*(ε + a)', '(b|ab)*a?'), ('strings whose second letter is a', '(a+b)a(a+b)*', '[ab]a[ab]*'), ('strings whose second letter from the end is a', '(a+b)*a(a+b)', '[ab]*a[ab]'), ('strings whose length is a multiple of 3', '((a+b)(a+b)(a+b))*', '([ab]{3})*'), ('strings that end with aa or bb', '(a+b)*(aa + bb)', '[ab]*(aa|bb)'), ('strings that start and end with different letters', 'a(a+b)*b + b(a+b)*a', 'a[ab]*b|b[ab]*a'), ('strings of length at least 2', '(a+b)(a+b)(a+b)*', '[ab][ab][ab]*'), ('strings of length at most 2', '(ε + a + b)(ε + a + b)', '[ab]?[ab]?'), ('strings with any a’s first and then at least one b', 'a*bb*', 'a*bb*')]
tests = [lambda w: w[:1] == 'a', lambda w: w[-1:] == 'b', lambda w: 'ab' in w, lambda w: w and w[0] == w[-1] == 'a', lambda w: len(w) % 2 == 0, lambda w: len(w) % 2, lambda w: w.count('a') % 2 == 0, lambda w: w.count('a') == 1, lambda w: w.count('a') > 1, lambda w: w.count('a') < 2, lambda w: 'ab' not in w, lambda w: 'aa' not in w, lambda w: w[1:2] == 'a', lambda w: w[-2:-1] == 'a', lambda w: len(w) % 3 == 0, lambda w: w[-2:] in ('aa', 'bb'), lambda w: w and w[0] != w[-1], lambda w: len(w) > 1, lambda w: len(w) < 3, lambda w: bool(re.fullmatch('a*b+', w))]
AL = [''.join(x) for n in range(8) for x in itertools.product('ab', repeat=n)]
def minst(t):  # Myhill–Nerode on short strings
    P_ = [w for w in AL if len(w) <= 4]; Z = [w for w in AL if len(w) <= 4]; return len({tuple(bool(t(p+z)) for z in Z) for p in P_})
it = []; i2 = []
for (d, a, b), t in zip(rx, tests):
    assert all(bool(t(w)) == bool(re.fullmatch(b, w)) for w in AL), d
    y = [w or 'ε' for w in AL if t(w)][:4]; n = [w or 'ε' for w in AL if not t(w)][:3]; it.append((f'Write a regular expression for {d} over {{a, b}}.', [f'In the language: {seq(y)}. Not in it: {seq(n)}.', f'**`{a}`**']))
    i2.append((f'How many states does the smallest DFA have for {d} over {{a, b}}?', ['Count the different things the machine must remember. A dead (trap) state counts too.', f'**{minst(t)} states**']))
S(RL, 'Writing regular expressions', 'Here + means "or", * means "zero or more times". Each answer was tested on all strings up to length 7.', it)
def f(r):
    n = r.choice([2, 3]); Q = [f'q{i}' for i in range(n)]; d = {(q, c): r.choice(Q) for q in Q for c in '01'}; Fi = r.choice(Q); w = ''.join(r.choice('01') for _ in range(r.randint(4, 6))); q = 'q0'; p = [q]
    for c in w: q = d[q, c]; p.append(q)
    return (f'A DFA starts in q0 and accepts in {Fi}. Its moves are: {"; ".join(f"{q} on 0 to {d[q, chr(48)]}, on 1 to {d[q, chr(49)]}" for q in Q)}. Does it accept {w}?', [' → '.join(p), f'It stops in {q}. **{"Accepted" if q == Fi else "Rejected"}**']) if len(set(p)) == n else None
S(RL, 'Running a DFA', 'Start at the start state and follow one arrow for each letter. Only the last state matters.', gen(118, f))
S(RL, 'States in the smallest DFA', 'Ask what the machine must remember after reading some letters. The numbers were worked out in code.', i2)
CF = '2/unit-08/03-context-free-languages'
gm = [('S → aSb ∣ ab', 'aⁿbⁿ, n ≥ 1', 'Each step adds one a in front and one b behind.'), ('S → aSb ∣ ε', 'aⁿbⁿ, n ≥ 0', 'The same, but the empty string is allowed.'), ('S → aS ∣ ε', 'a*', 'Any number of a’s.'), ('S → aS ∣ b', 'a*b', 'Some a’s, then one b.'), ('S → aSa ∣ bSb ∣ c', 'wcwᴿ', 'The right side is the mirror of the left, with c in the middle.'), ('S → aSa ∣ bSb ∣ ε', 'palindromes of even length', 'Letters are added in pairs, one on each side.'), ('S → aSa ∣ bSb ∣ a ∣ b', 'palindromes of odd length', 'One letter stays in the middle.'), ('S → aSbb ∣ ε', 'aⁿb²ⁿ, n ≥ 0', 'Two b’s for each a.'), ('S → aaSb ∣ ε', 'a²ⁿbⁿ, n ≥ 0', 'Two a’s for each b.'), ('S → AB, A → aA ∣ a, B → bB ∣ b', 'aᵐbⁿ, m ≥ 1, n ≥ 1', 'The two parts grow on their own.'), ('S → SS ∣ aSb ∣ ε', 'balanced strings, with a as "(" and b as ")"', 'Every a is closed by a later b.'), ('S → aSb ∣ aS ∣ ε', 'aᵐbⁿ, m ≥ n ≥ 0', 'Extra a’s may be added.'), ('S → aSb ∣ Sb ∣ ε', 'aᵐbⁿ, 0 ≤ m ≤ n', 'Extra b’s may be added.'), ('S → aSc ∣ B, B → bB ∣ ε', 'aⁿbᵐcⁿ, n, m ≥ 0', 'The a’s and c’s match, and the b’s are free.'), ('S → aSc ∣ T, T → bTc ∣ ε', 'aⁿbᵐcⁿ⁺ᵐ, n, m ≥ 0', 'Each a and each b brings one c.'), ('S → AC, A → aAb ∣ ε, C → cC ∣ ε', 'aⁿbⁿcᵐ, n, m ≥ 0', 'The a’s and b’s match, and the c’s are free.'), ('S → aaS ∣ ε', 'an even number of a’s', 'Two a’s are added each time.'), ('S → aB, B → bS ∣ b', '(ab)ⁿ, n ≥ 1', 'a and b take turns.'), ('S → aSbS ∣ bSaS ∣ ε', 'equal numbers of a’s and b’s, in any order', 'Every a is paired with a b.'), ('S → bS ∣ aA, A → aA ∣ bA ∣ ε', 'strings with at least one a', 'After the first a, anything may follow.')]
def lang(g, m=6):
    R_ = {p.split(' → ')[0]: [x.strip().replace('ε', '') for x in p.split(' → ')[1].split('∣')] for p in g.split(', ')}; seen = {'S'}; q = ['S']; out = set()
    while q:
        s = q.pop(); i = next((k for k, c in enumerate(s) if c.isupper()), None)
        if i is None: out.add(s); continue
        for x in R_[s[i]]:
            t = s[:i]+x+s[i+1:]
            if sum(c.islower() for c in t) <= m and len(t) <= m+4 and t not in seen: seen.add(t); q.append(t)
    return {w for w in out if len(w) <= m}
def L_(p, al='abc', m=6): return {w for n in range(m+1) for w in map(''.join, itertools.product(al, repeat=n)) if p(w)}
c_ = lambda w: (w.count('a'), w.count('b'), w.count('c')); so = lambda w: list(w) == sorted(w); rv = lambda w: w == w[::-1]
def bal(w):
    d = 0
    for x in w:
        d += 1 if x == 'a' else -1
        if d < 0: return False
    return d == 0
ck = [lambda w: so(w) and c_(w)[0] == c_(w)[1] >= 1 and not c_(w)[2], lambda w: so(w) and c_(w)[0] == c_(w)[1] and not c_(w)[2], lambda w: set(w) <= {'a'}, lambda w: bool(re.fullmatch('a*b', w)), lambda w: w.count('c') == 1 and rv(w) and w[len(w)//2] == 'c', lambda w: 'c' not in w and rv(w) and len(w) % 2 == 0, lambda w: 'c' not in w and rv(w) and len(w) % 2 == 1, lambda w: so(w) and c_(w)[1] == 2*c_(w)[0] and 'c' not in w, lambda w: so(w) and c_(w)[0] == 2*c_(w)[1] and 'c' not in w, lambda w: bool(re.fullmatch('a+b+', w)), lambda w: 'c' not in w and bal(w), lambda w: so(w) and 'c' not in w and c_(w)[0] >= c_(w)[1], lambda w: so(w) and 'c' not in w and c_(w)[0] <= c_(w)[1], lambda w: so(w) and c_(w)[0] == c_(w)[2], lambda w: so(w) and c_(w)[2] == c_(w)[0]+c_(w)[1], lambda w: so(w) and c_(w)[0] == c_(w)[1], lambda w: set(w) <= {'a'} and len(w) % 2 == 0, lambda w: bool(re.fullmatch('(ab)+', w)), lambda w: 'c' not in w and c_(w)[0] == c_(w)[1], lambda w: 'c' not in w and 'a' in w]
it = []
for (g, l, w), p in zip(gm, ck):
    A_ = lang(g); assert A_ == L_(p), (g, sorted(A_ ^ L_(p))[:5]); it.append((f'Which language does this grammar make? {g}', [f'Shortest strings: {seq([x or "ε" for x in sorted(A_, key=lambda x: (len(x), x))][:5])}', w, f'**{l}**'.replace(l, l.replace('*', '&#42;'))]))
S(CF, 'From a grammar to its language', 'Write the few shortest strings first. The pattern then shows itself. Each answer was tested on all strings up to length 6.', it)
LX = '2/unit-08/06-lexical-and-syntax-analysis'
cd = ['int x = 10;', 'a = b + c * d;', 'if (x > 5) y = 0;', 'printf("Hi %d", n);', 'i++;', 'x += 2;', 'return a[i];', 'for (i = 0; i < n; i++)', 'while (a != b)', 'float r = 3.14;', 'p->next = NULL;', 'x = y == z;', 'char c = \'a\';', '/* add */ s = a + b;', 'z = f(a, b);', 'a[i] = a[i+1];', 'x = -y;', 'if (a && b) c--;', 'int a, b, c;', '{ x = 1; }']
def tok(s): return re.findall(r'"[^"]*"|\'[^\']*\'|\d+\.\d+|\d+|\w+|->|\+\+|--|[+\-*/<>=!]=|&&|\S', re.sub(r'/\*.*?\*/', '', s))
S(LX, 'Counting tokens', 'A token is one smallest unit: keyword, name, number, string, operator or punctuation mark. Spaces and comments are not tokens.', [(f'How many tokens are there in `{s}`?', ['Tokens: ' + ' '.join(f'`{t}`' for t in tok(s)), f'**{len(tok(s))} tokens**']) for s in cd])
gs = ['S → aB ∣ b;B → c ∣ ε', 'S → AB;A → a ∣ ε;B → b', 'S → AB;A → a ∣ ε;B → b ∣ ε', 'S → aSb ∣ ε', 'S → (S) ∣ a', 'E → TX;X → +TX ∣ ε;T → i', 'S → ABc;A → a ∣ ε;B → b ∣ ε', 'S → Aa;A → b ∣ ε', 'S → aAb;A → cA ∣ ε', 'S → AS ∣ b;A → a', 'S → Bd;B → bB ∣ c', 'S → iSX ∣ a;X → eS ∣ ε', 'L → aM;M → ,aM ∣ ε', 'S → AaB;A → c ∣ ε;B → d ∣ ε', 'S → aAC;A → b ∣ ε;C → c', 'S → XY;X → xX ∣ ε;Y → yY ∣ ε', 'T → FY;Y → *FY ∣ ε;F → i ∣ (T)', 'S → aSa ∣ b', 'S → A ∣ B;A → aA ∣ c;B → bB ∣ d', 'D → tL;L → iM;M → ,iM ∣ ε']
it = []
for g in gs:
    R_ = {p.split(' → ')[0]: [x.strip() for x in p.split(' → ')[1].split('∣')] for p in g.split(';')}; Fi = {k: set() for k in R_}; Fo = {k: set() for k in R_}; Fo[next(iter(R_))].add('$')
    def fs(s):
        o = set()
        for c in s:
            if c == 'ε': return {'ε'}
            if c not in R_: return o-{'ε'} | {c}
            o |= Fi[c]-{'ε'}
            if 'ε' not in Fi[c]: return o
        return o | {'ε'}
    for _ in range(9):
        for k, v in R_.items():
            for x in v: Fi[k] |= fs(x)
    for _ in range(9):
        for k, v in R_.items():
            for x in v:
                for i, c in enumerate(x):
                    if c in R_:
                        z = fs(x[i+1:]) if x[i+1:] else {'ε'}; Fo[c] |= z-{'ε'}
                        if 'ε' in z: Fo[c] |= Fo[k]
    ll = all(not (fs(a) & fs(b)) and not ('ε' in fs(a) and fs(b) & Fo[k]) and not ('ε' in fs(b) and fs(a) & Fo[k]) for k, v in R_.items() for a, b in itertools.combinations(v, 2)); h = lambda s: '{' + seq(sorted(s, key=lambda c: (c == 'ε', c == '$', c))) + '}'
    it.append((f'Find FIRST and FOLLOW: {g.replace(";", "; ")}', [f'FIRST: ' + '; '.join(f'{k} = {h(v)}' for k, v in Fi.items()), 'FOLLOW: ' + '; '.join(f'{k} = {h(v)}' for k, v in Fo.items()), '**The grammar is LL(1)**: no two choices start in the same way.' if ll else '**The grammar is not LL(1)**: two choices clash.']))
S(LX, 'FIRST, FOLLOW and LL(1)', 'FIRST: what can a part begin with? FOLLOW: what can come just after it? $ marks the end of the input.', it)
IC = '2/unit-08/08-run-time-system-and-intermediate-code'
ie = ['a + b * c', '(a + b) * c', 'a * b + c * d', '(a + b) * (c - d)', 'a - b - c', 'a + b * c - d', 'a * (b + c) * d', '(a - b) / (c + d)', 'a * b * c', 'a / b + c', '(a + b + c) * d', 'a - (b - c)', 'a * b - c / d', '((a + b) * c) - d', 'a + (b * (c + d))', '(a + b) * (a + b)', 'a * a + b * b', '(a - b) * (a + b)', 'a + a * (b - c) + (b - c) * d', 'b * b - 4 * a * c']
import ast
def tac(s):
    o = []; m = {}
    def g(e):
        if isinstance(e, ast.Name): return e.id
        if isinstance(e, ast.Constant): return str(e.value)
        a, b = g(e.left), g(e.right); p = {ast.Add: '+', ast.Sub: '−', ast.Mult: '×', ast.Div: '÷'}[type(e.op)]; k = f'{a} {p} {b}'; o.append(f't{len(o)+1} = {k}'); return f't{len(o)}'
    g(ast.parse(s, mode='eval').body); return o
def dag(s):
    m = {}
    def g(e):
        if isinstance(e, ast.Name): return e.id
        if isinstance(e, ast.Constant): return str(e.value)
        k = (type(e.op).__name__, g(e.left), g(e.right)); return m.setdefault(k, f'n{len(m)}')
    g(ast.parse(s, mode='eval').body); return len(m)
it = []
for s in ie:
    t = tac(s); d = dag(s); it.append((f'Write three-address code for x = {pt(s) if 0 else s.replace("*", "×").replace("-", "−").replace("/", "÷")}.', t + [f'x = t{len(t)}', f'**{len(t)} temporaries**' + (f'. A DAG shares equal parts, so only {d} operations are needed.' if d < len(t) else ', and no part is repeated')]))
S(IC, 'Three-address code', 'Each line does only one operation and puts it in a new temporary: t1, t2 and so on.', it)
