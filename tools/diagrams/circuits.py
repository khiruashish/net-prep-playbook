from lib import *
from itertools import product
def chk(d,ins,fn):
    for t in product((0,1),repeat=len(ins)):
        r=d.sim(dict(zip(ins,t))); e=fn(*t); assert r==e,(d.n,t,r,e)
# 1 half adder / 3 half subtractor
def half(name,sub):
    d=D(name,340,170,'Half subtractor: an XOR gate gives D, a NOT and an AND gate give the borrow' if sub else 'Half adder: an XOR gate gives the sum, an AND gate gives the carry')
    P,o=d.gate('XOR',170,20);Q,q=d.gate('AND',170,105)
    d.inp('A',30,P[0][1]);d.inp('B',30,P[1][1])
    d.wire((30,P[0][1]),P[0]);d.wire((30,P[1][1]),P[1])
    d.dot(80,P[0][1]);d.dot(55,P[1][1])
    if sub:
        N,n=d.gate('NOT',100,Q[0][1]);d.wire((80,P[0][1]),(80,Q[0][1]),N[0]);d.wire(n,Q[0])
    else: d.wire((80,P[0][1]),(80,Q[0][1]),Q[0])
    d.wire((55,P[1][1]),(55,Q[1][1]),Q[1])
    d.wire(o,(255,o[1]));d.wire(q,(255,q[1]))
    d.out('S',255,o[1],'D' if sub else 'Sum');d.out('C',255,q[1],'Borrow' if sub else 'Carry')
    chk(d,'AB',lambda a,b:dict(S=a^b,C=(1-a)&b if sub else a&b))
half('half-adder',0);half('half-subtractor',1)
# 2 full adder
d=D('full-adder',430,215,'Full adder built from two XOR gates, two AND gates and one OR gate')
P,o=d.gate('XOR',90,20);R,r=d.gate('XOR',230,29);A,a=d.gate('AND',230,95);B,b=d.gate('AND',230,155);O,q=d.gate('OR',330,125)
d.inp('A',30,P[0][1]);d.inp('B',30,P[1][1]);d.inp('C',30,R[1][1]+16,'C');cy=R[1][1]+16
d.wire((30,P[0][1]),P[0]);d.wire((30,P[1][1]),P[1])
d.wire(o,(150,o[1]),(150,R[0][1]),R[0]);d.dot(185,R[0][1]);d.wire((185,R[0][1]),(185,A[0][1]),A[0])
d.wire((30,cy),(205,cy),(205,R[1][1]),R[1]);d.dot(205,cy);d.wire((205,cy),(205,A[1][1]),A[1])
d.dot(70,P[0][1]);d.wire((70,P[0][1]),(70,B[0][1]),B[0]);d.dot(48,P[1][1]);d.wire((48,P[1][1]),(48,B[1][1]),B[1])
d.wire(a,(300,a[1]),(300,O[0][1]),O[0]);d.wire(b,(300,b[1]),(300,O[1][1]),O[1])
d.wire(r,(385,r[1]));d.wire(q,(385,q[1]));d.out('S',385,r[1]);d.out('Co',385,q[1],'Cout')
chk(d,'ABC',lambda a,b,c:dict(S=a^b^c,Co=int(a+b+c>1)))
# 4 majority
d=D('majority-circuit',360,215,'Majority circuit: three AND gates for AB, BC and CA joined by one OR gate')
G=[d.gate('AND',130,y) for y in(20,85,150)];O,q=d.gate('OR',250,78,3,50)
X=dict(A=(30,60),B=(60,85),C=(90,110))
pins=dict(A=[G[0][0][0],G[2][0][1]],B=[G[0][0][1],G[1][0][0]],C=[G[1][0][1],G[2][0][0]])
for n,(x,_) in X.items():
    p=pins[n];y0=12;d.text(x,y0,n,b=1);d.io.setdefault('in',{})[n]=(x,18);d.wire((x,18),(x,max(k[1] for k in p)))
    for k in p:d.dot(x,k[1]);d.wire((x,k[1]),k)
