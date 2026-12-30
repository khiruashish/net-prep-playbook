from core import *
import heapq
A = '2/unit-07/'; A1 = A + '01-arrays-stacks-queues-linked-lists'
def f(r):
    b = r.randrange(1000, 5000, 100); w = r.choice([1, 2, 4, 8]); lo = r.choice([0, 1]); m, n = r.randint(5, 20), r.randint(5, 20); i, j = r.randint(lo+1, m-1+lo), r.randint(lo+1, n-1+lo); k = r.randrange(3)
    if k == 0: return f'Array A starts at address {b} and its first index is {lo}. Each item takes {w} byte{"s" if w > 1 else ""}. Find the address of A[{i}].', [f'{b} + ({i} − {lo}) × {w}', f'**{b+(i-lo)*w}**']
    ro = k == 1; x = (i-lo)*n+(j-lo) if ro else (j-lo)*m+(i-lo); return f'A[{lo}..{m-1+lo}][{lo}..{n-1+lo}] starts at {b} with {w} byte{"s" if w > 1 else ""} for each item, stored {"row" if ro else "column"} by {"row" if ro else "column"}. Find the address of A[{i}][{j}].', [f'There are {m} rows and {n} columns.', f'Items before it: {i-lo} × {n} + {j-lo} = {x}' if ro else f'Items before it: {j-lo} × {m} + {i-lo} = {x}', f'{b} + {x} × {w} = **{b+x*w}**']
S(A1, 'Address of an array item', 'Count how many items come before it, then multiply by the size.', gen(80, f))
def rex(r, d, L):
    if d == 0: return next(L)
    a, b = rex(r, r.randint(0, d-1), L), rex(r, r.randint(0, d-1), L); return (r.choice('+-*/^' if r.random() < .5 else '+*-'), a, b)
PR = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}; pt = lambda s: s.replace('*', '×').replace('-', '−')
def inf(e, p=0, right=False):
    if isinstance(e, str): return e
    q = PR[e[0]]; s = inf(e[1], q, e[0] == '^') + e[0] + inf(e[2], q, e[0] != '^'); return '(' + s + ')' if q < p or (q == p and right) else s
def post(e): return e if isinstance(e, str) else post(e[1])+post(e[2])+e[0]
def pre(e): return e if isinstance(e, str) else e[0]+pre(e[1])+pre(e[2])
def shunt(s):
    o = ''; K = []; T_ = []
    for c in s:
        if c.isalnum(): o += c
        elif c == '(': K.append(c)
        elif c == ')':
            while K[-1] != '(': o += K.pop()
            K.pop()
        else:
            while K and K[-1] != '(' and (PR[K[-1]] > PR[c] or PR[K[-1]] == PR[c] and c != '^'): o += K.pop()
            K.append(c)
        T_.append((c, ''.join(K) or 'empty', o or '–'))
    while K: o += K.pop()
    return o, T_
def f(r):
    e = rex(r, r.randint(2, 3), iter('ABCDEFGHIJ')); s = inf(e); 
    if not 5 <= len(s) <= 13: return
    p, T_ = shunt(s); assert p == post(e), s
    if r.random() < .3: return f'Change {pt(s)} to prefix.', ['Put each operator in front of its two parts, starting with the one done first.', f'**{pt(pre(e))}**']
    return f'Change {pt(s)} to postfix.', [table(['Read', 'Stack', 'Output'], [[pt(x) for x in t] for t in T_]), f'Empty the stack at the end: **{pt(p)}**']
S(A1, 'Infix to postfix and prefix', '^ is highest, then × and /, then + and −. ^ works from right to left, the others from left to right.', gen(81, f))
def f(r):
    n = r.randint(3, 5); e = rex(r, 2, iter(str(r.randint(1, 9)) for _ in range(10)))
    s = post(e); K = []; o = []
    if len(s) < 5: return
    for c in s:
        if c.isdigit(): K.append(F(int(c)))
        else:
            b, a = K.pop(), K.pop()
            if c == '^' and (b > 3 or b < 0) or c == '/' and (b == 0 or (a/b).denominator > 1) or a.denominator > 1: return
            v = {'+': a+b, '-': a-b, '*': a*b}.get(c) if c in '+-*' else a/b if c == '/' else a**int(b); K.append(v); o.append(f'{pt(c)}: {num(a)} {pt(c)} {num(b)} = {num(v)}. Stack: {seq(map(num, K))}')
    return f'Evaluate the postfix expression {pt(" ".join(s))}.', ['Push the numbers. At an operator, take out two. The one taken out first goes on the right.'] + o + [f'**{num(K[0])}**']
