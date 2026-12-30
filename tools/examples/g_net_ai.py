from core import *
D1 = '2/unit-09/01-data-communication'
def f(r):
    k = r.randrange(4); B = r.choice([2, 3, 4, 5, 8, 10, 20])
    if k == 0: L = r.choice([2, 4, 8, 16, 32]); return f'A channel without noise has a bandwidth of {B} kHz and uses {L} signal levels. What is its largest bit rate?', ['Nyquist: 2 × B × log₂ L', f'2 × {B} × {int(math.log2(L))} = **{2*B*int(math.log2(L))} kbps**']
    if k == 1: s = r.choice([15, 31, 63, 127, 255, 1023]); return f'A noisy channel has a bandwidth of {B} kHz and a signal-to-noise ratio of {s}. What is its capacity?', ['Shannon: B × log₂(1 + S/N)', f'{B} × log₂ {s+1} = {B} × {int(math.log2(s+1))} = **{B*int(math.log2(s+1))} kbps**']
    if k == 2: d = r.choice([10, 20, 30, 40, 50]); return f'The signal-to-noise ratio is {d} dB. What is the capacity of a {B} kHz channel?', [f'S/N = 10^({d} ÷ 10) = {num(10**(d//10))}', f'{B} × log₂ {num(10**(d//10)+1)} = {B} × {math.log2(10**(d//10)+1):.2f}', f'**about {num(B*math.log2(10**(d//10)+1))} kbps**']
    b = r.choice([1200, 2400, 4800, 9600]); L = r.choice([2, 4, 8, 16, 64]); return f'A line sends {b} signals each second (baud), with {L} different signals. What is the bit rate?', [f'Each signal carries log₂ {L} = {int(math.log2(L))} bit{"s" if L > 2 else ""}', f'{b} × {int(math.log2(L))} = **{num(b*int(math.log2(L)))} bps**']
S(D1, 'Bit rate, Nyquist and Shannon', 'No noise: Nyquist. Noise: Shannon. If dB is given, change it to a plain ratio first.', gen(120, f))
T2 = '2/unit-09/02-networks-and-topologies'
def f(r):
    n = r.randint(4, 40); k = r.randrange(5)
    if k == 0: return f'How many cables does a full mesh of {n} computers need, and how many ports are on each computer?', [f'{n} × {n-1} ÷ 2 = **{n*(n-1)//2} cables**', f'**{n-1} ports** each']
    if k == 1: return f'How many cables does a star of {n} computers round one switch need?', ['One cable for each computer.', f'**{n}**']
    if k == 2: return f'{n} computers are in a ring. How many links are there, and what is the longest shortest path if data can go both ways?', [f'**{n} links**', f'Half the way round: ⌊{n} ÷ 2⌋ = **{n//2} steps**']
    if k == 3: m = r.randint(2, 6); c = r.randint(3, 8); return f'{m} star networks, each with {c} computers and one switch, are joined by a full mesh of the switches. How many cables are there?', [f'Inside the stars: {m} × {c} = {m*c}', f'Between the switches: {m} × {m-1} ÷ 2 = {m*(m-1)//2}', f'**{m*c+m*(m-1)//2}**']
    d, s, b = r.choice([1, 2, 5, 10, 100, 1000]), 200000, r.choice([1, 10, 100]); L = r.choice([500, 1000, 1500]); tt = F(L*8, b); tp = F(d*1000, 200); return f'A {L}-byte frame goes over {num(d)} km at {b} Mbps. Signals travel at 2 × 10⁸ m/s. Find the sending time and the travel time.', [f'Sending: {L*8} bits ÷ {b} Mbps = **{num(tt)} µs**', f'Travel: {num(d*1000)} m ÷ (2 × 10⁸ m/s) = **{num(tp)} µs**', f'Total = {num(tt+tp)} µs']
S(T2, 'Counting cables and finding delay', 'Sending time depends on the frame size. Travel time depends on the distance.', gen(121, f))
Y4 = '2/unit-09/04-functions-of-the-layers'
def xdiv(a, g):
    a = list(a); o = []
    for i in range(len(a)-len(g)+1):
        if a[i] == '1':
            b = ''.join(a[i:i+len(g)])
            for j, c in enumerate(g): a[i+j] = str(int(a[i+j] != c))
            o.append(f'{b} ⊕ {g} = {"".join(a[i:i+len(g)])}')
    return ''.join(a[-(len(g)-1):]), o
