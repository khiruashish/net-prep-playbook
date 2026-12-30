from core import *
G = '2/unit-03/'
def f(r):
    w, h = r.choice([(640, 480), (800, 600), (1024, 768), (1280, 1024), (1920, 1080), (320, 200)]); b = r.choice([1, 4, 8, 16, 24, 32]); k = r.randrange(3); hz = r.choice([50, 60, 75, 85])
    if k == 0: return f'How much memory does a {w} × {h} screen need with {b} bit{"s" if b > 1 else ""} for each pixel?', [f'{w} × {h} × {b} = {num(w*h*b)} bits', f'÷ 8 = {num(w*h*b//8)} bytes', f'÷ 1024 = **{num(F(w*h*b, 8192))} KB**']
    if k == 1: return f'How many colours can a {w} × {h} screen with {b} bit{"s" if b > 1 else ""} for each pixel show?' , [f'2{sup(b)} = **{num(2**b)}**', 'The number of pixels does not matter here.']
    return f'A {w} × {h} screen is drawn {hz} times a second. Ignoring the return time of the beam, how long does one pixel take?', [f'Pixels in one second = {w} × {h} × {hz} = {num(w*h*hz)}', f'1 ÷ {num(w*h*hz)} s = **{num(F(10**9, w*h*hz))} ns**']
S(G+'07-graphics-basics', 'Frame buffer, colours and pixel time', 'Memory = width × height × bits for each pixel.', gen(140, f))
def f(r):
    x0, y0 = r.randint(0, 9), r.randint(0, 9); dx = r.randint(4, 8); dy = r.randint(1, dx-1); x1, y1 = x0+dx, y0+dy
    if r.random() < .5:
        p = 2*dy-dx; x, y = x0, y0; o = [f'dx = {dx}, dy = {dy}, first p = 2dy − dx = {num(p)}']; P_ = [(x, y)]
        for _ in range(dx): q = p; x += 1; (y, p) = (y+1, p+2*dy-2*dx) if p >= 0 else (y, p+2*dy); P_.append((x, y)); o.append(f'p = {num(q)}, {"0 or more: go up" if q >= 0 else "negative: stay level"}, plot ({x}, {y})')
        return f'Draw the line from ({x0}, {y0}) to ({x1}, {y1}) by Bresenham’s method.', o + [f'**{" ".join(f"({a}, {b})" for a, b in P_)}**']
    m = F(dy, dx); P_ = [(x0+i, math.floor(y0+m*i+F(1, 2))) for i in range(dx+1)]; return f'Draw the line from ({x0}, {y0}) to ({x1}, {y1}) by DDA.', [f'dx = {dx}, dy = {dy}, so take {dx} steps: x grows by 1 and y by {num(m, 3)}', 'y before rounding: ' + seq(num(y0+m*i) for i in range(dx+1)), f'**{" ".join(f"({a}, {b})" for a, b in P_)}**', 'A half is rounded up.']
