# The 20 practice circuits of "Logic gates and Boolean algebra".
# A circuit is a tree: ('NOR','A',('NOT','B')). Each letter keeps its own row, so gates never overlap.
def practice(num,tree,alt,fn,name=None):
    leaves=[];rows={};cols={}
    isg=lambda t:isinstance(t,tuple)
    big=lambda t:isg(t) and t[0]!='NOT'
    def depth(t): return 0 if not isg(t) else 1+max(depth(c) for c in t[1:])
    y=[0]
    def place(t,path):
        cols[path]=depth(t)
        if not isg(t): leaves.append((path,t));rows[path]=y[0];return
        k=t[1:]
        for i,c in enumerate(k):
            if i: y[0]+=40 if big(k[i-1]) or big(c) else 34 if isg(k[i-1]) or isg(c) else 18 if len(k)<3 else 16
            place(c,path+(i,))
        rows[path]=(rows[path+(0,)]+rows[path+(len(k)-1,)])/2
    place(tree,())
    names=sorted({n for _,n in leaves});rail=len(leaves)>len(names)
    top=58 if rail else 42;x0=(40+25*len(names)+18) if rail else 78
    X=lambda p:x0+(cols[p]-1)*82
    W=X(())+53+62;H=top+y[0]+36
    d=D(name or f'practice-circuit-{num:02d}',int(W),int(H),alt if name else f'Practice circuit {num}: {alt}')
    rx={n:30+25*i for i,n in enumerate(names)}
    if rail:
        for n in names:
            ys=[top+rows[p] for p,m in leaves if m==n]
            d.text(rx[n],18,n,b=1);d.io.setdefault('in',{})[n]=(rx[n],24);d.wire((rx[n],24),(rx[n],max(ys)))
    def draw(t,path):
        yy=top+rows[path]
        if not isg(t):
            if rail: d.dot(rx[t],yy);return (rx[t],yy)
            d.inp(t,34,yy);return (34,yy)
        ends=[draw(c,path+(i,)) for i,c in enumerate(t[1:])];x=X(path)
        if t[0]=='NOT': P,o=d.gate('NOT',x,yy)
        else:
            h=max(36,16*len(ends));P,o=d.gate(t[0],x,yy-h/2,len(ends))
            d.text(x+23,yy-h/2-5,t[0],size=12,c=ROSE,b=1)
        for e,p in zip(ends,P):
            if abs(e[1]-p[1])<.01: d.wire(e,p)
            else: d.wire(e,(x-14,e[1]),(x-14,p[1]),p)
        return o
    o=draw(tree,());d.wire(o,(o[0]+30,o[1]));d.out('F',o[0]+30,o[1])
    chk(d,names,lambda *v:dict(F=int(bool(fn(*v)))))
def n(t): return ('NOT',t)
practice(1,n(('NOR','A','B')),'a NOR gate followed by a NOT gate',lambda a,b:a|b)
practice(2,('NOR',n('A'),n('B')),'two NOT gates feed a NOR gate',lambda a,b:a&b)
practice(3,('NAND',n('A'),n('B')),'two NOT gates feed a NAND gate',lambda a,b:a|b)
practice(4,('NAND','A',n('B')),'A and inverted B feed a NAND gate',lambda a,b:(1-a)|b)
practice(5,('OR',('NOR','A','B'),('NOR','A',n('B'))),'two NOR gates feed an OR gate',lambda a,b:1-a)
practice(6,('OR',('AND','A','B'),('AND','A',n('B'))),'two AND gates feed an OR gate',lambda a,b:a)
practice(7,('AND',('OR','A','B'),('OR','A',n('B'))),'two OR gates feed an AND gate',lambda a,b:a)
practice(8,('NOR',('NAND','A','B'),'C'),'a NAND gate and C feed a NOR gate',lambda a,b,c:a&b&(1-c))
practice(9,('NOR',('NOR','A','B'),('NOR','A','C')),'two NOR gates feed a third NOR gate',lambda a,b,c:a|b&c)
# 10: a multiplexer is a block, not a gate
d=D('practice-circuit-10',270,170,'Practice circuit 10: a 2-to-1 multiplexer with B on input 0, the constant 1 on input 1 and A on the select line')
d.path('M110 20L170 44V96L110 120Z',fill=TINT)
for t,yy,l in(('I₀',45,'B'),('I₁',95,'1')):d.inp(l,60,yy);d.wire((60,yy),(110,yy));d.text(117,yy+5,t,'start',size=14)
d.text(151,75,'MUX',size=12,c=ROSE,b=1)
d.wire((170,70),(215,70));d.out('F',215,70);d.wire((140,146),(140,108));d.text(140,163,'A (select)',b=1)
practice(11,('OR',('XOR','A','B'),('AND','A','B')),'an XOR gate and an AND gate feed an OR gate',lambda a,b:a|b)
practice(12,('OR',('AND','A',('OR',n('A'),'B')),('AND','A',n('B'))),'an OR gate and two AND gates feed a last OR gate',lambda a,b:a)
practice(13,('XOR',n('A'),'B'),'inverted A and B feed an XOR gate',lambda a,b:a==b)
practice(14,('XOR','A',('AND','A','B')),'A and an AND gate feed an XOR gate',lambda a,b:a&(1-b))
practice(15,('NAND',('NAND','A','B'),('NAND',n('A'),n('B'))),'two NAND gates feed a third NAND gate',lambda a,b:a==b)
practice(16,('AND',('OR',n('A'),'B'),('OR','A',n('B'))),'two OR gates feed an AND gate',lambda a,b:a==b)
practice(17,('OR',('AND','A','B'),('AND',n('A'),'C'),('AND','B','C')),'three AND gates feed an OR gate',lambda a,b,c:b if a else c)
practice(18,('AND',('OR','A','B'),('OR',n('A'),'C')),'two OR gates feed an AND gate',lambda a,b,c:c if a else b)
practice(19,('OR',('AND','A','B','C'),('AND','A','B',n('C')),('AND','A',n('B'),'C')),'three 3-input AND gates feed an OR gate',lambda a,b,c:a&(b|c))
practice(20,('NAND',('NOR',('NOR','A','B'),('NOR','A','C')),n('C')),'three NOR gates and a NOT gate feed a NAND gate',lambda a,b,c:(1-a)|c)
