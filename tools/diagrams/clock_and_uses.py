# Clock, triggering, handshake, large multiplexers and the uses of both kinds of circuit.
SOFT='#fbd9e7'
def clk(d,x,y,h,n,half,first=0,c=INK):
    """n half periods; first = level of the first one. Returns the x of every edge."""
    wave(d,x,y,h,[(first+i)%2 for i in range(n)],half,c=c);return[x+half*i for i in range(1,n)]
# 1 clock signal
d=D('clock-signal',430,215,'Clock signal: a square wave with its rising edge, falling edge, high time, low time and period marked')
e=clk(d,50,120,60,7,50);d.text(42,66,'1','end',b=1);d.text(42,125,'0','end',b=1)
d.line((100,120),(100,60),c=ROSE,w=4);d.line((150,60),(150,120),c=ROSE,w=4)
d.text(92,42,'rising edge','middle',14,ROSE,1);d.text(182,42,'falling edge','middle',14,ROSE,1);d.line((96,46),(100,57),c=ROSE,w=1.5);d.line((165,46),(152,57),c=ROSE,w=1.5)
d.text(225,82,'high',size=13);d.text(275,112,'low',size=13)
d.line((200,120),(200,172),w=1.2,dash='4 4');d.line((300,120),(300,172),w=1.2,dash='4 4');d.line((202,160),(298,160),arrow=1);d.line((298,160),(202,160),arrow=1)
d.text(250,182,'one period T',b=1);d.text(250,204,'frequency f = 1 ÷ T',size=14)
# 2 four kinds of triggering
KIND=[('Positive level','while clock = 1'),('Negative level','while clock = 0'),('Positive edge','only at 0 → 1'),('Negative edge','only at 1 → 0')]
d=D('trigger-types',430,400,'Four kinds of triggering: positive level, negative level, positive edge and negative edge, each with the active part of the clock in pink and its symbol')
d.text(180,20,'Active part of the clock is pink',size=14);d.text(385,20,'Sign',size=14)
for k,(a,b) in enumerate(KIND):
    y=92+k*92;d.text(12,y-26,a,'start',b=1);d.text(12,y-6,b,'start',size=13)
    lv=1-k%2
    if k<2:
        for i in range(6):
            if i%2==lv: d.raw(f'<rect x="{140+32*i}" y="{y-44}" width="32" height="44" fill="{SOFT}"/>')
    ed=clk(d,140,y,44,6,32)
    if k>1:
        for i,x in enumerate(ed):
            if (i%2==0)==(k==2):
                d.line((x,y),(x,y-44),c=ROSE,w=4);d.path(f'M{x-6} {y-(16 if k==2 else 28)}L{x} {y-(28 if k==2 else 16)}L{x+6} {y-(16 if k==2 else 28)}',c=ROSE,w=3)
    d.box(372,y-52,46,58,'');s=y-23;lx=372
    if k%2: d.circ(367,s,5);lx=362
    d.line((345,s),(lx,s))
    if k>1: d.path(f'M372 {s-8}L384 {s}L372 {s+8}')
    else: d.text(388,s+5,'C',b=1)
# 3 one D, four answers (worked out by the program, then drawn)
Dw=[0,1,1,0,0,1,1,1,1,0,0,1,1,1,1,0];Cw=[0,0,1,1]*4
assert all(Dw[t]==Dw[t-1] or Cw[t]==Cw[t-1] for t in range(1,16)) # D never changes at a clock edge
def follow(kind):
    q,o=0,[]
    for t in range(16):
        c,p=Cw[t],Cw[t-1] if t else 0; old=Dw[t-1] if t else 0
        if kind==0 and c or kind==1 and not c: q=Dw[t]
        if kind==2 and c and not p or kind==3 and p and not c: q=old   # an edge copies the value just before it
        o.append(q)
    return o
TRIG=[follow(k) for k in range(4)]
d=D('trigger-outputs',430,350,'The same D and clock give four different outputs Q for positive level, negative level, positive edge and negative edge')
for i in range(1,16):
    if Cw[i]!=Cw[i-1]:d.line((120+18*i,20),(120+18*i,330),c='#c3c8dc',w=1.2,dash='4 4')
for r,(t,b,c) in enumerate([('Clock',Cw,INK),('D',Dw,INK)]+[(KIND[k][0],TRIG[k],ROSE) for k in range(4)]):
    y=52+r*55;d.text(110,y-8,t,'end',14,c,1);wave(d,120,y,28,b,18,c=c,w=2.4)
# 4 C-element
Aw=[0,1,1,1,0,0,1,0,0,1,1,0];Bw=[0,0,1,1,1,0,0,0,1,1,0,0];Yw=[];y0=0
for a,b in zip(Aw,Bw):
    y0=a if a==b else y0;Yw.append(y0)
