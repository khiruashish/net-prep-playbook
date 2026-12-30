from core import *
L = '2/unit-01/01-mathematical-logic'
fm = "p ∨ ¬p;p ∧ ¬p;p → q;(p → q) ∧ p;(p ∧ (p → q)) → q;p → (q → p);(p → q) ↔ (¬q → ¬p);(p → q) ↔ (q → p);(p ∧ q) → p;p → (p ∧ q);p → (p ∨ q);(p ∨ q) ∧ (¬p ∧ ¬q);((p ∨ q) ∧ ¬p) → q;((p → q) ∧ q) → p;¬(p ∧ q) ↔ (¬p ∨ ¬q);(p ∧ q) ∧ (p → ¬q);(p → q) ∨ (q → p);((p → q) ∧ (q → r)) → (p → r);(p ∨ q) → r;(p ↔ q) ∧ (p ↔ ¬q)".split(';')
def lg(s):
    t = [c for c in s if c != ' ']; i = [0]
    def pk(): return t[i[0]] if i[0] < len(t) else ''
    def a():
        c = pk(); i[0] += 1
        if c == '¬': return ('¬', a())
        if c == '(': e = b(); assert pk() == ')'; i[0] += 1; return e
        assert c.islower(); return c
    def b():
        x = a()
        if pk() and pk() in '∧∨→↔⊕': o = pk(); i[0] += 1; return (o, x, a())
        return x
    e = b(); assert i[0] == len(t), s; return e
def le(e, v):
    if isinstance(e, str): return v[e]
    if e[0] == '¬': return not le(e[1], v)
    x, y = le(e[1], v), le(e[2], v); return {'∧': x and y, '∨': x or y, '→': not x or y, '↔': x == y, '⊕': x != y}[e[0]]
def lt(s): V = [c for c in 'pqrs' if c in s]; return V, [(r, le(lg(s), dict(zip(V, r)))) for r in itertools.product((True, False), repeat=len(V))]
TF = lambda b: 'T' if b else 'F'
it = []
for s in fm:
    V, t = lt(s); y = [b for _, b in t]; k = 'Tautology (always true)' if all(y) else 'Contradiction (always false)' if not any(y) else 'Contingency (sometimes true, sometimes false)'
    w = [f'Rows for {seq(V, "")} = {seq(seq(map(TF, r), "") for r, _ in t)}', f'Values: {seq(map(TF, y))}']
    if any(y) and not all(y): w.append('For example, it is false when ' + ', '.join(f'{a} = {TF(b)}' for a, b in zip(V, next(r for r, b in t if not b))))
    it.append((f'Is {s} a tautology, a contradiction or a contingency?', w + [f'**{k}**']))
S(L, 'Tautology, contradiction or contingency', 'Only one case makes p → q false: p true and q false.', it)
pq = [('it rains', 'the match stops', 'the match does not stop', 'it does not rain'), ('a number is divisible by 4', 'it is even', 'it is not even', 'it is not divisible by 4'), ('Ravi studies', 'he passes', 'he does not pass', 'he does not study'), ('the switch is on', 'the lamp glows', 'the lamp does not glow', 'the switch is not on'), ('a shape is a square', 'it has four sides', 'it does not have four sides', 'it is not a square'), ('the file is open', 'it cannot be deleted', 'it can be deleted', 'the file is not open'), ('x = 2', 'x² = 4', 'x² is not 4', 'x is not 2')]
it = []
for i in range(20):
    p, q, nq, np = pq[i % 7]; k = i // 7; A = f'If {p}, then {q}.'
    it.append((f'Write the {["converse", "contrapositive", "inverse"][k]} of: "{A}"', [['Converse: swap the two parts.', 'Contrapositive: swap the two parts and deny both.', 'Inverse: deny both parts but do not swap.'][k], '**' + [f'If {q}, then {p}.', f'If {nq}, then {np}.', f'If {np}, then {nq}.'][k] + '**', ['It does not always have the same truth value as the first sentence.', 'It always has the same truth value as the first sentence.', 'It has the same truth value as the converse, not as the first sentence.'][k]]))