for (p,o),t,x in zip(G,O,(215,225,215)):d.wire(o,(x,o[1]),(x,t[1]),t)
d.wire(q,(310,q[1]));d.out('F',310,q[1])
for t,y in(('AB',30),('BC',95),('CA',185)):d.text(194,y,t,size=13,c=ROSE)
chk(d,'ABC',lambda a,b,c:dict(F=int(a+b+c>1)))
# 5 decoder
d=D('decoder-2-to-4',360,265,'2-to-4 decoder: two NOT gates and four AND gates, one for each input pair')
xs=dict(A=40,An=110,B=145,Bn=215)
G=[d.gate('AND',245,y) for y in(55,107,159,211)]
for n,x in(('A',40),('B',145)):
    d.text(x,14,n,b=1);d.io.setdefault('in',{})[n]=(x,20);d.wire((x,20),(x,242));d.dot(x,38)
    N,o=d.gate('NOT',x+18,38);d.wire((x,38),N[0]);d.wire(o,(x+70,38),(x+70,242))
    d.text(x+70,30,n+'′',b=1)
for i,(P,o) in enumerate(G):
    for p,x in((P[0],40 if i&2 else 110),(P[1],145 if i&1 else 215)):d.dot(x,p[1]);d.wire((x,p[1]),p)
    d.wire(o,(315,o[1]));d.out(f'D{i}',315,o[1])
chk(d,'AB',lambda a,b:{f'D{i}':int(2*a+b==i) for i in range(4)})
# 6 mux
d=D('mux-4-to-1',420,320,'4-to-1 multiplexer: four 3-input AND gates, two NOT gates and one OR gate')
G=[d.gate('AND',210,y,3) for y in(70,126,182,238)];O,q=d.gate('OR',320,145,4,64)
for n,x in(('S1',75),('S0',145)):
    d.text(x,16,n,b=1);d.io.setdefault('in',{})[n]=(x,22);d.wire((x,22),(x,280));d.dot(x,40)
    N,o=d.gate('NOT',x+8,40);d.wire((x,40),N[0]);d.wire(o,(x+50,40),(x+50,280))
for i,(P,o) in enumerate(G):
    d.inp(f'I{i}',35,P[0][1]);d.wire((35,P[0][1]),P[0])
    for p,x in((P[1],75 if i&2 else 125),(P[2],145 if i&1 else 195)):d.dot(x,p[1]);d.wire((x,p[1]),p)
    x=(300,285,285,300)[i];d.wire(o,(x,o[1]),(x,O[i][1]),O[i])
d.wire(q,(380,q[1]));d.out('Y',380,q[1])
for t in product((0,1),repeat=6):
    v=dict(zip(('S1','S0','I0','I1','I2','I3'),t));assert d.sim(v)=={'Y':v[f"I{2*v['S1']+v['S0']}"]}
# 7 De Morgan, two pairs
d=D('de-morgan-circuits',420,220,"De Morgan's laws as circuits: a NOR gate equals an AND gate with inverted inputs, and a NAND gate equals an OR gate with inverted inputs")
for y,g,h,t in((25,'NOR','AND','(A + B)′ = A′·B′'),(135,'NAND','OR','(A·B)′ = A′ + B′')):
    P,o=d.gate(g,60,y);Q,q=d.gate(h,280,y-13,2,62)
    j='1' if y<99 else '2'
    for k,n in enumerate('AB'):
        d.inp(n+j,30,P[k][1],n);d.wire((30,P[k][1]),P[k])
        yy=Q[k][1];d.inp(n+j+'x',210,yy,n);N,m=d.gate('NOT',220,yy);d.wire((210,yy),N[0]);d.wire(m,Q[k])
    d.wire(o,(135,o[1]));d.io.setdefault('out',{})['L'+j]=(135,o[1]);d.wire(q,(350,q[1]));d.io['out']['R'+j]=(350,q[1])
    d.text(165,o[1]+6,'=',size=22,b=1);d.text(210,y+73,t,c=ROSE,b=1)
