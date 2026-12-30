from core import *
O = '2/unit-05/'
def sched(P, alg, q=2):
    # P: list (name, arrival, burst[, pr]); returns gantt, finish
    rem = {p[0]: p[2] for p in P}; ar = {p[0]: p[1] for p in P}; pr = {p[0]: p[-1] for p in P}; t = 0; G = []; fin = {}; Q = []; seen = set(); cur = None
    order = [p[0] for p in P]
    def arrive(t):
        for n in sorted(order, key=lambda n: (ar[n], order.index(n))):
            if ar[n] <= t and n not in seen: seen.add(n); Q.append(n)
    arrive(0)
    while len(fin) < len(P):
        if not Q: t += 1; arrive(t); continue
        if alg == 'RR':
            n = Q.pop(0); d = min(q, rem[n]); G.append((n, t, t+d)); 
            for x in range(t+1, t+d+1): arrive(x)
            t += d; rem[n] -= d
            if rem[n]: Q.append(n)
            else: fin[n] = t
            continue
        key = {'FCFS': lambda n: (ar[n], order.index(n)), 'SJF': lambda n: (rem[n], ar[n], order.index(n)), 'SRTF': lambda n: (rem[n], n != cur, ar[n], order.index(n)), 'Priority': lambda n: (pr[n], ar[n], order.index(n))}[alg]
        n = min(Q, key=key); d = 1 if alg == 'SRTF' else rem[n]; cur = n
        if G and G[-1][0] == n and G[-1][2] == t: G[-1] = (n, G[-1][1], t+d)
        else: G.append((n, t, t+d))
        for x in range(t+1, t+d+1): arrive(x)
        t += d; rem[n] -= d
        if not rem[n]: Q.remove(n); fin[n] = t
    return G, fin
def mk(alg):
    def f(r):
        a = alg if alg != 'SJF' else r.choice(['SJF', 'SRTF']); n = r.choice([3, 4]); at = [0] + sorted(r.randint(0, 6) for _ in range(n-1)); P = [(f'P{i+1}', at[i], r.randint(1, 8)) for i in range(n)]
        if alg == 'Priority':
            pr = r.sample(range(1, 6), n); P = [p + (pr[i],) for i, p in enumerate(P)]
        if len({p[2] for p in P}) < n: return
        q = r.choice([2, 3]); G, fin = sched(P, a, q); tt = [fin[p[0]]-p[1] for p in P]; w = [x-p[2] for x, p in zip(tt, P)]; nm = {'FCFS': 'first come, first served', 'SJF': 'shortest job first (no pre-emption)', 'SRTF': 'shortest remaining time first', 'RR': f'round robin with time quantum {q}', 'Priority': 'priority scheduling (no pre-emption, 1 is the highest)'}[a]
        return f'Processes {seq(p[0] for p in P)} arrive at {seq(p[1] for p in P)} and need {seq(p[2] for p in P)} units' + (f', with priorities {seq(p[3] for p in P)}' if alg == 'Priority' else '') + f'. Find the average waiting time under {nm}.', ['Order: ' + ' → '.join(f'{x} ({b}–{e})' for x, b, e in G), 'Finish: ' + seq(f'{p[0]} at {fin[p[0]]}' for p in P), f'Turnaround = finish − arrival: {seq(tt)}, average {num(F(sum(tt), n))}', f'Waiting = turnaround − burst: {seq(w)}', f'**Average waiting time = {sum(w)} ÷ {n} = {num(F(sum(w), n))}**']
    return f