d=D('c-element',430,235,'Muller C-element: the output becomes 1 only when A and B are both 1, becomes 0 only when both are 0, and otherwise keeps its value')
d.path('M52 72H84A34 34 0 0 1 84 140H52Z',fill=TINT);d.text(80,113,'C',size=22,b=1)
for y,t in((89,'A'),(123,'B')):d.line((24,y),(52,y));d.text(18,y+5,t,'end',b=1)
d.line((118,106),(138,106));d.text(144,111,'Y','start',b=1)
for r,(t,b,c) in enumerate((('A',Aw,INK),('B',Bw,INK),('Y',Yw,ROSE))):
    y=62+r*60;d.text(186,y-8,t,'end',b=1,c=c);wave(d,194,y,30,b,19,c=c,w=2.4)
d.text(308,222,'Y changes only when A = B',size=14,c=ROSE,b=1)
# 5 handshake
d=D('request-acknowledge',430,330,'Handshake: the sender raises Request, the receiver raises Acknowledge, then both fall again')
d.box(20,20,110,84,'Sender');d.box(300,20,110,84,'Receiver')
d.line((130,36),(300,36),w=4,arrow=0);d.text(215,29,'Data',size=14,b=1);d.line((130,64),(300,64),arrow=1);d.text(215,58,'Request',size=14,b=1);d.line((300,92),(130,92),c=ROSE,arrow=1);d.text(215,86,'Acknowledge',size=14,b=1,c=ROSE)
R=[0,1,1,0,0,0];K=[0,0,1,1,0,0]
for r,(t,b,c) in enumerate((('Request',R,INK),('Acknowledge',K,ROSE))):
    y=190+r*70;d.text(118,y-10,t,'end',14,c,1);wave(d,130,y,36,b,48,c=c,w=2.6)
for x,y,t in((178,146,'1'),(226,216,'2'),(274,146,'3'),(322,216,'4')):d.circ(x,y,9,fill='#fff',w=1.5);d.text(x,y+5,t,size=13,b=1)
d.text(215,300,'1: data is ready.  2: I have taken it.',size=14);d.text(215,320,'3: request falls.  4: acknowledge falls, ready again.',size=14)
# 6 16-to-1 multiplexer
d=D('mux-16-from-8',430,400,'16-to-1 multiplexer built from two 8-to-1 multiplexers and one 2-to-1 multiplexer; S3 chooses the half')
subs=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉');OUTP=[]
for j in(0,1):
    P,o=trap(d,90,20+175*j,90,150,'8-to-1',8,k=.12);OUTP.append(o)
    for i,p in enumerate(P):d.line((62,p[1]),p,w=1.8);d.text(56,p[1]+5,'I'+str(8*j+i).translate(subs),'end',13,b=1)
P,o=trap(d,285,125,70,115,'2-to-1',2)
d.line(OUTP[0],(230,OUTP[0][1]),(230,P[0][1]),P[0]);d.line(OUTP[1],(230,OUTP[1][1]),(230,P[1][1]),P[1])
d.line(o,(395,o[1]),arrow=1);d.text(402,o[1]+5,'Y','start',b=1)
d.text(135,366,'S₂ S₁ S₀ go to both',size=14,c=ROSE,b=1);d.text(135,386,'and pick 1 of 8',size=13);d.line((320,300),(320,232),c=ROSE,arrow=1);d.text(320,318,'S₃',c=ROSE,b=1);d.text(320,338,'picks the half',size=13)
# 7 waveform from a multiplexer
W=[1,1,0,1,0,0,1,0]
d=D('mux-waveform',430,300,'A 3-bit counter on the selection lines of an 8-to-1 multiplexer sends the stored bits 1 1 0 1 0 0 1 0 out one after another as a wave')
P,o=trap(d,110,20,100,150,'8-to-1',8,k=.12)
for i,p in enumerate(P):d.line((80,p[1]),p,w=1.8);d.text(74,p[1]+5,f'I{str(i).translate(subs)} = {W[i]}','end',13,b=1)
d.line(o,(270,o[1]),arrow=1);d.text(278,o[1]+5,'Y','start',b=1);d.box(300,130,115,48,'3-bit counter','0, 1, 2, … 7',size=14);d.line((300,154),(160,154+38),(160,166),c=ROSE,arrow=1) if 0 else d.line((357,178),(357,196),(160,196),(160,164),c=ROSE,arrow=1)
wave(d,60,262,34,W,42,c=ROSE,w=2.6);d.text(52,250,'Y','end',b=1,c=ROSE)
for i,b in enumerate(W):d.text(81+42*i,284,b,size=14,b=1)
# 8 seven-segment
d=D('seven-segment',430,215,'A decoder changes the BCD code 0101 into the seven segment lines of a display that shows 5')
for i,(t,b) in enumerate((('8',0),('4',1),('2',0),('1',1))):
    y=55+32*i;d.text(40,y+5,b,'end',b=1,c=ROSE if b else INK);d.line((48,y),(100,y),arrow=1);d.text(18,y+5,t,'end',13)