for a,b in product((0,1),repeat=2):
    r=d.sim({n+j+x:v for n,v in(('A',a),('B',b)) for j in '12' for x in('','x')});assert r==dict(L1=1-(a|b),R1=1-(a|b),L2=1-(a&b),R2=1-(a&b))
# 8 NAND universal
d=D('nand-universal',420,265,'NOT, AND and OR gates built only from NAND gates')
P,o=d.gate('NAND',170,15);d.inp('A',60,33);d.wire((60,33),(140,33));d.dot(140,33);d.wire((140,33),(140,P[0][1]),P[0]);d.wire((140,33),(140,P[1][1]),P[1]);d.wire(o,(320,33));d.out('N',320,33,'A′')
P,o=d.gate('NAND',130,85);Q,q=d.gate('NAND',235,85);d.inp('A2',60,P[0][1],'A');d.inp('B2',60,P[1][1],'B');d.wire((60,P[0][1]),P[0]);d.wire((60,P[1][1]),P[1])
d.wire(o,(210,o[1]));d.dot(210,o[1]);d.wire((210,o[1]),(210,Q[0][1]),Q[0]);d.wire((210,o[1]),(210,Q[1][1]),Q[1]);d.wire(q,(320,q[1]));d.out('An',320,q[1],'A·B')
O,z=d.gate('NAND',235,184)
for n,y,k in(('A3',175,0),('B3',230,1)):
    P,o=d.gate('NAND',130,y-18);d.inp(n,60,y,n[0]);d.wire((60,y),(105,y));d.dot(105,y);d.wire((105,y),(105,P[0][1]),P[0]);d.wire((105,y),(105,P[1][1]),P[1]);d.wire(o,(210,y),(210,O[k][1]),O[k])
d.wire(z,(320,z[1]));d.out('Or',320,z[1],'A + B')
for t,y in(('NOT',38),('AND',108),('OR',207)):d.text(6,y,t,'start',c=ROSE,b=1)
for a,b in product((0,1),repeat=2):assert d.sim(dict(A=a,A2=a,B2=b,A3=a,B3=b))==dict(N=1-a,An=a&b,Or=a|b)
# 9 NAND XOR
d=D('nand-xor',400,170,'XOR gate built from four NAND gates')
G1,g1=d.gate('NAND',95,67);G2,g2=d.gate('NAND',195,20);G3,g3=d.gate('NAND',195,114);G4,g4=d.gate('NAND',290,67)
d.inp('A',35,29);d.inp('B',35,141);d.wire((35,29),G2[0]);d.wire((35,141),G3[1])
d.dot(70,29);d.wire((70,29),(70,G1[0][1]),G1[0]);d.dot(70,141);d.wire((70,141),(70,G1[1][1]),G1[1])
d.wire(g1,(172,85));d.dot(172,85);d.wire((172,85),(172,G2[1][1]),G2[1]);d.wire((172,85),(172,G3[0][1]),G3[0])
d.wire(g2,(268,g2[1]),(268,G4[0][1]),G4[0]);d.wire(g3,(268,g3[1]),(268,G4[1][1]),G4[1]);d.wire(g4,(362,85));d.out('Y',362,85)
chk(d,'AB',lambda a,b:dict(Y=a^b))
# 10 adder-subtractor
d=D('adder-subtractor',430,250,'4-bit adder-subtractor: four full adders, with an XOR gate on each B input and a control line M')
X=[330,235,140,45]
d.line((400,30),(30,30));d.text(408,24,'M',b=1)
for i,x in enumerate(X):
    d.box(x,150,62,44,'FA')
    d.text(x+14,128,f'A{"₀₁₂₃"[i]}',b=1);d.line((x+14,133),(x+14,150),arrow=1)
    # XOR drawn as a labelled gate, inputs from above
    d.raw(f'<g transform="translate({x+64} 60) rotate(90)">');n=len(d.g);d.gate('XOR',0,0);d.g=d.g[:n];d.raw('</g>')
    d.line((x+37,30),(x+37,62));d.dot(x+37,30);d.text(x+68,50,f'B{"₀₁₂₃"[i]}',b=1,a='start' if 0 else 'middle');d.line((x+55,42),(x+55,62))
    d.line((x+46,104),(x+46,150),arrow=1)
    d.line((x+31,194),(x+31,222),arrow=1);d.text(x+31,240,f'S{"₀₁₂₃"[i]}',b=1)
    if i<3:d.line((x,172),(x-33,172),arrow=1)