def f(r):
    g = r.choice(['1011', '1101', '10011', '101', '111', '1001']); m = '1'+''.join(r.choice('01') for _ in range(r.randint(4, 6))); R_, o = xdiv(m+'0'*(len(g)-1), g)
    if r.random() < .7: return f'Data is {m} and the generator is {g}. Find the CRC and the frame that is sent.', [f'Add {len(g)-1} zeros: {m+"0"*(len(g)-1)}'] + o + [f'**CRC = {R_}**', f'**Send {m}{R_}**']
    w = m+R_; bad = r.random() < .6
    if bad: i = r.randrange(len(w)); w = w[:i]+str(1-int(w[i]))+w[i+1:]
    R_, o = xdiv(w, g); return f'The frame {w} arrives. The generator is {g}. Is there an error?', o + [f'Remainder = {R_}', '**Yes, there is an error**, because the remainder is not zero' if '1' in R_ else '**No error is found**, because the remainder is zero']
S(Y4, 'CRC by division', 'Divide with XOR in place of subtraction. Begin each step at the next 1.', gen(122, f))
def f(r):
    d = [r.randint(0, 1) for _ in range(4)]; w = [0]*8; w[3], w[5], w[6], w[7] = d
    for p in (1, 2, 4): w[p] = sum(w[i] for i in range(1, 8) if i & p and i != p) % 2
    if r.random() < .45: return f'Make the 7-bit Hamming code (even parity) for data {seq(d, "")}. Places 1, 2 and 4 hold the parity bits.', [f'Data goes in places 3, 5, 6, 7: {seq(d)}', f'P1 checks 1, 3, 5, 7: P1 = {w[1]}', f'P2 checks 2, 3, 6, 7: P2 = {w[2]}', f'P4 checks 4, 5, 6, 7: P4 = {w[4]}', f'**{seq(w[1:], "")}** (place 1 is written first)']
    e = r.randint(1, 7); w[e] ^= 1; s = [sum(w[i] for i in range(1, 8) if i & p) % 2 for p in (1, 2, 4)]; q = seq(w[1:], ''); w[e] ^= 1; assert s[0]+2*s[1]+4*s[2] == e
    return f'The 7-bit Hamming code {q} arrives (even parity, place 1 written first). One bit may be wrong. Find it.', [f'Places 1, 3, 5, 7: {"odd, fails" if s[0] else "even, fine"}', f'Places 2, 3, 6, 7: {"odd, fails" if s[1] else "even, fine"}', f'Places 4, 5, 6, 7: {"odd, fails" if s[2] else "even, fine"}', f'Add the failing ones: {" + ".join(str(p) for p, x in zip((1, 2, 4), s) if x)} = {e}', f'**Bit {e} is wrong.** Correct code: {seq(w[1:], "")}']
S(Y4, 'Hamming code', 'The sum of the failing check numbers is the place of the wrong bit.', gen(123, f))
def f(r):
    a = F(r.choice([1, 2, 3, 4, 5, 9, 10, 12, 20, 24, 49]), r.choice([1, 2])); n = r.choice([1, 3, 4, 7, 8, 15]); k = r.choice(['stop-and-wait', 'go-back-N', 'selective repeat']); 
    if k == 'stop-and-wait': return f'Sending a frame takes 1 ms and one-way travel takes {num(a)} ms. Find the efficiency of stop-and-wait. Ignore the time of the acknowledgement.', [f'Cycle = 1 + 2 × {num(a)} = {num(1+2*a)} ms', f'1 ÷ {num(1+2*a)} = **{num(100/(1+2*a))}%**']
    if r.random() < .5: b = r.randint(2, 6); w = 2**b-1 if k == 'go-back-N' else 2**(b-1); return f'Sequence numbers have {b} bits. What is the largest sender window in {k}?', [f'There are 2{sup(b)} = {2**b} numbers.', f'Go-back-N: 2{sup(b)} − 1' if k == 'go-back-N' else f'Selective repeat: half of them, 2{sup(b-1)}', f'**{w}**']
    e = min(F(1), n/(1+2*a)); return f'{k.capitalize()} has a window of {n}. Sending a frame takes 1 ms and one-way travel takes {num(a)} ms. Find the efficiency when nothing is lost.', [f'Window ÷ (1 + 2a) = {n} ÷ {num(1+2*a)} = {num(n/(1+2*a))}', 'More than 1 is not possible, so the line is always busy.' if n > 1+2*a else 'The sender has to wait for part of the time.', f'**{num(100*e)}%**']
