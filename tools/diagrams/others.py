BL='#2a3f9d'
def cells(d,x,y,vals,w=30,h=30,fill='#fff',size=15,b=0,c=INK):
    for i,v in enumerate(vals): d.box(x+i*w,y,w,h,v,fill=fill if isinstance(fill,str) else fill[i],size=size,b=b,c=c)
# ---- data representation
d=D('ieee-754-single',420,140,'IEEE 754 single precision: 1 sign bit, 8 exponent bits, 23 fraction bits, filled in for −6.5')
for x,w,t,n,v,f in((10,50,'Sign','1 bit','1','#fbd9e6'),(60,120,'Exponent','8 bits','10000001',BLUE),(180,230,'Fraction','23 bits','10100000 … 0',TINT)):
    d.box(x,40,w,42,v,fill=f);d.text(x+w/2,24,t,b=1);d.text(x+w/2,102,n,size=14)
d.text(210,130,'−1.101 × 2² = −6.5, and 2 + 127 = 129 = 10000001',c=ROSE,size=14,b=1)
d=D('hamming-7-4',420,225,'Hamming code 0110011: which places each check bit covers')
code=[0,1,1,0,0,1,1]
def par(p):return [i for i in range(1,8) if i&p]
for p in(1,2,4):assert sum(code[i-1] for i in par(p))%2==0
for i in range(7):
    x=90+45*i;k=i+1 in(1,2,4);d.text(x+22,18,i+1,b=1);d.box(x,26,45,36,code[i],fill=BLUE if k else '#fff',b=1,size=17);d.text(x+22,80,f'P{i+1}' if k else 'data',size=13,c=ROSE if k else INK)
d.text(80,18,'Place','end',b=1);d.text(80,50,'Bit','end',b=1)
for r,p in enumerate((1,2,4)):
    y=112+36*r;d.text(80,y+5,f'P{p} checks','end',b=1);d.line((112,y),(382,y),c='#d5d9e8',w=1)
    for i in par(p):d.circ(112+45*(i-1),y,9,fill=ROSE,c=ROSE)
d=D('twos-complement-wheel',340,330,"4-bit numbers on a wheel: 0000 to 0111 are 0 to 7, and 1000 to 1111 are −8 to −1")
cx,cy=170,165;d.circ(cx,cy,100,fill='#fff')
for i in range(16):
    a=math.radians(-90+22.5*i);v=i if i<8 else i-16;c=INK if v>=0 else ROSE
    d.line((cx+96*math.cos(a),cy+96*math.sin(a)),(cx+104*math.cos(a),cy+104*math.sin(a)),c=c);d.text(cx+128*math.cos(a),cy+128*math.sin(a)+5,f'{i:04b}',size=14,c=c);d.text(cx+78*math.cos(a),cy+78*math.sin(a)+5,str(v).replace('-','−'),b=1,c=c)
d.text(cx,cy-4,'Clockwise',size=14);d.text(cx,cy+14,'= add 1',size=14)
# ---- register transfer, CPU
d=D('shift-operations',420,250,'Shift operations on 1001 0110: logical left, logical right, circular left and arithmetic right')
B='10010110'
for r,(t,res,note) in enumerate((('Logical left',B[1:]+'0','0 comes in at the right'),('Logical right','0'+B[:-1],'0 comes in at the left'),('Circular left',B[1:]+B[0],'the first bit goes to the end'),('Arithmetic right',B[0]+B[:-1],'the sign bit is copied'))):
    y=44+52*r;d.text(8,y+16,t,'start',b=1);n=7 if 'left' in t else 0
    cells(d,140,y-6,res,24,30,fill=['#fbd9e6' if i==n else '#fff' for i in range(8)]);d.text(140,y+41,note,'start',size=13,c=ROSE)
d.text(8,22,'Start: R','start',b=1);cells(d,140,2,B,24,28,fill=BLUE)
d=D('common-bus',420,240,'Common bus for four 4-bit registers: one 4-to-1 multiplexer for each bus line, all with the same selection lines')
for i in range(4):
    x=20+100*i;d.box(x,15,80,38,f'Register {"ABCD"[i]}',size=14)
    d.path(f'M{x} 125H{x+80}L{x+66} 163H{x+14}Z',fill=BLUE);d.text(x+40,149,f'MUX {3-i}',b=1,size=14)
    d.line((x+40,163),(x+40,205),arrow=1)
for j in range(4):
    y=68+11*j;d.line((20+100*j+16+0*j,53),(20+100*j+16,y));d.line((32,y),(20+300+16+j*16,y),c=[INK,ROSE,BL,GREEN][j],w=1.6)
    for i in range(4):x=20+100*i+16+16*j;d.line((x,y),(x,125),c=[INK,ROSE,BL,GREEN][j],w=1.6);d.dot(x,y,2.5,[INK,ROSE,BL,GREEN][j])
d.line((20,208),(400,208),w=5);d.text(210,232,'4-line common bus',b=1);d.text(210,185,'S₁ S₀ choose the register',size=13,c=ROSE) if 0 else None
d=D('register-organisation',400,240,'General register organisation: registers feed two multiplexers, the ALU, and the result goes back through a decoder')
d.box(30,20,95,190,'R1 … R7',sub='registers');d.box(180,30,70,50,'MUX A',size=14);d.box(180,140,70,50,'MUX B',size=14)
d.path('M300 40L370 80V145L300 185V128L315 112L300 97Z',fill=TINT);d.text(344,118,'ALU',b=1)
for y in(55,165):d.line((125,y),(180,y),arrow=1)
d.line((250,55),(280,55),(280,68),(300,68),arrow=1);d.line((250,165),(280,165),(280,156),(300,156),arrow=1);d.text(275,44,'A',b=1);d.text(275,184,'B',b=1)
d.line((370,112),(388,112),(388,228),(78,228),(78,210),c=ROSE,arrow=1);d.text(232,220,'result goes back',size=13,c=ROSE)
d=D('memory-stack',420,250,'Memory stack that grows down: PUSH lowers the stack pointer and writes, POP reads and raises it')
for k,(t,vals,sp) in enumerate((('Before',['A','B','',''],1),('After PUSH C',['A','B','C',''],2),('After POP',['A','B','(C)',''],1))):
    x=70+140*k;d.text(x+20,22,t,b=1,size=14)
    for i,v in enumerate(vals):d.box(x-10,36+38*i,60,38,v,fill='#fbd9e6' if i==sp else '#fff',size=15);
    if k==0:
        for i in range(4):d.text(x-16,60+38*i,103-i,'end',size=13)
    d.text(x+20,210,f'SP = {103-sp}',b=1,c=ROSE)
d.text(210,238,'The next free box has the lower address.',size=14)
d=D('pipeline-timing',420,215,'Four-stage pipeline: three instructions overlap and finish in 6 clock ticks')
d.text(80,24,'Clock tick','end',b=1);C=dict(F=BLUE,D=TINT,E='#fbd9e6',W='#eaf6ef')
for t in range(6):d.text(115+50*t,24,t+1,b=1);
for i in range(3):
    d.text(80,60+42*i,f'I{i+1}','end',b=1)
    for j,s in enumerate('FDEW'):d.box(90+50*(i+j),36+42*i,50,38,s,fill=C[s],size=17)
d.line((90,176),(390,176),arrow=1);d.text(240,200,'3 instructions: 4 + 3 − 1 = 6 ticks',c=ROSE,b=1,size=14)
d=D('daisy-chain',420,190,'Daisy chain: the acknowledge signal passes from device 1 to device 2 to device 3 until one keeps it')
d.box(10,50,72,60,'CPU')
for i in range(3):d.box(125+100*i,50,72,60,f'Device {i+1}',size=14);d.line((82 if i==0 else 25+100*i+72,72),(125+100*i,72),arrow=1);d.line((161+100*i,110),(161+100*i,150));d.dot(161+100*i,150)
d.line((361,150),(46,150),(46,110),c=ROSE,arrow=1);d.text(220,172,'Interrupt request, shared line',c=ROSE,b=1,size=14);d.text(210,30,'Acknowledge passes along: the nearest wins',b=1,size=14)
d=D('dma-transfer',420,260,'DMA: the CPU starts the controller, the controller takes the bus and moves data between the device and memory')
d.box(20,20,100,56,'CPU');d.box(160,20,100,56,'Memory');d.box(20,175,100,60,'DMA','controller');d.box(300,175,100,60,'Device','disk',size=14)
d.line((20,125),(400,125),w=6,c='#8a91ad');d.text(400,115,'System bus','end',b=1,size=14)
for x,a,b in((210,76,122),(90,128,175)):d.line((x,a),(x,b),arrow=1);d.line((x,b),(x,a),arrow=1)
d.line((45,175),(45,76),c=ROSE,arrow=1);d.text(5,100,'1. bus','start',c=ROSE,size=13);d.line((120,195),(300,195),arrow=1);d.line((300,215),(120,215),arrow=1);d.text(210,188,'ready / start',size=13);d.text(210,232,'data',size=13)
d.raw('<rect x="0" y="86" width="42" height="34" fill="#fff"/>');d.text(4,98,'Bus','start',c=ROSE,size=12);d.text(4,112,'request','start',c=ROSE,size=12)
d.raw(f'<rect x="0" y="120" width="0" height="0"/>')
# ---- cache, interconnection
d=D('cache-address-split',420,205,'How a 32-bit address is split for direct, 4-way set associative and fully associative mapping')
for r,(t,p) in enumerate((('Direct',(('Tag',18),('Line',10),('Offset',4))),('4-way set',(('Tag',20),('Set',8),('Offset',4))),('Fully assoc.',(('Tag',28),('Offset',4))))):
    y=20+62*r;d.text(88,y+24,t,'end',b=1,size=14);x=96
    for n,w in p:
        W=w*8+(26 if n=='Offset' else -26*0)*1;W=w*9.0 if n!='Offset' else 62;W=W*(250/(28*9.0)) if n!='Offset' else W
        d.box(x,y,W,38,f'{n} {w}',fill={'Tag':TINT,'Line':BLUE,'Set':BLUE,'Offset':'#fbd9e6'}[n],size=14);x+=W
d=D('cache-mapping',430,280,'Where memory block 12 may go in a cache of 8 lines: line 4 only, set 0 only, or any line')
for k,(t,ok,n) in enumerate((('Direct',[4],'12 mod 8 = 4'),('2-way set',[0,1],'12 mod 4 = set 0'),('Fully associative',range(8),'any line'))):
    x=50+140*k;d.text(x+35,20,t,b=1,size=14)
    for i in range(8):d.box(x,30+26*i,70,26,'12' if i in ok else '',fill='#fbd9e6' if i in ok else '#fff',size=14);d.text(x-6,48+26*i,i if k!=1 else (f'S{i//2}' if i%2==0 else ''),'end',size=13)
    d.text(x+35,262,n,c=ROSE,b=1,size=14)
d=D('crossbar-switch',340,250,'Crossbar: every processor can reach every memory through its own crosspoint')
for i in range(4):
    d.box(10,50+48*i,44,32,f'P{i+1}',size=14);d.line((54,66+48*i),(310,66+48*i));d.box(88+58*i,4,48,30,f'M{i+1}',size=14);d.line((112+58*i,34),(112+58*i,232))