S(A1, 'Evaluating postfix with a stack', 'Read from left to right. Only one number is left at the end.', gen(82, f))
def f(r):
    n = r.randint(5, 8); q = []; fr_, rr = 0, 0; o = []; ops = []
    for _ in range(9):
        if r.random() < .62: x = r.randint(10, 99); ops.append(f'add {x}'); (o.append(f'add {x}: full, not added') if len(q) == n-1 else (q.append(x), o.append(f'add {x} at place {rr}, rear becomes {(rr+1) % n}')))
        else:
            ops.append('remove'); 
            if q: o.append(f'remove {q.pop(0)}, front becomes {(fr_+1) % n}'); fr_ = (fr_+1) % n
            else: o.append('remove: empty, nothing happens')
            continue
        if 'full' not in o[-1]: rr = (rr+1) % n
    return f'A circular queue has {n} places, with front = rear = 0, and one place always stays empty. Do: {", ".join(ops)}. Where are front and rear?', o + [f'**front = {fr_}, rear = {rr}**, items: {seq(q) or "none"}', f'Number of items = (rear − front + {n}) mod {n} = {(rr-fr_) % n}']
S(A1, 'Circular queue', 'Move the pointers with (x + 1) mod n. Rear shows the next free place.', gen(83, f))
T2 = A + '02-trees'
class N:
    def __init__(s, k): s.k = k; s.l = s.r = None
def ins(t, k):
    if not t: return N(k)
    if k < t.k: t.l = ins(t.l, k)
    else: t.r = ins(t.r, k)
    return t
def tv(t, o): return [] if not t else {'p': [t.k]+tv(t.l, o)+tv(t.r, o), 'i': tv(t.l, o)+[t.k]+tv(t.r, o), 'q': tv(t.l, o)+tv(t.r, o)+[t.k]}[o]
def ht(t): return -1 if not t else 1+max(ht(t.l), ht(t.r))
def kids(t): return [] if not t else ([f'{t.k}: ' + ', '.join(x for x in (f'left {t.l.k}' if t.l else '', f'right {t.r.k}' if t.r else '') if x)] if t.l or t.r else []) + kids(t.l) + kids(t.r)
def f(r):
    a = r.sample(range(1, 99), r.randint(6, 9)); t = None
    for x in a: t = ins(t, x)
    return f'Insert {seq(a)} into an empty binary search tree. Give the three traversals and the height.', [f'Root {t.k}. Children are ' + '; '.join(kids(t)), f'Preorder: {seq(tv(t, "p"))}', f'Inorder: {seq(tv(t, "i"))} (always sorted)', f'Postorder: {seq(tv(t, "q"))}', f'**Height = {ht(t)}** (counted in edges)']
S(T2, 'Building a binary search tree', 'Smaller goes left, larger goes right. Inorder must come out sorted.', gen(84, f))
def f(r):
    a = list('ABCDEFGHIJ'[:r.randint(5, 8)]); r.shuffle(a)
    def b(x):
        if not x: return None
        i = r.randrange(len(x)); t = N(x[i]); t.l, t.r = b(x[:i]), b(x[i+1:]); return t
    t = b(a); k = r.choice('pq'); I = tv(t, 'i'); X = tv(t, k); L, R_ = tv(t.l, 'i'), tv(t.r, 'i'); return f'Inorder is {seq(I, " ")}. {"Preorder" if k == "p" else "Postorder"} is {seq(X, " ")}. Find the {"postorder" if k == "p" else "preorder"}.', [f'The root is the {"first" if k == "p" else "last"} of the {"preorder" if k == "p" else "postorder"}: {t.k}', f'In the inorder, left of {t.k}: {seq(L, " ") or "nothing"}. Right of it: {seq(R_, " ") or "nothing"}.', 'Do the same for each side. Children are ' + '; '.join(kids(t)), f'**{seq(tv(t, "q" if k == "p" else "p"), " ")}**']