S(Y4, 'Sliding window efficiency', 'a = travel time ÷ sending time. A cycle lasts 1 + 2a.', gen(124, f))
P5 = '2/unit-09/05-protocols-and-addressing'
ip = lambda x: '.'.join(str(x >> s & 255) for s in (24, 16, 8, 0))
def f(r):
    n = r.randint(17, 30); a = r.choice([10, 172, 192, 200, 150]) << 24 | r.randrange(256) << 16 | r.randrange(256) << 8 | r.randrange(1, 255); m = (0xffffffff << 32-n) & 0xffffffff; N_ = a & m; B = N_ | ~m & 0xffffffff
    if a in (N_, B): return
    o = 3 if n > 24 else 2; bl = 2**((32-n) % 8 or 8); v = a >> (8*(3-o)) & 255
    import ipaddress; z = ipaddress.ip_interface(f'{ip(a)}/{n}').network; assert str(z.network_address) == ip(N_) and str(z.broadcast_address) == ip(B)
    return f'For {ip(a)}/{n}, find the mask, network address, broadcast address and number of usable hosts.', [f'Mask: **{ip(m)}**', f'The {["", "", "third", "fourth"][o]} number moves in blocks of 256 − {m >> (8*(3-o)) & 255} = {bl}. {v} is in the block {v//bl*bl} to {v//bl*bl+bl-1}.', f'Network: **{ip(N_)}**', f'Broadcast: **{ip(B)}**', f'Hosts: 2{sup(32-n)} − 2 = **{num(2**(32-n)-2)}**']
S(P5, 'Subnet of an IPv4 address', 'Block size = 256 − the mask number that is not 255. The network is the start of the block and the broadcast is its end.', gen(125, f))
def f(r):
    if r.random() < .5: n = r.choice([24, 16]); s = r.randint(2, 60); b = (s-1).bit_length(); h = 32-n-b; nw = '192.168.1.0' if n == 24 else '172.16.0.0'; return f'Divide {nw}/{n} into at least {s} equal subnets. Give the new prefix and the usable hosts in each.', [f'2{sup(b)} = {2**b} ≥ {s}, so borrow {b} bit{"s" if b > 1 else ""}', f'New prefix: {n} + {b} = **/{n+b}**', f'Hosts: 2{sup(h)} − 2 = **{num(2**h-2)}**']
    if r.random() < .5: h = r.randint(5, 1000); b = (h+1).bit_length(); return f'A subnet must hold {h} hosts. What is the smallest size, and its prefix?', [f'We need 2ʰ − 2 ≥ {h}. 2{sup(b)} − 2 = {2**b-2} is enough.', f'32 − {b} = **/{32-b}**, with {2**b-2} usable hosts']
    a = r.randint(1, 254); c = 'A' if a < 127 else 'loopback' if a == 127 else 'B' if a < 192 else 'C' if a < 224 else 'D' if a < 240 else 'E'; q = f'{a}.{r.randint(0, 255)}.{r.randint(0, 255)}.{r.randint(1, 254)}'; return f'Which class is {q}?', ['First number: A 1–126, B 128–191, C 192–223, D 224–239, E 240–255. 127 is for loopback.', f'{a}: **' + (f'class {c}' if len(c) == 1 else 'loopback address') + '**'] + ({'D': ['Class D is for multicast.'], 'E': ['Class E is reserved.']}.get(c, []))