d.line((400,30),(415,30),(415,172),(392,172),arrow=1);d.line((45,172),(16,172),arrow=1);d.text(16,162,'C₄',b=1)
# 11 BCD adder
d=D('bcd-adder',420,330,'BCD adder: a 4-bit adder, a check for more than 9, and a second 4-bit adder that adds 6')
d.box(120,40,190,46,'4-bit adder 1');d.text(165,18,'Digit A',b=1);d.text(265,18,'Digit B',b=1);d.line((165,22),(165,40),arrow=1);d.line((265,22),(265,40),arrow=1)
d.line((345,63),(310,63),arrow=1);d.text(350,68,'Carry in','start',size=13)
d.box(20,130,150,56,'More than 9?','K + Z₈Z₄ + Z₈Z₂',size=14)
d.line((120,63),(60,63),(60,130),arrow=1);d.text(50,58,'K','end',b=1)
d.line((250,86),(250,226),arrow=1);d.text(258,120,'Z₈ Z₄ Z₂ Z₁','start',b=1);d.line((250,158),(170,158),arrow=1)
d.box(120,226,190,46,'4-bit adder 2');d.line((140,186),(140,226),c=ROSE,arrow=1);d.text(152,212,'0 C C 0','start',c=ROSE,b=1);d.line((50,186),(50,300),arrow=1);d.text(50,319,'Carry C (tens)',b=1);d.line((215,272),(215,300),arrow=1);d.text(230,319,'BCD sum digit',b=1)
# 12 SR latch
d=D('sr-latch-nor',330,190,'SR latch: two NOR gates, the output of each feeding the other')
P,o=d.gate('NOR',130,25);Q,q=d.gate('NOR',130,125)
d.inp('R',40,P[0][1]);d.inp('S',40,Q[1][1]);d.wire((40,P[0][1]),P[0]);d.wire((40,Q[1][1]),Q[1])
d.wire(o,(270,o[1]));d.wire(q,(270,q[1]));d.dot(225,o[1]);d.dot(225,q[1])
d.wire((225,o[1]),(225,75),(95,108),(95,Q[0][1]),Q[0],c=ROSE);d.wire((225,q[1]),(225,108),(95,75),(95,P[1][1]),P[1],c=ROSE)
d.out('Q',270,o[1]);d.out('Qn',270,q[1],'Q′')
r=d.sim(dict(S=1,R=0));assert r==dict(Q=1,Qn=0),r
r=d.sim(dict(S=0,R=1));assert r==dict(Q=0,Qn=1),r
# helper: flip-flop box
def ff(d,x,y,a,w=66,h=78,lab=''):
    d.box(x,y,w,h);d.text(x+8,y+22,a,'start',b=1)
    if a=='J':d.text(x+8,y+h-10,'K','start',b=1)
    d.path(f'M{x} {y+h/2-7}L{x+11} {y+h/2}L{x} {y+h/2+7}');d.text(x+w-8,y+22,'Q','end',b=1)
    if lab:d.text(x+w/2,y+h+18,lab,c=ROSE,b=1)
def wave(d,x,y,h,bits,step,c=INK,w=2):
    p=[];
    for i,b in enumerate(bits):
        yy=y-h*b;p+=[(x+i*step,yy),(x+(i+1)*step,yy)]
    d.line(*p,c=c,w=w)
