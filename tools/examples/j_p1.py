from core import *
import re
A = '1/unit-05/01-reasoning-series-codes'
def f(r):
    k = r.randrange(8); a, d, m = r.randint(2, 15), r.randint(2, 9), r.randint(2, 3)
    if k == 0: s = [a+d*i for i in range(6)]; w = f'Add {d} each time.'
    elif k == 1: s = [a]; [s.append(s[-1]+d+i*m) for i in range(5)]; w = f'The differences are {seq(d+i*m for i in range(5))}. They grow by {m}.'
    elif k == 2: a = r.randint(1, 5); s = [a*m**i for i in range(6)]; w = f'Multiply by {m} each time.'
    elif k == 3: a = r.randint(1, 5); s = [a]; [s.append(s[-1]*2+d) for i in range(5)]; w = f'Multiply by 2 and add {d}.'
    elif k == 4: b = r.randint(2, 8); s = [(b+i)**2+r.choice([0]) for i in range(6)]; w = f'Squares: {seq(f"{b+i}²" for i in range(6))}.'
    elif k == 5: b = r.randint(1, 5); c = r.choice([1, -1]); s = [(b+i)**3+c for i in range(6)]; w = f'Cubes of {seq(b+i for i in range(6))}, then {"add" if c > 0 else "take away"} 1.'
    elif k == 6: s = [a, a+d]; [s.append(s[-1]+s[-2]) for _ in range(4)]; w = 'Each number is the sum of the two before it.'
    else: e = r.randint(2, 9); b = r.randint(20, 60); s = [a, b, a+d, b-e, a+2*d, b-2*e]; w = f'Two series are mixed. Places 1, 3, 5 add {d}. Places 2, 4, 6 take away {e}.'
    return f'What comes next? {seq(s[:5])}, ?', [w, f'**{s[5]}**']