S(L, 'Converse, inverse and contrapositive', 'Only the contrapositive means the same as the first sentence.', it)
eq = "p → q|¬p ∨ q;¬(p → q)|p ∧ ¬q;p → q|q → p;p → q|¬q → ¬p;¬(p ∨ q)|¬p ∨ ¬q;¬(p ∧ q)|¬p ∨ ¬q;p ↔ q|(p → q) ∧ (q → p);p ⊕ q|¬(p ↔ q);p ∧ (q ∨ r)|(p ∧ q) ∨ (p ∧ r);p → (q → r)|(p ∧ q) → r;(p → q) → r|p → (q → r);p ∨ (p ∧ q)|p;p ∧ (p ∨ q)|q;¬p → q|p ∨ q;(p → r) ∧ (q → r)|(p ∨ q) → r;(p → r) ∧ (q → r)|(p ∧ q) → r;p → (q ∧ r)|(p → q) ∧ (p → r);¬p ↔ q|p ↔ ¬q;p ∨ (q ∧ r)|(p ∨ q) ∧ r;¬(¬p ∧ q)|p ∨ ¬q".split(';')
it = []
for l in eq:
    a, b = l.split('|'); V = [c for c in 'pqr' if c in l]; R_ = list(itertools.product((True, False), repeat=len(V))); x = [le(lg(a), dict(zip(V, r))) for r in R_]; y = [le(lg(b), dict(zip(V, r))) for r in R_]; bad = [r for r, i, j in zip(R_, x, y) if i != j]
    it.append((f'Are {a} and {b} equivalent?', [f'First: {seq(map(TF, x), " ")}', f'Second: {seq(map(TF, y), " ")}', '**Yes**, every row matches' if not bad else '**No**. They differ when ' + ', '.join(f'{i} = {TF(j)}' for i, j in zip(V, bad[0]))]))
S(L, 'Are the two statements equivalent?', 'Compare the truth values row by row, starting from all true.', it)
en = [('Every student passed.', '∀x (S(x) → P(x))', 'S(x): x is a student. P(x): x passed. "Every" goes with →.'), ('Some student passed.', '∃x (S(x) ∧ P(x))', '"Some" goes with ∧.'), ('No student passed.', '∀x (S(x) → ¬P(x))', 'The same as ¬∃x (S(x) ∧ P(x)).'), ('Not every student passed.', '∃x (S(x) ∧ ¬P(x))', 'At least one student did not pass.'), ('Only students passed.', '∀x (P(x) → S(x))', 'Whoever passed is a student. The arrow turns round.'), ('Everyone likes someone.', '∀x ∃y L(x, y)', 'The person liked can change with x.'), ('Someone is liked by everyone.', '∃y ∀x L(x, y)', 'One fixed person y for all x.'), ('Nobody likes everyone.', '¬∃x ∀y L(x, y)', 'The same as ∀x ∃y ¬L(x, y).'), ('Everyone likes himself or herself.', '∀x L(x, x)', 'The same person is in both places.'), ('All birds can fly.', '∀x (B(x) → F(x))', 'B(x): x is a bird. F(x): x can fly.'), ('Some birds cannot fly.', '∃x (B(x) ∧ ¬F(x))', 'This is the negation of "all birds can fly".'), ('Every even number greater than 2 is not prime.', '∀x ((E(x) ∧ x > 2) → ¬P(x))', 'Two conditions stand before the arrow.'), ('There is no largest integer.', '∀x ∃y (y > x)', 'For any number there is a bigger one.'), ('Every number has a square.', '∀x ∃y (y = x²)', 'y depends on x.'), ('There is a number that is smaller than or equal to every natural number.', '∃x ∀y (x ≤ y)', 'One fixed x works for all y. It is the smallest one.'), ('You can enter if you have a ticket.', 'T → E', '"E if T" means T → E.'), ('You can enter only if you have a ticket.', 'E → T', '"E only if T" means E → T.'), ('You can enter if and only if you have a ticket.', 'E ↔ T', 'Both directions.'), ('You cannot enter unless you have a ticket.', '¬T → ¬E', 'The same as E → T.'), ('It is cold but it is not raining.', 'C ∧ ¬R', '"But" is AND.')]
S(L, 'From English to symbols', 'Rule: ∀ goes with →, and ∃ goes with ∧.', [(f'Write in symbols: "{a}"', [c, f'**{b}**']) for a, b, c in en])
T = '2/unit-01/02-sets-and-relations'
def f(r):
    U = list(range(1, 11)); A, B, Q = [set(r.sample(U, r.randint(3, 5))) for _ in range(3)]; s = lambda x: st(sorted(x))
    k = r.choice([('A ∪ B', A | B, 'everything in A or B'), ('A ∩ B', A & B, 'only what is in both'), ('A − B', A - B, 'in A but not in B'), ('B − A', B - A, 'in B but not in A'), ('A ⊕ B', A ^ B, 'in exactly one of them'), ('A′', set(U) - A, 'in U but not in A'), ('(A ∪ B)′', set(U) - A - B, 'outside both'), ('A ∩ (B ∪ C)', A & (B | Q), f'first B ∪ C = {s(B|Q)}'), ('(A − B) ∪ C', (A - B) | Q, f'first A − B = {s(A-B)}'), ('(A ∩ B) − C', (A & B) - Q, f'first A ∩ B = {s(A&B)}')])
    return f'U = {{1, 2, …, 10}}, A = {s(A)}, B = {s(B)}' + (f', C = {s(Q)}' if 'C' in k[0] else '') + f'. Find {k[0]}.', [f'{k[0]}: {k[2]}.', f'**{s(k[1])}**']