S(G+'07-graphics-basics', 'Drawing a line: DDA and Bresenham', 'DDA adds the slope and rounds. Bresenham uses only whole numbers: if p ≥ 0, go up and add 2dy − 2dx; if not, add 2dy.', gen(141, f))
V = G + '08-2-d-geometry-and-viewing'; pn = lambda x, y: f'({fr(x)}, {fr(y)})'
def f(r):
    x, y = r.randint(-6, 9), r.randint(-6, 9); k = r.randrange(6); a, b = r.randint(-5, 5), r.randint(-5, 5); g = lambda v: f'({fr(v)})' if v < 0 else fr(v)
    if k == 0: return f'Translate {pn(x, y)} by ({fr(a)}, {fr(b)}).', [f'({fr(x)} + {g(a)}, {fr(y)} + {g(b)})', f'**{pn(x+a, y+b)}**']
    if k == 1: s, t = r.choice([2, 3, F(1, 2)]), r.choice([2, 3, 4]); return f'Scale {pn(x, y)} by {fr(s)} in x and {t} in y, about the origin.', [f'({fr(x)} × {fr(s)}, {fr(y)} × {t})', f'**{pn(x*s, y*t)}**']
    if k in (2, 3):
        d = r.choice([90, 180, 270]); R_ = {90: lambda p, q: (-q, p), 180: lambda p, q: (-p, -q), 270: lambda p, q: (q, -p)}[d]; w = {90: '(−y, x)', 180: '(−x, −y)', 270: '(y, −x)'}[d]
        if k == 2: return f'Rotate {pn(x, y)} by {d}° anticlockwise about the origin.', [f'For {d}°: (x, y) → {w}', f'**{pn(*R_(x, y))}**']
        u, v = x-a, y-b; p, q = R_(u, v); return f'Rotate {pn(x, y)} by {d}° anticlockwise about {pn(a, b)}.', [f'Move the centre to the origin: {pn(u, v)}', f'Rotate, (x, y) → {w}: {pn(p, q)}', f'Move back: **{pn(p+a, q+b)}**']
    if k == 4: n, z, w = r.choice([('the x-axis', (x, -y), '(x, −y)'), ('the y-axis', (-x, y), '(−x, y)'), ('the origin', (-x, -y), '(−x, −y)'), ('the line y = x', (y, x), '(y, x)'), ('the line y = −x', (-y, -x), '(−y, −x)')]); return f'Reflect {pn(x, y)} in {n}.', [f'(x, y) → {w}', f'**{pn(*z)}**']
    s = r.randint(2, 4); return f'Shear {pn(x, y)} in the x direction with factor {s}.', ['x′ = x + factor × y, and y stays', f'{fr(x)} + {s} × {g(y)}', f'**{pn(x+s*y, y)}**']
S(V, 'Moving, scaling, turning and reflecting a point', 'To turn about another point: move it to the origin, turn, and move back.', gen(142, f))
def f(r):
    a, b = r.choice([0, 10, 20]), r.choice([0, 10, 20]); W, H = r.choice([20, 40, 50, 100]), r.choice([20, 40, 50, 100]); c, d = r.choice([0, 100, 200]), r.choice([0, 50, 100]); P_, Q = r.choice([100, 200, 400]), r.choice([100, 200, 300]); x, y = a+W*r.randint(1, 9)//10, b+H*r.randint(1, 9)//10; X, Y = c+F((x-a)*P_, W), d+F((y-b)*Q, H)
    return f'The window goes from ({a}, {b}) to ({a+W}, {b+H}). The viewport goes from ({c}, {d}) to ({c+P_}, {d+Q}). Where does ({x}, {y}) go?', [f'Scale in x = {P_} ÷ {W} = {num(F(P_, W))}, scale in y = {Q} ÷ {H} = {num(F(Q, H))}', f'x = {c} + ({x} − {a}) × {num(F(P_, W))} = {num(X)}', f'y = {d} + ({y} − {b}) × {num(F(Q, H))} = {num(Y)}', f'**({num(X)}, {num(Y)})**']
S(V, 'Window to viewport', 'Find how far the point is from the window corner, scale it, and add the viewport corner.', gen(143, f))
def f(r):
    L, B_, R_, T = 10, 10, 40, 30; p, q = [(r.randint(0, 50), r.randint(0, 40)) for _ in range(2)]; c = lambda p: f'{int(p[1] > T)}{int(p[1] < B_)}{int(p[0] > R_)}{int(p[0] < L)}'; a, b = c(p), c(q); n = f'{int(a, 2) & int(b, 2):04b}'
    if p == q: return
    v = 'all inside' if a == b == '0000' else 'outside, drop it' if n != '0000' else 'must be cut'; f.c[v] = f.c.get(v, 0)+1
    if f.c[v] > 7: return
    return f'The clip window goes from (10, 10) to (40, 30). Find the region codes of {p} and {q}, and say what Cohen–Sutherland does with the line between them.', [f'{p}: **{a}**', f'{q}: **{b}**', f'AND of the codes = {n}', {'all inside': '**Accept**: both codes are 0000', 'outside, drop it': '**Reject**: the AND is not 0000, so both ends are outside the same edge', 'must be cut': '**Not decided yet**: cut the line at a window edge and test again'}[v]]