C5 = O + '05-cpu-scheduling'
S(C5, 'First come, first served', 'Run the jobs in order of arrival. The CPU waits if nobody has come yet.', gen(60, mk('FCFS')))
S(C5, 'Shortest job first and shortest remaining time', 'SJF chooses only when the CPU is free. SRTF looks again each time a job arrives.', gen(61, mk('SJF')))
S(C5, 'Round robin', 'If a job arrives at the same moment that a time slice ends, the new job joins the queue first. Exams normally use this rule.', gen(62, mk('RR')))
S(C5, 'Priority scheduling', 'Among the jobs that have arrived, choose the best priority.', gen(63, mk('Priority')))
def f(r):
    k = r.randrange(3)
    if k == 0: n = r.randint(1, 8); return f'A program calls fork() {n} time{"s" if n > 1 else ""}, one after another. How many processes are there at the end, and how many are new?', ['Each fork doubles the number of processes.', f'2{sup(n)} = **{2**n} processes**, of which **{2**n-1} are new**']
    if k == 1: n = r.randint(2, 7); return f'`for (i = 0; i < {n}; i++) fork(); printf("Hi");` How many times is Hi printed?', [f'The loop forks {n} times, so there are 2{sup(n)} processes at the end.', 'Every process prints once.', f'**{2**n} times**']
    pt = r.choice(['fork(); print A; fork(); print B;', 'print A; fork(); fork(); print B;', 'fork(); fork(); print A; fork(); print B;', 'print A; fork(); print B; fork(); print C;', 'fork(); print A; print B; fork(); print C;', 'fork(); print A; fork(); fork(); print B;', 'fork(); fork(); print A; print B;'])
    n = 1; c = {}; o = []
    for s in pt.split('; '):
        s = s.strip(';')
        if s == 'fork()': n *= 2; o.append(f'fork(): now {n} processes')
        else: c[s[-1]] = n; o.append(f'{s}: {n} time{"s" if n > 1 else ""}')
    return f'How many letters in all does this print? {pt}', o + [f'**{sum(c.values())} letters**']
S(O+'03-process-management', 'Counting processes made by fork()', 'After fork(), both the parent and the child go on from the next line.', gen(64, f))
def f(r):
    s = r.randint(0, 10); o = r.randint(1, 12); v = r.randint(1, 12); f_ = s - o + v; return f'A counting semaphore starts at {s}. Then {o} wait (P) and {v} signal (V) operations are done. What is its final value?', ['Each wait takes 1 away. Each signal adds 1.', f'{s} − {o} + {v} = **{num(f_)}**'] + ([f'Negative means {-f_} process{"es are" if f_ < -1 else " is"} waiting.'] if f_ < 0 else [])
S(O+'03-process-management', 'Semaphore values', 'Here the value may go below zero, and its size is then the number of waiting processes.', gen(65, f))
def f(r):
    p = r.choice([50, 60, 70, 75, 80, 90, 95]); n = r.choice([2, 4, 8, 16, 0]); P_ = F(p, 100); s = 1/((1-P_)+(P_/n if n else 0)); return f'{p}% of a program can run in parallel. What is the largest speed-up with ' + (f'{n} cores?' if n else 'any number of cores?'), [f'Serial part = {num(1-P_)}', f'Speed-up = 1 ÷ ({num(1-P_)} + {num(P_)} ÷ {n})' if n else f'With endless cores the parallel part takes no time: 1 ÷ {num(1-P_)}', f'**{num(s)} times**']
S(O+'04-threads', 'Amdahl’s law', 'Speed-up = 1 ÷ (serial part + parallel part ÷ cores).', gen(66, f))
D6 = O + '06-deadlocks'
def f(r):
    k = r.randrange(3)
    if k == 0: n, m = r.randint(2, 9), r.randint(2, 6); return f'{n} processes each need at most {m} units of one resource. What is the smallest number of units that makes deadlock impossible?', [f'Worst case: each holds {m-1} and waits for one more: {n} × {m-1} = {n*(m-1)}', f'One extra unit lets somebody finish: **{n*(m-1)+1}**']
    if k == 1:
        R_, m = r.randint(4, 20), r.randint(2, 5); n = (R_-1)//(m-1); return f'There are {R_} units of one resource, and each process needs at most {m}. What is the largest number of processes that can never deadlock?', [f'We need n × ({m} − 1) + 1 ≤ {R_}', f'n ≤ {R_-1} ÷ {m-1}, so **n = {n}**']
    d = [r.randint(1, 6) for _ in range(r.randint(3, 4))]; R_ = r.randint(max(d), sum(d)); safe = sum(d) < R_ + len(d); return f'{len(d)} processes need at most {seq(d)} units of one resource. There are {R_} units. Can a deadlock happen?', [f'Units that can be held while everyone still waits: {" + ".join(str(x-1) for x in d)} = {sum(d)-len(d)}', f'There are {R_} units.', '**No**, at least one unit is left, so somebody can finish' if safe else '**Yes**, all units can be held while everyone waits']
