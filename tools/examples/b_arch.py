from core import *
D = '2/unit-02/04-data-representation'
def base(n, b):
    s = ''
    while n: s = '0123456789ABCDEF'[n % b] + s; n //= b
    return s or '0'
def f(r):
    n = r.randint(10, 255); a = n; o = []
    while a: o.append(f'{a} ÷ 2 = {a//2}, remainder {a%2}'); a //= 2
    return f'Change {n} to binary.', o + [f'Read the remainders from bottom to top: **{n:b}**']
S(D, 'Decimal to binary', 'Divide by 2 again and again. Read the remainders from bottom to top.', gen(20, f))
def f(r):
    n = r.randint(9, 255); s = f'{n:b}'; p = [2**(len(s)-1-i) for i, c in enumerate(s) if c == '1']; return f'Change binary {s} to decimal.', [f'Add the place values that have a 1: {seq(p, " + ")}', f'**{n}**']
S(D, 'Binary to decimal', 'The places are 1, 2, 4, 8, 16, 32, 64, 128 from the right.', gen(21, f))
def f(r):
    n = r.randint(40, 4000); a, b = r.sample([8, 16, 10], 2); N = {8: 'octal', 16: 'hexadecimal', 10: 'decimal'}; s = base(n, a)
    if a == 10: 
        o = []; x = n
        while x: d = x % b; o.append(f'{x} ÷ {b} = {x//b}, remainder {d}' + (f' = {base(d, 16)}' if d > 9 else '')); x //= b
        o.append('Read the remainders from bottom to top.')
    else:
        w = {8: 3, 16: 4}; g = [format(int(c, 16), f'0{w[a]}b') for c in s]
        if b == 10: o = [' + '.join(f'{int(c, 16)}×{a}{sup(len(s)-1-i)}' for i, c in enumerate(s)), ' + '.join(str(int(c, 16) * a**(len(s)-1-i)) for i, c in enumerate(s))]
        else: t = f'{n:b}'; t = t.zfill(-(-len(t)//w[b])*w[b]); o = [f'Write {w[a]} bits for each digit: {" ".join(g)}', f'Group again in {w[b]}s from the right: {" ".join(t[i:i+w[b]] for i in range(0, len(t), w[b]))}']
    return f'Change {N[a]} {s} to {N[b]}.', o + [f'**{base(n, b)}**']
S(D, 'Octal and hexadecimal', 'One octal digit is 3 bits. One hexadecimal digit is 4 bits. A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.', gen(22, f))
def f(r):
    k = r.randint(2, 5); m = r.randrange(1, 2**k, 2); w = r.randint(0, 15); x = F(m, 2**k); s = format(m, f'0{k}b')
    if r.random() < .5:
        o = []; y = x
        while y: o.append(f'{num(y, 6)} × 2 = {num(y*2, 6)}, take {int(y*2 >= 1)}'); y = y * 2 - int(y * 2 >= 1)
        return f'Change {num(w + x, 6)} to binary.', [f'Whole part: {w} = {w:b}'] + o + [f'**{w:b}.{s}**']
    return f'Change binary {w:b}.{s} to decimal.', [f'Whole part: {w}', 'Fraction part: ' + ' + '.join(f'1/{2**(i+1)}' for i, c in enumerate(s) if c == '1') + f' = {num(x, 6)}', f'**{num(w + x, 6)}**']
S(D, 'Binary fractions', 'After the point the places are 1/2, 1/4, 1/8, 1/16 and 1/32.', gen(23, f))
def f(r):
    n = r.randint(1, 127); b = f'{n:08b}'; o = f'{255-n:08b}'; t = f'{256-n:08b}'
    if r.random() < .6: return f'Write −{n} in 8-bit sign-magnitude, 1’s complement and 2’s complement.', [f'+{n} = {b}', f'Sign-magnitude, change the first bit: **{format(n+128, "08b")}**', f'1’s complement, turn over every bit: **{o}**', f'2’s complement, add 1: **{t}**']
    return f'What number is {t} in 8-bit 2’s complement?', ['The first bit is 1, so the number is negative.', f'Turn over: {format(n-1, "08b")}, add 1: {b} = {n}', f'**−{n}**']
S(D, 'Negative numbers', 'For 2’s complement: turn over every bit, then add 1. The same steps bring you back.', gen(24, f))
def f(r):
    a, b = r.randint(-128, 127), r.randint(-128, 127); A, B = a & 255, b & 255; s = (A + B) & 255; v = s - 256 if s > 127 else s; ov = v != a + b
    return f'Add {A:08b} and {B:08b} as 8-bit 2’s complement numbers. Is there an overflow?', [f'As decimal: {num(a)} + {num(b) if b >= 0 else "(" + num(b) + ")"} = {num(a+b)}', f'8-bit result: {s:08b}, which means {num(v)}' + (', and the carry out of the last bit is dropped' if A + B > 255 else ''), '**Overflow**: the true answer does not fit in −128 to 127' if ov else '**No overflow**: the result is right']
S(D, 'Adding signed numbers and spotting overflow', 'Overflow happens only when both numbers have the same sign and the result has the other sign.', gen(25, f))
def f(r):
    n = r.randint(10, 999); g = n ^ n >> 1; k = r.randint(0, 3); bcd = ' '.join(f'{int(c):04b}' for c in str(n)); x3 = ' '.join(f'{int(c)+3:04b}' for c in str(n)); m = n % 128 + 8; g = m ^ m >> 1
    return [(f'Write decimal {n} in BCD.', ['Write 4 bits for each decimal digit.', f'**{bcd}**', f'Pure binary would be {n:b}, which is different.']), (f'Write decimal {n} in excess-3 code.', ['Add 3 to each digit, then write 4 bits: ' + seq(int(c)+3 for c in str(n)), f'**{x3}**']), (f'Change binary {m:b} to Gray code.', ['Copy the first bit. After that, XOR each bit with the bit on its left.', f'**{g:b}**']), (f'Change Gray code {g:b} to binary.', ['Copy the first bit. After that, XOR each Gray bit with the binary bit just found.', f'**{m:b}**'])][k]
S(D, 'BCD, excess-3 and Gray code', 'BCD and excess-3 work digit by digit. Gray code changes only one bit from each number to the next.', gen(26, f))
def f(r):
    x = F(r.randrange(1, 256), 2**r.randint(0, 5)) * r.choice([1, -1]); a = abs(x); e = 0
    while a >= 2: a /= 2; e += 1
    while a < 1: a *= 2; e -= 1
    m = int((a - 1) * 2**23); import struct; bits = f'{int(x < 0)} {e+127:08b} {m:023b}'; h = struct.pack('>f', float(x)).hex().upper(); assert f'{int(bits.replace(" ", ""), 2):08X}' == h
    w = f'{m:023b}'.rstrip('0') or '0'
    return f'Write {num(x, 6)} in IEEE 754 single precision.', [f'Sign bit: {int(x < 0)}', f'Normal form: 1.{w} × 2{sup(e)}', f'Stored exponent: {e} + 127 = {e+127} = {e+127:08b}'.replace(': -', ': −'), f'Fraction: {w}, then zeros up to 23 bits', f'**{int(x<0)} {e+127:08b} {w}…** = {h} in hexadecimal']
S(D, 'IEEE 754 single precision', '1 sign bit, 8 exponent bits (bias 127), 23 fraction bits. The 1 before the point is not stored.', gen(27, f))
R = '2/unit-02/05-register-transfer-and-microoperations'
def f(r):
    a = r.randrange(256); k = r.choice(['logical left', 'logical right', 'circular left', 'circular right', 'arithmetic right', 'arithmetic left']); s = f'{a:08b}'
    t = {'logical left': s[1:]+'0', 'logical right': '0'+s[:-1], 'circular left': s[1:]+s[0], 'circular right': s[-1]+s[:-1], 'arithmetic right': s[0]+s[:-1], 'arithmetic left': s[1:]+'0'}[k]
    w = {'logical left': '0 enters on the right.', 'logical right': '0 enters on the left.', 'circular left': 'The bit that falls off the left comes back on the right.', 'circular right': 'The bit that falls off the right comes back on the left.', 'arithmetic right': 'The sign bit is copied, so the number is halved (rounded down).', 'arithmetic left': '0 enters on the right. The number doubles, unless the sign changes.'}[k]
    return f'R1 = {s}. Do one {k} shift.', [w, f'**R1 = {t}**'] + ((['The sign bit changed, so there is an **overflow**.'] if s[0] != t[0] else ['The sign bit did not change, so there is no overflow.']) if k == 'arithmetic left' else [])
S(R, 'Shift micro-operations', 'Ask one question: which bit enters the empty place?', gen(28, f))
def f(r):
    a, b = r.randrange(256), r.randrange(256); k, sym, v, w = r.choice([('selective set', 'A ∨ B', a | b, 'OR sets the bits where B is 1.'), ('selective complement', 'A ⊕ B', a ^ b, 'XOR turns over the bits where B is 1.'), ('selective clear', 'A ∧ B′', a & ~b, 'Bits where B is 1 become 0.'), ('mask', 'A ∧ B', a & b, 'Bits where B is 0 become 0.')])
    return f'A = {a:08b} and B = {b:08b}. Do the {k} operation on A.', [f'{k.capitalize()} is A ← {sym}. {w}', f'**A = {v:08b}**']
S(R, 'Logic micro-operations', 'B says which bits to work on.', gen(29, f))
C = '2/unit-02/08-central-processing-unit'
def f(r):
    M = {}; pc = r.randrange(100, 400, 2); AD = r.randrange(500, 900, 10); R1 = r.randrange(300, 500, 10); X = r.randrange(20, 100, 10); m = r.choice(['Direct', 'Indirect', 'Immediate', 'Register', 'Register indirect', 'Relative', 'Indexed']); ind = r.randrange(200, 999); nx = pc + 2
    t = {'Direct': ([f'The address is in the instruction.'], f'EA = {AD}'), 'Indirect': (['The address field points to a place that holds the real address.', f'M[{AD}] = {ind}'], f'EA = {ind}'), 'Immediate': (['The operand itself is in the instruction, in the second word.'], f'operand = {AD}, stored at address {pc+1}'), 'Register': (['The operand is in the register, so memory is not used.'], f'operand = {R1}, no memory address'), 'Register indirect': (['The register holds the address.'], f'EA = {R1}'), 'Relative': (['Add the address field to the PC. The PC already points to the next instruction.', f'{nx} + {AD}'], f'EA = {nx+AD}'), 'Indexed': (['Add the address field and the index register.', f'{AD} + {X}'], f'EA = {AD+X}')}[m]
    return f'A two-word instruction is at address {pc}, and its address field is {AD}. R1 = {R1}, index register = {X}, M[{AD}] = {ind}. Find the effective address in {m.lower()} mode.', t[0] + [f'**{t[1]}**']
S(C, 'Effective address in each addressing mode', 'EA means effective address: where the operand really is.', gen(30, f))
def f(r):
    w = r.choice([16, 24, 32]); regs = r.choice([8, 16, 32, 64]); mem = r.choice([10, 12, 16, 18, 20]); k = int(math.log2(regs)); n = r.choice([1, 2]); left = w - n*k - mem
    if not 3 <= left <= 9: return
    return f'An instruction has {w} bits. It names {n} register{"s" if n > 1 else ""} out of {regs} and one memory address in {2**(mem-10)} K words. How many opcode bits are left, and how many operations can they name?', [f'One register needs log₂ {regs} = {k} bits' + (f', two need {2*k}' if n > 1 else ''), f'{2**(mem-10)} K = 2{sup(mem)}, so the address needs {mem} bits', f'{w} − {n*k} − {mem} = **{left} bits**', f'2{sup(left)} = **{2**left} operations**']
S(C, 'Fields of an instruction', 'Take the register bits and address bits away from the instruction length. What is left is the opcode.', gen(31, f))
PI = '2/unit-02/09-pipelining-and-vector-processing'
def f(r):
    k = r.randint(3, 8); n = r.choice([10, 20, 50, 100, 200, 500, 1000]); d = [r.choice([20, 25, 30, 40, 50, 60]) for _ in range(k)]; l = r.choice([0, 2, 5]); c = max(d) + l; a = n * sum(d); b = (k + n - 1) * c
    return f'A pipeline has {k} stages of {seq(d)} ns' + (f' and a latch delay of {l} ns' if l else '') + f'. Find the clock time, the time for {n} tasks, and the speed-up.', [f'Clock = slowest stage{" + latch" if l else ""} = **{c} ns**', f'Pipeline time = (k + n − 1) × clock = ({k} + {n} − 1) × {c} = **{num(b)} ns**', f'Without a pipeline: {n} × {sum(d)} = {num(a)} ns', f'Speed-up = {num(a)} ÷ {num(b)} = **{num(F(a, b))}**']
S(PI, 'Pipeline time and speed-up', 'The first task needs k clocks. After that one task finishes in every clock.', gen(32, f))
def f(r):
    b, p = r.choice([10, 15, 20, 25, 30]), r.choice([1, 2, 3, 4]); m = r.choice([20, 40, 50, 60]); k = r.choice([4, 5, 6, 8]); cpi = 1 + F(b, 100) * F(m, 100) * p
    return f'A {k}-stage pipeline has an ideal CPI of 1. {b}% of instructions are branches, {m}% of the branches are taken, and each taken branch costs {p} clock{"s" if p > 1 else ""}. Find the real CPI and the speed-up over a machine without a pipeline.', [f'Stalls per instruction = {num(F(b, 100))} × {num(F(m, 100))} × {p} = {num(cpi-1, 4)}', f'CPI = 1 + {num(cpi-1, 4)} = **{num(cpi, 4)}**', f'Speed-up = stages ÷ CPI = {k} ÷ {num(cpi, 4)} = **{num(k/cpi)}**'] 
S(PI, 'Branch stalls', 'Extra clocks per instruction = branch share × taken share × penalty.', gen(33, lambda r: (lambda x: (x[0].replace('A 8-', 'An 8-'), x[1]))(f(r))))
IO = '2/unit-02/10-input-output-organization'
def f(r):
    k = r.randrange(3)
    if k == 0:
        b = r.choice([300, 1200, 2400, 4800, 9600, 19200]); s = r.choice([1, 2]); p = r.choice([0, 1]); t = 1 + 8 + p + s; return f'A serial line runs at {b} bits per second. Each character has 1 start bit, 8 data bits, {p} parity bit{"s" if p != 1 else ""} and {s} stop bit{"s" if s > 1 else ""}. How many characters go in one second?', [f'Bits for one character = 1 + 8 + {p} + {s} = {t}', f'{b} ÷ {t} = **{num(F(b, t))}**']
    if k == 1:
        f0 = r.choice([1, 2, 5, 10]); n = r.choice([100, 200, 400, 500, 800]); q = r.choice([30, 50, 60, 100]); return f'A {f0} MHz processor polls a device {q} times a second. One poll takes {n} clocks. What share of processor time goes to polling?', [f'Clocks used in one second = {q} × {n} = {num(q*n)}', f'{num(q*n)} ÷ {num(f0*10**6)} × 100', f'**{num(F(q*n*100, f0*10**6), 3)}%**']
    w = r.choice([1, 2, 4]); d = r.choice([1, 2, 4, 8, 16]) * 1000; c = r.choice([100, 200, 500]); W = d // w
    return f'A device sends {num(d)} KB (1 KB = 1000 bytes) in one second by DMA cycle stealing, {w} byte{"s" if w > 1 else ""} at a time. One memory cycle takes {c} ns. What share of memory cycles does DMA take?', [f'Transfers in one second = {num(d*1000)} ÷ {w} = {num(W*1000)}', f'Time used = {num(W*1000)} × {c} ns = {num(F(W*1000*c, 10**6), 3)} ms out of 1000 ms', f'**{num(F(W*1000*c, 10**7), 3)}%**'] if W*1000*c < 10**9 else None
S(IO, 'Serial lines, polling and DMA', 'Find how much time or how many bits one unit takes, then see how many fit in one second.', gen(34, lambda r: (lambda x: x if x and x[1] else None)(f(r))))
MH = '2/unit-02/11-memory-hierarchy'
def kb(x): return f'{x} bytes' if x < 1024 else f'{x//1024} KB' if x < 2**20 else f'{x//2**20} MB' if x < 2**30 else f'{x//2**30} GB'
def f(r):
    A = r.choice([16, 20, 24, 32]); c = 2**r.randint(10, 18); b = 2**r.randint(3, 7); w = r.choice([1, 2, 4, 8, 0]); L = c // b
    if w and (L // w < 4) or c >= 2**(A-1): return
    s = 1 if w == 0 else L // w; o, i = int(math.log2(b)), int(math.log2(s)); n = {1: 'direct mapped', 0: 'fully associative'}.get(w, f'{w}-way set associative')
    return f'A {n} cache holds {kb(c)} in blocks of {b} bytes. Addresses have {A} bits. Find the tag, {"index" if w == 1 else "set"} and offset bits.', [f'Offset = log₂ {b} = {o} bits', f'Lines = {kb(c)} ÷ {b} = {num(L)}', 'There is only one set, so there are 0 set bits' if w == 0 else f'Lines = 2{sup(i)}, so index = {i} bits' if w == 1 else f'Sets = {num(L)} ÷ {w} = {num(s)}, so set = {i} bits', f'Tag = {A} − {i} − {o} = {A-i-o} bits', f'**Tag {A-i-o}, {"index" if w == 1 else "set"} {i}, offset {o}**']
S(MH, 'Splitting an address for the cache', 'Offset from the block size, set or index from the number of sets, and the rest is the tag.', gen(35, f))
def f(r):
    h = r.choice([80, 85, 90, 92, 95, 96, 98, 99]); c = r.choice([1, 2, 5, 10, 15, 20]); m = r.choice([50, 80, 100, 150, 200]); k = r.random() < .5; H = F(h, 100); t = c + (1-H)*m if k else H*c + (1-H)*m
    return f'Cache time is {c} ns, main memory time is {m} ns, and the hit ratio is {num(H)}. Find the average access time when memory is tried ' + ('only after the cache misses' if k else 'at the same time as the cache') + '.', ([f'Every access pays for the cache. Misses also pay for memory.', f'{c} + {num(1-H)} × {m}'] if k else [f'A hit costs {c} ns and a miss costs {m} ns.', f'{num(H)} × {c} + {num(1-H)} × {m}']) + [f'**{num(t)} ns**']
S(MH, 'Average memory access time', 'Read the question for the order: one after the other (hierarchical), or both together (simultaneous).', gen(36, f))
def f(r):
    k = r.randrange(3); p = r.randint(1, 5); T = r.choice([256, 512, 1024, 2048, 4096]); s = r.choice([32, 63, 64, 128, 256]); b = 512; rpm = r.choice([3600, 5400, 6000, 7200, 10000, 12000, 15000]); sk = r.choice([3, 4, 5, 8, 10])
    if k == 0: C = p*2*T*s*b; return f'A disk has {p} platter{"s" if p > 1 else ""} used on both sides, {T} tracks on each surface, {s} sectors on each track and 512 bytes in each sector. Find its capacity.', [f'Surfaces = {p} × 2 = {2*p}', f'{2*p} × {T} × {s} × 512 = {num(C)} bytes', f'**{num(F(C, 2**20))} MB** (1 MB = 2²⁰ bytes)']
    rt = F(60000, rpm)
    if k == 1: return f'A disk turns at {num(rpm)} rpm and its average seek time is {sk} ms. Find the average time to reach a sector.', [f'One turn = 60,000 ÷ {num(rpm)} = {num(rt)} ms', f'Average wait = half a turn = {num(rt/2)} ms', f'{sk} + {num(rt/2)} = **{num(sk+rt/2)} ms**']
    return f'A disk turns at {num(rpm)} rpm with {s} sectors on each track. How long does it take to read one sector that is already under the head?', [f'One turn = {num(rt)} ms', f'{num(rt)} ÷ {s} sectors', f'**{num(rt/s, 3)} ms**']
S(MH, 'Disk capacity and time', 'Capacity = surfaces × tracks × sectors × bytes. Average rotation wait = half a turn.', gen(37, f))
def f(r):
    n = r.choice([3, 4]); pol = r.choice(['LRU', 'FIFO']); w = [r.randint(1, 7) for _ in range(9)]; c = []; h = 0; o = []
    for x in w:
        if x in c:
            h += 1; o.append(f'{x} hit')
            if pol == 'LRU': c.remove(x); c.append(x)
        else:
            z = ''
            if len(c) == n: z = f', {c.pop(0)} leaves'
            c.append(x); o.append(f'{x} miss{z}')
    if h < 2: return
    return f'A fully associative cache has {n} empty lines and uses {pol}. Blocks are asked for in this order: {seq(w)}. How many hits are there?', ['; '.join(o), f'**{h} hits, {9-h} misses**, hit ratio {num(F(h, 9))}']
S(MH, 'Cache hits with LRU and FIFO', 'LRU throws out the block not used for the longest time. FIFO throws out the block that came first.', gen(38, f))
MP = '2/unit-02/12-multiprocessors'
def f(r):
    k = r.randrange(4); n = r.randint(2, 7); N = 2**n
    if k == 0: return f'How many processors, links and at most how many steps are there in a {n}-dimensional hypercube?', [f'Processors = 2{sup(n)} = **{N}**', f'Each has {n} links, and each link joins two: {N} × {n} ÷ 2 = **{N*n//2} links**', f'Longest shortest path = **{n} steps**, one for each bit']
    if k == 1: a, b = r.sample(range(N), 2); d = bin(a ^ b).count('1'); return f'In a {n}-cube, how many steps are there from node {a:0{n}b} to node {b:0{n}b}?', ['Each step changes one bit, so count the bits that differ.', f'{a:0{n}b} ⊕ {b:0{n}b} = {a^b:0{n}b}', f'**{d} step{"s" if d > 1 else ""}**']
    if k == 2: p, m = r.randint(4, 32), r.randint(4, 32); return f'How many crosspoints does a crossbar switch need for {p} processors and {m} memory modules?', ['There is one switch wherever a processor line crosses a memory line.', f'{p} × {m} = **{p*m}**']
    if n < 3: return
    return f'How many stages and 2×2 switches does an {N}×{N} omega network need?'.replace('an 1', 'a 1' if N < 18 or N > 100 else 'an 1').replace('an 32', 'a 32').replace('an 64', 'a 64'), [f'Stages = log₂ {N} = **{n}**', f'Switches in each stage = {N} ÷ 2 = {N//2}', f'{n} × {N//2} = **{n*N//2} switches**']
S(MP, 'Hypercube, crossbar and omega network', 'Count nodes, links and switches from the size.', gen(39, f))
# ---- number system conversions, one set for each kind of change
N = '2/unit-02/13-number-system-conversions'; NAME = {2: 'binary', 8: 'octal', 10: 'decimal', 16: 'hexadecimal'}; WID = {2: 1, 8: 3, 16: 4}
def divs(n, b):
    o = []
    while n: d = n % b; o.append(f'{n} ÷ {b} = {n//b}, remainder {d}' + (f' = {base(d, 16)}' if d > 9 else '')); n //= b
    return o + (['Read the remainders from bottom to top.'] if len(o) > 1 else [])
def places(s, b): return [' + '.join(f'{int(c, 16)} × {b**(len(s)-1-i)}' for i, c in enumerate(s)), ' + '.join(str(int(c, 16) * b**(len(s)-1-i)) for i, c in enumerate(s))]
def cut(t, w): t = t.zfill(-(-len(t)//w)*w); return ' '.join(t[i:i+w] for i in range(0, len(t), w))
def bitsof(s, b): return ' '.join(format(int(c, 16), f'0{WID[b]}b') for c in s)
def both(b, lo, hi):
    def f(r):
        n = r.randint(lo, hi); s = base(n, b)
        if r.random() < .5: return f'Change decimal {n} to {NAME[b]}.', divs(n, b) + [f'**{s}**']
        return f'Change {NAME[b]} {s} to decimal.', places(s, b) + [f'**{n}**']
    return f
S(N, 'Decimal to octal and back', 'To octal: divide by 8, remainders upwards. To decimal: the places are 512, 64, 8 and 1.', gen(401, both(8, 20, 2500)))
S(N, 'Decimal to hexadecimal and back', 'To hexadecimal: divide by 16, remainders upwards, and 10 to 15 become A to F. To decimal: the places are 256, 16 and 1.', gen(402, both(16, 30, 4095)))
def group(b):
    def f(r):
        n = r.randint(40, 4095); s = base(n, b); w = WID[b]
        if r.random() < .5: return f'Change binary {n:b} to {NAME[b]}.', [f'Group in {w}s from the right: {cut(f"{n:b}", w)}', f'**{s}**']
        return f'Change {NAME[b]} {s} to binary.', [f'Write {w} bits for each digit: {bitsof(s, b)}', f'**{n:b}**'] + (['The zeros at the front are left out.'] if bitsof(s, b)[0] == '0' else [])
    return f
S(N, 'Binary to octal and back', 'One octal digit is 3 bits, worth 4, 2 and 1.', gen(403, group(8)))
S(N, 'Binary to hexadecimal and back', 'One hexadecimal digit is 4 bits, worth 8, 4, 2 and 1.', gen(404, group(16)))
def f(r):
    n = r.randint(64, 4095); a, b = r.choice([(8, 16), (16, 8)]); s = base(n, a)
    return f'Change {NAME[a]} {s} to {NAME[b]}.', [f'Write {WID[a]} bits for each digit: {bitsof(s, a)}', f'Group again in {WID[b]}s from the right: {cut(f"{n:b}", WID[b])}', f'**{base(n, b)}**']
S(N, 'Octal to hexadecimal and back', 'Go through binary. Do not go through decimal.', gen(405, f))
def f(r):
    k = r.randint(3, 6); m = r.randrange(1, 2**k, 2); w = r.randint(1, 40); b = r.choice([8, 16]); z = format(m, f'0{k}b'); g = WID[b]; p = z.ljust(-(-k//g)*g, '0'); h = ''.join(base(int(p[i:i+g], 2), 16) for i in range(0, len(p), g)); x = F(m, 2**k)
    assert sum(F(int(c, 16), b**(i+1)) for i, c in enumerate(h)) == x; dec = f'{w}' + f'{float(x):.10f}'.rstrip('0')[1:]; assert F(dec) == w + x
    if r.random() < .5: return f'Change binary {w:b}.{z} to {NAME[b]}.', [f'Before the point, group from the right: {cut(f"{w:b}", g)} = {base(w, b)}', f'After the point, group from the left' + (' and add zeros at the end' if len(p) > k else '') + f': {" ".join(p[i:i+g] for i in range(0, len(p), g))} = {h}', f'**{base(w, b)}.{h}**']
    return f'Change {NAME[b]} {base(w, b)}.{h} to decimal.', [f'Before the point: {w}', 'After the point: ' + ' + '.join(f'{int(c, 16)}/{b**(i+1)}' for i, c in enumerate(h)) + ' = ' + f'{float(x):.10f}'.rstrip('0'), f'**{dec}**']
S(N, 'Octal and hexadecimal numbers with a point', 'Start at the point and move away from it on both sides.', gen(406, f))
def f(r):
    b = r.choice([8, 16]); lo, hi = (30, 500) if b == 8 else (40, 1000); x, y = r.randint(lo, hi), r.randint(lo, hi)
    if r.random() < .5:
        A, B = base(x, b), base(y, b); L = max(len(A), len(B)); c = 0; o = []
        for p, q in zip(reversed(A.zfill(L)), reversed(B.zfill(L))):
            t = int(p, 16) + int(q, 16) + c; o.append(f'{int(p, 16)} + {int(q, 16)}' + (f' + {c}' if c else '') + f' = {t}: write {base(t % b, 16)}' + (', carry 1' if t >= b else '')); c = t // b
        return f'Add {A} and {B} in {NAME[b]}.', o + ([f'Write the last carry in front.'] if c else []) + [f'**{base(x+y, b)}**', f'Check in decimal: {x} + {y} = {x+y}']
    x, y = max(x, y), min(x, y); A, B = base(x, b), base(y, b)
    if x == y: return
    c = 0; o = []
    for p, q in zip(reversed(A), reversed(B.zfill(len(A)))):
        i, j = int(p, 16) - c, int(q, 16); w = f'{int(p, 16)}' + (' − 1' if c else ''); c = int(i < j); o.append((f'{w} is smaller than {j}, so borrow {b}: {w} + {b} − {j} = {i+b-j}' if c else f'{w} − {j} = {i-j}') + (f', write {base(i + b*c - j, 16)}' if i + b*c - j > 9 else ''))
    return f'Take {B} from {A} in {NAME[b]}.', o + [f'**{base(x-y, b)}**', f'Check in decimal: {x} − {y} = {x-y}']
S(N, 'Adding and subtracting in octal and hexadecimal', 'Carry when you reach the base. A borrow brings 8 in octal and 16 in hexadecimal.', gen(407, f))
def f(r):
    b = r.choice([8, 16]); n = r.randint(300, 4000); s = base(n, b); D16 = '0123456789ABCDEF'[:b]; L = len(s)
    wrong = {s[:-1] + D16[(int(s[-1], 16) + r.randint(1, b-1)) % b], s[:-1] + D16[(int(s[-1], 16) + r.randint(1, b-1)) % b], s[:-2] + D16[(int(s[-2], 16) + r.randint(1, b-1)) % b] + s[-1]}
    if len(wrong) != 3 or s in wrong: return
    op = [s, *sorted(wrong)]; r.shuffle(op); d = n % b; left = [x for x in op if int(x[-1], 16) == d]; q = n // b
    return f'Which is decimal {n} in {NAME[b]}: {op[0]}, {op[1]}, {op[2]} or {op[3]}?', [f'Last digit: {n} ÷ {b} = {q}, remainder {d}' + (f' = {base(d, 16)}' if d > 9 else ''), f'Only {left[0]} and {left[1]} end in {base(d, 16)}.', f'Next digit: {q} ÷ {b} = {q//b}, remainder {q % b}' + (f' = {base(q % b, 16)}' if q % b > 9 else ''), f'**{s}**']
S(N, 'Choosing the right option quickly', 'Find the last digit first. It is the remainder, and it removes most options.', gen(408, f))