# 14 level against edge
d=D('latch-against-flip-flop',420,215,'Timing: a latch follows D for the whole time the clock is high; a flip-flop copies D only at the rising edge')
clk=[0,0,1,1,1,1,0,0,0,0,1,1,1,1,0,0];D_=[0,1,1,0,1,0,0,1,1,0,0,1,0,1,1,0]
L=[];F=[];l=f=0
for i,(c,x) in enumerate(zip(clk,D_)):
    if c:l=x
    if c and not clk[i-1]:f=D_[i-1]   # value just before the edge
    L.append(l);F.append(f)
for y,t,b,c in((45,'Clock',clk,INK),(95,'D',D_,INK),(145,'Latch Q',L,ROSE),(195,'Flip-flop Q',F,ROSE)):d.text(82,y-6,t,'end',b=1);wave(d,92,y,26,b,20,c)
for i in range(1,16):
    if clk[i] and not clk[i-1]:d.line((92+20*i,8),(92+20*i,205),c='#8a91ad',w=1,dash='4 4')
# 15 shift register
d=D('shift-register',430,175,'4-bit shift register: four D flip-flops, each Q joined to the next D, with one shared clock')
xs=[60,155,250,345]
for i,x in enumerate(xs):
    ff(d,x,20,'D',60);d.line((x-10,150),(x-10,59),(x,59));d.dot(x-10,150)
    d.line((xs[i-1]+60 if i else 28,37),(x,37),arrow=1)
d.line((405,37),(426,37),arrow=1);d.line((28,150),(335,150));d.text(16,36,'In',b=1);d.text(24,168,'Clock','middle',b=1);d.text(414,24,'Out',b=1,size=14)
# 16 ripple counter with waves
d=D('ripple-counter',430,360,'3-bit ripple counter: three JK flip-flops with J = K = 1, each clocked by the Q before it, with its waveforms')
xs=[70,195,320]
for i,x in enumerate(xs):
    ff(d,x,35,'J');d.circ(x-5,74,4.5);d.text(x-22,57,'1','end',b=1);d.line((x-18,52),(x,52));d.text(x-22,109,'1','end',b=1);d.line((x-18,104),(x,104))
    if i:d.line((xs[i-1]+66,52),(xs[i-1]+88,52),(xs[i-1]+88,74),(x-9.5,74))
    d.line((x+66,52),(x+88 if i<2 else x+78,52));d.dot(x+76 if i<2 else x+78,52);d.line((x+76 if i<2 else x+78,52),(x+76 if i<2 else x+78,22));d.text(x+76,16,f'Q{"₀₁₂"[i]}',b=1)
d.line((18,74),(60.5,74));d.text(8,92,'Clock','start',size=13,b=1)
st=20
rows=[('Clock',[1,0]*8),('Q₀',None),('Q₁',None),('Q₂',None)]
cnt=0;q=[[],[],[]]
for k in range(8):
    for half_ in(0,1):
        if half_:cnt=(cnt+1)%8
        for b in range(3):q[b].append(cnt>>b&1)
for r,(t,b) in enumerate(rows):
    y=185+r*42;d.text(72,y-5,t,'end',b=1);wave(d,82,y,24,b or q[r-1],st,INK if r==0 else ROSE)
for k in range(8):d.text(82+st*(2*k+1)+st,345,(k+1)%8 if k<7 else '',b=1);d.line((82+st*(2*k+1),158),(82+st*(2*k+1),325),c='#b9bed2',w=1,dash='3 4')
d.text(82+st/2,345,'0',b=1);d.text(72,345,'Count','end',b=1)
# 17 synchronous counter
d=D('synchronous-counter',430,215,'3-bit synchronous up counter: one clock for all three JK flip-flops, and an AND gate for the last one')
xs=[60,175,320]
for i,x in enumerate(xs):
    ff(d,x,50,'J');d.line((x-14,195),(x-14,89),(x,89));d.dot(x-14,195)
    d.line((x-7,67),(x,67));d.line((x-7,67),(x-7,118),(x,118));d.dot(x-7,67)