S(D6, 'How many units avoid a deadlock?', 'Imagine the worst case: everyone holds one unit less than needed.', gen(67, f))
def f(r):
    n, m = 4, 3; A = [[r.randint(0, 3) for _ in range(m)] for _ in range(n)]; N = [[r.randint(0, 5) for _ in range(m)] for _ in range(n)]; V = [r.randint(0, 3) for _ in range(m)]; w = V[:]; done = []; o = []; again = True
    while again:
        again = False
        for i in range(n):
            if i not in done and all(N[i][j] <= w[j] for j in range(m)): w = [a+b for a, b in zip(w, A[i])]; done.append(i); o.append(f'P{i} can finish. Free is now {seq(w)}'); again = True
    if not done or any(not any(a) for a in A): return
    if len(done) < n and r.random() < .6: return
    return f'Allocation: {"; ".join(f"P{i} = {seq(a)}" for i, a in enumerate(A))}. Maximum: {"; ".join(f"P{i} = {seq(x+y for x, y in zip(a, b))}" for i, (a, b) in enumerate(zip(A, N)))}. Available = {seq(V)}. Is the state safe?', ['Need = maximum − allocation: ' + '; '.join(f'P{i} = {seq(x)}' for i, x in enumerate(N))] + o + ([f'**Safe**, order {" → ".join(f"P{i}" for i in done)}'] if len(done) == n else [f'Now {" and ".join(f"P{i}" for i in range(n) if i not in done)} cannot get what {"they need" if n-len(done) > 1 else "it needs"}.', '**Not safe**'])
S(D6, 'Banker’s algorithm', 'Find the need. Then finish any process whose need fits, and take its units back. We check P0 to P3 in turn. Another safe order may also be correct.', gen(68, f))
M7 = O + '07-memory-management'
def f(r):
    k = r.randrange(3)
    if k == 0: ps = r.choice([256, 512, 1024, 2048, 4096]); a = r.randint(ps, 8*ps-1); p, d = divmod(a, ps); fr_ = r.randint(1, 30); return f'The page size is {ps} bytes. Page {p} is in frame {fr_}. Change logical address {a} to a physical address.', [f'{a} ÷ {ps} = page {p}, offset {d}', f'{fr_} × {ps} + {d} = **{fr_*ps+d}**']
    if k == 1:
        A, o = r.choice([16, 20, 24, 32]), r.randint(9, 13); e = r.choice([2, 4, 8]); T = 2**(A-o)*e; u = f'{T} bytes' if T < 1024 else f'{T//1024} KB' if T < 2**20 else f'{T//2**20} MB'; return f'Addresses have {A} bits and pages are {2**o} bytes. Each page table entry takes {e} bytes. How many pages are there, and how big is the page table?', [f'Offset = {o} bits, so the page number has {A} − {o} = {A-o} bits', f'Pages = 2{sup(A-o)} = **{num(2**(A-o))}**', f'Table = {num(2**(A-o))} × {e} = **{u}**']
    b = [r.randint(100, 9000) for _ in range(3)]; l = [r.randint(100, 900) for _ in range(3)]; s = r.randrange(3); d = r.randint(50, 950); return f'Segments 0, 1, 2 have bases {seq(b)} and limits {seq(l)}. Find the physical address of segment {s}, offset {d}.', [f'Is {d} less than the limit {l[s]}?'] + ([f'Yes. {b[s]} + {d} = **{b[s]+d}**'] if d < l[s] else ['**No. This is an addressing error (trap).**'])
S(M7, 'Paging and segmentation addresses', 'Paging: divide by the page size. Segmentation: check the limit first, then add the base.', gen(69, f))
def pr(w, n, alg):
    c = []; o = []; h = 0
    for i, x in enumerate(w):
        if x in c:
            h += 1; o.append(f'{x} hit')
            if alg == 'LRU': c.remove(x); c.append(x)
            continue
        z = ''
        if len(c) == n:
            v = c[0] if alg != 'Optimal' else max(c, key=lambda y: (w[i+1:].index(y) if y in w[i+1:] else 99, -c.index(y))); c.remove(v); z = f' (out {v})'
        c.append(x); o.append(f'{x} fault{z}')
    return h, o