d.text(30,24,'digit 5',size=14,b=1);d.box(100,35,110,140,'Decoder','BCD to 7 lines')
SEG=dict(a=(0,0,1,0),b=(1,0,1,1),c=(1,1,1,2),d=(0,2,1,2),e=(0,1,0,2),f=(0,0,0,1),g=(0,1,1,1));lit='acdfg'
for i,k in enumerate('abcdefg'):
    y=45+20*i;on=k in lit;d.line((210,y),(262,y),c=ROSE if on else '#8a91ad',w=2.6 if on else 1.6);d.text(270,y+5,f'{k} = {int(on)}','start',14,ROSE if on else INK,1)
    x1,y1,x2,y2=SEG[k];X,Y=335,45;d.line((X+60*x1,Y+58*y1),(X+60*x2,Y+58*y2),c=ROSE if on else '#d5d9e8',w=9)
for k,x,y in(('a',365,34),('b',408,79),('c',408,137),('d',365,182),('e',322,137),('f',322,79),('g',365,95)):d.text(x,y,k,size=13)
# 9 both kinds in a CPU
d=D('cpu-both-kinds',430,300,'Inside a CPU: registers in pink are sequential, the multiplexer and the ALU in blue are combinational, and the result returns to a register at the clock')
d.box(20,70,100,50,'Registers','A, B, C, D');d.box(165,70,70,50,'MUX',fill=BLUE);d.box(280,55,90,80,'ALU',fill=BLUE)
d.line((120,95),(165,95),arrow=1);d.line((235,95),(280,95),arrow=1);d.line((370,95),(400,95),(400,195),(70,195),(70,120),arrow=1);d.text(235,188,'result goes back at the clock edge',size=14)
d.box(20,8,100,34,'Clock');d.line((70,42),(70,70),arrow=1);d.box(235,8,180,30,'Control unit',size=14);d.line((325,38),(325,55),arrow=1);d.line((235,23),(200,23),(200,70),arrow=1)
d.box(20,228,20,20);d.text(50,243,'Sequential: remembers','start',14);d.box(215,228,20,20,fill=BLUE);d.text(245,243,'Combinational: calculates','start',14);d.text(215,282,'The control unit holds both kinds',size=14)
# 10 digital clock
assert 32768==2**15
d=D('digital-clock-chain',430,255,'Digital clock: 32,768 ticks a second go through 15 flip-flops to give 1 tick a second, then counters for seconds, minutes and hours')
d.box(15,30,110,56,'Crystal','32,768 Hz',fill=BLUE);d.box(160,30,110,56,'15 flip-flops','÷ 32,768',size=14);d.box(305,30,110,56,'Seconds','mod 60')
d.line((125,58),(160,58),arrow=1);d.line((270,58),(305,58),arrow=1);d.text(287,48,'1 Hz',size=13,b=1,c=ROSE)
d.box(305,140,110,56,'Minutes','mod 60');d.box(160,140,110,56,'Hours','mod 24');d.box(15,140,110,56,'Display','with decoders',fill=BLUE)
d.line((360,86),(360,140),arrow=1);d.text(352,117,'1 a minute','end',13,ROSE,1);d.line((305,168),(270,168),arrow=1);d.line((160,168),(125,168),arrow=1);d.text(215,232,'Each counter ticks when the one before it starts again',size=14)
# 11 serial link
d=D('serial-link',430,235,'Two shift registers: the sender turns eight bits side by side into a line of bits, and the receiver puts them side by side again')
B='01000001'
for x,t in((20,'Sender'),(250,'Receiver')):
    d.text(x+80,22,t,b=1)
    for i,b in enumerate(B):d.box(x+20*i,70,20,34,b,size=14);d.line((x+10+20*i,*( (42,)[0:1])),(x+10+20*i,68),arrow=1) if x==20 else d.line((x+10+20*i,104),(x+10+20*i,132),arrow=1)
d.line((180,87),(250,87),c=ROSE,w=3,arrow=1);d.text(215,78,'1 wire',size=13,c=ROSE,b=1)
d.text(100,126,'shift register',size=14);d.text(330,60,'shift register',size=14);d.text(100,144,'8 bits go in together',size=13);d.text(330,150,'8 bits come out together',size=13)
d.text(215,186,'One bit moves at each clock tick: 8 ticks for one byte',size=14);d.text(215,210,'01000001 is the letter A in ASCII',size=14,c=ROSE,b=1)
print('trigger rows',[''.join(map(str,r)) for r in [Cw,Dw]+TRIG],'C',Yw)