f.c = {}
S(V, 'Region codes in Cohen–Sutherland clipping', 'The bits are: above, below, right, left. This is a common order, but books differ.', gen(144, f))
Q4 = '2/unit-06/04-software-quality'
def f(r):
    k = r.randrange(4)
    if k == 0: a, b = r.choice([50, 68, 95, 100, 120, 190, 200, 480, 500]), r.choice([1, 2, 4, 5, 10, 20]); return f'The mean time to failure is {a} hours and the mean time to repair is {b} hours. Find the MTBF and the availability.', [f'MTBF = {a} + {b} = **{a+b} hours**', f'Availability = {a} ÷ {a+b} = **{num(F(100*a, a+b))}%**']
    if k == 1: e, d = r.randint(20, 200), r.randint(1, 30); return f'{e} errors were found before delivery and {d} defects after it. Find the defect removal efficiency.', [f'E ÷ (E + D) = {e} ÷ {e+d}', f'**{num(F(e, e+d), 3)}**, or {num(F(100*e, e+d), 1)}%']
    if k == 2: n1, n2, N1, N2 = r.randint(5, 16), r.randint(4, 16), r.randint(17, 50), r.randint(17, 50); vo = (N1+N2)*math.log2(n1+n2); return f'A program has {n1} different operators, {n2} different operands, {N1} operators in all and {N2} operands in all. Find Halstead’s vocabulary, length and volume.', [f'Vocabulary n = {n1} + {n2} = **{n1+n2}**', f'Length N = {N1} + {N2} = **{N1+N2}**', f'Volume = N × log₂ n = {N1+N2} × {math.log2(n1+n2):.3f} = **{num(vo, 1)} bits**']
    e, l = r.randint(20, 300), r.choice([2, 5, 8, 10, 12, 20, 25, 40]); return f'A program of {l} KLOC has {e} defects. What is its defect density?', [f'{e} ÷ {l} = **{num(F(e, l))} defects for each KLOC**']
S(Q4, 'Quality numbers', 'MTBF = MTTF + MTTR. Availability = MTTF ÷ MTBF.', gen(145, f))
S6 = '2/unit-06/05-estimation-and-scheduling'
def f(r):
    c = [r.randint(5, 40), r.randint(5, 40), r.randint(3, 25), r.randint(2, 12), r.randint(1, 8)]; w = [4, 5, 4, 10, 7]; u = sum(a*b for a, b in zip(c, w)); s = r.randrange(20, 60); C = F(65+s, 100); return f'A project has {c[0]} inputs, {c[1]} outputs, {c[2]} inquiries, {c[3]} internal files and {c[4]} external interfaces, all of average weight. The 14 factors add up to {s}. Find the function points.', ['Average weights: 4, 5, 4, 10, 7', ' + '.join(f'{a}×{b}' for a, b in zip(c, w)) + f' = {u}', f'Adjustment = 0.65 + 0.01 × {s} = {num(C)}', f'{u} × {num(C)} = **{num(u*C)}**']
S(S6, 'Function points', 'Multiply the counts by the weights, add them, then multiply by the adjustment.', gen(146, f))
def f(r):
    k = r.choice([2, 5, 10, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400]); m = r.choice(['organic', 'semi-detached', 'embedded']); a, b, d = {'organic': (2.4, 1.05, .38), 'semi-detached': (3.0, 1.12, .35), 'embedded': (3.6, 1.20, .32)}[m]; E_ = a*k**b; T = 2.5*E_**d; return f'Use basic COCOMO for {"an" if m[0] in "oe" else "a"} {m} project of {k} KLOC.', [f'Effort = {a} × {k}^{b} = **{num(E_, 1)} person-months**'.replace('^', ' to the power '), f'Time = 2.5 × {num(E_, 1)} to the power {d} = **{num(T, 1)} months**', f'People = {num(E_, 1)} ÷ {num(T, 1)} = about {num(E_/T, 1)}']