S(P5, 'Planning subnets, and address classes', 'Borrowed bits give subnets. The bits left over give hosts, and 2 of them are lost.', gen(126, f))
def f(r):
    t = r.randrange(1500, 6000, 100)+20; M = r.choice([620, 820, 1020, 1500, 576, 1000]); p = (M-20)//8*8; d = t-20; o = []; off = 0; n = 0
    if d <= p: return
    while d: q = min(p, d) if d > p else d; n += 1; d -= q; o.append(f'Fragment {n}: {q} bytes of data, offset {off//8}, more fragments = {int(d > 0)}'); off += q
    return f'An IPv4 packet of {num(t)} bytes (20-byte header) goes over a link with an MTU of {num(M)} bytes. Show the fragments.', [f'Data = {num(t-20)} bytes. Space for data = {M} − 20 = {M-20}' + (f', cut to {p} so that it divides by 8' if p != M-20 else ', which divides by 8')] + o + [f'**{n} fragments**']
S(P5, 'IPv4 fragmentation', 'Each fragment has its own 20-byte header. The offset is counted in units of 8 bytes.', gen(127, f))
S6 = '2/unit-09/06-network-security'
def f(r):
    w = r.choice(['HELLO', 'EXAM', 'PAPER', 'CLOUD', 'INDIA', 'SECRET', 'ROUTER', 'STUDY', 'QUIZ', 'LAZY']); k = r.randint(2, 20); e = ''.join(chr((ord(c)-65+k) % 26+65) for c in w)
    if r.random() < .4: K = r.choice(['KEY', 'CAT', 'BAD']); v = ''.join(chr((ord(c)+ord(K[i % 3])-130) % 26+65) for i, c in enumerate(w)); return f'Encrypt {w} with the Vigenère cipher and key {K}.', ['A = 0, B = 1, …, Z = 25. Add letter by letter, mod 26.', '; '.join(f'{c} + {K[i % 3]} = {ord(c)-65} + {ord(K[i % 3])-65} = {(ord(c)+ord(K[i % 3])-130) % 26} = {v[i]}' for i, c in enumerate(w)), f'**{v}**']
    if r.random() < .5: return f'Encrypt {w} with a Caesar cipher and key {k}.', [f'Move each letter {k} places on. After Z comes A.', '; '.join(f'{a} → {b}' for a, b in zip(w, e)), f'**{e}**']
    return f'Decrypt {e}, which was made with a Caesar cipher and key {k}.', [f'Move each letter {k} places back.', '; '.join(f'{b} → {a}' for a, b in zip(w, e)), f'**{w}**']
S(S6, 'Caesar and Vigenère ciphers', 'A = 0, B = 1 and so on up to Z = 25.', gen(128, f))
def f(r):
    p, q = r.sample([3, 5, 7, 11, 13, 17], 2); n, ph = p*q, (p-1)*(q-1); e = r.choice([x for x in range(3, 24) if math.gcd(x, ph) == 1 and x < ph]); d = pow(e, -1, ph); m = r.randint(2, min(n-1, 12)); c = pow(m, e, n)
    if n < 26 or d == e: return
    return f'RSA with p = {p}, q = {q}, e = {e}. Find d, and encrypt the message {m}.', [f'n = {p} × {q} = {n}', f'φ(n) = {p-1} × {q-1} = {ph}', f'd: {e} × {d} = {e*d} = {e*d//ph} × {ph} + 1, so **d = {d}**', f'Cipher = {m}{sup(e)} mod {n} = **{c}**', f'Check: {c}{sup(d)} mod {n} = {pow(c, d, n)}']
S(S6, 'RSA by hand', 'n = pq, φ = (p − 1)(q − 1), and e × d must leave 1 when divided by φ.', gen(129, f))
def f(r):
    p, g = r.choice([(7, 3), (11, 2), (13, 2), (17, 3), (19, 2), (23, 5)]); a, b = r.sample(range(2, p-1), 2); A_, B_ = pow(g, a, p), pow(g, b, p); return f'Diffie–Hellman with p = {p} and g = {g}. Asha chooses {a} and Bala chooses {b}. Find the shared key.', [f'Asha sends {g}{sup(a)} mod {p} = {A_}', f'Bala sends {g}{sup(b)} mod {p} = {B_}', f'Asha finds {B_}{sup(a)} mod {p} = {pow(B_, a, p)}', f'Bala finds {A_}{sup(b)} mod {p} = {pow(A_, b, p)}', f'**Shared key = {pow(B_, a, p)}**']