d.line((20,195),(306,195));d.text(16,212,'Clock','start',b=1);d.text(30,72,'1',b=1);d.line((37,67),(53,67))
d.line((126,67),(168,67));d.dot(145,67);d.line((145,67),(145,24));d.text(145,16,'Q₀',b=1)
d.line((241,67),(252,67),(252,24));d.text(252,16,'Q₁',b=1)
P,o=d.gate('AND',262,49);d.line((145,34),(256,34),(256,P[0][1]),P[0]);d.dot(145,34);d.line((252,67),(252,P[1][1]),P[1]);d.dot(252,67);d.line(o,(313,67))
d.line((386,67),(404,67),(404,24));d.text(404,16,'Q₂',b=1)
# 18 k-map
d=D('k-map-groups',360,290,'K-map with two groups: the middle four ones give BD, and the four corners give B′D′')
g=['00','01','11','10'];ones={0,2,5,7,8,10,13,15};X0,Y0,c=80,50,58
d.text(X0-10,Y0-12,'AB \\ CD','end',size=13)
for i,a in enumerate(g):
    d.text(X0+c*i+c/2,Y0-12,a,b=1);d.text(X0-14,Y0+c*i+c/2+5,a,'end',b=1)
    for j,b in enumerate(g):
        m=int(a+b,2);d.box(X0+c*j,Y0+c*i,c,c,'1' if m in ones else '0',fill='#fff',size=18,b=m in ones)
d.raw(f'<rect x="{X0+c+7}" y="{Y0+c+7}" width="{2*c-14}" height="{2*c-14}" rx="16" fill="none" stroke="{ROSE}" stroke-width="3"/>')
for x,sx in((X0,1),(X0+4*c,-1)):
    for y,sy in((Y0,1),(Y0+4*c,-1)):d.path(f'M{x+sx*48} {y}V{y+sy*32}Q{x+sx*48} {y+sy*48} {x+sx*32} {y+sy*48}H{x}',c='#2a3f9d',w=3)
d.text(X0+4*c+8,Y0+2*c+5,'BD','start',c=ROSE,b=1);d.text(X0+4*c+8,Y0+20,'B′D′','start',c='#2a3f9d',b=1)
# 19 memory unit
d=D('memory-unit',400,215,'Memory unit: k address lines, n data lines, read and write controls')
d.box(140,30,130,150,'Memory','2ᵏ words of n bits')
for y,t in((62,'k address lines'),(108,'Read'),(148,'Write')):d.line((110,y),(140,y),arrow=1);d.text(104,y+5,t,'end',size=14,b=1)
d.line((205,4),(205,30),arrow=1);d.text(213,16,'n data lines in','start',size=14,b=1);d.line((205,180),(205,208),arrow=1);d.text(213,202,'n data lines out','start',size=14,b=1)
# mux function
d=D('mux-function',330,215,'F = Σ(1, 2, 6, 7) made with a 4-to-1 multiplexer: inputs C, C′, 0 and 1, selection lines A and B')
d.path('M120 20L220 45V155L120 180Z',fill=TINT);d.text(180,98,'4-to-1',b=1,size=14);d.text(180,115,'MUX',b=1,size=14)
for i,t in enumerate(('C','C′','0','1')):
    y=42+38*i;d.line((70,y),(120,y),arrow=1);d.text(62,y+5,t,'end',b=1,c=ROSE);d.text(126,y+5,'I'+'₀₁₂₃'[i],'start',size=13)