def pg(alg):
    def f(r):
        n = r.choice([3, 3, 4]); w = [r.randint(0, 6) for _ in range(12)]
        if any(a == b for a, b in zip(w, w[1:])): return
        h, o = pr(w, n, alg); return (f'There are {n} empty frames. The pages asked for are {seq(w)}. How many page faults happen with {alg}?', ['; '.join(o), f'**{12-h} faults**, {h} hits']) if h > 1 else None
    return f
S(M7, 'FIFO page replacement', 'The page that came in first goes out first. A hit does not change the order.', gen(70, pg('FIFO')))
S(M7, 'LRU page replacement', 'The page not used for the longest time goes out. A hit makes a page fresh again.', gen(71, pg('LRU')))
S(M7, 'Optimal page replacement', 'The page that will not be needed for the longest time goes out.', gen(72, pg('Optimal')))
def f(r):
    if r.random() < .5: h, t, m = r.choice([80, 85, 90, 95, 98]), r.choice([5, 10, 20]), r.choice([100, 150, 200]); H = F(h, 100); return f'The TLB takes {t} ns and is right {h}% of the time. Memory takes {m} ns. The page table is in memory (one level). Find the effective access time.', [f'TLB hit: {t} + {m} = {t+m} ns', f'TLB miss: {t} + {m} + {m} = {t+2*m} ns', f'{num(H)} × {t+m} + {num(1-H)} × {t+2*m} = **{num(H*(t+m)+(1-H)*(t+2*m))} ns**']
    m, s, n = r.choice([100, 200]), r.choice([4, 5, 8, 10]), r.choice([1000, 2000, 5000, 10000, 100000]); return f'Memory takes {m} ns and a page fault takes {s} ms. One access in {num(n)} faults. Find the effective access time.', [f'Fault rate p = {num(F(1, n), 6)}, and {s} ms = {num(s*10**6)} ns', f'(1 − p) × {m} + p × {num(s*10**6)}', f'**{num(F(n-1, n)*m+F(s*10**6, n), 1)} ns**']
S(M7, 'Effective access time', 'Average of the two cases, each multiplied by how often it happens.', gen(73, f))
def f(r):
    H = [r.randrange(100, 700, 50) for _ in range(5)]; P = [r.randrange(80, 500, 20)+r.choice([0, 12, 7]) for _ in range(4)]; k = r.choice(['first', 'best', 'worst']); h = H[:]; o = []
    if len(set(H)) < 5: return
    for i, p in enumerate(P):
        c = [j for j in range(5) if h[j] >= p]
        if not c: o.append(f'{p} KB does not fit anywhere and must wait'); continue
        j = c[0] if k == 'first' else (min if k == 'best' else max)(c, key=lambda j: (h[j], -j if k == 'worst' else j)); o.append(f'{p} KB goes in hole {j+1} ({h[j]} KB), {h[j]-p} KB left'); h[j] -= p
    return f'Free holes are {seq(H)} KB, in this order. Place processes of {seq(P)} KB with {k} fit.', [{'first': 'Take the first hole that is big enough, always starting from the front.', 'best': 'Take the smallest hole that is big enough.', 'worst': 'Take the largest hole.'}[k]] + o + ['**' + ('All are placed' if not any('wait' in x for x in o) else 'Some process has to wait') + f'**. Holes now: {seq(h)} KB']
S(M7, 'First fit, best fit and worst fit', 'After each step, write the new size of the hole. The rest of a hole can be used again.', gen(74, f))
D8 = O + '08-storage-and-files'
def dk(H, Q, a, up=True, mx=199):
    lo = sorted(q for q in Q if q < H); hi = sorted(q for q in Q if q >= H)
    if a == 'FCFS': return Q[:]
    if a == 'SSTF':
        q = Q[:]; o = []; c = H
        while q: x = min(q, key=lambda t: (abs(t-c), t)); q.remove(x); o.append(x); c = x
        return o
    if a == 'LOOK': return hi + lo[::-1]
    if a == 'C-LOOK': return hi + lo
    if a == 'SCAN': return hi + ([mx] if lo and (not hi or hi[-1] != mx) else []) + lo[::-1]
    return hi + ([mx] if not hi or hi[-1] != mx else []) + [0] + [x for x in lo if x]