S(S6, 'Diffie–Hellman key exchange', 'Both sides reach the same number, and it is never sent.', gen(130, f))
def f(r):
    k = r.randrange(3); i, j = r.randint(0, 3), r.randint(1, 3); N_ = i*i+i*j+j*j
    if N_ < 3: return
    c = r.choice([210, 280, 350, 420, 490, 560, 840]); m = r.randint(2, 12)
    if k == 0: return f'What is the cluster size for i = {i}, j = {j} in a hexagonal cell plan?', ['N = i² + ij + j²', f'{i*i} + {i*j} + {j*j} = **{N_}**']
    if k == 1 and c % N_ == 0: return f'{c} channels are shared in a cluster of {N_} cells, and the cluster is used {m} times. Find the channels in each cell and the total capacity.', [f'{c} ÷ {N_} = **{c//N_} channels in each cell**', f'{c} × {m} = **{num(c*m)} calls at one time**']
    if k == 2: R_ = r.choice([1, 2, 3, 5]); return f'The cell radius is {R_} km and the cluster size is {N_}. How far apart are two cells that use the same channels?', ['D = R × √(3N)', f'{R_} × √{3*N_} = **{num(R_*math.sqrt(3*N_))} km**']
S('2/unit-09/07-mobile-technology', 'Cells, clusters and reuse distance', 'N = i² + ij + j², so N can be 3, 4, 7, 9, 12 and so on.', gen(131, f))
def f(r):
    b, d = r.choice([2, 3]), r.choice([2, 3]) ; d = 3 if b == 2 else 2; L = [r.randint(0, 20) for _ in range(b**d)]; top = r.choice(['MAX', 'MIN']); lv = [L]; mx = (top == 'MAX') == (d % 2 == 1)
    for i in range(d): lv.append([(max if mx else min)(lv[-1][k:k+b]) for k in range(0, len(lv[-1]), b)]); mx = not mx
    vis = []
    def ab(i, dep, a, be, M):
        if dep == d: vis.append(i); return L[i]
        for c in range(b):
            v = ab(i*b+c, dep+1, a, be, not M)
            if M: a = max(a, v)
            else: be = min(be, v)
            if a >= be: break
        return a if M else be
    ab(0, 0, -99, 99, top == 'MAX'); nv = [L[i] for i in range(len(L)) if i not in vis]; ms = ['MAX' if ((top == 'MAX') == ((d-i) % 2 == 0)) else 'MIN' for i in range(1, d+1)]
    return f'A game tree has {b} branches at each node, and the root is {top}. The leaves from left to right are {seq(L)}. Find the value of the root, and the leaves that alpha–beta skips.', [f'{m} level: {seq(l)}' for m, l in zip(ms, lv[1:])] + [f'**Value = {lv[-1][0]}**', f'Alpha–beta, left to right, skips {len(nv)} leaf{"" if len(nv) == 1 else ""}: {seq(nv)}'.replace(' leaf:', ' leaf:' if len(nv) == 1 else ' leaves:') if nv else 'Alpha–beta skips nothing here.']
S('2/unit-10/02-problem-solving-and-search', 'Minimax and alpha–beta', 'Work upwards from the leaves. MAX takes the largest child and MIN the smallest.', gen(132, f))
def f(r):
    X = 'abcd'; A_, B_ = [{x: F(r.randint(0, 10), 10) for x in X} for _ in range(2)]; sh = lambda A: '{' + ', '.join(f'{num(v)}/{x}' for x, v in A.items()) + '}'; k = r.choice([('A ∪ B', 'larger', lambda x: max(A_[x], B_[x])), ('A ∩ B', 'smaller', lambda x: min(A_[x], B_[x])), ('A′', '1 − value', lambda x: 1-A_[x]), ('A ∩ B′', 'smaller of A and 1 − B', lambda x: min(A_[x], 1-B_[x])), ('the algebraic product AB', 'product', lambda x: A_[x]*B_[x]), ('the algebraic sum', 'a + b − ab', lambda x: A_[x]+B_[x]-A_[x]*B_[x]), ('the bounded sum', 'smaller of 1 and a + b', lambda x: min(1, A_[x]+B_[x])), ('the bounded difference', 'larger of 0 and a − b', lambda x: max(0, A_[x]-B_[x]))])
    return f'A = {sh(A_)}' + (f' and B = {sh(B_)}' if k[0] != 'A′' else '') + f'. Find {k[0]}.', [f'For each item take: {k[1]}.', f'**{sh({x: k[2](x) for x in X})}**']