d.line((220,100),(268,100),arrow=1);d.text(275,105,'F','start',b=1)
for x,t,y in((150,'A',173),(190,'B',163)):d.line((x,200),(x,y),arrow=1);d.text(x+12,204,t,b=1)
# 24 XOR from three NOR gates and an OR gate
d=D('nor-xor',430,190,'XOR made from three NOR gates and one OR gate')
M,m=d.gate('NOR',110,77);P,p=d.gate('NOR',225,20);R,r=d.gate('NOR',225,134);O,q=d.gate('OR',330,77)
d.inp('X',30,P[0][1]);d.inp('Y',30,R[1][1])
d.wire((30,P[0][1]),P[0]);d.wire((30,R[1][1]),R[1])
d.dot(75,P[0][1]);d.wire((75,P[0][1]),(75,M[0][1]),M[0]);d.dot(75,R[1][1]);d.wire((75,R[1][1]),(75,M[1][1]),M[1])
d.wire(m,(195,m[1]));d.dot(195,m[1]);d.wire((195,m[1]),(195,P[1][1]),P[1]);d.wire((195,m[1]),(195,R[0][1]),R[0])
d.wire(p,(305,p[1]),(305,O[0][1]),O[0]);d.wire(r,(305,r[1]),(305,O[1][1]),O[1]);d.wire(q,(390,q[1]));d.out('F',390,q[1])
d.text(200,100,'(X + Y)′','start',size=13,c=ROSE);d.text(290,28,'X′Y',size=13,c=ROSE);d.text(290,172,'XY′',size=13,c=ROSE)
chk(d,'XY',lambda a,b:dict(F=a^b))
# 25 full subtractor
d=D('full-subtractor',430,225,'Full subtractor: two half subtractors and an OR gate that joins the two borrows')
P,o=d.gate('XOR',95,20);R,r=d.gate('XOR',240,29);A,a=d.gate('AND',240,98);B,b=d.gate('AND',150,165);O,q=d.gate('OR',340,130)
cz=R[1][1]+20
d.inp('A',30,P[0][1]);d.inp('B',30,P[1][1]);d.inp('Z',30,cz)
d.wire((30,P[0][1]),P[0]);d.wire((30,P[1][1]),P[1])
d.wire(o,(150,o[1]),(150,R[0][1]),R[0]);d.dot(170,R[0][1]);N,n=d.gate('NOT',185,A[0][1])
d.wire((170,R[0][1]),(170,A[0][1]),N[0]);d.wire(n,A[0])
d.wire((30,cz),(225,cz),(225,R[1][1]),R[1]);d.dot(225,cz);d.wire((225,cz),(225,A[1][1]),A[1])
d.dot(70,P[0][1]);K,k=d.gate('NOT',90,B[0][1]);d.wire((70,P[0][1]),(70,B[0][1]),K[0]);d.wire(k,B[0])
d.dot(48,P[1][1]);d.wire((48,P[1][1]),(48,B[1][1]),B[1])
d.wire(a,(315,a[1]),(315,O[0][1]),O[0]);d.wire(b,(315,b[1]),(315,O[1][1]),O[1])
d.wire(r,(395,r[1]));d.wire(q,(395,q[1]));d.out('S',395,r[1],'D');d.out('Bo',395,q[1],'Bor')
chk(d,'ABZ',lambda a,b,z:dict(S=(a-b-z)&1,Bo=int(a-b-z<0)))
# 26 one-bit comparator
d=D('comparator-1-bit',400,215,'1-bit comparator: an AND gate for A less than B, an XNOR gate for A equal to B, an AND gate for A greater than B')
L,l=d.gate('AND',210,20);E_,e=d.gate('XNOR',210,85);G_,g=d.gate('AND',210,150)
d.inp('A',30,E_[0][1]);d.inp('B',30,E_[1][1])
d.wire((30,E_[0][1]),E_[0]);d.wire((30,E_[1][1]),E_[1])
N,n=d.gate('NOT',130,L[0][1]);d.dot(100,E_[0][1]);d.wire((100,E_[0][1]),(100,L[0][1]),N[0]);d.wire(n,L[0])
d.dot(120,E_[1][1]);d.wire((120,E_[1][1]),(120,L[1][1]),L[1])
d.wire((100,E_[0][1]),(100,G_[0][1]),G_[0]);d.dot(60,E_[1][1]);K,k=d.gate('NOT',130,G_[1][1]);d.wire((60,E_[1][1]),(60,G_[1][1]),K[0]);d.wire(k,G_[1])
for nm,o,t in(('L',l,'A < B'),('E',e,'A = B'),('G',g,'A > B')):d.wire(o,(310,o[1]));d.out(nm,310,o[1],t)
chk(d,'AB',lambda a,b:dict(L=int(a<b),E=int(a==b),G=int(a>b)))
# 27 4-to-2 encoder
d=D('encoder-4-to-2',360,190,'4-to-2 encoder: one OR gate joins D2 and D3 to give Y1, another joins D1 and D3 to give Y0')
P,p=d.gate('OR',190,30);Q,q=d.gate('OR',190,115)
ys=dict(D3=P[0][1],D2=P[1][1],D1=Q[1][1]);
d.inp('D3',45,P[0][1],'D₃');d.inp('D2',45,P[1][1],'D₂');d.inp('D1',45,Q[1][1],'D₁')
d.wire((45,P[0][1]),P[0]);d.wire((45,P[1][1]),P[1]);d.wire((45,Q[1][1]),Q[1])
d.dot(120,P[0][1]);d.wire((120,P[0][1]),(120,Q[0][1]),Q[0])
d.text(38,179,'D₀','end',b=1);d.line((45,174),(110,174),dash='4 4');d.text(118,179,'not joined to any gate','start',size=13)
d.wire(p,(290,p[1]));d.wire(q,(290,q[1]));d.out('Y1',290,p[1],'Y₁');d.out('Y0',290,q[1],'Y₀')
for i in range(1,4):
    v=d.sim({f'D{j}':int(i==j) for j in(1,2,3)});assert v=={'Y1':i>>1,'Y0':i&1}
