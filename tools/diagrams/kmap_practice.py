# The 20 practice problems of "K-maps and combinational circuits".
GRAY={1:[0,1],2:[0,1,3,2]}
def kmap(name,nv,ones,alt,dc=(),groups=()):
    """groups: list of (cells, term). Cells are numbered as minterms; each group is drawn as a ring."""
    rb,cb=nv//2,nv-nv//2;R,C=GRAY[rb],GRAY[cb];c=50;x0,y0=74,58;nR,nC=len(R),len(C)
    w=x0+c*nC+(30 if not groups else 178);h=max(y0+c*nR+22,y0+28*len(groups)+10)
    d=D(name,w,h,alt);L='ABCD'[:nv];b=lambda v,n:format(v,f'0{n}b')
    d.line((x0,y0),(x0-46,y0-42),w=1.5)
    d.text(x0-32,y0-6,L[:rb],b=1);d.text(x0-8,y0-26,L[rb:],b=1)
    for i,v in enumerate(C): d.text(x0+c*i+c/2,y0-9,b(v,cb),b=1)
    for j,v in enumerate(R): d.text(x0-10,y0+c*j+c/2+5,b(v,rb),'end',b=1)
    for j,r in enumerate(R):
        for i,k in enumerate(C):
            m=r<<cb|k;x,y=x0+c*i,y0+c*j;one=m in ones
            d.raw(f'<rect x="{x}" y="{y}" width="{c}" height="{c}" fill="{TINT if one else "#fff"}" stroke="#8a91ad" stroke-width="1"/>')
            d.text(x+c/2,y+c/2+7,'1' if one else 'X' if m in dc else '0',size=19,b=one,c=INK if one or m in dc else '#6b7290')
    def runs(s,n):
        if len(s)==n or n==2: return [(min(s),max(s),0,0)]
        if set(s)=={0,3}: return [(0,0,1,0),(3,3,0,1)]
        return [(min(s),max(s),0,0)]
    for g,(cells,term) in enumerate(groups):
        col=[ROSE,INK,GREEN][g];q=5+4*g
        for r0,r1,ot,ob in runs(sorted({R.index(m>>cb) for m in cells}),nR):
            for c0,c1,ol,or_ in runs(sorted({C.index(m&(1<<cb)-1) for m in cells}),nC):
                l,r=x0+c*c0+(-9 if ol else q),x0+c*(c1+1)-(-9 if or_ else q);t,u=y0+c*r0+(-9 if ot else q),y0+c*(r1+1)-(-9 if ob else q)
                # sides that wrap round the edge stay open
                p=[(l,t),(r,t),(r,u),(l,u)];op=[ot,or_,ob,ol]
                for k in range(4):
                    if not op[k]: d.line(p[k],p[(k+1)%4],c=col,w=2.5,dash=('0','7 4','2 3')[g] if g else 0)
        y=y0+18+28*g;X=x0+c*nC+26
        d.line((X,y-5),(X+26,y-5),c=col,w=2.5,dash=('0','7 4','2 3')[g] if g else 0);d.text(X+34,y,term,'start',c=col,b=1)
    for j,r in enumerate(R):   # cell numbers last, with a pale edge so that the rings never hide them
        for i,k in enumerate(C):
            m=r<<cb|k;bg=TINT if m in ones else '#fff'
            d.raw(f'<text x="{x0+c*i+c-4}" y="{y0+c*j+c-4}" text-anchor="end" font-size="11" fill="#555c7a" stroke="{bg}" stroke-width="4" paint-order="stroke">{m}</text>')