Z = '2/unit-10/07-fuzzy-sets'
S(Z, 'Fuzzy set operations', '0.7/a means that a belongs to the set with degree 0.7.', gen(133, f))
def f(r):
    A_ = {x: F(r.randint(1, 10), 10) for x in 'abcde'}; t = F(r.randint(3, 8), 10); sh = '{' + ', '.join(f'{num(v)}/{x}' for x, v in A_.items()) + '}'; k = r.randrange(3); g = lambda c: '{' + seq(x for x, v in A_.items() if c(v)) + '}'
    if k == 0: return f'A = {sh}. Find the λ-cut and the strong λ-cut for λ = {num(t)}.', [f'λ-cut, degree ≥ {num(t)}: **{g(lambda v: v >= t)}**', f'Strong cut, degree > {num(t)}: **{g(lambda v: v > t)}**']
    if k == 1: return f'A = {sh}. Find the support, core and height, and say if A is normal.', [f'Support (degree above 0): **{g(lambda v: v > 0)}**', f'Core (degree 1): **{g(lambda v: v == 1)}**'.replace('{}', '∅'), f'Height = largest degree = **{num(max(A_.values()))}**', '**Normal**, because the height is 1' if max(A_.values()) == 1 else '**Not normal**, because the height is below 1']
    a, b, c = sorted(r.sample(range(0, 60, 5), 3)); x = r.randint(a, c); v = F(x-a, b-a) if x <= b else F(c-x, c-b); return f'A triangle membership function has corners {a}, {b}, {c}. Find the degree of {x}.', [(f'{x} is on the rising side: ({x} − {a}) ÷ ({b} − {a})' if x <= b else f'{x} is on the falling side: ({c} − {x}) ÷ ({c} − {b})'), f'**{num(v)}**']
S(Z, 'λ-cuts, support and membership', 'A cut changes a fuzzy set into an ordinary set.', gen(134, f))
def f(r):
    k = r.randrange(4); a, b = [''.join(r.choice('01') for _ in range(8)) for _ in range(2)]; p, q = sorted(r.sample(range(1, 8), 2))
    if a == b: return
    if k == 0: return f'Parents are {a} and {b}. Do one-point crossover after bit {p}.', ['Keep the first part and exchange the rest.', f'**{a[:p]}{b[p:]} and {b[:p]}{a[p:]}**']
    if k == 1: return f'Parents are {a} and {b}. Do two-point crossover, exchanging bits {p+1} to {q}.', [f'Exchange only the middle: {a[p:q]} and {b[p:q]}', f'**{a[:p]}{b[p:q]}{a[q:]} and {b[:p]}{a[p:q]}{b[q:]}**']
    if k == 2: return f'Mutate bit {p} and bit {q} of {a}, counting from the left.', ['Turn over these bits only.', '**' + ''.join(str(1-int(c)) if i+1 in (p, q) else c for i, c in enumerate(a)) + '**']
    f_ = [r.randint(5, 60) for _ in range(4)]; s = sum(f_); i = r.randrange(4); return f'Four strings have fitness {seq(f_)}. In roulette wheel selection, what is the chance of string {i+1}, and how many copies are expected in a new group of 4?', [f'Total = {s}', f'{f_[i]} ÷ {s} = **{num(F(f_[i], s), 3)}**', f'× 4 = **{num(F(4*f_[i], s))} copies**']