S(T, 'Set operations', 'U is the set of everything we are talking about.', gen(41, f))
def f(r):
    n = r.choice([3, 3, 4]); A = range(1, n+1); X = [(a, b) for a in A for b in A]; m = r.randrange(5); R_ = set(r.sample(X, r.randint(2, 5)))
    if m > 0: R_ |= {(a, a) for a in A}
    if m in (2, 3): R_ |= {(b, a) for a, b in R_}
    if m >= 3:
        for _ in range(4): R_ |= {(a, d) for a, b in R_ for c, d in R_ if b == c}
    if len(R_) > 9 or not R_: return
    re = [a for a in A if (a, a) not in R_]; sy = [(a, b) for a, b in sorted(R_) if (b, a) not in R_]; an = [(a, b) for a, b in sorted(R_) if a < b and (b, a) in R_]; tr = [(p, q, (p[0], q[1])) for p in sorted(R_) for q in sorted(R_) if p[1] == q[0] and (p[0], q[1]) not in R_]
    pp = lambda p: f'({p[0]}, {p[1]})'
    w = ['Reflexive: ' + (f'no, {pp((re[0], re[0]))} is missing' if re else 'yes'), 'Symmetric: ' + (f'no, {pp(sy[0])} is there but {pp(sy[0][::-1])} is not' if sy else 'yes'), 'Antisymmetric: ' + (f'no, both {pp(an[0])} and {pp(an[0][::-1])} are there' if an else 'yes'), 'Transitive: ' + (f'no, {pp(tr[0][0])} and {pp(tr[0][1])} are there but {pp(tr[0][2])} is not' if tr else 'yes')]
    e, p = not re and not sy and not tr, not re and not an and not tr
    return f'On {st(A)}, R = {{{seq(map(pp, sorted(R_)))}}}. Which properties does R have?', w + ['**' + ('Both an equivalence relation and a partial order' if e and p else 'Equivalence relation' if e else 'Partial order' if p else 'Neither an equivalence relation nor a partial order') + '**']