def mux(d,x,y,names,sel,out=None,h=None):
    """multiplexer block; returns the pins, the output point and the point of the select line"""
    k=len(names);h=h or 34*k+24;P=[(x,y+h*(i+.5)/k) for i in range(k)]
    d.path(f'M{x} {y}L{x+70} {y+16}V{y+h-16}L{x} {y+h}Z',fill=TINT)
    for i,p in enumerate(P): d.text(x+7,p[1]+5,'I'+'₀₁₂₃'[i],'start',size=14)
    d.text(x+47,y+h/2+4,'MUX',size=12,c=ROSE,b=1)
    for n,p in zip(names,P):
        if n: d.inp(n,x-44,p[1]);d.wire((x-44,p[1]),p)
    for i,n in enumerate(sel):
        X=x+35 if len(sel)==1 else x+22+26*i;e=y+h-16*(X-x)/70
        d.wire((X,y+h+24),(X,e));d.text(X,y+h+40,n,b=1)
    if len(sel)==1: d.text(x+48,y+h+40,'(select)','start',size=13)
    else: d.text(x+58,y+h+40,'(S₁ S₀)','start',size=13)
    return P,(x+70,y+h/2)
def decoder(name,n,outs,gate,alt):
    k=2**n;st=24;H=k*st+20;d=D(name,370,H+20,alt);d.box(90,10,96,H,'','')
    d.text(138,H/2+2,f'{n}-to-{k}',size=13,c=ROSE,b=1);d.text(138,H/2+18,'decoder',size=13,c=ROSE,b=1)
    for i in range(n):
        y=10+H*(i+.5)/n;d.inp('ABC'[i],46,y);d.wire((46,y),(90,y))
    Y=lambda i:10+10+st*(i+.5);m=(Y(outs[0])+Y(outs[-1]))/2
    for i in range(k):
        d.text(179,Y(i)+5,i,'end',size=13)
        if i not in outs: d.wire((186,Y(i)),(202,Y(i)))
    P,o=d.gate(gate,262,m-18);d.text(285,m-23,gate,size=12,c=ROSE,b=1)
    for i,p in zip(outs,P): d.wire((186,Y(i)),(240,Y(i)),(240,p[1]),p)
    d.wire(o,(330,m));d.out('F',330,m)
KM=[ # variables, ones, don't cares, groups (cells, term), circuit of the answer, its function, group the zeros?
 (2,[1,2,3],[],[([2,3],'A'),([1,3],'B')],('OR','A','B'),0),
 (3,[0,2,4,6],[],[([0,2,4,6],'C′')],n('C'),0),
 (3,[1,2,3,6,7],[],[([2,3,6,7],'B'),([1,3],'A′C')],('OR','B',('AND',n('A'),'C')),0),
 (3,[0,2,6,7],[],[([0,2],'A′C′'),([6,7],'AB')],('OR',('AND',n('A'),n('C')),('AND','A','B')),0),
 (3,[1,3,4,5,7],[],[([0,2],'(A + C)'),([2,6],'(B′ + C)')],('AND',('OR','A','C'),('OR',n('B'),'C')),1),
 (4,[0,2,5,7,8,10],[],[([0,2,8,10],'B′D′'),([5,7],'A′BD')],('OR',('AND',n('B'),n('D')),('AND',n('A'),'B','D')),0),
 (4,[1,3,5,7,9,11,12,13],[],[([1,3,5,7],'A′D'),([1,3,9,11],'B′D'),([12,13],'ABC′')],('OR',('AND',n('A'),'D'),('AND',n('B'),'D'),('AND','A','B',n('C'))),0),
 (4,[5,6,7,8,9],[10,11,12,13,14,15],[([8,9,10,11,12,13,14,15],'A'),([5,7,13,15],'BD'),([6,7,14,15],'BC')],('OR','A',('AND','B','D'),('AND','B','C')),0),
 (4,[0,1,2,4,5,6,12,13,14],[],[([3,7,11,15],'(C′ + D′)'),([8,9,10,11],'(A′ + B)')],('AND',('OR',n('C'),n('D')),('OR',n('A'),'B')),1),
 (3,[0,1,2,5,6,7],[],[([0,1],'A′B′'),([5,7],'AC'),([2,6],'BC′')],('OR',('AND',n('A'),n('B')),('AND','A','C'),('AND','B',n('C'))),0)]