S('2/unit-10/08-genetic-algorithms', 'Crossover, mutation and selection', 'Crossover mixes two parents. Mutation turns over single bits.', gen(135, f))
NN = '2/unit-10/09-artificial-neural-networks'
def f(r):
    n = r.choice([2, 3]); x = [r.randint(0, 3) for _ in range(n)]; w = [F(r.randint(-10, 10), 10) for _ in range(n)]; b = F(r.randint(-10, 10), 10); s = sum(p*q for p, q in zip(x, w))+b; k = r.choice(['step', 'sigmoid', 'ReLU', 'tanh']); v = {'step': int(s >= 0), 'sigmoid': 1/(1+math.exp(-s)), 'ReLU': max(s, F(0)), 'tanh': math.tanh(s)}[k]; g = lambda y: f'({num(y)})' if y < 0 else num(y)
    return f'A neuron has inputs {seq(x)}, weights {seq(map(num, w))} and bias {num(b)}. Find its output with the {k} function.', ['Net input = ' + ' + '.join(f'{i}×{g(j)}' for i, j in zip(x, w)) + f' + {g(b)} = {num(s)}', {'step': '1 if the net input is 0 or more, otherwise 0', 'sigmoid': f'1 ÷ (1 + e^({num(-s)}))', 'ReLU': f'The larger of 0 and {num(s)}', 'tanh': f'tanh({num(s)})'}[k], f'**{num(v, 3)}**']
S(NN, 'Output of one neuron', 'First the weighted sum with the bias, then the activation function.', gen(136, f))
def f(r):
    x = [r.choice([0, 1, 1, 2]) for _ in range(2)]; w = [F(r.randint(-10, 10), 10) for _ in range(2)]; b = F(r.randint(-5, 5), 10); t = r.randint(0, 1); e = r.choice([F(1, 10), F(1, 2), F(1, 5), F(1)]); s = sum(p*q for p, q in zip(x, w))+b; y = int(s >= 0)
    if not any(x) or (y == t and r.random() < .85): return
    d = t-y; W = [p+e*d*q for p, q in zip(w, x)]; return f'A perceptron has weights {seq(map(num, w))} and bias {num(b)}. Input {seq(x)} should give {t}. The learning rate is {num(e)}. Find the new weights and bias.', [f'Net input = {num(s)}, so output = {y} (step at 0)', f'Error = target − output = {t} − {y} = {num(d)}', 'Change = rate × error × input: ' + seq(num(e*d*q) for q in x) + f'; bias {num(e*d)}', f'**Weights {seq(map(num, W))}, bias {num(b+e*d)}**' + (' (nothing changes when the answer is right)' if not d else '')]
S(NN, 'One perceptron learning step', 'New weight = old weight + rate × error × input.', gen(137, f))
def f(r):
    n = r.choice(['the cat sat', 'the dog ran', 'a cat ran', 'the cat ran', 'the dog sat', 'a dog sat', 'the bird sang', 'a bird ran']); C = r.sample(['the cat sat', 'the dog ran', 'a cat ran', 'the cat ran', 'the dog sat', 'a dog sat', 'the bird sang', 'a bird ran'], 4); a, b = n.split()[0], n.split()[1]
    if r.random() < .5: a, b = b, n.split()[2]
    A_ = sum(s.split().count(a) for s in C); AB = sum((a, b) in zip(s.split(), s.split()[1:]) for s in C); V = len({w for s in C for w in s.split()}); sm = r.random() < .4
    if not A_: return
    return f'Sentences: {"; ".join(C)}. Find the bigram probability P({b} ∣ {a})' + (' with add-one smoothing.' if sm else '.'), [f'"{a}" appears {A_} time{"s" if A_ > 1 else ""}. "{a} {b}" appears {AB} time{"s" if AB != 1 else ""}.'] + ([f'There are {V} different words.', f'({AB} + 1) ÷ ({A_} + {V}) = **{fr(F(AB+1, A_+V))}**'] if sm else [f'{AB} ÷ {A_} = **{fr(F(AB, A_))}**'])
S('2/unit-10/05-natural-language-processing', 'Bigram probabilities', 'Count the pair, then divide by the count of the first word.', gen(138, f))