S(T, 'Properties of a relation', 'Equivalence = reflexive + symmetric + transitive. Partial order = reflexive + antisymmetric + transitive.', gen(42, f))
def f(r):
    m, n = r.randint(2, 5), r.randint(2, 5); k = r.randrange(7); P = math.perm
    if k == 0: return f'How many functions are there from a set of {m} elements to a set of {n}?', [f'Each of the {m} elements has {n} choices.', f'{n}{sup(m)} = **{n**m}**']
    if k == 1: return f'How many one-to-one functions are there from a set of {m} elements to a set of {n}?', ([' × '.join(str(n-i) for i in range(m)), f'**{P(n, m)}**'] if m <= n else [f'{m} is more than {n}, so two elements must share a value.', '**0**'])
    if k == 2:
        t = sum((-1)**i * math.comb(n, i) * (n-i)**m for i in range(n+1)); return f'How many onto functions are there from a set of {m} elements to a set of {n}?', ([f'{m} is less than {n}, so some element is always missed.', '**0**'] if m < n else ['Take away the functions that miss some element: Σ (−1)ⁱ C(n, i)(n − i)ᵐ', ' '.join(('+ ' if i % 2 == 0 else '− ') + f'{math.comb(n, i)}×{(n-i)**m}' for i in range(n))[2:], f'**{t}**'])
    if k == 3: return f'How many relations are there from a set of {m} elements to a set of {n}?', [f'There are {m} × {n} = {m*n} pairs. Each is in or out.', f'2{sup(m*n)} = **{num(2**(m*n))}**']
    if k == 4: return f'How many subsets does a set of {m+n} elements have, and how many are proper?', [f'2{sup(m+n)} = **{2**(m+n)}**', f'All except the set itself: **{2**(m+n)-1}**']
    if k == 5: return f'How many reflexive relations are there on a set of {n} elements?', [f'The {n} pairs (a, a) must be in. The other {n*n-n} are free.', f'2{sup(n*n-n)} = **{num(2**(n*n-n))}**']
    return f'How many symmetric relations are there on a set of {n} elements?', [f'Free choices: {n} pairs (a, a) and {n*(n-1)//2} twin pair{"s" if n > 2 else ""} such as (a, b) with (b, a).', f'2{sup(n*(n+1)//2)} = **{num(2**(n*(n+1)//2))}**']
S(T, 'Counting functions, relations and subsets', 'Ask how many free choices there are, then multiply.', gen(43, f))
CN = '2/unit-01/03-counting-and-induction'
def f(r):
    k = r.randrange(7); n, m = r.randint(5, 10), r.randint(2, 4); C, P = math.comb, math.perm
    if k == 0: return f'In how many ways can {m} people out of {n} stand in a row?', ['Order matters, so use P(n, r).', f'{" × ".join(str(n-i) for i in range(m))} = **{num(P(n, m))}**']
    if k == 1: return f'In how many ways can a team of {m} be chosen from {n} people?', ['Order does not matter, so use C(n, r).', f'{P(n, m)} ÷ {math.factorial(m)} = **{C(n, m)}**']
    if k == 2: return f'In how many ways can {n} people sit at a round table?', ['Turning the table changes nothing, so fix one person.', f'({n} − 1)! = **{num(math.factorial(n-1))}**']
    if k == 3: return f'In how many ways can {n} same sweets be given to {m} children?', [f'Stars and bars: C({n} + {m} − 1, {m} − 1) = C({n+m-1}, {m-1})', f'**{C(n+m-1, m-1)}**']
    if k == 4: return f'In how many ways can {n} same sweets be given to {m} children so that each gets at least one?', [f'Give one to each first. {n-m} are left.', f'C({n} − 1, {m} − 1) = C({n-1}, {m-1}) = **{C(n-1, m-1)}**']
    if k == 5:
        w = r.choice(['BANANA', 'LEVEL', 'BALLOON', 'SUCCESS', 'MATHEMATICS', 'COMMITTEE', 'INDIA', 'ENGINEERING', 'APPLE', 'STATISTICS']); d = {c: w.count(c) for c in w if w.count(c) > 1}; t = math.factorial(len(w))
        for v in d.values(): t //= math.factorial(v)
        return f'In how many ways can the letters of {w} be arranged?', [f'{len(w)} letters. Repeated: ' + seq(f'{c} {v} times' for c, v in d.items()), f'{len(w)}! ÷ (' + ' × '.join(f'{v}!' for v in d.values()) + f') = **{num(t)}**']
    b, g = r.randint(4, 7), r.randint(3, 6); x, y = r.randint(1, 3), r.randint(1, 3); return f'In how many ways can {x} {"boy" if x == 1 else "boys"} and {y} {"girl" if y == 1 else "girls"} be chosen from {b} boys and {g} girls?', [f'C({b}, {x}) = {C(b, x)} and C({g}, {y}) = {C(g, y)}', f'Both must happen, so multiply: **{C(b, x)*C(g, y)}**']
