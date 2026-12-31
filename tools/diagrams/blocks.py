# Adders, subtractors, demultiplexer, decoders and encoders for "K-maps and combinational circuits"
SUB='₀₁₂₃₄₅₆₇'
for name,box,c,out,last,alt in(('binary-adder-4-bit','FA','C','S','carry out','4-bit binary adder: four full adders in a row, each carry goes to the next adder on the left'),('binary-subtractor-4-bit','FS','B','D','borrow out','4-bit binary subtractor: four full subtractors in a row, each borrow goes to the next one on the left')):
    d=D(name,470,190,alt);X=[365,265,165,65];k='Z' if box=='FS' else 'C'
    for i,x in enumerate(X):
        d.box(x,70,62,50,box)
        for q,t in((14,'A'),(48,'B')):d.text(x+q,28,t+SUB[i],b=1);d.line((x+q,35),(x+q,70),arrow=1)
        d.line((x+31,120),(x+31,150),arrow=1);d.text(x+31,170,out+SUB[i],b=1)
        if i<3:d.line((x,95),(x-38,95),arrow=1);d.text(x-19,87,k+SUB[i+1],size=13,c=ROSE,b=1)
    d.line((450,95),(427,95),arrow=1);d.text(456,100,'0','start',b=1)
    d.line((65,95),(35,95),arrow=1);d.text(18,100,k+SUB[4],b=1,c=ROSE);d.text(8,138,last,'start',size=12)
def rails(d,ins,ybot,ynot=38):
    """ins: name, label, x of the plain rail, x of the inverted rail (or None)"""
    for nm,t,x,xn in ins:
        d.text(x,14,t,b=1);d.io.setdefault('in',{})[nm]=(x,20);d.wire((x,20),(x,ybot))
        if xn:
            d.dot(x,ynot);N,o=d.gate('NOT',x+14,ynot);d.wire((x,ynot),N[0]);d.wire(o,(xn,ynot),(xn,ybot));d.text(xn,ynot-8,t+'′',b=1)
# 1-to-4 demultiplexer
d=D('demux-1-to-4',400,310,'1-to-4 demultiplexer: the data line D goes to four 3-input AND gates, and S1 and S0 open one of them')
rails(d,[('D','D',30,None),('S1','S₁',65,132),('S0','S₀',165,232)],275)
for i in range(4):
    P,o=d.gate('AND',270,56+58*i,3)
    for p,x in zip(P,(30,65 if i&2 else 132,165 if i&1 else 232)):d.dot(x,p[1]);d.wire((x,p[1]),p)
    d.wire(o,(350,o[1]));d.out(f'Y{i}',350,o[1],'Y'+SUB[i])
for v,a,b in product((0,1),repeat=3):assert d.sim(dict(D=v,S1=a,S0=b))=={f'Y{i}':int(v and 2*a+b==i) for i in range(4)}
# 3-to-8 decoder
d=D('decoder-3-to-8',440,530,'3-to-8 decoder: three NOT gates and eight 3-input AND gates, one for each input pattern')
rails(d,[('A','A',30,97),('B','B',125,192),('C','C',220,287)],510)
for i in range(8):
    P,o=d.gate('AND',320,54+57*i,3)
    for p,(x,xn),b in zip(P,((30,97),(125,192),(220,287)),(i>>2&1,i>>1&1,i&1)):X=x if b else xn;d.dot(X,p[1]);d.wire((X,p[1]),p)
    d.wire(o,(395,o[1]));d.out(f'D{i}',395,o[1],'D'+SUB[i])
chk(d,'ABC',lambda a,b,c:{f'D{i}':int(4*a+2*b+c==i) for i in range(8)})
# 8-to-3 encoder
d=D('encoder-8-to-3',410,300,'8-to-3 encoder: three 4-input OR gates; Y2 takes lines 4 to 7, Y1 takes 2, 3, 6, 7 and Y0 takes 1, 3, 5, 7')
rails(d,[(f'D{i}','D'+SUB[i],25+30*i,None) for i in range(1,8)],275)
d.text(25,14,'D₀',b=1);d.line((25,20),(25,60),dash='4 4')
for g,bit in enumerate((2,1,0)):
    P,o=d.gate('OR',275,42+82*g,4)
    for p,i in zip(P,[i for i in range(8) if i>>bit&1]):d.dot(25+30*i,p[1]);d.wire((25+30*i,p[1]),p)
    d.wire(o,(360,o[1]));d.out(f'Y{bit}',360,o[1],'Y'+SUB[bit])
for i in range(1,8):assert d.sim({f'D{j}':int(i==j) for j in range(1,8)})=={f'Y{b}':i>>b&1 for b in range(3)}
# 4-to-2 priority encoder
d=D('priority-encoder-4-to-2',410,275,'4-to-2 priority encoder: Y1 is D3 or D2, Y0 is D3 or D1 with D2 inverted, and V is the OR of all four lines')
rails(d,[(f'D{i}','D'+SUB[i],120-30*i,None) for i in range(4)],255)
T=lambda i,p:(d.dot(120-30*i,p[1]),d.wire((120-30*i,p[1]),p))
O1,o1=d.gate('OR',290,40);T(3,O1[0]);T(2,O1[1])
O2,o2=d.gate('OR',290,103);A_,a=d.gate('AND',205,133);T(3,O2[0]);T(1,A_[0]);N,q=d.gate('NOT',150,A_[1][1]);T(2,N[0]);d.wire(q,A_[1]);d.wire(a,(272,a[1]),(272,O2[1][1]),O2[1])
O3,o3=d.gate('OR',290,185,4)
for i,p in zip((3,2,1,0),O3):T(i,p)
for nm,o,t in(('Y1',o1,'Y₁'),('Y0',o2,'Y₀'),('V',o3,'V')):d.wire(o,(365,o[1]));d.out(nm,365,o[1],t)
for t in product((0,1),repeat=4):
    r=d.sim({f'D{i}':v for i,v in enumerate(t)});hi=max([i for i in range(4) if t[i]],default=0);assert r==dict(Y1=hi>>1,Y0=hi&1,V=int(any(t))),(t,r)