for i in range(4):
    for j in range(4):on=(i,j) in((0,1),(1,0),(2,3),(3,2));d.circ(112+58*j,66+48*i,7,fill=ROSE if on else '#fff',c=ROSE if on else INK)
d=D('omega-network',430,330,'Omega network for 8 processors: 3 stages of four 2 × 2 switches, joined by perfect shuffles')
Y=lambda i:28+38*i;SX=[110,210,310]
shuf=lambda i:((i<<1)|(i>>2))&7
def route(s,t):
    p=s;o=[]
    for k in range(3):p=shuf(p);p=(p&6)|(t>>(2-k)&1);o.append(p)
    return o
for s in range(8):
    for t in range(8):assert route(s,t)[-1]==t
path=route(2,5);cur=2
for k in range(3):
    x0=44 if k==0 else SX[k-1]+44
    for i in range(8):hot=i==cur;d.line((x0,Y(i)),(SX[k]-18,Y(shuf(i))),(SX[k],Y(shuf(i))),c=ROSE if hot else '#8a91ad',w=2.8 if hot else 1.4)
    for j in range(4):d.box(SX[k],Y(2*j)-14,44,66,'',fill=TINT)
    d.line((SX[k],Y(shuf(cur))),(SX[k]+44,Y(path[k])),c=ROSE,w=2.8);cur=path[k]
for i in range(8):hot=i==5;d.line((354,Y(i)),(384,Y(i)),c=ROSE if hot else '#8a91ad',w=2.8 if hot else 1.4);d.text(36,Y(i)+5,f'{i:03b}','end',b=i==2,c=ROSE if i==2 else INK);d.text(392,Y(i)+5,f'{i:03b}','start',b=i==5,c=ROSE if i==5 else INK)
d.text(215,322,'Path from 010 to 101: at each stage use the next bit of 101',size=13,c=ROSE)
d=D('hypercube',330,250,'Hypercube of 8 nodes: neighbours differ in exactly one bit')
pt=lambda i:(70+130*(i&1)+70*(i>>2&1),200-120*(i>>1&1)-50*(i>>2&1))
for i in range(8):
    for b in(1,2,4):
        if i<i^b:d.line(pt(i),pt(i^b),c=[0,INK,ROSE,0,BL][b])
for i in range(8):x,y=pt(i);d.circ(x,y,19,fill='#fff');d.text(x,y+5,f'{i:03b}',size=14,b=1)
# ---- discrete maths
d=D('hasse-boolean-8',320,290,'Hasse diagram of the subsets of {a, b, c}: the Boolean algebra with 8 elements')
P={'':(160,260),'a':(60,185),'b':(160,185),'c':(260,185),'ab':(60,100),'ac':(160,100),'bc':(260,100),'abc':(160,28)}
for x in P:
    for y in P:
        if set(x)<set(y) and len(y)==len(x)+1:d.line(P[x],P[y],c='#8a91ad',w=1.8)