# 28 controlled inverter
d=D('controlled-inverter',420,190,'Controlled inverter: four XOR gates share one control line C; C = 0 passes the word and C = 1 gives its 1’s complement')
G=[d.gate('XOR',70+92*i,95) for i in range(4)]
d.io['in']={'C':(25,160)};d.text(18,165,'C','end',b=1)
d.wire((25,160),(334,160))
for i,((P,o),b) in enumerate(zip(G,'1010')):
    x=58+92*i;t='A'+'₃₂₁₀'[i];d.text(x,24,t,b=1);d.io['in'][f'A{3-i}']=(x,32);d.wire((x,32),(x,P[0][1]),P[0])
    if i<3:d.dot(x,160)
    d.wire((x,160),(x,P[1][1]),P[1])
    d.wire(o,(o[0]+8,o[1]),(o[0]+8,60));d.io.setdefault('out',{})[f'Y{3-i}']=(o[0]+8,60);d.text(o[0]+8,52,'Y'+'₃₂₁₀'[i],b=1)
from itertools import product as _p
for t in _p((0,1),repeat=5):
    v=dict(zip(('C','A3','A2','A1','A0'),t));r=d.sim(v);assert all(r[f'Y{i}']==v[f'A{i}']^v['C'] for i in range(4))
# 29 name the gate from its waves
d=D('gate-from-waves',420,175,'Waves of A, B and Y: Y is low only while A and B are both high, so the gate is NAND')
A_=[0,0,1,1,0,1];B_=[0,1,0,1,1,1];Y_=[1-(a&b) for a,b in zip(A_,B_)]
for i in(3,5):d.raw(f'<rect x="{70+54*i}" y="8" width="54" height="142" fill="{TINT}"/>')
for y,t,b,c in((40,'A',A_,INK),(90,'B',B_,INK),(140,'Y',Y_,ROSE)):
    d.text(58,y-6,t,'end',b=1,c=c);wave(d,70,y,26,b,54,c)
for i in range(6):d.text(97+54*i,167,i+1,size=13)
