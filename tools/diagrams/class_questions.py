# Circuits for class-questions.md. practice() draws a tree of gates and checks it.
X_=lambda a,b:int(a!=b)
practice(0,('AND',('OR','A','B'),'C'),'A and B enter an OR gate; its output and C enter an AND gate',lambda A,B,C:int((A or B) and C),name='class-or-and')
practice(0,('OR',('AND','A',('NOT','B')),('AND',('NOT','A'),'B')),'Two AND gates, each with one inverted input, joined by an OR gate',X_,name='class-two-and-or')
practice(0,('OR',('AND',('NOT','A'),('NOT','B')),('AND','A','B')),'A and B go inverted into one AND gate and direct into another; an OR gate joins the two',lambda A,B:int(A==B),name='class-both-same')
practice(0,('AND',('OR','A','B'),('AND','A','B')),'A and B enter an OR gate and an AND gate; both results enter a last AND gate',lambda A,B:int(A and B),name='class-or-and-and')
practice(0,('NAND',('NAND',('NAND','A','A'),'B'),('NAND','A',('NAND','B','B'))),'Five NAND gates; two of them have joined inputs',X_,name='class-five-nand')
def chain(name,kinds,fn,alt):
    d=D(name,150+88*len(kinds),110,alt);P,o=d.gate(kinds[0],70,37)
    for n,p in zip('AB',P):d.inp(n,30,p[1]);d.wire((30,p[1]),p)
    x=70
    for k in kinds[1:]:
        x+=90
        if k=='NOT':Q,q=d.gate('NOT',x,o[1]);d.wire(o,Q[0])
        else:
            Q,q=d.gate(k,x,o[1]-18);j=x-14;d.wire(o,(j,o[1]));d.dot(j,o[1])
            for p in Q:d.wire((j,o[1]),(j,p[1]),p)
        o=q
    d.wire(o,(o[0]+28,o[1]));d.out('Y',o[0]+28,o[1])
    for a in(0,1):
        for b in(0,1):assert d.sim(dict(A=a,B=b))=={'Y':fn(a,b)},name
chain('class-nand-nand',['NAND','NAND'],lambda a,b:a&b,'A NAND gate followed by a NAND gate with joined inputs')
chain('class-nor-nor',['NOR','NOR'],lambda a,b:a|b,'A NOR gate followed by a NOR gate with joined inputs')
chain('class-nor-nand-not',['NOR','NAND','NOT'],lambda a,b:1-(a|b),'A NOR gate, then a NAND gate with joined inputs, then a NOT gate')
d=D('class-waves',430,235,'Waves in six equal steps: A = 1 0 0 1 1 0, B = 1 0 1 0 1 0, Y = 0 1 1 1 0 1')
_w=dict(A=[1,0,0,1,1,0],B=[1,0,1,0,1,0],Y=[0,1,1,1,0,1]);assert all(y==1-(a&b) for a,b,y in zip(*_w.values()))
for i in range(1,6):d.line((50+58*i,18),(50+58*i,218),c='#c3c8dc',w=1.2,dash='4 4')
for r,(n,b) in enumerate(_w.items()):
    y=60+70*r;c=ROSE if n=='Y' else INK;d.text(38,y-12,n,'end',b=1,c=c);wave(d,50,y,36,b,58,c=c,w=2.6)
    for i,v in enumerate(b):d.text(79+58*i,y+(-42 if v else -6),v,size=13)
d=D('class-device',330,215,'A chip with one data input D, select inputs S0 and S1, an enable input with a small circle, and four outputs with small circles')
d.box(120,20,100,175,'')
for y,t,inv in((50,'D',0),(95,'S₀',0),(122,'S₁',0),(168,'EN′',1)):
    d.text(62,y+5,t,'end',b=1);d.line((70,y),(110 if inv else 120,y))
    if inv:d.circ(115,y,5)
for i in range(4):y=55+32*i;d.circ(225,y,5);d.line((230,y),(268,y));d.text(276,y+5,f'Y{"₀₁₂₃"[i]}′','start',b=1)
def muxbox(name,n,lines,alt):
    d=D(name,340,225,alt);d.box(105,15,130,140,f'{n} × 1','MUX')
    for y,t in((35,'I₀'),(62,'I₁'),(138,'I'+''.join('₀₁₂₃₄₅₆₇₈₉'[int(c)] for c in str(n-1)))):d.text(62,y+5,t,'end',b=1);d.line((70,y),(105,y),arrow=1)
    for y in(84,100,116):d.circ(82,y,1.6,fill=INK)
    d.line((235,85),(285,85),arrow=1);d.text(293,90,'Y','start',b=1)
    for x,t in lines:
        if t=='…':d.text(x,182,t,b=1)
        else:d.line((x,190),(x,155),arrow=1);d.text(x,210,t,b=1)
muxbox('class-mux-64',64,[(130,'S₅'),(158,'…'),(186,'S₁'),(214,'S₀')],'A 64 by 1 multiplexer with inputs I0 to I63 and selection lines S5 to S0')
muxbox('class-mux-8',8,[(135,'S₂'),(170,'S₁'),(205,'S₀')],'An 8 by 1 multiplexer with inputs I0 to I7 and selection lines S2, S1 and S0')
# the XOR made of NOR gates, without the expressions, as a question
d=D('class-three-nor',400,190,'A NOR gate for X and Y feeds two more NOR gates, one with X and one with Y; an OR gate joins them')
M,m=d.gate('NOR',95,77);U,u=d.gate('NOR',215,17);L,l=d.gate('NOR',215,137);O,o=d.gate('OR',310,77)
d.inp('X',30,U[0][1]);d.inp('Y',30,L[1][1]);d.wire((30,U[0][1]),U[0]);d.wire((30,L[1][1]),L[1])
d.dot(62,U[0][1]);d.wire((62,U[0][1]),(62,M[0][1]),M[0]);d.dot(62,L[1][1]);d.wire((62,L[1][1]),(62,M[1][1]),M[1])
d.wire(m,(185,m[1]));d.dot(185,m[1]);d.wire((185,m[1]),(185,U[1][1]),U[1]);d.wire((185,m[1]),(185,L[0][1]),L[0])
d.wire(u,(290,u[1]),(290,O[0][1]),O[0]);d.wire(l,(290,l[1]),(290,O[1][1]),O[1]);d.wire(o,(375,o[1]));d.out('F',375,o[1])
for a in(0,1):
    for b in(0,1):assert d.sim(dict(X=a,Y=b))=={'F':a^b}