def ds(As):
    def f(r):
        H = r.randint(40, 150); Q = r.sample([x for x in range(1, 199) if x != H], 7); a = r.choice(As); p = dk(H, Q, a)
        if not any(q < H for q in Q) or not any(q > H for q in Q): return
        d = [abs(x-y) for x, y in zip([H]+p, p)]; w = {'FCFS': 'Go in the order asked.', 'SSTF': 'Always go to the nearest track.', 'LOOK': 'Go up to the last request, then come back.', 'C-LOOK': 'Go up to the last request, jump to the lowest request, then go up again.', 'SCAN': 'Go up to the end of the disk (199), then come back.', 'C-SCAN': 'Go up to the end (199), jump to 0, then go up again. The jump is counted here.'}[a]
        return f'The head is at track {H} (tracks 0 to 199). Requests: {seq(Q)}. Find the head movement with {a}' + ('' if a in ('FCFS', 'SSTF') else ', moving towards larger numbers first') + '.', [w, f'{H} → ' + ' → '.join(map(str, p)), ' + '.join(map(str, d)), f'**{sum(d)} tracks**']
    return f
S(D8, 'Disk scheduling: FCFS and SSTF', 'Head movement is the sum of all the distances.', gen(75, ds(['FCFS', 'SSTF'])))
S(D8, 'Disk scheduling: SCAN, C-SCAN, LOOK and C-LOOK', 'SCAN goes to the end of the disk. LOOK stops at the last request. The C types serve only in one direction. We count the jump of C-SCAN and C-LOOK as movement. Some books do not, so read the question.', gen(76, ds(['SCAN', 'C-SCAN', 'LOOK', 'C-LOOK'])))
def f(r):
    a, b, c = r.randrange(8), r.randrange(8), r.randrange(8); s = ''.join(''.join(ch if v >> (2-i) & 1 else '-' for i, ch in enumerate('rwx')) for v in (a, b, c)); w = lambda v: ' and '.join(n for i, n in enumerate(['read', 'write', 'execute']) if v >> (2-i) & 1) or 'nothing'
    if r.random() < .5: return f'What does chmod {a}{b}{c} allow?', [f'Owner {a}: {w(a)}', f'Group {b}: {w(b)}', f'Others {c}: {w(c)}', f'**`{s}`**']
    return f'Write the permissions `{s}` as a number.', [f'{s[i:i+3]} = {v}'.join(['`', '']) .replace(' =', '` =', 1) for i, v in ((0, a), (3, b), (6, c))] + [f'**{a}{b}{c}**']
S(O+'10-linux-and-windows', 'Linux file permissions', 'Read = 4, write = 2, execute = 1. Add them for the owner, the group and others.', gen(77, f))
def f(r):
    c = {'A': 0, 'B': 0, 'C': 0}; o = []; m = []; q = []; n = 0
    for _ in range(6):
        p = r.choice('ABC')
        ok = [x for x in m if x[1] == p]
        if ok and r.random() < .7: x = ok[0]; m.remove(x); old = c[p]; c[p] = max(old, x[2])+1; q.append(f'{p} receives m{x[0]}'); o.append(f'{p} receives m{x[0]}: max({old}, {x[2]}) + 1 = {c[p]}')
        elif r.random() < .6: n += 1; t = r.choice([z for z in 'ABC' if z != p]); c[p] += 1; m.append((n, t, c[p])); q.append(f'{p} sends m{n} to {t}'); o.append(f'{p} sends m{n}: {c[p]}')
        else: c[p] += 1; q.append(f'{p} does a local step'); o.append(f'{p} local step: {c[p]}')
    return (f'Lamport clocks of A, B and C start at 0. In order: {"; ".join(q)}. Find the final clocks.', o + [f'**A = {c["A"]}, B = {c["B"]}, C = {c["C"]}**']) if sum('receives' in x for x in q) > 1 else None
S(O+'11-distributed-systems', 'Lamport logical clocks', 'Add 1 for each event. When a message comes, take the larger of the two clocks, then add 1.', gen(78, f))