S(CN, 'Permutations and combinations', 'First ask: does the order matter? Then ask: can things repeat?', gen(44, f))
def f(r):
    if r.random() < .5:
        n = r.choice([100, 200, 300, 500, 1000]); a, b = r.sample([2, 3, 4, 5, 6, 7, 9, 10], 2); l = math.lcm(a, b); x, y, z = n//a, n//b, n//l; q = r.random() < .5
        return f'How many numbers from 1 to {n} are divisible by ' + (f'neither {a} nor {b}' if q else f'{a} or {b}') + '?', [f'By {a}: {x}. By {b}: {y}. By both (LCM {l}): {z}.', f'{x} + {y} − {z} = {x+y-z}'] + ([f'{n} − {x+y-z} = **{n-x-y+z}**'] if q else [f'**{x+y-z}**'])
    b, k = r.choice([(7, 'days of the week'), (12, 'months'), (26, 'first letters'), (10, 'last digits'), (4, 'suits of cards')]); m = r.randint(2, 5); return f'How many {"cards" if b == 4 else "people" if b != 10 else "numbers"} are needed to be sure that at least {m} share one of the {b} {k}?', [f'Worst case: {m-1} in each of the {b} boxes, which is {b*(m-1)}. One more forces a match.', f'{b} × {m-1} + 1 = **{b*(m-1)+1}**']
S(CN, 'Inclusion–exclusion and pigeonhole', 'Take away what was counted twice. For pigeonhole, fill every box as much as allowed, then add one.', gen(45, f))
PR = '2/unit-01/04-probability'
D2 = list(itertools.product(range(1, 7), repeat=2))
def f(r):
    k = r.randrange(5)
    if k == 0: s = r.randint(2, 12); w = [d for d in D2 if sum(d) == s]; return f'Two dice are thrown. What is the probability that the sum is {s}?', [f'Good results: {seq(w)}', f'{len(w)} out of 36 = **{fr(F(len(w), 36))}**']
    if k == 1: s = r.randint(8, 11); w = sum(sum(d) >= s for d in D2); return f'Two dice are thrown. What is the probability that the sum is at least {s}?', [f'Sums {s} to 12 can happen in {" + ".join(str(sum(sum(d) == i for d in D2)) for i in range(s, 13))} = {w} ways.', f'{w} out of 36 = **{fr(F(w, 36))}**']
    if k == 2: n = r.randint(3, 6); j = r.randint(1, n-1); return f'A fair coin is thrown {n} times. What is the probability of exactly {j} head{"s" if j > 1 else ""}?', [f'C({n}, {j}) = {math.comb(n, j)} good results out of 2{sup(n)} = {2**n}', f'**{fr(F(math.comb(n, j), 2**n))}**']
    if k == 3: n = r.randint(3, 6); return f'A fair coin is thrown {n} times. What is the probability of at least one head?', [f'The opposite is "no head": 1/{2**n}', f'1 − 1/{2**n} = **{fr(1-F(1, 2**n))}**']
    a, b = r.randint(3, 7), r.randint(2, 6); t = a+b; c = r.choice(['both red', 'one of each colour']); p = F(a*(a-1), t*(t-1)) if c == 'both red' else F(2*a*b, t*(t-1)); return f'A bag has {a} red and {b} blue balls. Two are taken out without putting any back. What is the probability of {c}?', [f'{a}/{t} × {a-1}/{t-1}' if c == 'both red' else f'Red then blue, or blue then red: 2 × {a}/{t} × {b}/{t-1}', f'**{fr(p)}**']