S(S6, 'Basic COCOMO', 'Constants (a, b, d): organic 2.4, 1.05, 0.38; semi-detached 3.0, 1.12, 0.35; embedded 3.6, 1.20, 0.32.', gen(147, f))
def f(r):
    A_ = 'ABCDEFG'[:r.choice([6, 7])]; p = {}; 
    for i, x in enumerate(A_): p[x] = [] if i < r.choice([1, 2]) else sorted(r.sample(A_[max(0, i-4):i], min(i, r.choice([1, 1, 2]))))
    d = {x: r.randint(1, 9) for x in A_}; ef = {}
    for x in A_: ef[x] = d[x]+max([ef[y] for y in p[x]] or [0])
    T = max(ef.values()); lf = {}
    for x in A_[::-1]: lf[x] = min([lf[y]-d[y] for y in A_ if x in p[y]] or [T])
    sl = {x: lf[x]-ef[x] for x in A_}; cr = [x for x in A_ if sl[x] == 0]
    if any(cr[i] not in p[cr[i+1]] for i in range(len(cr)-1)) or len(cr) < 3: return
    return f'Tasks and days: {"; ".join(f"{x} {d[x]}" + (f" (after {seq(p[x], chr(32)+chr(97)+chr(110)+chr(100)+chr(32))})" if p[x] else "") for x in A_)}. Find the critical path and the project time.', ['Earliest finish: ' + seq(f'{x} {ef[x]}' for x in A_), 'Latest finish: ' + seq(f'{x} {lf[x]}' for x in A_), 'Slack: ' + seq(f'{x} {sl[x]}' for x in A_), f'**{" → ".join(cr)}, {T} days**']
S(S6, 'Critical path', 'Forward: take the largest finish before you. Backward: take the smallest start after you. Slack 0 means critical.', gen(148, f))
S7 = '2/unit-06/06-testing'
def f(r):
    k = r.randrange(4)
    if k == 0: n = r.randint(5, 14); e = n+r.randint(0, 6); return f'A flow graph has {e} edges and {n} nodes. Find its cyclomatic complexity.', [f'V(G) = E − N + 2 = {e} − {n} + 2', f'**{e-n+2}**, so at most {e-n+2} independent path{"s" if e-n+2 > 1 else ""} must be tested']
    if k == 1: i, w, a = r.randint(1, 5), r.randint(1, 4), r.randint(0, 2); return f'A function has {i} if statement{"s" if i > 1 else ""} and {w} while loop{"s" if w > 1 else ""}' + (f', and {a} of the conditions join{"s" if a == 1 else ""} two tests with &&' if a else '') + '. Find its cyclomatic complexity.', [f'Decisions = {i} + {w}' + (f' + {a} extra for &&' if a else '') + f' = {i+w+a}', f'V(G) = decisions + 1 = **{i+w+a+1}**']
    lo = r.choice([1, 5, 10, 18, 20, 100]); hi = lo+r.choice([9, 20, 40, 50, 90])
    if k == 2: return f'A field accepts whole numbers from {lo} to {hi}. Give the boundary value tests.', ['Test each edge and the values just beside it.', f'**{lo-1}, {lo}, {lo+1}, {hi-1}, {hi}, {hi+1}**', f'{lo-1} and {hi+1} must be refused.']
    m = (lo+hi)//2; return f'A field accepts whole numbers from {lo} to {hi}. Give the equivalence classes and one test for each.', [f'Below {lo} (not valid): {lo-5}'.replace('-', '−'), f'{lo} to {hi} (valid): {m}', f'Above {hi} (not valid): {hi+10}', '**3 classes, 3 tests**']
S(S7, 'Cyclomatic complexity and test values', 'V(G) = E − N + 2 = decisions + 1.', gen(149, f))