S(T2, 'Rebuilding a tree from two traversals', 'Inorder plus one of the other two fixes the tree.', gen(85, f))
def f(r):
    a = r.sample(range(1, 99), r.randint(6, 8)); m = r.choice(['max', 'min']); h = []; o = []
    B = (lambda x, y: x > y) if m == 'max' else (lambda x, y: x < y)
    if r.random() < .5:
        for x in a:
            h.append(x); i = len(h)-1
            while i and B(h[i], h[(i-1)//2]): h[i], h[(i-1)//2] = h[(i-1)//2], h[i]; i = (i-1)//2
            o.append(f'Insert {x}: {seq(h)}')
        return f'Insert {seq(a)} one by one into an empty {m}-heap. Write the final array.', o + [f'**{seq(h)}**']
    h = a[:]; n = len(h)
    for s in range(n//2-1, -1, -1):
        i = s
        while 2*i+1 < n:
            c = 2*i+1
            if c+1 < n and B(h[c+1], h[c]): c += 1
            if not B(h[c], h[i]): break
            h[i], h[c] = h[c], h[i]; i = c
        o.append(f'Fix from place {s}: {seq(h)}')
    return f'Turn the array {seq(a)} into a {m}-heap by build-heap (from the last parent to the root).', o + [f'**{seq(h)}**']
S(T2, 'Building a heap', 'Places start at 0. The children of place i are 2i + 1 and 2i + 2. One-by-one insertion and build-heap can give different heaps.', gen(86, f))
def f(r):
    k = r.randrange(7); h = r.randint(2, 9); n = r.randint(3, 60); m = r.randint(2, 5)
    if k == 0: return f'What are the largest and smallest numbers of nodes in a binary tree of height {h} (in edges)?', [f'Largest: 2{sup(h+1)} − 1 = **{2**(h+1)-1}**', f'Smallest: a single chain, **{h+1}**']
    if k == 1: return f'A binary tree has {n} leaves. How many nodes have two children?', ['Nodes with two children = leaves − 1, in every binary tree.', f'**{n-1}**']
    if k == 2: return f'A full binary tree has {n} internal nodes (each with two children). How many nodes does it have in all?', [f'Leaves = {n} + 1 = {n+1}', f'2 × {n} + 1 = **{2*n+1}**']
    if k == 3: n = r.randint(2, 7); c = math.comb(2*n, n)//(n+1); return f'How many different binary search trees can hold {n} different keys?', [f'Catalan number: C({2*n}, {n}) ÷ ({n} + 1) = {math.comb(2*n, n)} ÷ {n+1}', f'**{c}**']
    if k == 4: return f'What is the smallest height (in edges) of a binary tree with {n} nodes?', [f'⌊log₂ {n}⌋', f'**{n.bit_length()-1}**']
    if k == 5: return f'A complete {m}-ary tree has {n} internal nodes, each with {m} children. How many leaves does it have?', [f'All nodes = {m} × {n} + 1 = {m*n+1}', f'Leaves = {m*n+1} − {n} = **{m*n+1-n}**']
    h = r.randint(1, 8); a, b = 1, 2; q = [a, b]
    for _ in range(h): q.append(q[-1]+q[-2]+1)
    return f'What is the smallest number of nodes in an AVL tree of height {h} (in edges)?', ['N(h) = N(h − 1) + N(h − 2) + 1, with N(0) = 1 and N(1) = 2', f'{seq(q[:h+1])}', f'**{q[h]}**']
S(T2, 'Counting nodes, leaves and height', 'Height here is counted in edges. Some books count levels, so check the question.', gen(87, f))
G3 = A + '03-graphs-and-hashing'
def f(r):
    m = r.choice([7, 10, 11, 13]); K = r.sample(range(10, 100), r.randint(5, 6)); w = r.choice(['linear probing', 'quadratic probing', 'chaining', 'double hashing']); T_ = [None]*m; o = []; co = 0
    if w == 'double hashing' and m == 10: return
    for k in K:
        h = k % m
        if w == 'chaining': T_[h] = (T_[h] or [])+[k]; o.append(f'{k} mod {m} = {h}' + (', chain ' + ' → '.join(map(str, T_[h])) if len(T_[h]) > 1 else '')); co += len(T_[h]) > 1; continue
        st_ = 1 if w[0] == 'l' else 5-k % 5; tr_ = []
        for i in range(m):
            p = (h+(i*i if w[0] == 'q' else i*st_)) % m; tr_.append(p)
            if T_[p] is None: T_[p] = k; break
        else: return
        co += len(tr_) > 1; o.append(f'{k} mod {m} = {h}' + (f' is taken, try {seq(tr_[1:])}, placed at {tr_[-1]}' if len(tr_) > 1 else ''))
    if not co: return
    return f'Insert {seq(K)} into a hash table of size {m} with h(k) = k mod {m} and {w}' + (', step = 5 − (k mod 5)' if w[0] == 'd' else ', trying h + i²' if w[0] == 'q' else '') + '. Where does each key go?', o + ['**' + ', '.join(f'{i}: {" → ".join(map(str, x)) if isinstance(x, list) else x}' for i, x in enumerate(T_) if x is not None) + '**', f'Load factor = {len(K)} ÷ {m} = {num(F(len(K), m))}']
S(G3, 'Hashing and collisions', 'A collision is when the place is already taken. Each method has its own way to find another place.', gen(88, f))
P4 = A + '04-performance-analysis'
lp = [('for (i = 0; i < n; i++) x++;', 'n times', 'Θ(n)'), ('for (i = 0; i < n; i += 2) x++;', 'n/2 times; a constant does not matter', 'Θ(n)'), ('for (i = 1; i < n; i *= 2) x++;', 'i = 1, 2, 4, 8, …', 'Θ(log n)'), ('for (i = n; i > 0; i /= 3) x++;', 'n is divided by 3 each time', 'Θ(log n)'), ('for (i = 0; i < n; i++) for (j = 0; j < n; j++) x++;', 'n × n', 'Θ(n²)'), ('for (i = 0; i < n; i++) for (j = 0; j < i; j++) x++;', '0 + 1 + … + (n − 1) = n(n − 1)/2', 'Θ(n²)'), ('for (i = 0; i < n; i++) for (j = 1; j < n; j *= 2) x++;', 'n times log n', 'Θ(n log n)'), ('for (i = 1; i < n; i *= 2) for (j = 0; j < i; j++) x++;', '1 + 2 + 4 + … is less than 2n', 'Θ(n)'), ('for (i = 1; i * i <= n; i++) x++;', 'stops when i passes √n', 'Θ(√n)'), ('for (i = 0; i < n; i++) x++; for (j = 0; j < n; j++) x++;', 'n + n = 2n; loops one after another are added', 'Θ(n)'), ('for (i = 0; i < 100; i++) x++;', 'always 100, whatever n is', 'Θ(1)'), ('for (i = 0; i < n; i++) for (j = 0; j < 100; j++) x++;', '100n', 'Θ(n)'), ('for (i = 0; i < n; i++) for (j = i; j < n; j++) for (k = 0; k < n; k++) x++;', 'about n²/2 pairs, each with n steps', 'Θ(n³)'), ('for (i = 2; i < n; i = i * i) x++;', 'i = 2, 4, 16, 256, …; the power doubles', 'Θ(log log n)'), ('for (i = 1; i <= n; i++) for (j = 1; j <= n; j += i) x++;', 'n/1 + n/2 + n/3 + … = n × (1 + 1/2 + 1/3 + …)', 'Θ(n log n)'), ('for (i = 0; i < n; i++) for (j = 0; j < i * i; j++) x++;', '0² + 1² + 2² + … is about n³/3', 'Θ(n³)'), ('for (i = 1; i < n; i *= 2) for (j = 1; j < n; j *= 2) x++;', 'log n × log n', 'Θ((log n)²)'), ('for (i = n; i > 1; i /= 2) for (j = 0; j < n; j++) x++;', 'log n rounds of n steps', 'Θ(n log n)'), ('for (i = 0; i * i < n; i++) for (j = 0; j < n; j++) x++;', '√n rounds of n steps', 'Θ(n√n)'), ('for (i = n; i > 0; i /= 2) for (j = 0; j < i; j++) x++;', 'n + n/2 + n/4 + … is less than 2n', 'Θ(n)')]
S(P4, 'Time of a loop', 'Count how many times the inside runs. Loops inside each other multiply. Loops one after another add.', [(f'What is the time of this code? `{a}`', [f'It runs {b}.' if b[0] in 'n√' and 'times' in b[:9] else f'Count: {b}.', f'**{c}**']) for a, b, c in lp])
def f(r):
    b = r.choice([2, 2, 3, 4]); a = r.choice([1, 2, 3, 4, 5, 7, 8, 9, 16]); d = r.choice([0, 1, 2, 3]); fx = ['1', 'n', 'n²', 'n³'][d]; e = math.log(a, b); E_ = round(e) if abs(e-round(e)) < 1e-9 else None; es = str(E_) if E_ is not None else f'log{sub(b)} {a} ≈ {e:.2f}'
    pw = lambda k: {0: '1', 1: 'n'}.get(k, f'n{sup(k)}')
    lead = pw(E_) if E_ is not None else f'n^(log{sub(b)} {a})'
    if E_ == d: w, ans = f'They are equal, so multiply by log n (case 2).', f'Θ({"" if d == 0 else fx + " "}log n)'
    elif e > d: w, ans = f'n to the power {es} grows faster than {fx} (case 1).', f'Θ({lead})'
    else: w, ans = f'{fx} grows faster (case 3). The extra condition also holds: a ÷ b{sup(d)} is less than 1.', f'Θ({fx})'
    return f'Solve T(n) = {a if a > 1 else ""}T(n/{b}) + {fx}.', [f'a = {a}, b = {b}, so log{sub(b)} {a} = {es.split("≈ ")[-1]}', w, f'**{ans}**']
S(P4, 'Master theorem', 'Compare f(n) with n raised to log_b a. The one that grows faster wins. If they are equal, multiply by log n.'.replace('log_b a', 'the power log a to the base b'), gen(89, f))
S5 = A + '05-searching-and-sorting'
def f(r):
    n = r.randint(9, 16); a = sorted(r.sample(range(1, 99), n)); k = r.choice(a) if r.random() < .7 else r.choice([x for x in range(1, 99) if x not in a]); l, h = 0, n-1; o = []; ok = False
    while l <= h:
        m = (l+h)//2
        if a[m] == k: o.append(f'low {l}, high {h}, middle {m}: {a[m]}, found'); ok = True; break
        o.append(f'low {l}, high {h}, middle {m}: {a[m]} is too {"small, go right" if a[m] < k else "big, go left"}')
        if a[m] < k: l = m+1
        else: h = m-1
    return f'Search for {k} by binary search in {seq(a)}. How many items are looked at?', o + [f'**{len(o)} item{"s" if len(o) > 1 else ""}**, ' + (f'found at place {m} (counting from 0)' if ok else 'and it is not there')]
S(S5, 'Binary search', 'Middle = (low + high) ÷ 2, rounded down. Places start at 0.', gen(90, f))
def f(r):
    a = r.sample(range(1, 60), 6); k = r.choice(['bubble', 'selection', 'insertion']); x = a[:]; o = []; sw = 0; p = r.randint(2, 3)
    for t in range(p):
        if k == 'bubble':
            for j in range(5-t):
                if x[j] > x[j+1]: x[j], x[j+1] = x[j+1], x[j]
        elif k == 'selection': m = min(range(t, 6), key=lambda j: x[j]); x[t], x[m] = x[m], x[t]
        else:
            j = t+1
            while j and x[j-1] > x[j]: x[j-1], x[j] = x[j], x[j-1]; j -= 1
        o.append(f'After pass {t+1}: {seq(x)}')
    inv = sum(a[i] > a[j] for i in range(6) for j in range(i+1, 6)); return f'Do {p} passes of {k} sort (small to large) on {seq(a)}.', [{'bubble': 'Each pass carries the largest one left to the end.', 'selection': 'Each pass puts the smallest one left in its place.', 'insertion': 'Each pass puts the next item in its place among those on its left.'}[k]] + o[:-1] + [f'**{o[-1]}**'] + ([f'Total swaps to sort fully = number of pairs in the wrong order = {inv}'] if k != 'selection' else [])
S(S5, 'Passes of bubble, selection and insertion sort', 'Exams often show the list after some passes and ask which sort it is.', gen(91, f))
def f(r):
    a = r.sample(range(1, 90), 7)
    if r.random() < .5:
        x = a[:]; p = x[-1]; i = -1; o = []
        for j in range(6):
            if x[j] <= p: i += 1; ch = i != j; x[i], x[j] = x[j], x[i]; o.append(f'{x[i]} ≤ {p}, goes to place {i}: {seq(x)}')
        x[i+1], x[-1] = x[-1], x[i+1]; return f'Do one partition of quick sort on {seq(a)} with the last item as the pivot (Lomuto method).', o + [f'Put the pivot after them: **{seq(x)}**', f'{p} is now in its final place, {i+1}.']
    a = a + [r.choice([z for z in range(1, 90) if z not in a])]; o = []; c = [[v] for v in a]
    while len(c) > 1: c = [sorted(c[i]+c[i+1]) for i in range(0, len(c), 2)]; o.append('Merge: ' + ' ∣ '.join(seq(y) for y in c))
    return f'Sort {seq(a)} with bottom-up merge sort. Show each round.', ['Start with 8 lists of one item. Join them two by two.'] + o + [f'**{seq(c[0])}**']
S(S5, 'Quick sort partition and merge sort', 'After a partition the pivot is in its final place, with smaller items on its left.', gen(92, f))
D6 = A + '06-design-techniques'
def f(r):
    n = r.choice([3, 4]); w = [r.randint(1, 7) for _ in range(n)]; v = [r.randint(5, 40) for _ in range(n)]; W = r.randint(6, 12)
    if sum(w) <= W or len({F(a, b) for a, b in zip(v, w)}) < n: return
    if r.random() < .5:
        o = []; c = W; t = F(0)
        for i in sorted(range(n), key=lambda i: -F(v[i], w[i])):
            q = min(c, w[i]); 
            if not q: break
            t += F(v[i]*q, w[i]); c -= q; o.append(f'Take {"all" if q == w[i] else f"{q}/{w[i]}"} of item {i+1}: value {num(F(v[i]*q, w[i]))}, room left {c}')
        return f'Fractional knapsack: room {W}, weights {seq(w)}, values {seq(v)}. Find the best value.', ['Value per unit: ' + seq(num(F(a, b)) for a, b in zip(v, w))] + o + [f'**{num(t)}**']
    b = max((sum(v[i] for i in s), s) for k in range(n+1) for s in itertools.combinations(range(n), k) if sum(w[i] for i in s) <= W); d = [0]*(W+1); o = []
    for i in range(n):
        for c in range(W, w[i]-1, -1): d[c] = max(d[c], d[c-w[i]]+v[i])
        o.append(f'With items 1 to {i+1}: {seq(d)}')
    assert d[W] == b[0]; return f'0/1 knapsack: room {W}, weights {seq(w)}, values {seq(v)}. Find the best value.', [f'Best value for room 0, 1, 2, …, {W}, adding one item at a time:'] + o + [f'**{b[0]}**, by taking item{"s" if len(b[1]) > 1 else ""} {seq(i+1 for i in b[1])}']
S(D6, 'Knapsack: fractional and 0/1', 'Fractional: be greedy by value per unit weight. 0/1: greedy can fail, so use the table.', gen(93, f))
def f(r):
    a = ''.join(r.choice('ABCD') for _ in range(r.randint(5, 6))); b = ''.join(r.choice('ABCD') for _ in range(r.randint(4, 6))); m, n = len(a), len(b); T_ = [[0]*(n+1) for _ in range(m+1)]
    for i in range(m):
        for j in range(n): T_[i+1][j+1] = T_[i][j]+1 if a[i] == b[j] else max(T_[i][j+1], T_[i+1][j])
    s = ''; i, j = m, n
    while i and j:
        if a[i-1] == b[j-1]: s = a[i-1]+s; i -= 1; j -= 1
        elif T_[i-1][j] >= T_[i][j-1]: i -= 1
        else: j -= 1
    return (f'Find the longest common subsequence of {a} and {b}.', ['Same letter: diagonal + 1. Otherwise: the larger of up and left. Row by row:'] + [f'{a[i]}: {seq(T_[i+1][1:], " ")}' for i in range(m)] + [f'**Length {len(s)}**, for example {s}']) if len(s) > 1 else None
S(D6, 'Longest common subsequence', 'The letters must keep their order but need not be side by side. There can be more than one answer of the same length.', gen(94, f))
def f(r):
    n = r.choice([3, 3, 4]); p = [r.choice([2, 3, 4, 5, 6, 8, 10, 15, 20]) for _ in range(n+1)]; nm = 'ABCD'
    def al(i, j): return [(0, nm[i])] if i == j else [(x+y+p[i]*p[k+1]*p[j+1], '('+u+v+')') for k in range(i, j) for x, u in al(i, k) for y, v in al(k+1, j)]
    L = sorted(al(0, n-1)); return (f'Matrices {seq(nm[:n])} have sizes {seq(f"{p[i]}×{p[i+1]}" for i in range(n))}. What is the smallest number of multiplications for the product {nm[:n]}?', [f'{s[1:-1]}: {num(c)}' for c, s in L] + [f'**{num(L[0][0])}**, as {L[0][1][1:-1]}']) if L[0][0] < L[1][0] else None
S(D6, 'Matrix chain multiplication', 'Multiplying p×q by q×r costs p × q × r. Add the costs for each way to place the brackets.', gen(95, f))
def f(r):
    n = r.randint(4, 6); q = r.sample(range(3, 50), n); h = [(x, i, c, {c: ''}) for i, (x, c) in enumerate(zip(q, 'ABCDEF'))]; heapq.heapify(h); o = []; i = n
    while len(h) > 1:
        a, b = heapq.heappop(h), heapq.heappop(h)
        if h and b[0] == h[0][0]: return
        o.append(f'Join {a[2]} ({a[0]}) and {b[2]} ({b[0]}) = {a[0]+b[0]}'); heapq.heappush(h, (a[0]+b[0], i, a[2]+b[2], {**{k: '0'+v for k, v in a[3].items()}, **{k: '1'+v for k, v in b[3].items()}})); i += 1
    c = h[0][3]; t = sum(x*len(c[k]) for x, k in zip(q, 'ABCDEF')); return f'Letters {seq("ABCDEF"[:n])} appear {seq(q)} times. Find a Huffman code and the total number of bits.', o + ['Codes (0 for the smaller side): ' + seq(f'{k} = {c[k]}' for k in sorted(c)), f'Bits = ' + ' + '.join(f'{x}×{len(c[k])}' for x, k in zip(q, 'ABCDEF')) + f' = **{t}**', f'Average = {num(F(t, sum(q)))} bits for each letter']
S(D6, 'Huffman coding', 'Always join the two smallest. The code lengths matter; 0 and 1 may be exchanged.', gen(96, f))
G7 = A + '07-graph-algorithms'
def rg(r, n, e, lo=1, hi=15):
    V = 'ABCDEF'[:n]; al = list(itertools.combinations(V, 2)); 
    E = r.sample(al, e); W = r.sample(range(lo, hi+5), e); s = {V[0]}
    for _ in range(n):
        for a, b in E:
            if a in s or b in s: s |= {a, b}
    return (V, dict(zip(sorted(E), W))) if len(s) == n else None
el = lambda E: seq(f'{a}{b} {w}' for (a, b), w in E.items())
def f(r):
    g = rg(r, 5, r.randint(6, 8))
    if not g: return
    V, E = g; d = {v: 0 if v == 'A' else 999 for v in V}; done = []; o = []; pv = {}
    while len(done) < 5:
        u = min((v for v in V if v not in done), key=lambda v: (d[v], v)); done.append(u); ch = []
        for (a, b), w in E.items():
            if u in (a, b):
                v = b if a == u else a
                if v not in done and d[u]+w < d[v]: d[v] = d[u]+w; pv[v] = u; ch.append(f'{v} = {d[v]}')
        o.append(f'Fix {u} ({d[u]})' + (': now ' + seq(ch) if ch else ''))
    def pth(v): return v if v == 'A' else pth(pv[v])+v
    return f'Undirected edges with weights: {el(E)}. Find the shortest distances from A by Dijkstra.', o + ['**' + ', '.join(f'{v} = {d[v]}' for v in V[1:]) + '**', 'Paths: ' + seq(pth(v) for v in V[1:])]
S(G7, 'Dijkstra’s shortest paths', 'Fix the nearest vertex, then improve its neighbours. Repeat. Weights must not be negative.', gen(97, f))
def f(r):
    g = rg(r, r.choice([5, 6]), r.randint(7, 9))
    if not g: return
    V, E = g; k = r.choice(['Kruskal', 'Prim']); o = []; t = 0; ch = []
    if k == 'Kruskal':
        c = {v: v for v in V}
        for (a, b), w in sorted(E.items(), key=lambda x: x[1]):
            if len(ch) == len(V)-1: break
            if c[a] == c[b]: o.append(f'{a}{b} {w}: skip, it closes a cycle'); continue
            x = c[b]; c = {v: c[a] if y == x else y for v, y in c.items()}; ch.append(a+b); t += w; o.append(f'{a}{b} {w}: take')
    else:
        s = {'A'}
        while len(s) < len(V): (a, b), w = min(((e, w) for e, w in E.items() if (e[0] in s) != (e[1] in s)), key=lambda x: x[1]); s |= {a, b}; ch.append(a+b); t += w; o.append(f'Take {a}{b} {w}. In the tree: {seq(sorted(s), "")}')
    return f'Edges with weights: {el(E)}. Find the minimum spanning tree by {k}’s method' + (', starting at A.' if k == 'Prim' else '.'), o + [f'**Weight {t}**, edges {seq(ch)}']
S(G7, 'Minimum spanning tree', 'Kruskal takes edges from small to large and skips cycles. Prim grows one tree. A tree on n vertices has n − 1 edges.', gen(98, f))
def f(r):
    g = rg(r, 6, r.randint(6, 9))
    if not g: return
    V, E = g; ad = {v: sorted({b if a == v else a for a, b in E if v in (a, b)}) for v in V}; k = r.choice(['BFS', 'DFS']); o = []
    if k == 'BFS':
        q = ['A']; s = ['A']
        while q:
            u = q.pop(0); n = [x for x in ad[u] if x not in s]; s += n; q += n; o.append(f'Visit {u}' + (f', add {seq(n)}' if n else '') + (f'. Queue: {seq(q)}' if q else '. Queue empty'))
    else:
        s = []
        def go(u, p):
            s.append(u); o.append(f'Visit {u}' + (f' from {p}' if p else ''))
            for x in ad[u]:
                if x not in s: go(x, u)
        go('A', '')
    return f'Edges: {seq(a+b for a, b in E)}. Give the {k} order from A, taking neighbours in alphabetical order.', o + [f'**{seq(s, " ")}**']
S(G7, 'BFS and DFS orders', 'BFS uses a queue and goes level by level. DFS goes as deep as it can, then comes back.', gen(99, f))
N9 = A + '09-advanced-algorithms'
def f(r):
    a, b = r.randint(100, 999), r.randint(20, 400); o = []; x, y = a, b
    while y: o.append(f'{x} = {x//y} × {y} + {x%y}'); x, y = y, x % y
    return (f'Find gcd({a}, {b}) by Euclid’s method, and the LCM.', o + [f'**gcd = {x}**', f'LCM = {a} × {b} ÷ {x} = {num(a*b//x)}']) if len(o) > 2 else None
S(N9, 'Euclid’s algorithm', 'Divide, then divide the old divisor by the remainder. The last remainder that is not zero is the gcd.', gen(100, f))
def f(r):
    a, e, m = r.randint(2, 20), r.randint(5, 40), r.randint(7, 60); o = []; p = a % m; v = 1; b = f'{e:b}'
    if a >= m: return
    us = []
    for i, c in enumerate(b[::-1]):
        if i: q = p; p = p*p % m; o.append(f'{a}{sup(2**i)} = {q}² = {q*q} = {p} mod {m}')
        if c == '1': us.append((2**i, p)); v = v*p % m
    assert v == pow(a, e, m); return f'Find {a}{sup(e)} mod {m}.', [f'{e} = {seq((x for x, _ in us[::-1]), " + ")}'] + o + [f'Multiply {seq((y for _, y in us), " × ")} mod {m} = **{v}**']
S(N9, 'Modular powers by repeated squaring', 'Write the power in binary, square again and again, and multiply only the needed ones.', gen(101, f))