S(PR, 'Dice, coins and balls', 'Probability = good results ÷ all results, when all results are equally likely.', gen(46, f))
def f(r):
    p = r.choice([1, 2, 5, 10, 20, 30, 40]); s = r.choice([80, 90, 95, 98]); q = r.choice([2, 5, 10, 20]); n = 10000; a = p*s; b = (100-p)*q
    x = r.choice(['a machine part is faulty', 'an email is spam', 'a bank note is fake']); y = {'a machine part is faulty': ('faulty', 'part', 'parts'), 'an email is spam': ('spam', 'email', 'emails'), 'a bank note is fake': ('fake', 'note', 'notes')}[x]
    return f'{p}% of {y[2]} are {y[0]}. A checker flags {s}% of the {y[0]} ones, and also flags {q}% of the good ones by mistake. A{"n" if y[1][0] in "aeiou" else ""} {y[1]} is flagged. What is the probability that it is really {y[0]}?', [f'Imagine 10,000 {y[2]}: {num(p*100)} {y[0]}, {num((100-p)*100)} good.', f'Flagged: {num(a)} {y[0]} and {num(b)} good.', f'{num(a)} ÷ ({num(a)} + {num(b)}) = **{num(F(a, a+b), 3)}**']
S(PR, 'Bayes’ theorem with counting', 'Imagine 10,000 things and count. It is the same as the formula and much easier.', gen(47, f))
GR = '2/unit-01/05-group-theory'
def f(r):
    n = r.randint(6, 30)
    if r.random() < .6: a = r.randint(2, n-1); g = math.gcd(a, n); m = [a*i % n for i in range(1, n//g+1)]; return f'What is the order of {a} in Z{sub(n)} (addition mod {n})?', [f'Order = n ÷ gcd(a, n) = {n} ÷ gcd({a}, {n}) = {n} ÷ {g}', f'**{n//g}**'] + ([f'Check: {seq(m)}'] if len(m) < 13 else [])
    u = [i for i in range(1, n) if math.gcd(i, n) == 1]; return f'Which elements generate Z{sub(n)}, and how many are there?', [f'a is a generator when gcd(a, {n}) = 1.', f'**{seq(u)}**: {len(u)} generators' + ('' if n < 40 else '')]
S(GR, 'Orders and generators in Zₙ', 'Keep adding the element until you get 0. The number of steps is its order.', gen(48, f))
def f(r):
    n = r.choice([5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]); u = [i for i in range(1, n) if math.gcd(i, n) == 1]; a = r.choice(u[1:]); p = [a]
    while p[-1] != 1: p.append(p[-1]*a % n)
    i = pow(a, -1, n); return f'In the group of units mod {n} (multiplication), find the order and the inverse of {a}.', [f'Powers of {a}: {seq(p)}', f'It reaches 1 after {len(p)} steps, so the **order is {len(p)}**', f'{a} × {i} = {a*i} = 1 mod {n}, so the **inverse is {i}**']
S(GR, 'Multiplication mod n: order and inverse', 'The units are the numbers with no common factor with n.', gen(49, f))
def f(r):
    n = r.randint(4, 7); p = list(range(1, n+1)); r.shuffle(p); s = set(); c = []
    for i in range(1, n+1):
        if i in s: continue
        y = [i]; s.add(i); j = p[i-1]
        while j != i: y.append(j); s.add(j); j = p[j-1]
        c.append(y)
    c2 = [y for y in c if len(y) > 1]
    if not c2: return
    o = math.lcm(*map(len, c)); t = sum(len(y)-1 for y in c); return f'A permutation sends {seq(range(1, n+1))} to {seq(p)}. Write its cycles, its order, and say if it is even or odd.', ['Start at 1 and follow the arrows until you return.', 'Cycles: **' + ''.join('(' + seq(y, ' ') + ')' for y in c2) + '**', f'Order = LCM of the lengths {seq(map(len, c2))} = **{o}**', f'Swaps needed = {t}, so it is **{"even" if t % 2 == 0 else "odd"}**']
S(GR, 'Permutations and cycles', 'A cycle of length k is k − 1 swaps.', gen(50, f))
GT = '2/unit-01/06-graph-theory'
def f(r):
    n = r.randint(4, 7); d = sorted((r.randint(0, n-1) for _ in range(n)), reverse=True); q = f'Can a simple graph have the degrees {seq(d)}?'
    if sum(d) % 2: return (q, [f'The sum is {sum(d)}, which is odd.', '**No.** The sum of degrees is always 2 × edges.']) if r.random() < .3 else None
    x = d[:]; o = []; ok = True
    while x and x[0]:
        k = x[0]; y = x[1:]
        if k > len(y): ok = False; o.append(f'{k} neighbours are needed but only {len(y)} vertices are left'); break
        y = [v-1 if i < k else v for i, v in enumerate(y)]; o.append(f'Remove {k}, take 1 from the next {k}: {seq(y)}'.replace('-', '−')); x = sorted(y, reverse=True)
        if x[-1] < 0: ok = False; break
        if x != y: o.append(f'Sort again: {seq(x)}')
    import networkx as nx; assert nx.is_graphical(d) == ok
    return q, [f'The sum is {sum(d)}, which is even, so go on (Havel–Hakimi).'] + o + ['**Yes**, we reached all zeros' if ok else '**No**']
S(GT, 'Is this degree list possible?', 'Havel–Hakimi: remove the largest degree k, take 1 away from the next k numbers, sort, repeat.', gen(51, f))
def f(r):
    k = r.randrange(8); n, m = r.randint(3, 12), r.randint(2, 9)
    if k == 0: return f'How many edges are there in the complete graph K{sub(n)}?', [f'{n} × {n-1} ÷ 2 = **{n*(n-1)//2}**']
    if k == 1: return f'How many edges and vertices does K{sub(m)},{sub(n)} have?', [f'Each of the {m} joins each of the {n}.', f'**{m*n} edges, {m+n} vertices**']
    if k == 2: return f'A graph has {n*2} vertices, each of degree 3. How many edges does it have?', [f'Sum of degrees = {n*2} × 3 = {n*6}', f'Half of it: **{n*3}**']
    if k == 3: e = n+m-2; return f'A connected planar graph has {n} vertices and {e} edges. How many regions does it have?', ['Euler’s formula: V − E + R = 2', f'R = 2 − {n} + {e} = **{2-n+e}** (the outside counts too)'] if e <= 3*n-6 and n >= 3 else ['', '']
    if k == 4: return f'Does K{sub(n)} have an Euler circuit?', [f'Every vertex has degree {n-1}.', '**Yes**, all degrees are even' if n % 2 else '**No**, the degrees are odd']
    if k == 5: return f'How many edges does a forest with {n+m} vertices and {m} trees have?', ['Each tree has one edge less than its vertices.', f'{n+m} − {m} = **{n}**']
    if k == 6: return f'What is the chromatic number of the cycle C{sub(n)}?', ['Colour round the cycle: red, blue, red, blue…', '**2**, because the length is even' if n % 2 == 0 else '**3**, because the length is odd and the last vertex touches both colours']
    return f'What is the largest number of edges in a simple planar graph with {n} vertices?', [f'3V − 6 = 3 × {n} − 6 = **{3*n-6}**']
S(GT, 'Counting edges, regions and colours', 'Most of these need one formula. The first step is to choose the right one.', gen(52, lambda r: (lambda x: x if x[1][0] else None)(f(r))))
O = '2/unit-01/08-optimization'
def f(r):
    a, b, c, d = [r.randint(1, 4) for _ in range(4)]; p, q = r.randint(2, 9), r.randint(2, 9); e, g = r.randint(8, 24), r.randint(8, 24); D_ = a*d-b*c
    if not D_: return
    x, y = F(e*d-b*g, D_), F(a*g-e*c, D_); V = {(F(0), F(0)), (min(F(e, a), F(g, c)), F(0)), (F(0), min(F(e, b), F(g, d)))}
    if x > 0 and y > 0: V.add((x, y))
    else: return
    if x.denominator > 1 or y.denominator > 1: return
    V = sorted(V); z = [p*u+q*v for u, v in V]
    if z.count(max(z)) > 1: return
    i = z.index(max(z)); t = lambda k, s: (str(k) if k > 1 else '') + s
    return f'Maximise Z = {t(p, "x")} + {t(q, "y")} with {t(a, "x")} + {t(b, "y")} ≤ {e}, {t(c, "x")} + {t(d, "y")} ≤ {g}, x ≥ 0, y ≥ 0.', [f'The two lines meet at ({fr(x)}, {fr(y)}).', 'Test the corners: ' + '; '.join(f'({fr(u)}, {fr(v)}) gives {num(w)}' for (u, v), w in zip(V, z)), f'**Z = {num(z[i])} at x = {fr(V[i][0])}, y = {fr(V[i][1])}**']
S(O, 'Linear programming by corners', 'The best value is always at a corner of the allowed region. Find the corners and test each one.', gen(53, f))
def tr(r):
    s = [r.randrange(10, 60, 5) for _ in range(3)]; d = [r.randrange(10, 60, 5) for _ in range(2)]; d.append(sum(s)-sum(d))
    if d[2] < 10: return
    return s, d, [r.sample(range(1, 16), 3) for _ in range(3)]
def f(r):
    t = tr(r)
    if not t: return
    s, d, c = t; m = r.choice(['north-west corner', 'least cost']); S_, D_ = s[:], d[:]; o = []; T_ = 0; cells = sorted((c[i][j], i, j) for i in range(3) for j in range(3))
    if m == 'least cost' and len({x[0] for x in cells}) < 9: return
    i = j = 0
    while sum(S_):
        if m == 'least cost': _, i, j = next(x for x in cells if S_[x[1]] and D_[x[2]])
        else:
            while not S_[i]: i += 1
            while not D_[j]: j += 1
        q = min(S_[i], D_[j]); S_[i] -= q; D_[j] -= q; T_ += q*c[i][j]; o.append(f'S{sub(i+1)} → D{sub(j+1)}: {q} units × {c[i][j]} = {q*c[i][j]}')
    return f'Find the first plan and its cost by the {m} method. Costs are S₁: {seq(c[0])}; S₂: {seq(c[1])}; S₃: {seq(c[2])}. Supply is {seq(s)}. Demand is {seq(d)}.', o + [f'**Cost = {num(T_)}**', 'This is only a starting plan. It may not be the cheapest.']
S(O, 'Transportation: first plan', 'North-west corner starts at the top left and ignores cost. Least cost always takes the cheapest free cell.', gen(54, f))
def f(r):
    c = [[r.randint(1, 20) for _ in range(3)] for _ in range(3)]; w = sorted((sum(c[i][p[i]] for i in range(3)), p) for p in itertools.permutations(range(3)))
    if w[0][0] == w[1][0]: return
    a = [[x-min(l) for x in l] for l in c]; mn = [min(a[i][j] for i in range(3)) for j in range(3)]; b = [[a[i][j]-mn[j] for j in range(3)] for i in range(3)]; p = w[0][1]; z = all(b[i][p[i]] == 0 for i in range(3)); R_ = lambda m: '; '.join(seq(l) for l in m)
    return f'Give three jobs to three workers at the lowest cost. The costs for jobs 1, 2, 3 are: A: {seq(c[0])}; B: {seq(c[1])}; C: {seq(c[2])}.', [f'Take the smallest number out of each row: {R_(a)}', f'Then out of each column: {R_(b)}', 'Choose one zero in each row and column.' if z else 'The zeros are not enough for all three, so cover them with the fewest lines and adjust once more.', '**' + ', '.join(f'{"ABC"[i]} does job {p[i]+1}' for i in range(3)) + f'**: {" + ".join(str(c[i][p[i]]) for i in range(3))} = **{w[0][0]}**']
S(O, 'Assignment problem', 'This is the Hungarian method. Each answer was checked against all six possible ways.', gen(55, f))