S(A, 'Number series', 'Look at the differences first, then at ratios, then at squares and cubes, then try two mixed series.', gen(150, f))
L = lambda n: chr((n-1) % 26+65)
def f(r):
    k = r.randrange(4); a = r.randint(1, 10)
    if k == 0: d = r.randint(2, 5); s = [L(a+d*i) for i in range(6)]; w = f'Places in the alphabet: {seq(((a+d*i-1) % 26)+1 for i in range(6))}. Go {d} places on each time.'
    elif k == 1: d = r.randint(1, 3); s = [L(a+i*d)+L(27-a-i*d) for i in range(6)]; w = f'The first letter goes {d} forward and the second goes {d} back.'
    elif k == 2: s = [L(a+i*(i+1)//2) for i in range(6)]; w = 'The steps are 1, 2, 3, 4, 5.'
    else: d, e = r.randint(1, 4), r.randint(1, 4); b = r.randint(1, 9); s = [L(a+i*d)+str(b+i*e) for i in range(6)]; w = f'The letter goes {d} on and the number grows by {e}.'
    return f'What comes next? {seq(s[:5])}, ?', [w, f'**{s[5]}**']
S(A, 'Letter series', 'Change letters to numbers: A = 1, E = 5, J = 10, O = 15, T = 20, Z = 26.', gen(151, f))
W = ['TEACH', 'BOOK', 'ROAD', 'TRAIN', 'WATER', 'PAPER', 'MANGO', 'CHAIR', 'LIGHT', 'GREEN', 'MUSIC', 'RIVER', 'TABLE', 'CLASS']
def f(r):
    a, b = r.sample(W, 2); k = r.randrange(4); d = r.randint(1, 4)
    g, w = {0: (lambda s: ''.join(L(ord(c)-64+d) for c in s), f'Each letter goes {d} place{"s" if d > 1 else ""} on.'), 1: (lambda s: ''.join(L(27-(ord(c)-64)) for c in s), 'Each letter is changed for its opposite: A for Z, B for Y and so on. The places add up to 27.'), 2: (lambda s: s[::-1], 'The word is written backwards.'), 3: (lambda s: ''.join(L(ord(c)-64+i+1) for i, c in enumerate(s)), 'The first letter goes 1 place on, the second 2 places, the third 3 places and so on.')}[k]
    return f'If {a} is written as {g(a)}, how is {b} written?', [w, '; '.join(f'{x} → {y}' for x, y in zip(b, g(b))) if k != 2 else f'Read {b} from the end.', f'**{g(b)}**']
S(A, 'Coding and decoding', 'Compare the word with its code letter by letter and find the rule. Then use it.', gen(152, f))
B = '1/unit-05/02-ratio-percentage-money'
def f(r):
    k = r.randrange(5); p = r.choice([5, 10, 12, 15, 20, 25, 30, 40, 60, 75]); n = r.randrange(40, 1000, 20)
    if k == 0: return f'What is {p}% of {n}?', [f'{n} × {p} ÷ 100 = **{num(F(n*p, 100))}**']
    if k == 1: x = F(n*p, 100); return f'{num(x)} is what percentage of {n}?', [f'{num(x)} ÷ {n} × 100 = **{p}%**']
    if k == 2: return f'A price goes up from ₹{n} by {p}%. What is the new price?', [f'{n} × {num(F(100+p, 100))} = **₹{num(F(n*(100+p), 100))}**']
    if k == 3: q = r.choice([5, 10, 20, 25, 30]); t = F((100+p)*(100-q), 100)-100; return f'A price goes up by {p}% and then down by {q}%. What is the change in all?', [f'Start with 100: {num(100+p)}, then {num(100+t)}', f'**{num(abs(t))}% {"more" if t > 0 else "less" if t < 0 else "change"}**']
    return f'After a rise of {p}%, a price is ₹{num(F(n*(100+p), 100))}. What was it before?', [f'{num(F(n*(100+p), 100))} ÷ {num(F(100+p, 100))} = **₹{n}**', f'Do not take {p}% off the new price. That gives a wrong answer.']
S(B, 'Percentages', 'For two changes, start with 100 and do them one after the other.', gen(153, f))
def f(r):
    k = r.randrange(4); a, b, c = r.sample(range(1, 10), 3); u = r.choice([10, 20, 25, 50, 100, 120])
    if k == 0:
        if math.gcd(a, b, c) > 1: return
        return f'Divide ₹{num((a+b+c)*u)} in the ratio {a} : {b} : {c}.', [f'Parts = {a+b+c}, so one part = ₹{u}', f'**₹{num(a*u)}, ₹{num(b*u)}, ₹{num(c*u)}**']
    if k == 1:
        d = r.randint(2, 9); x, y, z = a*c, b*c, b*d; g = math.gcd(x, y, z); return f'If A : B = {a} : {b} and B : C = {c} : {d}, find A : B : C.', [f'Make B the same in both: multiply the first by {c} and the second by {b}.', f'{x} : {y} and {y} : {z}', f'**{x//g} : {y//g} : {z//g}**']
    if k == 2: return f'{a} pens cost ₹{a*u}. What do {b} pens cost?', [f'One pen costs ₹{u}', f'{b} × {u} = **₹{num(b*u)}**']
    if math.gcd(a, b) > 1: return
    m = r.randint(2, 9); t = r.randint(2, 9); return (f'Two numbers are in the ratio {a} : {b}. If {t} is added to each, the ratio is {fr(F(a*m+t, b*m+t)).replace("/", " : ") if F(a*m+t, b*m+t).denominator > 1 else fr(F(a*m+t, b*m+t)) + " : 1"}. Find the numbers.', [f'Call them {a}x and {b}x.'.replace('1x', 'x'), 'Cross-multiply and solve for x.', f'x = {m}: **{a*m} and {b*m}**', f'Check: ({a*m} + {t}) : ({b*m} + {t}) = {a*m+t} : {b*m+t}'])
S(B, 'Ratio and proportion', 'Find the value of one part first.', gen(154, f))
def f(r):
    k = r.randrange(5); c = r.randrange(100, 2000, 50); p = r.choice([5, 10, 12, 15, 20, 25, 30, 40]); q = r.choice([5, 10, 15, 20])
    if k == 0: s = F(c*(100+p), 100); return f'A thing is bought for ₹{num(c)} and sold for ₹{num(s)}. Find the profit percentage.', [f'Profit = ₹{num(s-c)}', f'{num(s-c)} ÷ {num(c)} × 100 = **{p}%**']
    if k == 1: s = F(c*(100-p), 100); return f'A thing is sold for ₹{num(s)} at a loss of {p}%. What did it cost?', [f'₹{num(s)} is {100-p}% of the cost.', f'{num(s)} ÷ {num(F(100-p, 100))} = **₹{num(c)}**']
    if k == 2: return f'The marked price is ₹{num(c)}. The shop gives {p}% off and then {q}% off. What do you pay?', [f'After {p}% off: ₹{num(F(c*(100-p), 100))}', f'After {q}% off: **₹{num(F(c*(100-p)*(100-q), 10000))}**', f'This is the same as one discount of {num(100-F((100-p)*(100-q), 100))}%, not {p+q}%.']
    if k == 3: m = r.choice([20, 25, 30, 40, 50, 60]); t = F((100+m)*(100-q), 100)-100; return f'A shop marks its goods {m}% above cost and gives {q}% off. Find the profit or loss.', [f'Cost 100, marked {100+m}, sold at {num(100+t)}', f'**{num(abs(t))}% {"profit" if t > 0 else "loss"}**'] if t else None
    n = r.randint(5, 25); m = r.choice([x for x in range(4, 26) if x != n]); t = F((n-m)*100, m); return f'The cost of {n} pens is the same as the selling price of {m} pens. Find the profit or loss.', [f'({n} − {m}) ÷ {m} × 100 = {num(t)}', f'**{num(abs(t))}% {"profit" if t > 0 else "loss"}**']
S(B, 'Profit, loss and discount', 'Profit and loss are always counted on the cost price, unless the question says otherwise.', gen(155, lambda r: (lambda x: x if x[1] else None)(f(r))))
def f(r):
    P_, R_, T = r.choice([1000, 2000, 4000, 5000, 8000, 10000, 12000]), r.choice([4, 5, 6, 8, 10, 12, 20]), r.choice([2, 3]); k = r.randrange(4); si = F(P_*R_*T, 100); ci = P_*(F(100+R_, 100)**T-1)
    if k == 0: return f'Find the simple interest on ₹{num(P_)} at {R_}% a year for {T} years.', [f'{num(P_)} × {R_} × {T} ÷ 100 = **₹{num(si)}**']
    if k == 1: return f'Find the compound interest on ₹{num(P_)} at {R_}% a year for {T} years.', [f'After year {i+1}: ₹{num(P_*F(100+R_, 100)**(i+1))}' for i in range(T)] + [f'Interest = **₹{num(ci)}**']
    if k == 2: return f'What is the difference between compound and simple interest on ₹{num(P_)} at {R_}% a year for 2 years?', [f'For 2 years it is P × (R ÷ 100)²', f'{num(P_)} × {num(F(R_, 100))}² = **₹{num(P_*F(R_, 100)**2)}**']
    n = r.choice([2, 3, 4]); return f'At what rate of simple interest does money become {n} times itself in {T*5} years?', [f'The interest must be {n-1} time{"s" if n > 2 else ""} the money: {(n-1)*100}% in {T*5} years', f'{(n-1)*100} ÷ {T*5} = **{num(F((n-1)*100, T*5))}% a year**']
S(B, 'Simple and compound interest', 'Simple interest is the same every year. Compound interest also earns on the earlier interest.', gen(156, f))
C = '1/unit-05/03-time-distance-work'
def f(r):
    k = r.randrange(6); v = r.choice([36, 45, 54, 60, 72, 90]); t = r.randint(2, 6)
    if k == 0: return f'A car goes at {v} km/h. How far does it go in {t} hours?', [f'{v} × {t} = **{v*t} km**']
    if k == 1: L_ = r.randrange(100, 400, 50); return f'A train {L_} m long runs at {v} km/h. How long does it take to pass a pole?', [f'{v} km/h = {v} × 5 ÷ 18 = {num(F(v*5, 18))} m/s', f'{L_} ÷ {num(F(v*5, 18))} = **{num(F(L_*18, v*5))} seconds**']
    if k == 2: L_, M = r.randrange(100, 400, 50), r.randrange(100, 600, 50); return f'A train {L_} m long runs at {v} km/h. How long does it take to cross a bridge of {M} m?', [f'Distance = {L_} + {M} = {L_+M} m', f'Speed = {num(F(v*5, 18))} m/s', f'**{num(F((L_+M)*18, v*5))} seconds**']
    if k == 3: a, b = r.sample([20, 30, 40, 50, 60, 80, 90, 120], 2); return f'A person goes to a place at {a} km/h and comes back by the same road at {b} km/h. Find the average speed.', [f'2ab ÷ (a + b) = 2 × {a} × {b} ÷ {a+b}', f'**{num(F(2*a*b, a+b))} km/h**, not {num(F(a+b, 2))}']
    if k == 4: a, b = r.sample([30, 40, 45, 50, 60, 70], 2); D = (a+b)*t; return f'Two cars start {D} km apart and drive towards each other at {a} and {b} km/h. When do they meet?', [f'They come nearer by {a} + {b} = {a+b} km each hour', f'{D} ÷ {a+b} = **{t} hours**']
    a = r.randint(6, 15); b = r.randint(1, 5); D = (a*a-b*b); return f'A boat goes {a} km/h in still water and the stream flows at {b} km/h. How long does it take to go {D} km down the stream and come back?', [f'Down: {D} ÷ {a+b} = {num(F(D, a+b))} h', f'Up: {D} ÷ {a-b} = {num(F(D, a-b))} h', f'**{num(F(D, a+b)+F(D, a-b))} hours**']
S(C, 'Speed, trains and boats', 'km/h × 5 ÷ 18 gives m/s. Opposite directions add the speeds.', gen(157, f))
def f(r):
    k = r.randrange(5); a, b = r.sample([6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36], 2)
    if k == 0: return f'A can do a job in {a} days and B in {b} days. How long do they take together?', [f'In one day: 1/{a} + 1/{b} = {fr(F(1, a)+F(1, b))}', f'**{num(1/(F(1, a)+F(1, b)))} days**']
    if k == 1: a, b = min(a, b), max(a, b); return f'A and B together finish a job in {a} days. A alone needs {b} days. How long does B need alone?', [f'B in one day: 1/{a} − 1/{b} = {fr(F(1, a)-F(1, b))}', f'**{num(1/(F(1, a)-F(1, b)))} days**']
    if k == 2: m, d, n = r.choice([6, 8, 10, 12, 15]), r.choice([6, 9, 10, 12, 15, 20]), r.choice([4, 5, 9, 18, 20]); return f'{m} people finish a job in {d} days. How long do {n} people need?', [f'Work = {m} × {d} = {m*d} person-days', f'{m*d} ÷ {n} = **{num(F(m*d, n))} days**']
    if k == 3: a, b = min(a, b), max(a, b); return f'One pipe fills a tank in {a} hours. Another empties it in {b} hours. Both are open. When is the tank full?', [f'In one hour: 1/{a} − 1/{b} = {fr(F(1, a)-F(1, b))}', f'**{num(1/(F(1, a)-F(1, b)))} hours**']
    x = r.randint(2, 4); left = 1-x*(F(1, a)+F(1, b)); return (f'A needs {a} days and B needs {b} days for a job. They work together for {x} days, then A leaves. How many more days does B need?', [f'Done together: {x} × {fr(F(1, a)+F(1, b))} = {fr(1-left)}', f'Left: {fr(left)}', f'{fr(left)} × {b} = **{num(left*b)} days**']) if left > 0 else None
S(C, 'Time and work', 'Find how much is done in one day. Then turn it round.', gen(158, f))
def f(r):
    n = r.randint(11, 125); d = n % 10; k = 100 if 80 <= n <= 120 else 50 if 30 <= n <= 70 else 0
    if n % 10 == 0: return
    if d == 5: t = n//10; o = [f'It ends in 5, so {t} × {t+1} = {t*(t+1)}, then write 25']
    elif k == 100: e = n-100; o = [f'{n} = 100 {"+" if e > 0 else "−"} {abs(e)}', f'Left part: {n} {"+" if e > 0 else "−"} {abs(e)} = {n+e}. Right part: {abs(e)}² = {e*e}'] + ([f'Carry the {e*e//100}'] if e*e > 99 else [])
    elif k == 50: e = n-50; o = [f'{n} = 50 {"+" if e > 0 else "−"} {abs(e)}', f'Left part: 25 {"+" if e > 0 else "−"} {abs(e)} = {25+e}. Right part: {abs(e)}² = {e*e}'] + ([f'Carry the {e*e//100}'] if e*e > 99 else [])
    else: z = round(n, -1); e = n-z; o = [f'({z} {"+" if e > 0 else "−"} {abs(e)})² = {z}² {"+" if e > 0 else "−"} 2 × {z} × {abs(e)} + {abs(e)}²', f'{z*z} {"+" if e > 0 else "−"} {2*z*abs(e)} + {e*e}']
    return f'Find {n}² quickly.', o + [f'**{num(n*n)}**']
S('1/unit-05/04-squares', 'Squares in your head', 'Choose the nearest easy number: 50, 100 or a multiple of 10.', gen(159, f))
D = '1/unit-07/'
def f(r):
    n = r.choice([5, 6, 7, 8]); a = [r.randint(2, 30) for _ in range(n-1)]; a.append(r.choice(a)); r.shuffle(a); s = sorted(a); m = max(set(a), key=a.count)
    if sum(a.count(x) == a.count(m) for x in set(a)) > 1: return
    md = F(s[n//2], 1) if n % 2 else F(s[n//2-1]+s[n//2], 2); return f'Find the mean, median, mode and range of {seq(a)}.', [f'In order: {seq(s)}', f'Mean = {sum(a)} ÷ {n} = **{num(F(sum(a), n))}**', f'Median = middle value' + ('' if n % 2 else f' = ({s[n//2-1]} + {s[n//2]}) ÷ 2') + f' = **{num(md)}**', f'Mode = most frequent value = **{m}**', f'Range = {s[-1]} − {s[0]} = **{s[-1]-s[0]}**']
S(D+'01-data-and-classification', 'Mean, median, mode and range', 'Always put the numbers in order before you find the median.', gen(160, f))
def f(r):
    N_ = ['Rent', 'Food', 'Travel', 'Fees', 'Savings']; p = [r.randrange(10, 35, 5) for _ in range(4)]; p.append(100-sum(p)); T = r.choice([20000, 24000, 36000, 40000, 48000, 60000]); k = r.randrange(4); i, j = r.sample(range(5), 2); h = seq(f'{a} {b}%' for a, b in zip(N_, p))
    if p[4] < 5: return
    if k == 0: return f'A pie chart shows the spending of ₹{num(T)}: {h}. How much goes to {N_[i]}?', [f'{num(T)} × {p[i]} ÷ 100 = **₹{num(F(T*p[i], 100))}**']
    if k == 1: return f'A pie chart shows: {h}. What is the angle of {N_[i]}?', ['100% is 360°, so 1% is 3.6°', f'{p[i]} × 3.6 = **{num(F(p[i]*36, 10))}°**']
    if k == 2: return f'A pie chart shows the spending of ₹{num(T)}: {h}. How much more or less is {N_[i]} than {N_[j]}?', [f'{p[i]}% − {p[j]}% = {num(p[i]-p[j])}%', f'**₹{num(F(T*abs(p[i]-p[j]), 100))} {"more" if p[i] > p[j] else "less"}**'] if p[i] != p[j] else None
    return f'A pie chart shows: {h}. {N_[i]} is what percentage of {N_[j]}?', [f'{p[i]} ÷ {p[j]} × 100 = **{num(F(100*p[i], p[j]))}%**', 'The total is not needed.']
S(D+'02-charts-and-mapping', 'Reading a pie chart', '100% = 360°. So 1% = 3.6°.', gen(161, lambda r: (lambda x: x if x and x[1] else None)(f(r))))
def f(r):
    Y = [2020, 2021, 2022, 2023, 2024]; a = [r.randrange(100, 500, 20) for _ in Y]; b = [r.randrange(100, 500, 20) for _ in Y]; h = f'Students in {seq(Y)}: College A had {seq(a)}, and College B had {seq(b)}.'; k = r.randrange(5); i = r.randint(1, 4)
    if k == 0: c = F((a[i]-a[i-1])*100, a[i-1]); return (f'{h} What was the percentage change in A from {Y[i-1]} to {Y[i]}?', [f'({a[i]} − {a[i-1]}) ÷ {a[i-1]} × 100', f'**{num(abs(c))}% {"rise" if c > 0 else "fall"}**']) if c else None
    if k == 1: return f'{h} What was the average for B?', [f'{sum(b)} ÷ 5 = **{num(F(sum(b), 5))}**']
    if k == 2: q = F(a[i], b[i]); return f'{h} What was the ratio of A to B in {Y[i]}?', [f'{a[i]} : {b[i]} = **{q.numerator} : {q.denominator}**']
    if k == 3: d = [abs(x-y) for x, y in zip(a, b)]; return (f'{h} In which year was the difference largest?', [f'Differences: {seq(d)}', f'**{Y[d.index(max(d))]}**, by {max(d)}']) if d.count(max(d)) == 1 else None
    s, t = sum(a), sum(b); return f'{h} What percentage of all these students were in A?', [f'A: {num(s)}. Both: {num(s+t)}', f'{num(s)} ÷ {num(s+t)} × 100 = **{num(F(100*s, s+t))}%**']
S(D+'03-solved-sets', 'Reading a table of two colleges', 'Read only the numbers you need. A percentage change is always counted on the earlier value.', gen(162, f))
sy = "All A are B;All B are C|All A are C;Some C are A#All A are B;Some B are C|Some A are C;Some C are B#No A is B;All B are C|Some C are not A;No A is C#Some A are B;No B is C|Some A are not C;No A is C#All A are B;No B is C|No A is C;No C is A#Some A are B;Some B are C|Some A are C;No A is C#All A are B;All C are B|Some A are C;All A are C#All B are A;All B are C|Some A are C;All A are C#No A is B;No B is C|No A is C;Some A are C#Some A are B;All B are C|Some A are C;Some C are A#All A are B;Some A are C|Some B are C;All B are C#No B is A;Some B are C|Some C are not A;No C is A#Some A are not B;All C are B|Some A are not C;All A are C#All A are B;Some C are not B|Some C are not A;No C is A#All A are B;All B are C|All C are A;Some B are A#No A is B;Some C are A|Some C are not B;Some C are B#Some B are A;All B are C|Some A are C;Some C are not A#All C are B;No A is B|No A is C;Some A are C#All B are A;No B is C|Some A are not C;No A is C#Some A are not B;Some B are C|Some A are C;Some A are not C".split('#')
def tv(s, m):
    X, Y = [i for i, c in enumerate('ABC') if re.search(rf'\b{c}\b', s)] if 0 else ['ABC'.index(c) for c in re.findall(r'\b[ABC]\b', s)]; I = [c for c in range(8) if m >> c & 1]; x = [c for c in I if c >> X & 1]; b = [bool(c >> Y & 1) for c in x]
    return all(b) if s.startswith('All') else not any(b) if s.startswith('No') else (False in b) if ' not ' in s else True in b
nm = ['pens', 'books', 'red things']; sets_ = [('teachers', 'readers', 'singers'), ('cats', 'pets', 'runners'), ('roses', 'flowers', 'red things'), ('phones', 'machines', 'gifts'), ('poets', 'dreamers', 'travellers')]
it = []
for i, l in enumerate(sy):
    p, c = l.split('|'); p, c = p.split(';'), c.split(';'); M = [m for m in range(1, 256) if all(any(m >> z & 1 and z >> t & 1 for z in range(8)) for t in range(3)) and all(tv(s, m) for s in p)]; ok = [all(tv(s, m) for m in M) for s in c]; assert M; w = sets_[i % 5]
    def sb(s):
        s = re.sub(r'^No ([ABC]) is ([ABC])', r'No \1 are \2', s); return re.sub(r'\b[ABC]\b', lambda m: w['ABC'.index(m[0])], s)
    if l.startswith('Some A are not B;Some B'): pass
    it.append((f'{sb(p[0])}. {sb(p[1])}. Which follows? (I) {sb(c[0])}. (II) {sb(c[1])}.', [f'({"I" if j == 0 else "II"}) {"is true in every possible picture, so it **follows**" if k else "can be false while both statements are true, so it **does not follow**"}.' for j, k in enumerate(ok)] + ['**' + {(1, 1): 'Both follow', (1, 0): 'Only I follows', (0, 1): 'Only II follows', (0, 0): 'Neither follows'}[tuple(map(int, ok))] + '**']))
S('1/unit-06/02-syllogism-and-venn', 'Syllogisms', 'Draw the circles in every possible way. A conclusion follows only if no picture makes it false. Each group is taken to have at least one member, as exams usually do. Each answer was checked against all possible pictures in code.', it)
def f(r):
    n = r.choice([50, 60, 80, 100, 120, 150, 200]); a, b = r.randrange(n//4, 3*n//4), r.randrange(n//4, 3*n//4); c = r.randint(max(0, a+b-n), min(a, b)); u = a+b-c; x, y = r.choice([('tea', 'coffee'), ('cricket', 'football'), ('Hindi', 'English')])
    if not 0 < c < min(a, b): return
    k = r.randrange(3); h = f'Of {n} people, {a} like {x}, {b} like {y}' ; v = ['Use total = first + second − both.']
    if k == 0: return f'{h} and {c} like both. How many like neither?', v + [f'At least one: {a} + {b} − {c} = {u}', f'{n} − {u} = **{n-u}**']
    if k == 1: return f'{h} and {n-u} like neither. How many like both?', v + [f'At least one: {n} − {n-u} = {u}', f'{a} + {b} − {u} = **{c}**']
    return f'{h} and {c} like both. How many like exactly one of them?', [f'Only {x}: {a} − {c} = {a-c}', f'Only {y}: {b} − {c} = {b-c}', f'**{a+b-2*c}**']
S('1/unit-06/02-syllogism-and-venn', 'Counting with Venn diagrams', 'Fill the middle of the picture first, then move outwards.', gen(163, f))