for i,(nv,ones,dc,gr,tree,z) in enumerate(KM,1):
    N=['two','three','four'][nv-2]
    if i==4: practice(0,('OR',('AND',n('A'),n('B'),n('C')),('AND',n('A'),'B',n('C')),('AND','A','B')),'Practice 4: three AND gates feed an OR gate',lambda a,b,c:4*a+2*b+c in(0,2,6,7),'kmap-practice-04')
    else: kmap(f'kmap-practice-{i:02d}',nv,ones,f'Practice {i}: a {N}-variable K-map to solve',dc)
    kmap(f'kmap-practice-{i:02d}-groups',nv,ones,f'Answer to practice {i}: the {N}-variable K-map with its groups',dc,gr)
    vs=sorted(set(re.findall("'([A-D])'",str(tree))));used=[('ABCD'[:nv]).index(v) for v in vs]
    def fn(*v,ones=ones,nv=nv,used=used):
        m=sum(b<<nv-1-u for u,b in zip(used,v)); return m in ones   # letters that are not used are 0 here
    if i==8: fn=lambda a,b,c,d_:a|b&d_|b&c
    practice(0,tree,f'Answer to practice {i}: the simplified circuit',fn,f'kmap-practice-{i:02d}-answer')
# circuits 11 to 20
d=D('kmap-practice-11',330,165,'Practice 11: a 2-to-1 multiplexer with B on input 0, inverted B on input 1 and A on the select line')
P,o=mux(d,175,15,['',''],['A']);x=45;d.text(x-12,P[0][1]+5,'B',b=1)
d.wire((x,P[0][1]),P[0]);d.dot(70,P[0][1]);N_,q=d.gate('NOT',100,P[1][1]);d.wire((70,P[0][1]),(70,P[1][1]),N_[0]);d.wire(q,P[1]);d.wire(o,(290,o[1]));d.out('F',290,o[1])
practice(0,('XOR',('XOR','A','B'),'C'),'Practice 12: two XOR gates in a row',lambda a,b,c:a^b^c,'kmap-practice-12')
decoder('kmap-practice-13',2,[0,3],'OR','Practice 13: a 2-to-4 decoder; outputs 0 and 3 feed an OR gate')
practice(0,('AND',('XNOR','A','C'),('XNOR','B','D')),'Practice 14: two XNOR gates feed an AND gate',lambda a,b,c,e:a==c and b==e,'kmap-practice-14')
d=D('kmap-practice-15',300,150,'Practice 15: a full adder whose carry input is the constant 1')
d.box(100,20,100,110,'Full adder',size=14)
for t,y in(('A',42),('B',75),('1',108)): d.inp(t,56,y);d.wire((56,y),(100,y))
d.text(106,125,'Cin','start',size=12)
for t,y in(('S',50),('Cout',100)): d.wire((200,y),(240,y));d.out(t,240,y)
d=D('kmap-practice-16',440,215,'Practice 16: a 2-to-1 multiplexer feeds input 1 of a second one')
P,o=mux(d,75,70,['C','1'],['B']);Q,q=mux(d,260,30,['0',''],['A'],h=120);d.wire(o,(200,o[1]),(200,Q[1][1]),Q[1]);d.wire(q,(375,q[1]));d.out('F',375,q[1])
d=D('kmap-practice-17',270,220,'Practice 17: a 4-to-1 multiplexer with 0, C, C and 1 on its inputs and A, B on the select lines')
P,o=mux(d,80,10,['0','C','C','1'],['A','B']);d.wire(o,(200,o[1]));d.out('F',200,o[1])
decoder('kmap-practice-18',3,[0,7],'NOR','Practice 18: a 3-to-8 decoder; outputs 0 and 7 feed a NOR gate')
practice(0,('OR',('AND','A',n('C')),('AND',('XNOR','A','C'),'B',n('D'))),'Practice 19: an XNOR gate, two AND gates and an OR gate',lambda a,b,c,e:2*a+b>2*c+e,'kmap-practice-19')