for x,(a,b) in P.items():w=26+14*len(x);d.box(a-w/2-6,b-15,w+12,30,'{'+', '.join(x)+'}' if x else '∅',size=14)
d=D('set-operations',430,330,'Venn diagrams of union, intersection, difference and symmetric difference')
for k,(t,f) in enumerate((('A ∪ B','UU'),('A ∩ B','I'),('A − B','L'),('A ⊕ B','LR'))):
    x=30+210*(k%2);y=10+160*(k//2);a,b,r,cyy=x+62,x+118,48,y+62;h=(b-a)/2;v=math.sqrt(r*r-h*h);m=(a+b)/2
    lens=f'M{m} {cyy-v:.1f}A{r} {r} 0 0 1 {m} {cyy+v:.1f}A{r} {r} 0 0 1 {m} {cyy-v:.1f}Z'
    if f=='UU':d.circ(a,cyy,r,fill='#f3b9cf',w=0,c='none');d.circ(b,cyy,r,fill='#f3b9cf',w=0,c='none')
    if f=='I':d.path(lens,fill='#f3b9cf',w=0,c='none')
    if 'L' in f:d.path(f'M{m} {cyy-v:.1f}A{r} {r} 0 1 0 {m} {cyy+v:.1f}A{r} {r} 0 0 1 {m} {cyy-v:.1f}Z',fill='#f3b9cf',w=0,c='none')
    if 'R' in f:d.path(f'M{m} {cyy-v:.1f}A{r} {r} 0 1 1 {m} {cyy+v:.1f}A{r} {r} 0 0 0 {m} {cyy-v:.1f}Z',fill='#f3b9cf',w=0,c='none')
    for c in(a,b):d.raw(f'<circle cx="{c}" cy="{cyy}" r="{r}" fill="none" stroke="{INK}" stroke-width="2"/>')
    d.text(a-30,cyy+5,'A',b=1);d.text(b+30,cyy+5,'B',b=1);d.text(m,cyy+76,t,b=1,c=ROSE,size=17)
d=D('function-kinds',430,215,'One-one, onto and bijective functions drawn with arrows')
for k,(t,A,Bn,m,n) in enumerate((('One-one, not onto',2,3,(0,2),'one target is free'),('Onto, not one-one',3,2,(0,0,1),'two share a target'),('Bijective (both)',3,3,(1,0,2),'perfect pairs'))):
    x=30+140*k;ya=lambda i,N:100+(i-(N-1)/2)*40
    d.text(x+45,22,t,b=1,size=14)
    for cx_ in(x+8,x+82):d.raw(f'<ellipse cx="{cx_}" cy="100" rx="24" ry="66" fill="{TINT}" stroke="#ecc5d6" stroke-width="1.5"/>')
    for i,j in enumerate(m):d.line((x+8,ya(i,A)),(x+76,ya(j,Bn)),arrow=1)
    for i in range(A):d.dot(x+8,ya(i,A),4.5)
    for i in range(Bn):d.dot(x+82,ya(i,Bn),4.5,INK if i in m else ROSE)
    d.text(x+45,195,n,size=13,c=ROSE)
# ---- languages and graphics
d=D('array-storage-order',420,220,'A 3 by 4 array stored row by row and column by column; a[1][2] is at place 6 or place 7')
for r,(t,g) in enumerate((('Row by row (C)',[(i,j) for i in range(3) for j in range(4)]),('Column by column (Fortran)',[(i,j) for j in range(4) for i in range(3)]))):
    y=30+100*r;d.text(6,y,t,'start',b=1)
    for k,(i,j) in enumerate(g):
        hot=(i,j)==(1,2);assert not hot or k==(6,7)[r];d.box(6+34*k,y+10,34,32,f'{i},{j}',fill='#fbd9e6' if hot else [BLUE,'#fff',TINT,'#eaf6ef'][i if r==0 else j],size=14,b=hot);d.text(23+34*k,y+60,100+k,size=12)
d.text(6,212,'Pink: a[1][2]. Base address 100, size 1.','start',size=14,c=ROSE)
def grid(d,x0,y0,nx,ny,c):
    for i in range(nx+1):d.line((x0+i*c,y0),(x0+i*c,y0+ny*c),c='#ccd0e0',w=1)
    for j in range(ny+1):d.line((x0,y0+j*c),(x0+nx*c,y0+j*c),c='#ccd0e0',w=1)
d=D('bresenham-line',340,250,'Bresenham line from (0, 0) to (5, 3): the chosen pixels against the true line')
c=46;x0,y0=36,16;grid(d,x0,y0,6,4,c);p=1;y=0;pts=[(0,0)]
for x in range(1,6):
    if p>=0:y+=1;p+=6-10
    else:p+=6
    pts.append((x,y))
assert pts==[(0,0),(1,1),(2,1),(3,2),(4,2),(5,3)]
for a,b in pts:d.raw(f'<rect x="{x0+a*c+2}" y="{y0+(3-b)*c+2}" width="{c-4}" height="{c-4}" fill="#f3b9cf"/>')
d.line((x0+c/2,y0+3.5*c),(x0+5.5*c,y0+.5*c),w=2.5)
for i in range(6):d.text(x0+i*c+c/2,y0+4*c+18,i,size=14)
for j in range(4):d.text(x0-8,y0+(3-j)*c+c/2+5,j,'end',size=14)
d.text(174,246,'x',i=1,size=14)
d=D('scan-line-fill',380,240,'Scan-line fill: crossings on one row are sorted and filled in pairs')
poly=[(40,200),(40,50),(140,140),(230,30),(330,90),(330,200)];d.path('M'+'L'.join(f'{a} {b}' for a,b in poly)+'Z',fill=TINT)
ys=105;X=sorted(a+(ys-b)*(a2-a)/(b2-b) for (a,b),(a2,b2) in zip(poly,poly[1:]+poly[:1]) if (b-ys)*(b2-ys)<0);assert len(X)==4
d.line((10,ys),(365,ys),c='#8a91ad',dash='5 4',w=1.5)
for a,b in((X[0],X[1]),(X[2],X[3])):d.line((a,ys),(b,ys),c=ROSE,w=6)
for i,a in enumerate(X):d.dot(a,ys,5);d.text(a+(-10 if i in(0,2) else 10),ys-10,i+1,b=1)
d.text(190,230,'Fill from 1 to 2, then from 3 to 4',b=1,size=14,c=ROSE)
d=D('cohen-sutherland-regions',390,300,'Cohen-Sutherland region codes around the window, with one line accepted, one rejected and one to be cut')
R=[['1001','1000','1010'],['0001','0000','0010'],['0101','0100','0110']]
for i in range(3):
    for j in range(3):x=[0,130,260][j];y=[0,85,185][i];w=130;h=[85,100,85][i];d.box(x,y,w,h,'',fill=TINT if (i,j)==(1,1) else '#fff',c='#8a91ad');d.text(x+10,y+20,R[i][j],'start',b=1,c=ROSE if (i,j)==(1,1) else INK)
d.raw(f'<rect x="130" y="85" width="130" height="100" fill="none" stroke="{INK}" stroke-width="3"/>')
for a,b,t,c,o in(((150,165),(235,130),'accept',GREEN,(195,176)),((30,45),(225,30),'reject',ROSE,(80,62)),((185,105),(375,212),'cut',BL,(355,235))):d.line(a,b,c=c,w=3);d.dot(*a,4,c);d.dot(*b,4,c);d.text(*o,t,c=c,b=1,size=14)
d.text(195,290,'Bits: top, bottom, right, left',size=14)
# ---- operating system
d=D('threading-models',430,240,'Threading models: many user threads on one kernel thread, one each, or many on some')
for k,(t,u,kn,L) in enumerate((('Many-to-one',3,1,[(0,0),(1,0),(2,0)]),('One-to-one',3,3,[(0,0),(1,1),(2,2)]),('Many-to-many',3,2,[(0,0),(1,0),(1,1),(2,1)]))):
    x=75+143*k;U_=lambda i,n:x+(i-(n-1)/2)*38;d.text(x,20,t,b=1,size=14)
    for a,b in L:d.line((U_(a,u),72),(U_(b,kn),165),c='#8a91ad')
    for i in range(u):d.circ(U_(i,u),62,14,fill=BLUE);d.text(U_(i,u),67,'U',size=13,b=1)
    for i in range(kn):d.circ(U_(i,kn),178,14,fill='#fbd9e6');d.text(U_(i,kn),183,'K',size=13,b=1)
d.line((5,118),(425,118),dash='6 5',c=INK,w=1.3);d.text(215,228,'U = user thread, K = kernel thread',size=14)
d=D('process-and-threads',420,250,'One process with three threads: code, data and files are shared; each thread has its own registers and stack')
d.box(10,30,400,205,'',fill='#fff');d.text(20,22,'One process','start',b=1)
for i,t in enumerate(('Code','Data, heap','Open files')):d.box(24+126*i,44,120,34,t,fill=BLUE,size=14)
d.text(210,98,'shared by all threads',size=13,c=ROSE)
for i in range(3):
    x=24+126*i;d.text(x+60,120,f'Thread {i+1}',b=1,size=14);d.box(x,128,120,28,'Registers, PC',size=13,b=0);d.box(x,156,120,28,'Stack',size=13,b=0);d.path(f'M{x+60} 190q-10 5 0 10t0 10t0 10',arrow=0,c=ROSE,w=2)
# Gantt charts are calculated
J=dict(P1=(0,7),P2=(2,4),P3=(4,1),P4=(5,4))
def simu(kind):
    rem={p:b for p,(a,b) in J.items()};t=0;o=[];cur=None;rq=[]
    if kind=='RR':
        seen=set();q=[]
        def arr(t):
            for p,(a,_) in J.items():
                if a<=t and p not in seen:seen.add(p);q.append(p)
        arr(0)
        while q:
            p=q.pop(0);r=min(2,rem[p]);o.append((p,t,t+r));t+=r;rem[p]-=r;arr(t)
            if rem[p]:q.append(p)
        return o
    while any(rem.values()):
        R_=[p for p in rem if rem[p] and J[p][0]<=t]
        if kind=='FCFS':p=min(R_,key=lambda p:J[p][0]);r=rem[p]
        if kind=='SJF':p=min(R_,key=lambda p:(J[p][1],J[p][0]));r=rem[p]
        if kind=='SRTF':p=min(R_,key=lambda p:(rem[p],J[p][0]));r=1
        if o and o[-1][0]==p:o[-1]=(p,o[-1][1],t+r)
        else:o.append((p,t,t+r))
        t+=r;rem[p]-=r
    return o
d=D('gantt-scheduling',430,300,'Gantt charts for FCFS, SJF, SRTF and round robin on the same four processes')
CC=dict(P1=BLUE,P2='#fbd9e6',P3='#fff1c9',P4='#d9f0e3')
for r,(k,t,w) in enumerate((('FCFS','FCFS',4.75),('SJF','SJF, not preemptive',4),('SRTF','SRTF, preemptive',3),('RR','Round robin, quantum 2',5))):
    y=22+70*r;S_=simu(k);avg=sum(max(e for q,_,e in S_ if q==p)-sum(J[p]) for p in J)/4;assert avg==w,(k,avg)
    d.text(10,y-4,t,'start',b=1,size=14);d.text(420,y-4,f'average wait {w:g}','end',size=14,c=ROSE)
    for p,a,b in S_:d.box(10+25.5*a,y+3,25.5*(b-a),30,p,fill=CC[p],size=13);d.text(10+25.5*a,y+48,a,size=12)
    d.text(10+25.5*16,y+48,16,size=12)
Q=[98,183,37,122,14,124,65,67]
M=dict(FCFS=Q,SSTF=[65,67,37,14,98,122,124,183],LOOK=[37,14,65,67,98,122,124,183])
d=D('disk-scheduling',430,330,'Head movement for FCFS, SSTF and LOOK on the same requests, starting at track 53')
sx=lambda t:20+t*390/199
d.line((sx(0),30),(sx(199),30))
for t in(0,14,37,53,65,98,122,183,199):d.line((sx(t),26),(sx(t),34));d.text(sx(t),18,t,size=12,b=t==53)
for k,(n,tot,c,w) in enumerate((('FCFS',640,'#8a91ad',2),('SSTF',236,ROSE,2.6),('LOOK',208,BL,2.6))):
    p=[53]+M[n];assert sum(abs(a-b) for a,b in zip(p,p[1:]))==tot;off=(0,0,0)[k]
    pts=[(sx(t)+(3 if n=='LOOK' else 0),44+i*28+(3 if n=='LOOK' else 0)) for i,t in enumerate(p)];d.line(*pts,c=c,w=w,dash='6 4' if n=='LOOK' else 0)
    for a in pts:d.dot(*a,3,c)
    d.line((20+140*k,308),(44+140*k,308),c=c,w=3,dash='6 4' if n=='LOOK' else 0);d.text(50+140*k,313,f'{n}: {tot}','start',b=1,size=14)
d.text(425,60,'time goes down','end',size=12) if 0 else None
d=D('segmentation-map',420,290,'Segments 0, 1 and 2 of a program placed at 1400, 6300 and 4300 in memory')
seg=[(1400,1000,BLUE),(6300,400,'#fbd9e6'),(4300,400,'#d9f0e3')];yy=lambda a:20+(a-1000)/6000*250
d.box(265,yy(1000),80,250,'',fill='#fff')
for i,(b,l,f) in enumerate(seg):
    d.box(20,40+72*i,90,44,f'Segment {i}',fill=f,size=14);d.box(265,yy(b),80,l/6000*250,'',fill=f);d.text(305,yy(b+l/2)+5,i,b=1,size=14)
    d.line((110,62+72*i),(262,yy(b+l/2)),arrow=1);d.text(352,yy(b)+(5 if i else 3),b,'start',size=13);d.text(352,yy(b+l)+(9 if i else 8),b+l,'start',size=13)
d.text(65,24,'Program',b=1);d.text(305,14,'Memory',b=1)
d=D('raid-levels',430,250,'RAID 0, 1 and 5: where the data and parity blocks go')
for k,(t,rows,n) in enumerate((('RAID 0',[['A1','A2'],['A3','A4'],['A5','A6']],'stripes, no copy'),('RAID 1',[['A1','A1'],['A2','A2'],['A3','A3']],'mirror'),('RAID 5',[['A1','A2','P'],['A3','P','A4'],['P','A5','A6']],'parity moves around'))):
    x=(12,132,255)[k];w=52;d.text(x+w*len(rows[0])/2,20,t,b=1)
    for j in range(len(rows[0])):
        d.raw(f'<ellipse cx="{x+w*j+w/2}" cy="42" rx="{w/2-4}" ry="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.6"/>')
        for i,r in enumerate(rows):d.box(x+w*j+4,46+44*i,w-8,40,r[j],fill='#fbd9e6' if r[j]=='P' else '#fff',size=15)
    d.text(x+w*len(rows[0])/2,204,n,size=13,c=ROSE)
d.text(215,238,'P = parity (XOR of the row)',size=14)
# ---- data structures, theory, compiler
d=D('array-stack-queue-list',430,330,'Array, stack, queue and linked list drawn side by side')
d.text(8,20,'Array','start',b=1);cells(d,90,6,['7','3','9','4','1'],44,34);[d.text(112+44*i,56,i,size=13,c=ROSE) for i in range(5)]
d.text(8,95,'Queue','start',b=1);cells(d,130,80,['A','B','C'],44,34);d.line((90,97),(128,97),arrow=1) if 0 else None
d.line((130,97),(88,97),arrow=1);d.text(92,86,'out',size=13,c=ROSE);d.line((304,97),(264,97),arrow=1);d.text(290,86,'in',size=13,c=ROSE);d.text(152,130,'front',size=13);d.text(240,130,'rear',size=13)
d.text(8,175,'Linked list','start',b=1)
for i,v in enumerate('ABC'):x=100+105*i;d.box(x,158,36,34,v);d.box(x+36,158,28,34,'•' if i<2 else '∕',fill=BLUE);d.line((x+50,175),(x+103,175),arrow=1) if i<2 else None
d.text(8,250,'Stack','start',b=1)
for i,v in enumerate('CBA'):d.box(110,215+34*i,60,34,v,fill='#fbd9e6' if i==0 else '#fff')
d.text(178,237,'← top: push and pop here','start',size=14,c=ROSE);d.text(178,305,'first in, last out','start',size=14)
d=D('turing-machine-tape',420,240,'Turing machine adding 1 to 1011: the tape and head after each step')
tape=list('1011');hd=3;y=30;steps=[(''.join(tape),3,'at the right end')]
while hd>=0 and tape[hd]=='1':tape[hd]='0';hd-=1;steps.append((''.join(tape),hd,'1 → 0, move left'))
tape[hd]='1';steps.append((''.join(tape),hd,'0 → 1, stop'));assert ''.join(tape)=='1100'
for r,(s_,h_,n) in enumerate(steps):
    y=24+56*r;cells(d,60,y,['␣']+list(s_)+['␣'],34,30,fill=['#fbd9e6' if i-1==h_ else '#fff' for i in range(6)],b=1);xx=60+34*(h_+1)+17;d.path(f'M{xx-7} {y+44}L{xx} {y+33}L{xx+7} {y+44}Z',fill=ROSE,c=ROSE);d.text(280,y+20,n,'start',size=14)
d=D('activation-stack',420,270,'Run-time stack when main has called quick and quick has called part; one record is opened up')
for i,(t,f) in enumerate((('main','#fff'),('quick',BLUE),('part','#fbd9e6'))):d.box(20,50+58*i,120,58,t,fill=f)
d.text(80,38,'Stack',b=1);d.line((80,226),(80,256),arrow=1);d.text(92,250,'grows down','start',size=13)
for i,t in enumerate(('Actual parameters','Return value','Control link','Access link','Return address, registers','Locals and temporaries')):d.box(220,24+38*i,190,38,t,fill=TINT,size=13,b=0)
d.line((140,166),(220,24),c='#8a91ad',w=1.3);d.line((140,224),(220,252),c='#8a91ad',w=1.3)
d.line((220,119),(200,119),(200,137),(142,137),c=ROSE,arrow=1);d.text(214,14,'Record of part','start',b=1,size=14)
d=D('language-classes',420,260,'Language classes inside each other: regular, context-free, context-sensitive, recursive, recursively enumerable')
for i,(t,f) in enumerate((('Recursively enumerable','#fff'),('Recursive (decidable)','#eef0fa'),('Context-sensitive','#e1f1e8'),('Context-free','#fff1c9'),('Regular','#fbd9e6'))):
    d.raw(f'<rect x="{10+22*i}" y="{8+36*i}" width="{400-44*i}" height="{216-40*i}" rx="16" fill="{f}" stroke="{INK}" stroke-width="1.6"/>');d.text(210,32+36*i,t,b=1,size=14)
d.text(210,250,'The halting problem is RE but not recursive',size=14,c=ROSE)
# ---- networks
bits='01001110';
def coded(k):
    o=[];lv=0;prev=1
    for b in bits:
        if k=='NRZ-L':o+=[int(b)]*2
        if k=='NRZ-I':lv^=int(b);o+=[lv]*2
        if k=='Manchester':o+=[0,1] if b=='1' else [1,0]
        if k=='AMI':
            if b=='1':o+=[prev]*2;prev=-prev
            else:o+=[0]*2
    return o
d=D('line-codes',430,290,'The bits 01001110 in NRZ-L, NRZ-I, Manchester and AMI')
for i,b in enumerate(bits):d.text(110+40*i,18,b,b=1);d.line((90+40*i,26),(90+40*i,280),c='#ccd0e0',w=1,dash='3 4')
d.line((410,26),(410,280),c='#ccd0e0',w=1,dash='3 4');d.text(80,18,'Bits','end',b=1)
for r,k in enumerate(('NRZ-L','NRZ-I','Manchester','AMI')):
    y=68+64*r;d.text(82,y-8,k,'end',b=1,size=14);d.line((90,y-14 if k!='AMI' else y-14),(410,y-14),c='#e3e6f0',w=1);o=coded(k);h=28
    pts=[];[pts.extend([(90+20*i,(y-14-14*v) if k=='AMI' else y-h*v),(110+20*i,(y-14-14*v) if k=='AMI' else y-h*v)]) for i,v in enumerate(o)];d.line(*pts,c=ROSE,w=2.5)
d.text(215,288,'Manchester here: 1 = low to high (IEEE 802.3)',size=13)
d=D('modulation',430,260,'The bits 1 0 1 1 sent by ASK, FSK and PSK')
for i,b in enumerate('1011'):d.text(120+80*i,18,b,b=1);d.line((80+80*i,26),(80+80*i,250),c='#ccd0e0',w=1,dash='3 4')
d.line((400,26),(400,250),c='#ccd0e0',w=1,dash='3 4')
for r,k in enumerate(('ASK','FSK','PSK')):
    y=64+74*r;d.text(66,y+5,k,'end',b=1);p=[]
    for i,b in enumerate('1011'):
        for t in range(0,81):
            f=4 if k!='FSK' else (6 if b=='1' else 3);A=26 if k!='ASK' or b=='1' else 8;ph=math.pi if k=='PSK' and b=='0' else 0;p.append((80+80*i+t,y-A*math.sin(2*math.pi*f*t/80+ph)))
    d.line(*[(round(a,1),round(b,1)) for a,b in p],c=ROSE,w=1.8)
d=D('fdm-and-tdm',430,220,'FDM gives each channel its own frequency all the time; TDM gives each channel the whole band in turns')
CH=[BLUE,'#fbd9e6','#fff1c9']
for x,t in((40,'FDM'),(255,'TDM')):d.text(x+75,18,t,b=1);d.line((x,190),(x+165,190),arrow=1);d.line((x,190),(x,24),arrow=1);d.text(x+150,210,'time',size=13);d.raw(f'<text x="{x-8}" y="110" font-size="13" fill="{INK}" text-anchor="middle" transform="rotate(-90 {x-8} 110)">frequency</text>')
for i in range(3):d.box(40,140-48*i,145,40,f'Channel {i+1}',fill=CH[i],size=14)
for i in range(6):d.box(255+25*i,44,25,146,i%3+1,fill=CH[i%3],size=15)
d=D('encapsulation',430,280,'Encapsulation: each layer adds its own header, and the data link layer also adds a trailer')
Ls=[('Application',[('Data',150,'#fff')]),('Transport',[('TCP',44,BLUE)]),('Network',[('IP',36,'#fbd9e6')]),('Data link',[('Frame',48,'#fff1c9')])]
xr=330
for r,(t,_) in enumerate(Ls):
    y=14+58*r;d.text(8,y+24,t,'start',b=1,size=14);x=230
    d.box(x,y,130,38,'Data',fill='#fff')
    for k in range(1,r+1):n,w,f=Ls[k][1][0];x-=w;d.box(x,y,w,38,n,fill=f,size=13)
    if r==3:d.box(360,y,54,38,'Trailer',fill='#fff1c9',size=13)
    if r<3:d.line((295,y+38),(295,y+56),arrow=1)
    d.text(424,y-0+24,'',b=0)
d.text(8,262,'Units: data, segment, packet, frame. Then bits on the wire.','start',size=14,c=ROSE)
# ---- databases, Paper 1
d=D('er-diagram',430,270,'ER diagram: Student enrols in Course, many to many, with attributes')
def ell(x,y,w,t,u=0,dash=0,dbl=0):
    d.raw(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="18" fill="#fff" stroke="{INK}" stroke-width="1.6"'+(' stroke-dasharray="5 4"' if dash else '')+'/>')
    if dbl:d.raw(f'<ellipse cx="{x}" cy="{y}" rx="{w-4}" ry="14" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    d.text(x,y+5,t,size=14)
    if u:d.line((x-w*.45,y+9),(x+w*.45,y+9),w=1.2)
for a,b in(((70,130),(45,45)),((70,130),(125,60)),((70,130),(40,215)),((70,130),(125,225)),((360,130),(325,50)),((360,130),(385,215)),((100,130),(330,130)),((215,130),(215,215))):d.line(a,b,w=1.6)
ell(45,40,34,'RollNo',1);ell(130,60,32,'Name');ell(42,215,34,'Phone',dbl=1);ell(130,225,32,'Age',dash=1);ell(325,48,36,'Code',1);ell(380,215,34,'Title');ell(215,220,36,'Grade')
d.box(20,108,100,44,'Student');d.box(310,108,100,44,'Course');d.path('M215 98L275 130L215 162L155 130Z',fill=BLUE);d.text(215,135,'Enrols',b=1,size=14);d.text(137,122,'M',b=1,c=ROSE);d.text(293,122,'N',b=1,c=ROSE)
d=D('square-of-a-sum',330,290,'The square of 43 cut into parts: 40 × 40, two strips 40 × 3, and 3 × 3')
d.box(50,40,170,170,'1600',fill=BLUE,size=20);d.box(220,40,46,170,'120',fill=TINT);d.box(50,210,170,46,'120',fill=TINT);d.box(220,210,46,46,'9',fill='#fbd9e6')
d.text(135,30,'40',b=1);d.text(243,30,'3',b=1);d.text(38,130,'40','end',b=1);d.text(38,238,'3','end',b=1);d.text(165,280,'43² = 1600 + 120 + 120 + 9 = 1849',b=1,c=ROSE);assert 43*43==1849

d=D('cpu-registers',430,330,'CPU registers and memory: PC to MAR, MAR to memory, memory to MDR, MDR to IR or AC, and the ALU with AC')
d.raw(f'<rect x="8" y="26" width="286" height="296" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 5"/>');d.text(16,18,'CPU','start',b=1)
d.box(330,60,92,220,'Memory',sub='code and data');d.box(24,44,96,46,'PC',sub='next address');d.box(180,44,100,46,'MAR',sub='address')
d.box(180,132,100,46,'MDR',sub='word');d.box(24,132,96,46,'IR',sub='instruction');d.box(24,222,96,46,'Control unit',sub='decodes',size=14);d.box(180,264,100,46,'AC',sub='result')
d.path('M176 214H214L230 224L246 214H284L264 244H196Z',fill=BLUE);d.text(230,239,'ALU',b=1,size=13)
d.line((120,67),(180,67),arrow=1);d.line((280,67),(330,67),arrow=1);d.line((280,155),(330,155),arrow=1);d.line((330,155),(280,155),arrow=1);d.line((180,155),(120,155),arrow=1);d.line((72,178),(72,222),arrow=1);d.line((265,178),(265,214),arrow=1);d.line((230,244),(230,264),arrow=1);d.line((180,287),(160,287),(160,200),(200,200),(200,214),c=ROSE,arrow=1)
d.text(150,59,'1',c=ROSE,b=1);d.text(306,59,'2',c=ROSE,b=1);d.text(306,147,'3',c=ROSE,b=1);d.text(150,147,'4',c=ROSE,b=1)
# ---- registers and flags
d=D('register-8-bit',430,190,'8-bit register: eight D flip-flops with one shared clock, holding 10110101')
for i,v in enumerate('10110101'):
    x=16+51*i;d.text(x+20,18,f'D{"₇₆₅₄₃₂₁₀"[i]}',size=13,b=1);d.line((x+20,22),(x+20,42),arrow=1);d.box(x,42,40,52,v,size=18);d.path(f'M{x+13} 94L{x+20} 84L{x+27} 94');d.line((x+20,94),(x+20,132));d.dot(x+20,132)
    d.text(x+20,164,2**(7-i),size=13,c=ROSE if v=='1' else INK,b=v=='1')
d.line((16,132),(413,132));d.text(16,150,'Clock','start',size=13,b=1);d.text(215,184,'128 + 32 + 16 + 4 + 1 = 181',c=ROSE,b=1,size=14);assert int('10110101',2)==181
d=D('flag-register-8085',430,165,'Flag register of the 8085: bit 7 sign, bit 6 zero, bit 4 auxiliary carry, bit 2 parity, bit 0 carry')
for i,(t,n) in enumerate((('S','Sign'),('Z','Zero'),('–',''),('AC','Half carry'),('–',''),('P','Parity'),('–',''),('CY','Carry'))):
    x=15+50*i;d.text(x+25,20,7-i,size=13);d.box(x,28,50,42,t,fill='#fff' if t=='–' else BLUE if t=='AC' else '#fbd9e6',size=17);d.text(x+25,92,n.split(' ')[0],size=13,c=ROSE);d.text(x+25,108,(n.split(' ')+[''])[1],size=13,c=ROSE)
d.text(215,146,'– means not used. The 8085 has no overflow flag.',size=14)
d=D('register-sizes-x86',430,215,'One register seen at four sizes: RAX 64 bits, EAX 32, AX 16, AH and AL 8 bits each')
for r,(n,w) in enumerate((('RAX',64),('EAX',32),('AX',16))):
    W=w*5.4;d.text(56,34+44*r,n,'end',b=1);d.box(412-W,14+44*r,W,32,f'{w} bits',fill=[TINT,BLUE,'#d9f0e3'][r],size=14)
d.text(56,166,'AH, AL','end',b=1);d.box(412-86.4,146,43.2,32,'AH',fill='#fff1c9',size=14);d.box(412-43.2,146,43.2,32,'AL',fill='#fbd9e6',size=14);d.text(412,198,'8 bits each','end',size=13)
d=D('register-map',430,330,'Registers of a CPU in two groups: general-purpose, and special-purpose for memory, control, status, stack and index, and devices')
d.box(150,6,130,36,'CPU registers',fill=BLUE)
d.box(10,76,120,40,'General',sub='',fill='#d9f0e3');d.box(150,76,270,40,'Special-purpose',fill='#fbd9e6')
d.line((190,42),(70,76),arrow=1);d.line((240,42),(285,76),arrow=1)
d.box(10,140,120,60,'R0, R1, R2 …',sub='any job',size=14);d.line((70,116),(70,140),arrow=1)
for (x,y,t,s) in((150,140,'Memory','MAR, MDR (MBR)'),(290,140,'Control','PC, IR, TR'),(150,204,'Arithmetic','AC, flag register'),(290,204,'Address help','SP, index, base'),(150,268,'Devices','INPR, OUTR')):d.box(x,y,130,52,t,sub=s,size=14)
d.line((285,116),(285,294),(280,294));[d.line((285,yy),(xx,yy)) for yy in(166,230) for xx in(280,290)]
d=D('index-register-walk',430,190,'An index register walking through an array that starts at address 500')
v=[12,7,25,9,31]
for i,a in enumerate(v):d.box(120+60*i,60,60,44,a,fill='#fbd9e6' if i==2 else '#fff',size=17);d.text(150+60*i,50,500+i,size=13);d.text(150+60*i,126,f'X = {i}',size=13,c=ROSE if i==2 else INK,b=i==2)
d.text(110,88,'Array','end',b=1);d.text(110,50,'Address','end',size=13);d.text(110,126,'Index','end',size=13)
d.path('M270 136V150',c=ROSE,arrow=0);d.text(215,172,'LDA 500, X with X = 2 reads box 500 + 2 = 502, which is 25',size=14,c=ROSE,b=1);d.text(215,20,'The instruction stays the same. Only X changes.',b=1,size=14)
d=D('program-counter-steps',430,225,'Program counter: it goes up by one at each fetch, and a jump instruction loads a new address')
P=[(200,'LDA 500'),(201,'ADD 501'),(202,'JMP 205'),(203,'…'),(204,'…'),(205,'STA 502')]
for i,(a,t) in enumerate(P):d.box(150,14+33*i,130,33,t,fill=BLUE if i in(0,1,2,5) else '#fff',size=14);d.text(142,36+33*i,a,'end',size=14,b=1)
for i in(0,1):d.path(f'M282 {30+33*i}C305 {32+33*i} 305 {56+33*i} 284 {59+33*i}',arrow=1);d.text(308,50+33*i,'PC + 1','start',size=14)
d.path('M282 100C400 105 400 190 284 194',c=ROSE,arrow=1);d.text(374,140,'jump:','start',c=ROSE,size=14,b=1);d.text(374,157,'PC ← 205'.split(' ← ')[0]+' ← 205','start',c=ROSE,size=12,b=1);d.text(20,100,'PC holds',  'start',size=14);d.text(20,117,'the next','start',size=14);d.text(20,134,'address','start',size=14)
# ---- one picture for each register
PK='#fbd9e6'
def mem(d,x,y,rows,hot,w=100,t='Memory'):
    d.text(x+w/2,y-8,t,b=1,size=14)
    for i,(a,v) in enumerate(rows):d.box(x,y+30*i,w,30,v,fill=PK if i==hot else '#fff',size=14);d.text(x-6,y+20+30*i,a,'end',size=13,b=i==hot,c=ROSE if i==hot else INK)
d=D('reg-mar',430,190,'MAR holds 500 and sends it one way over the address bus, which picks box 500 in memory')
d.box(14,66,100,56,'MAR',sub='500',fill=BLUE);mem(d,316,34,[(499,'12'),(500,'7'),(501,'30'),(502,'4')],1)
d.line((114,94),(236,94),w=7,c='#8a91ad');d.path('M232 82L254 94L232 106Z',fill='#8a91ad',c='#8a91ad');d.text(176,76,'Address bus',b=1,size=14);d.text(176,124,'one way only',c=ROSE,size=14);d.text(215,180,'MAR says WHERE. Box 500 is chosen.',b=1,size=14)
d=D('reg-mdr',430,190,'MDR holds the word 7 and is joined to memory by the two-way data bus')
d.box(14,66,100,56,'MDR',sub='7',fill=BLUE);mem(d,316,34,[(499,'12'),(500,'7'),(501,'30'),(502,'4')],1)
d.line((136,94),(236,94),w=7,c='#8a91ad');d.path('M232 82L254 94L232 106Z',fill='#8a91ad',c='#8a91ad');d.path('M138 82L116 94L138 106Z',fill='#8a91ad',c='#8a91ad');d.text(185,76,'Data bus',b=1,size=14);d.text(185,124,'both ways',c=ROSE,size=14);d.text(215,180,'MDR holds WHAT is in the box: 7.',b=1,size=14)
d=D('reg-ir',430,215,'IR of the basic computer holding ADD 500: bit I is 0, the opcode is 001, the address is 0001 1111 0100')
assert int('000111110100',2)==500
for x,w,t,n,f in((15,50,'0','I',TINT),(65,90,'001','Opcode',PK),(155,260,'0001 1111 0100','Address',BLUE)):d.box(x,40,w,42,t,fill=f,size=17);d.text(x+w/2,28,n,b=1,size=14)
for x,n in((40,'bit 15'),(110,'bits 14–12'),(285,'bits 11–0')):d.text(x,98,n,size=12)
d.line((110,106),(110,140),arrow=1);d.line((285,106),(285,140),arrow=1);d.box(45,140,130,46,'Control unit',sub='001 means ADD',size=14);d.box(220,140,130,46,'MAR',sub='500',size=14);d.text(215,208,'I = 0 means a direct address',c=ROSE,size=14)
d=D('reg-accumulator',430,220,'Accumulator: AC gives 5 to the ALU, DR gives 7, and the answer 12 goes back into AC')
d.box(20,20,110,50,'AC before',sub='5',fill=BLUE,size=14);d.box(20,130,110,50,'DR',sub='7, from memory',size=14);d.path('M190 40L262 74V126L190 160V112L206 100L190 88Z',fill=TINT);d.text(236,106,'ALU',b=1)
d.line((130,45),(160,45),(160,64),(190,64),arrow=1);d.line((130,155),(160,155),(160,136),(190,136),arrow=1);d.line((262,100),(306,100),arrow=1);d.box(306,75,110,50,'AC after',sub='12',fill=PK,size=14);d.text(215,208,'AC ← AC + DR: the old value is replaced',b=1,size=14,c=ROSE)
d=D('reg-general',430,250,'General-purpose registers R0 to R7: ADD R1, R2, R3 takes 6 and 9 and puts 15 in R1')
for i in range(8):d.box(62,14+26*i,70,26,{1:'15',2:'6',3:'9'}.get(i,''),fill=PK if i==1 else BLUE if i in(2,3) else '#fff',size=14);d.text(54,32+26*i,f'R{i}','end',b=1,size=14)
d.path('M250 50L322 80V122L250 152V112L264 101L250 90Z',fill=TINT);d.text(298,106,'ALU',b=1)
d.line((132,79),(250,79),arrow=1);d.line((132,105),(200,105),(200,134),(250,134),arrow=1);d.text(222,70,'6',b=1);d.text(222,126,'9',b=1)
d.line((322,101),(360,101),(360,24),(150,24),(150,53),(132,53),c=ROSE,arrow=1);d.text(372,106,'15','start',c=ROSE,b=1);d.text(290,186,'ADD R1, R2, R3',b=1);d.text(290,208,'3 bits choose 1 of 8',size=14)
d=D('reg-temporary',430,175,'Temporary register in the interrupt cycle: PC to TR, then TR to memory box 0, then PC gets the new address 1')
d.box(14,50,100,52,'PC',sub='201');d.box(165,50,100,52,'TR',sub='201',fill=PK);d.box(316,50,100,52,'Memory box 0',sub='201',size=14)
d.line((114,76),(165,76),arrow=1);d.line((265,76),(316,76),arrow=1);d.text(139,66,'1',c=ROSE,b=1);d.text(290,66,'2',c=ROSE,b=1)
d.text(215,28,'An interrupt arrives while PC = 201',b=1,size=14);d.text(215,136,'TR keeps the return address for a moment.',size=14);d.text(215,158,'3: PC ← 1, where the service program starts',size=14,c=ROSE,b=1)
def dev(name,alt,inp):
    d=D(name,430,175,alt);L=[('Keyboard','key A'),('INPR','0100 0001'),('AC','low 8 bits')] if inp else [('AC','low 8 bits'),('OUTR','0100 0001'),('Printer','prints A')]
    for i,(t,s) in enumerate(L):d.box(14+151*i,50,108,54,t,sub=s,fill=PK if i==1 else TINT)
    for i in(0,1):d.line((122+151*i,77),(165+151*i,77),arrow=1)
    d.line((219,104),(219,122));d.text(219,138,'FGI = 1: a character has arrived' if inp else 'FGO = 1: the printer is free',c=ROSE,b=1,size=14);d.text(215,162,'INP copies it to AC, then FGI = 0' if inp else 'OUT copies AC to OUTR, then FGO = 0',size=14);d.text(215,28,'Slow device on the left, fast CPU on the right' if inp else 'Fast CPU on the left, slow device on the right',size=14)
assert ord('A')==0b01000001
dev('reg-input','Input register: the key A goes from the keyboard to INPR and then to AC',1);dev('reg-output','Output register: a character goes from AC to OUTR and then to the printer',0)
d=D('reg-base',430,245,'Base register: the same distance 2 finds the same item after the block moves from 1000 to 3000')
for k,(b,n) in enumerate(((1000,'Before'),(3000,'After moving'))):
    x=95+215*k;d.text(x+42,18,n,b=1,size=14);d.box(x-8,28,100,36,f'Base = {b}',fill=PK,size=14)
    for i,v in enumerate(('name','age','marks','grade')):d.box(x,84+30*i,84,30,v,fill=BLUE if i==2 else '#fff',size=14);d.text(x-6,104+30*i,b+i,'end',size=13,b=i==2)
d.text(215,234,'marks = base + 2. Only the base register changed.',b=1,size=14,c=ROSE)
d=D('reg-flags-example',430,205,'Flags after 127 + 1 in 8 bits: sign and overflow are 1; zero, carry and parity are 0')
for y,t,b in((14,'127','01111111'),(46,'+ 1','00000001'),(88,'Result','10000000')):d.text(105,y+20,t,'end',b=1);cells(d,118,y,b,30,28,fill=[PK]+['#fff']*7 if y==88 else '#fff')
d.line((110,81),(365,81),w=1.5)
for i,(n,v) in enumerate((('Z',0),('C',0),('S',1),('P',0),('V',1))):d.box(118+50*i,134,44,34,v,fill=PK if v else '#fff',size=17);d.text(140+50*i,186,n,b=1)
d.text(105,156,'Flags','end',b=1)
# ---- chips and parts
d=D('sequence-detector-101',430,235,'State diagram of the 101 detector: S0 goes to S1 on 1, S1 to S2 on 0, S2 back to S1 on 1 with output 1, and S2 to S0 on 0')
SP=[(70,120),(215,120),(360,120)]
for i,(x,y) in enumerate(SP):d.circ(x,y,26,fill=PK if i==2 else TINT);d.text(x,y+5,f'S{i}',b=1)
d.path('M97 120H187',arrow=1);d.text(142,112,'1 / 0',size=14);d.path('M234 102C262 78 312 78 339 100',arrow=1);d.text(287,74,'0 / 0',size=14);d.path('M339 140C312 162 262 162 236 139',c=ROSE,arrow=1);d.text(287,152,'1 / 1',size=14,c=ROSE,b=1)
d.path('M352 146C320 226 110 226 78 147',arrow=1);d.text(215,200,'0 / 0',size=14);d.path('M58 96C40 48 100 48 82 95',arrow=1);d.text(70,48,'0 / 0',size=14);d.path('M203 96C185 48 245 48 227 95',arrow=1);d.text(215,48,'1 / 0',size=14);d.text(215,228,'Label: input / output',size=13)
def dip(d,x,y,names,w,ph,t):
    n=len(names)//2;h=ph*n+10;d.box(x,y,w,h,'',fill='#e3e6f0');d.path(f'M{x+w/2-9} {y}A9 9 0 0 0 {x+w/2+9} {y}',fill='#fff')
    for i,s in enumerate(names):
        L=i<n;yy=y+5+ph*(i if L else 2*n-1-i)+ph/2;px=x-14 if L else x+w;d.box(px,yy-5,14,10,'',fill='#fff')
        d.text(x-20 if L else x+w+20,yy+5,i+1,'end' if L else 'start',size=13,b=1,c=ROSE);d.text(x+6 if L else x+w-6,yy+5,s,'start' if L else 'end',size=12)
    d.circ(x+13,y+9,3.2,fill=INK) if 0 else None;d.text(x+w/2,y+h+22,t,b=1,size=14)
d=D('dip-8-and-16',430,290,'Pin numbers of an 8-pin chip (555 timer) and a 16-pin chip (74138 decoder), counted from the notch')
dip(d,42,70,['GND','TRIG','OUT','RESET','CTRL','THRES','DISCH','VCC'],116,28,'8 pins: 555 timer');dip(d,268,16,['A','B','C','G2A','G2B','G1','Y7','GND','Y6','Y5','Y4','Y3','Y2','Y1','Y0','VCC'],116,28,'16 pins: 74138')
d.path('M100 48V66',arrow=1,c=ROSE);d.text(100,42,'notch',size=13,c=ROSE);d.text(100,262,'Count down the left side,',size=13);d.text(100,279,'then up the right side',size=13)
d=D('component-symbols',430,215,'Symbols of a resistor, capacitor, diode and NPN transistor')
for i,t in enumerate(('Resistor','Capacitor','Diode','Transistor (NPN)')):
    x=[14,120,226,330][i];d.text(x+44,150,t,b=1,size=14 if i<3 else 13);y=80
    if i==0:d.line((x,y),(x+18,y),(x+22,y-10),(x+30,y+10),(x+38,y-10),(x+46,y+10),(x+54,y-10),(x+62,y+10),(x+66,y),(x+86,y));n='slows current'
    if i==1:d.line((x,y),(x+38,y));d.line((x+38,y-20),(x+38,y+20),w=3);d.line((x+50,y-20),(x+50,y+20),w=3);d.line((x+50,y),(x+88,y));n='stores charge'
    if i==2:d.line((x,y),(x+30,y));d.path(f'M{x+30} {y-16}L{x+56} {y}L{x+30} {y+16}Z',fill=BLUE);d.line((x+56,y-16),(x+56,y+16),w=3);d.line((x+56,y),(x+88,y));n='one-way current'
    if i==3:d.circ(x+48,y,30,fill=TINT);d.line((x,y),(x+38,y));d.line((x+38,y-17),(x+38,y+17),w=3);d.line((x+38,y-8),(x+60,y-22),(x+60,y-46));d.line((x+38,y+8),(x+60,y+22),arrow=1);d.line((x+60,y+22),(x+60,y+46));d.text(x+6,y-7,'B',b=1,size=13);d.text(x+72,y-36,'C',b=1,size=13);d.text(x+72,y+46,'E',b=1,size=13);n='switch, amplifier'
    d.text(x+44,170,n,size=13,c=ROSE)
d.text(215,203,'B = base, C = collector, E = emitter',size=13)
d=D('transistor-switch',430,240,'Transistor as a switch, which makes a NOT gate: input 0 gives output 1, and input 1 gives output 0')
for k,(i_,o_) in enumerate(((0,1),(1,0))):
    x=30+215*k;d.text(x+80,18,f'Input {i_}',b=1);d.text(x+92,40,'+5 V',size=13,b=1);d.line((x+92,46),(x+92,56));d.box(x+84,56,16,34,'',fill='#fff');d.line((x+92,90),(x+92,116));d.dot(x+92,104);d.line((x+92,104),(x+135,104));d.text(x+140,109,o_,'start',b=1,c=ROSE,size=18)
    d.circ(x+82,134,26,fill=PK if i_ else '#fff');d.line((x+92,112),(x+92,122),(x+74,128));d.line((x+74,120),(x+74,148),w=3);d.line((x+74,140),(x+92,148),arrow=1);d.line((x+92,148),(x+92,178));d.line((x+30,134),(x+74,134));d.text(x+22,139,i_,'end',b=1,size=18)
    d.line((x+78,178),(x+106,178));d.line((x+84,184),(x+100,184));d.line((x+89,190),(x+95,190));d.text(x+80,214,'switch open' if not i_ else 'switch closed',size=14,c=ROSE)
d.text(215,234,'Output = NOT input',b=1,size=14)
d=D('capacitor-charging',430,210,'Capacitor charging: the voltage reaches 63 percent after one time constant RC and about 99 percent after five')
X_=lambda t:60+t*62;Y_=lambda v:165-v*130
d.line((60,165),(400,165),arrow=1);d.line((60,165),(60,18),arrow=1);d.line((60,Y_(1)),(385,Y_(1)),dash='5 4',c='#8a91ad',w=1.3)
d.line(*[(round(X_(t/20),1),round(Y_(1-math.exp(-t/20)),1)) for t in range(0,102)],c=ROSE,w=3);d.line((X_(1),165),(X_(1),Y_(1-math.exp(-1))),(60,Y_(1-math.exp(-1))),dash='4 4',w=1.3);assert round(1-math.exp(-1),2)==.63 and round(1-math.exp(-5),2)==.99
d.text(52,Y_(.632)+5,'63%','end',size=13,b=1);d.text(52,Y_(1)+5,'100%','end',size=13,b=1)
for t in(1,2,3,4,5):d.text(X_(t),184,f'{t}RC' if t>1 else 'RC',size=13)
d.text(400,204,'time','end',size=13);d.text(68,24,'voltage','start',size=13)
def sine(x,y,w,a,c,ph=0):return [(round(x+i,1),round(y-a*math.sin(2*math.pi*c*i/w+ph),1)) for i in range(0,int(w)+1,2)]
d=D('amplifier-and-oscillator',430,250,'An amplifier makes a small signal larger; an oscillator makes a repeating signal from a steady supply')
d.text(8,24,'Amplifier','start',b=1);d.line(*sine(20,75,100,7,2),c=ROSE,w=2.4);d.path('M165 38L245 75L165 112Z',fill=TINT);d.text(190,80,'× 5',b=1);d.line((122,75),(165,75));d.line((245,75),(270,75));d.line(*sine(275,75,130,35,2),c=ROSE,w=2.4)
d.text(8,150,'Oscillator','start',b=1);d.line((20,200),(120,200),c=ROSE,w=2.4);d.text(70,190,'steady supply',size=13);d.box(165,172,80,54,'Osc.',fill=TINT);d.line((120,200),(165,200),arrow=1);d.line((245,200),(270,200));p=[];
for i in range(5):p+=[(275+26*i,218),(275+26*i,180),(288+26*i,180),(288+26*i,218)]
d.line(*p,(405,218),c=ROSE,w=2.4);d.text(340,242,'clock pulses',size=13);d.text(340,128,'same shape, larger',size=13)
d=D('timer-and-counter',430,240,'A timer gives one pulse of a fixed length after a trigger; a counter counts the pulses that arrive')
d.text(8,22,'Timer','start',b=1);d.text(84,50,'Trigger','end',size=13);d.line((92,52),(130,52),(130,34),(140,34),(140,52),(410,52),w=2.2);d.text(84,96,'Output','end',size=13);d.line((92,98),(130,98),(130,72),(300,72),(300,98),(410,98),c=ROSE,w=2.4);d.text(215,92,'t = 1.1 × R × C',size=14,b=1)
d.text(8,140,'Counter','start',b=1);d.text(84,172,'Pulses','end',size=13);p=[(92,174)]
for i in range(6):x=105+50*i;p+=[(x,174),(x,154),(x+20,154),(x+20,174)]
d.line(*p,(410,174),w=2.2);d.text(84,212,'Count','end',size=13)
for i in range(6):d.box(100+50*i,192,36,30,i+1,fill=PK if i==5 else '#fff',size=15)
d=D('microprocessor-microcontroller',430,290,'A microprocessor needs memory and input-output chips outside; a microcontroller has them all on one chip')
d.text(100,18,'Microprocessor',b=1);d.box(55,34,90,50,'CPU chip',fill=PK,size=14)
for i,t in enumerate(('RAM','ROM','I/O ports','Timer')):x,y=(8,125) if i==0 else (108,125) if i==1 else (8,185) if i==2 else (108,185);d.box(x,y,86,40,t,size=14)
d.line((100,84),(100,218));[d.line((100-0,y),(94,y)) or d.line((100,y),(108,y)) for y in(145,205)];d.text(100,252,'separate chips on a board',size=13,c=ROSE)
d.text(320,18,'Microcontroller',b=1);d.box(218,34,204,196,'',fill='#e3e6f0')
for i,t in enumerate(('CPU','RAM','Flash / ROM','I/O ports','Timer','ADC')):d.box(230+94*(i%2),46+60*(i//2),86,50,t,fill=PK if i==0 else '#fff',size=14)
d.text(320,252,'all on one chip',size=13,c=ROSE);d.text(215,280,'Left: inside a PC. Right: inside a washing machine or a toy.',size=13)
d=D('analog-and-digital-signal',430,235,'An analog signal takes any value in a range; a digital signal takes only two levels, 1 and 0')
d.text(8,24,'Analog','start',b=1);d.line((90,60),(410,60),c='#ccd0e0',w=1.2);d.line(*[(90+i,round(60-26*math.sin(i/28)-9*math.sin(i/11+1),1)) for i in range(0,321,2)],c=ROSE,w=2.6);d.text(250,112,'any value, such as 2.37 V',size=14)
d.text(8,142,'Digital','start',b=1);p=[]
for i,b in enumerate('10110010'):p+=[(90+40*i,190-34*int(b)),(130+40*i,190-34*int(b))];d.text(110+40*i,210,b,b=1,size=14)
d.line(*p,c=INK,w=2.6);d.text(82,161,'1','end',size=13);d.text(82,195,'0','end',size=13);d.text(250,230,'only two levels',size=14)
def opamp(d,x,y):d.path(f'M{x} {y}L{x+80} {y+42}L{x} {y+84}Z',fill=TINT)
d=D('operational-amplifier',430,265,'Operational amplifier: the symbol with its two inputs, and the inverting amplifier with gain minus Rf over Rin')
d.text(85,18,'Symbol',b=1);opamp(d,60,60);d.line((20,81),(60,81));d.line((20,123),(60,123));d.line((140,102),(175,102));d.text(68,87,'−','start',b=1,size=18);d.text(68,130,'+','start',b=1,size=18);d.text(6,196,'− is the inverting input','start',size=12);d.text(6,212,'+ is the non-inverting input','start',size=12);d.text(158,92,'out',size=13)
d.line((95,78),(95,46));d.text(95,40,'+V',size=13,b=1);d.line((95,126),(95,160));d.text(95,176,'−V',size=13,b=1)
d.text(320,18,'Inverting amplifier',b=1);opamp(d,300,96);d.text(308,123,'−','start',b=1,size=18);d.text(308,166,'+','start',b=1,size=18)
d.line((205,117),(222,117));d.box(222,108,38,18,'',fill='#fff');d.line((260,117),(300,117));d.text(241,100,'Rin',size=13,b=1);d.text(202,107,'in','end',size=13) if 0 else d.text(210,140,'input',size=13)
d.dot(282,117);d.line((282,117),(282,62),(320,62));d.box(320,53,42,18,'',fill='#fff');d.text(341,46,'Rf',size=13,b=1);d.line((362,62),(396,62),(396,138));d.line((380,138),(418,138));d.dot(396,138);d.text(400,160,'output',size=13)
d.line((300,159),(284,159),(284,186));d.line((272,186),(296,186));d.line((277,192),(291,192));d.line((281,198),(287,198))
d.text(320,226,'Gain = − Rf ÷ Rin',b=1,c=ROSE);d.text(215,250,'Rf = 100 kΩ, Rin = 10 kΩ: gain = −10',size=14)
d=D('tht-and-smd',430,245,'Through-hole part with legs going through the board and solder below, and a surface-mount part soldered on top')
for x,t in((20,'Through hole (THT)'),(235,'Surface mount (SMD)')):d.text(x+88,20,t,b=1);d.box(x,110,175,30,'',fill='#d9f0e3');d.text(x+88,130,'board',size=13)
d.box(68,50,80,34,'part',fill='#e3e6f0',size=14)
for x in(80,136):d.line((x,84),(x,162),w=4,c='#8a91ad');d.path(f'M{x-13} 140L{x} 158L{x+13} 140Z',fill='#c9ccd8')
d.box(292,82,62,22,'part',fill='#e3e6f0',size=13)
for x in(286,360):d.path(f'M{x-13} 110L{x} 90L{x+13} 110Z',fill='#c9ccd8')
d.text(108,186,'legs go through holes',size=13,c=ROSE);d.text(108,204,'solder is below',size=13,c=ROSE);d.text(323,186,'no holes',size=13,c=ROSE);d.text(323,204,'solder is on the same side',size=13,c=ROSE);d.text(215,234,'Side view of the circuit board',size=14)
# ---- multiplexer
def trap(d,x,y,w,h,t,ins,fill=TINT,size=14,k=.16):
    d.path(f'M{x} {y}L{x+w} {y+h*k}V{y+h*(1-k)}L{x} {y+h}Z',fill=fill);d.text(x+w/2+4,y+h/2+5,t,b=1,size=size)
    return [(x,y+h*(i+.5)/ins) for i in range(ins)],(x+w,y+h/2)
d=D('mux-as-switch',430,235,'A 4-to-1 multiplexer as a switch: with S1 S0 = 10 the switch joins input I2 to the output Y')
for i in range(4):
    y=36+42*i;d.text(40,y+5,f'I{"₀₁₂₃"[i]}','end',b=1,c=ROSE if i==2 else INK);d.line((48,y),(140,y),c=ROSE if i==2 else INK,w=3 if i==2 else 2);d.circ(146,y,6,fill=PK if i==2 else '#fff',c=ROSE if i==2 else INK)
d.line((151,118),(278,100),c=ROSE,w=4);d.circ(284,99,6,fill=PK,c=ROSE);d.line((290,99),(372,99),c=ROSE,w=3);d.text(380,104,'Y = I₂','start',b=1,c=ROSE)
d.raw(f'<rect x="118" y="12" width="196" height="172" rx="12" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 5"/>');d.line((216,212),(216,186),arrow=1);d.text(216,230,'S₁ S₀ = 1 0, which is 2 in binary',b=1,size=14)
d=D('mux-2-to-1',400,190,'2-to-1 multiplexer: a NOT gate, two AND gates and an OR gate, giving Y = S′I0 + S I1')
A,a=d.gate('AND',190,20);B,b=d.gate('AND',190,100);O,o=d.gate('OR',285,60);N,n=d.gate('NOT',110,A[1][1])
d.inp('I0',40,A[0][1],'I₀');d.wire((40,A[0][1]),A[0]);d.inp('I1',40,B[0][1],'I₁');d.wire((40,B[0][1]),B[0])
d.inp('S',40,165);d.wire((40,165),(80,165),(80,A[1][1]),N[0]);d.wire(n,A[1]);sy=B[1][1];d.dot(80,sy);d.wire((80,sy),B[1])
d.wire(a,(262,a[1]),(262,O[0][1]),O[0]);d.wire(b,(262,b[1]),(262,O[1][1]),O[1]);d.wire(o,(355,o[1]));d.out('Y',355,o[1])
for i0 in(0,1):
    for i1 in(0,1):
        for s in(0,1):assert d.sim(dict(I0=i0,I1=i1,S=s))=={'Y':(i0,i1)[s]}
d=D('mux-8-from-4',430,330,'8-to-1 multiplexer built from two 4-to-1 multiplexers and one 2-to-1 multiplexer')
P,u=trap(d,90,14,80,124,'4-to-1',4);Q_,v=trap(d,90,166,80,124,'4-to-1',4);R_,w=trap(d,290,107,64,90,'2-to-1',2,fill=BLUE,size=13)
for i,(x,y) in enumerate(P+Q_):d.line((50,y),(x,y));d.text(42,y+5,f'I{"₀₁₂₃₄₅₆₇"[i]}','end',b=1,size=14)
d.line(u,(230,u[1]),(230,R_[0][1]),R_[0]);d.line(v,(230,v[1]),(230,R_[1][1]),R_[1]);d.line(w,(392,w[1]));d.text(400,w[1]+5,'Y','start',b=1)
d.line((60,316),(130,316),(130,282),arrow=1);d.line((130,316),(192,316),(192,150),(130,150),(130,130),arrow=1);d.dot(130,316);d.text(52,321,'S₁ S₀','end',b=1,size=14)
d.line((322,240),(322,192),arrow=1);d.text(322,258,'S₂',b=1);d.text(322,278,'chooses the half',size=13,c=ROSE)
d=D('mux-demux-link',430,220,'A multiplexer sends four signals in turn over one line, and a demultiplexer separates them again')
P,u=trap(d,70,20,80,130,'MUX',4);d.path('M280 41V129L360 150V20Z',fill=BLUE);d.text(318,90,'DEMUX',b=1,size=13)
for i in range(4):y=P[i][1];d.line((40,y),(70,y));d.line((360,y),(392,y),arrow=1);d.text(32,y+5,'ABCD'[i],'end',b=1);d.text(398,y+5,'ABCD'[i],'start',b=1)
d.line((150,85),(280,85),w=4,c=ROSE);d.text(215,74,'one shared line',size=13,c=ROSE,b=1);d.text(215,106,'A B C D A B …',size=13)
d.line((110,180),(110,146),arrow=1);d.line((320,180),(320,144),arrow=1);d.line((110,180),(320,180));d.text(215,200,'same selection lines, in step',size=13)
# ---- memory
d=D('memory-types-tree',430,470,'Types of memory as a tree: volatile RAM and registers in blue, non-volatile ROM and secondary memory in pink')
T_=[(0,'Memory',0),(1,'Primary: the CPU reaches it directly',0),(2,'Registers and cache',1),(2,'RAM: SRAM and DRAM',1),(2,'ROM: PROM, EPROM, EEPROM',2),(1,'Secondary: keeps files',0),(2,'Magnetic: hard disk, tape, floppy, Zip',2),(2,'Optical: CD, DVD, Blu-ray, HVD',2),(2,'Flash: SSD, pen drive, memory card',2)]
yp={}
for i,(l,t,k) in enumerate(T_):
    x=10+36*l;y=10+44*i;w=410-36*l;d.box(x,y,w,34,'',fill=['#fff',BLUE,PK][k]);d.text(x+12,y+22,t,'start',b=1,size=14)
    if l:d.line((x-18,yp[l-1]),(x-18,y+17),(x,y+17),w=1.6)
    yp[l]=y+34
d.box(14,424,22,18,'',fill=BLUE);d.text(44,438,'volatile: lost without power','start',size=13);d.box(224,424,22,18,'',fill=PK);d.text(254,438,'non-volatile: kept','start',size=13)
d=D('memory-pyramid',430,345,'Memory hierarchy as a pyramid: registers, cache, main memory, SSD, hard disk, and optical disc and tape')
L_=[('Registers','bytes, under 1 ns'),('Cache: L1, L2, L3','KB to MB, 1 to 20 ns'),('Main memory (RAM)','GB, about 100 ns'),('SSD','GB to TB, about 100 µs'),('Hard disk','TB, about 10 ms'),('Optical disc and tape','archive, seconds or more')]
xl=lambda y:215-(26+(y-10)*.62);xr=lambda y:430-xl(y)
for i,(t,s) in enumerate(L_):
    a=10+50*i;b=a+50;d.path(f'M{xl(a):g} {a}L{xr(a):g} {a}L{xr(b):g} {b}L{xl(b):g} {b}Z',fill=[PK,'#fbe3ec','#fff1c9','#e1f1e8',BLUE,'#e3e6f0'][i])
    if i==0:d.text(215,a+32,'Regs',b=1,size=13)
    elif i==1:d.text(215,a+22,'Cache',b=1,size=14);d.text(215,a+39,'L1, L2, L3',size=12)
    else:d.text(215,a+22,t,b=1,size=14);d.text(215,a+40,s,size=12)
d.line((22,200),(22,20),arrow=1);d.text(30,24,'faster,','start',size=13);d.text(30,40,'costs more','start',size=13);d.line((408,20),(408,200),arrow=1);d.text(400,24,'larger,','end',size=13);d.text(400,40,'slower','end',size=13)
d.text(215,332,'Speeds are typical values, to compare the levels',size=13)
d=D('cache-levels',430,335,'Cache levels in a two-core processor: each core has registers, L1 for instructions and data, and L2; L3 is shared; main memory is outside')
d.raw(f'<rect x="6" y="8" width="418" height="248" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 5"/>');d.text(14,26,'Processor chip','start',b=1,size=13)
for k in(0,1):
    x=18+202*k;d.box(x,36,190,156,'',fill='#f6f7fb');d.text(x+95,54,f'Core {k+1}: ALU and control',b=1,size=13);d.box(x+10,62,170,28,'Registers',fill=PK,size=13);d.box(x+10,98,82,38,'L1 I',sub='instructions',size=13);d.box(x+98,98,82,38,'L1 D',sub='data',size=13);d.box(x+10,144,170,38,'L2',sub='its own',fill='#fff1c9',size=13);d.line((x+95,192),(x+95,208))
d.box(18,208,392,38,'L3: shared by all cores',fill='#e1f1e8',size=14);d.line((214,246),(214,280),arrow=1);d.box(94,282,240,42,'Main memory (DRAM)',fill=BLUE,size=14)
d=D('sram-and-dram-cell',430,235,'An SRAM cell stores a bit in two inverters that hold each other; a DRAM cell stores it as charge on a capacitor')
d.text(105,20,'SRAM: 6 transistors',b=1,size=14)
d.path('M80 62L118 80L80 98Z',fill=TINT);d.circ(123,80,4.5);d.path('M130 122L92 140L130 158Z',fill=TINT);d.circ(87,140,4.5)
d.line((127.5,80),(160,80),(160,140),(130,140));d.line((82.5,140),(50,140),(50,80),(80,80));d.dot(50,110);d.dot(160,110);d.line((20,110),(50,110));d.line((160,110),(190,110));d.text(20,102,'Q','start',b=1,size=13);d.text(190,102,'Q′','end',b=1,size=13)
d.text(105,190,'the loop holds the bit',size=13,c=ROSE);d.text(105,208,'no refresh',size=13,c=ROSE)
d.text(325,20,'DRAM: 1 transistor',b=1,size=14);d.line((240,56),(410,56));d.text(410,48,'word line','end',size=13);d.line((325,56),(325,84));d.line((303,84),(347,84),w=3);d.line((303,93),(347,93),w=3);d.line((258,40),(258,170));d.text(252,186,'bit line','middle',size=13);d.line((258,112),(308,112),(308,93));d.line((342,93),(342,112),(370,112),(370,124));d.dot(258,112);d.line((350,124),(390,124),w=3);d.line((350,134),(390,134),w=3);d.line((370,134),(370,152));d.line((358,152),(382,152));d.line((363,158),(377,158));d.text(396,134,'C','start',b=1)
d.text(340,190,'the charge leaks',size=13,c=ROSE);d.text(340,208,'refresh every few ms',size=13,c=ROSE)
d=D('hard-disk-parts',430,300,'Hard disk: top view with a track and a sector, and side view with three platters, six heads and a cylinder')
cx,cy=112,135
for r in(92,72,52,32):d.circ(cx,cy,r,fill='#fff' if r!=92 else '#f6f7fb',w=1.4)
d.raw(f'<circle cx="{cx}" cy="{cy}" r="72" fill="none" stroke="{ROSE}" stroke-width="4"/>')
a0,a1=math.radians(-60),math.radians(-20);pt_=lambda r,a:f'{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}'
d.path(f'M{pt_(92,a0)}A92 92 0 0 1 {pt_(92,a1)}L{pt_(32,a1)}A32 32 0 0 0 {pt_(32,a0)}Z',fill=BLUE,w=1.4);d.path(f'M{pt_(80,a0)}A80 80 0 0 1 {pt_(80,a1)}L{pt_(64,a1)}A64 64 0 0 0 {pt_(64,a0)}Z',fill=PK,w=1.6);d.circ(cx,cy,9,fill=INK)
d.text(cx,20,'Top view',b=1);d.text(30,252,'pink ring = track','start',size=13,c=ROSE);d.text(30,270,'pink block = sector','start',size=13,c=ROSE)
X0=250;d.text(330,20,'Side view',b=1);d.line((318,44),(318,218),w=9,c='#8a91ad')
for i in range(3):
    y=74+52*i;d.box(X0,y,136,9,'',fill=BLUE)
    for s_,yy in((0,y-9),(1,y+18)):d.line((412,yy),(366,yy),w=3);d.path(f'M366 {yy}l-7 {5 if s_==0 else -5}',w=3)
d.line((412,60),(412,200),w=6);d.line((359,44),(359,218),c=ROSE,dash='5 4');d.text(359,236,'cylinder',size=13,c=ROSE);d.text(286,236,'spindle',size=13);d.text(404,52,'arm','end',size=13);d.text(330,264,'3 platters, 6 surfaces, 6 heads',b=1,size=13)
d=D('optical-disc-reading',430,215,'Reading an optical disc: a laser shines on pits and lands; a change between them is read as 1, no change as 0')
p=[(20,140)];b_='0010001001000';lv=0;x=20;st=30
for i,c in enumerate(b_):
    if c=='1':p+=[(x+15,140-24*lv)];lv^=1;p+=[(x+15,140-24*lv)]
    d.text(x+15,184,c,b=c=='1',c=ROSE if c=='1' else INK);x+=st
p+=[(x,140-24*lv)];d.path('M'+'L'.join(f'{a} {b}' for a,b in p)+f'L{x} 158L20 158Z',fill=BLUE)
d.text(46,133,'land' if 0 else 'land',size=13);d.text(155,108,'pit',size=13);d.box(196,14,70,30,'Laser',fill=PK,size=14);d.line((225,44),(207,112),c=ROSE,arrow=1);d.line((213,112),(300,48),c=ROSE,arrow=1);d.box(300,28,84,30,'Sensor',size=14);d.text(215,208,'A change between pit and land = 1. No change = 0.',size=13,b=1)
d=D('hdd-and-ssd',430,225,'Hard disk has moving parts: spinning platter and arm. SSD has a controller and flash chips with no moving parts')
d.text(100,20,'Hard disk (HDD)',b=1);d.box(14,32,172,140,'',fill='#f6f7fb');d.circ(86,100,54,fill=BLUE);d.circ(86,100,8,fill=INK);d.line((168,156),(112,86),w=7,c='#8a91ad');d.circ(168,156,7,fill=INK);d.text(100,194,'moving parts',size=13,c=ROSE);d.text(100,212,'milliseconds',size=13)
d.text(318,20,'Solid state drive (SSD)',b=1);d.box(224,32,192,140,'',fill='#f6f7fb');d.box(230,48,74,108,'Controller',size=13);
for i in range(4):d.box(310+50*(i%2),48+58*(i//2),44,50,'Flash',fill=PK,size=12)
d.text(320,194,'no moving parts',size=13,c=ROSE);d.text(320,212,'about 100 microseconds',size=13)
# ---- number systems
d=D('regroup-bits',470,236,'The bits 100111101011 in groups of three give octal 4753, and in groups of four give hexadecimal 9EB')
for i,v in enumerate('100111101011'): d.box(12+37*i,96,33,40,v,fill='#fff',size=19)
for i,v in enumerate('4753'): x=12+111*i;d.path(f'M{x} 88V76H{x+107}V88',c=ROSE);d.text(x+53,66,v,b=1,size=24,c=ROSE)
for i,v in enumerate('9EB'): x=12+148*i;d.path(f'M{x} 144V156H{x+144}V144');d.text(x+72,184,v,b=1,size=24);d.text(x+72,204,['8 + 1','8 + 4 + 2','8 + 2 + 1'][i],size=13)
d.text(12,24,'Groups of 3 bits: octal','start',b=1,c=ROSE);d.text(12,228,'Groups of 4 bits: hexadecimal','start',b=1);assert 0b100111101011==0o4753==0x9EB==2539
d=D('bit-weights',430,170,'The place values 128, 64, 32, 16, 8, 4, 2, 1 above the bits 10110101, which add up to 181')
for i,v in enumerate('10110101'): x=15+51*i;d.text(x+20,24,128>>i,b=1,c=ROSE if v=='1' else '#5b6078');d.box(x,36,42,48,v,fill='#fbd9e6' if v=='1' else '#fff',size=20)
d.text(215,116,'Add the places that have a 1:',size=14);d.text(215,146,'128 + 32 + 16 + 4 + 1 = 181',b=1,size=18,c=ROSE);assert int('10110101',2)==181==128+32+16+4+1
d=D('divide-by-two',390,330,'156 divided by 2 again and again gives the remainders 0, 0, 1, 1, 1, 0, 0, 1; read upwards they give 10011100')
d.text(100,24,'Divide by 2',b=1);d.text(232,24,'Remainder',b=1,c=ROSE);n=156;r=''
for i in range(8): y=36+31*i;d.text(100,y+20,f'{n} ÷ 2 = {n//2}',size=16);d.box(212,y,40,27,n%2,fill='#fbd9e6',c=ROSE,size=16);r=str(n%2)+r;n//=2
d.line((282,278),(282,42),c=ROSE,w=3,arrow=1);d.text(296,152,'Read','start',b=1,c=ROSE);d.text(296,172,'upwards','start',b=1,c=ROSE);d.text(195,316,'156 = 10011100 in binary',b=1,size=17);assert r=='10011100'
d=D('fraction-by-two',410,212,'0.6875 multiplied by 2 four times gives the whole parts 1, 0, 1, 1, read downwards as 0.1011')
d.text(110,24,'Multiply by 2',b=1);d.text(250,24,'Whole part',b=1,c=ROSE);x=0.6875;r=''
for i in range(4): y=36+33*i;d.text(110,y+20,f'{x:g} × 2 = {x*2:g}',size=16);w=int(x*2);d.box(230,y,40,28,w,fill='#fbd9e6',c=ROSE,size=16);r+=str(w);x=x*2-w
d.line((298,40),(298,162),c=ROSE,w=3,arrow=1);d.text(312,98,'Read','start',b=1,c=ROSE);d.text(312,118,'downwards','start',b=1,c=ROSE);d.text(205,200,'0.6875 = 0.1011 in binary',b=1,size=17);assert r=='1011' and x==0
# buffer and three-state buffer
d=D('buffer-gates',430,150,'Buffer: a triangle without a circle, output Y = A. Three-state buffer: the same triangle with an enable input E on top')
for x,t in((60,'Buffer'),(275,'Three-state buffer')):
    d.path(f'M{x} 47L{x+50} 72L{x} 97Z',fill=TINT);d.line((x-35,72),(x,72));d.line((x+50,72),(x+88,72))
    d.text(x-42,77,'A','end',b=1);d.text(x+95,77,'Y','start',b=1);d.text(x+25,136,t,b=1,c=ROSE)
d.line((300,30),(300,59.5));d.text(300,22,'E',b=1)
# building a memory from chips
d=D('memory-from-chips',420,300,'A 16K by 8 memory made from eight 4K by 4 chips: four rows of two chips, and a 2-to-4 decoder that picks the row')
d.box(80,40,70,205,'2-to-4','decoder',fill=BLUE)
for i in range(4):
    y=40+54*i;d.line((150,y+21),(190,y+21),arrow=1)
    for j in range(2):d.box(190+100*j,y,90,43,'4K × 4',size=14)
    d.text(390,y+26,str(i),'start',size=14,c=ROSE,b=1)
d.line((30,120),(80,120),arrow=1);d.line((30,160),(80,160),arrow=1);d.text(52,110,'A13',size=13);d.text(52,150,'A12',size=13)
d.text(235,22,'4 bits',size=13,c=ROSE);d.text(335,22,'4 bits',size=13,c=ROSE);d.text(397,22,'Row',size=13,c=ROSE)
d.text(210,280,'A11 to A0 go to every chip',size=14)
