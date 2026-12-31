# Pictures of the types of computer (own drawings). Each art_ function fills a 320 by 180 space.
SCR='#dfe6fb';GREY='#c9cee0';DARK='#39426f'
def rr(d,x,y,w,h,f='#fff',r=5,c=INK,sw=2): d.raw(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>')
def person(d,x,y,h):   # feet at (x, y); shows the real size of the machine
    k=h/100;d.raw(f'<g transform="translate({x:g} {y:g}) scale({k:g})" fill="{ROSE}"><circle cx="0" cy="-90" r="10"/><path d="M-13 -76H13Q18 -76 18 -70V-38H11V0H2V-34H-2V0H-11V-38H-18V-70Q-18 -76 -13 -76Z"/></g>')
def leds(d,x,y,n,st=9,r=2.2):
    for i in range(n): d.raw(f'<circle cx="{x+st*i:g}" cy="{y:g}" r="{r}" fill="{(GREEN,ROSE,GREEN)[i%3]}"/>')
def tower(d,x,y,w,h):
    rr(d,x,y,w,h,BLUE);rr(d,x+7,y+10,w-14,9,'#fff',2,sw=1.3);rr(d,x+7,y+24,w-14,9,'#fff',2,sw=1.3);d.circ(x+w/2,y+h-18,5,fill='#fff',w=1.5);leds(d,x+w/2-4,y+h-34,2)
def monitor(d,x,y,w,h,fill=SCR):
    rr(d,x,y,w,h,DARK);d.raw(f'<rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" fill="{fill}"/>');d.path(f'M{x+w/2-9} {y+h}V{y+h+13}H{x+w/2-28}V{y+h+18}H{x+w/2+28}V{y+h+13}H{x+w/2+9}V{y+h}Z',fill=GREY)
def keyboard(d,x,y,w):
    d.path(f'M{x+8} {y}H{x+w-8}L{x+w} {y+20}H{x}Z',fill='#fff')
    for j in(6,12): d.line((x+10-j/2,y+j),(x+w-10+j/2,y+j),w=1.6,dash='7 3')
def laptop(d,x,y,w,h):
    rr(d,x,y,w,h,DARK);d.raw(f'<rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" fill="{SCR}"/>');d.path(f'M{x} {y+h}H{x+w}L{x+w+16} {y+h+20}H{x-16}Z',fill=GREY);d.line((x+4,y+h+8),(x+w-4,y+h+8),w=1.6,dash='6 3')
def art_desktop(d): tower(d,30,25,52,120);monitor(d,100,22,140,92);keyboard(d,102,145,132);d.raw(f'<ellipse cx="262" cy="154" rx="9" ry="13" fill="#fff" stroke="{INK}" stroke-width="2"/>');d.line((262,141),(262,150),w=1.5)
def art_micro(d):
    tower(d,6,38,34,88);monitor(d,46,34,92,64);keyboard(d,48,122,88);laptop(d,168,48,74,50)
    rr(d,262,36,32,46,DARK,4);d.raw(f'<rect x="266" y="41" width="24" height="34" fill="{SCR}"/>');rr(d,270,98,19,36,DARK,4);d.raw(f'<rect x="272.500" y="102" width="14" height="26" fill="{SCR}"/>')
    for x,y,t in((70,164,'Desktop'),(205,140,'Laptop'),(278,30,'Tablet'),(279,150,'Phone')): d.text(x,y,t,size=12,b=1)
def art_workstation(d):
    tower(d,14,14,60,132);monitor(d,88,24,108,80);monitor(d,204,24,108,80);keyboard(d,130,140,120)
    p=[(120,55),(148,43),(170,55),(142,69)];d.line(*p,p[0],c=ROSE);d.line((120,55),(120,78),(142,92),(142,69),c=ROSE);d.line((142,92),(170,78),(170,55),c=ROSE)
    d.path('M216 92L236 60L252 76L272 44L298 66',c=GREEN);d.line((216,94),(300,94),w=1.5)
def rack(d,x,y,w,h,n,f='#fff'):
    rr(d,x,y,w,h,DARK,3);s=(h-10)/n
    for i in range(n): rr(d,x+5,y+5+s*i+1.5,w-10,s-3,f,2,sw=1);leds(d,x+11,y+5+s*(i+.5),2,7,1.8);d.line((x+28,y+5+s*(i+.5)),(x+w-12,y+5+s*(i+.5)),w=1.5,c=GREY)
def art_server(d):
    for i in range(3): rack(d,28+68*i,14,60,150,9)
    person(d,266,164,120)
def art_mini(d):
    rr(d,60,22,92,142,BLUE,3);rr(d,68,30,76,40,DARK,2)
    for j in(39,50): leds(d,76,j,8,8.6,2.3)
    for i in range(9): d.line((75+8*i,59),(75+8*i,66),c='#fff',w=3)
    d.circ(90,98,18,fill='#fff');d.circ(90,98,4,fill=INK)
    for y in(84,96,108): rr(d,116,y,28,7,'#fff',2,sw=1.3)
    for y in(134,143,152): d.line((72,y),(140,y),c=GREY,w=3)
    rr(d,172,100,66,28,'#fff',3);d.path('M180 100V84H230V100',fill='#fff');d.line((186,90),(224,90),w=1.3);d.line((180,120),(230,120),w=2,dash='5 3');d.line((180,128),(180,164));d.line((230,128),(230,164));person(d,276,164,122)
def art_mainframe(d):
    for i in range(4):
        x=14+56*i;rr(d,x,18,54,146,BLUE if i%2 else '#fff',2);d.line((x+42,80),(x+42,102),w=3)
        for y in(30,37,44,51): d.line((x+8,y),(x+34,y),c=GREY,w=2.5)
        leds(d,x+10,64,3)
    rr(d,30,82,20,24,SCR,2,sw=1.5);person(d,272,164,112)
def art_super(d):
    for r,(y,h,k) in enumerate(((22,54,'#fff'),(52,70,BLUE),(88,76,DARK))):
        x0=(46,26,6)[r];w=(22,25,28)[r]
        for i in range(9): rr(d,x0+w*i,y,w,h,k,1,sw=1.5);leds(d,x0+w*i+7,y+10,2,8,1.8);d.line((x0+w*i+6,y+20),(x0+w*i+w-6,y+20),c=GREY,w=2)
        if r==2: d.path(f'M{x0} 140Q{x0+w*4.5} 108 {x0+w*9} 140',c='#fbd9e6',w=5)
    person(d,288,164,62)
def art_embedded(d):
    rr(d,34,14,112,150,'#fff',6);d.line((34,44),(146,44));d.circ(54,29,7,fill=GREY);rr(d,96,22,40,14,DARK,2,sw=1);leds(d,72,29,2);d.circ(90,102,42,fill=GREY);d.circ(90,102,31,fill=SCR);d.path('M62 108Q76 96 90 108T118 108',c=ROSE)
    d.line((136,29),(196,62),c=ROSE,dash='5 4');rr(d,206,50,70,70,DARK,4)
    for i in range(5):
        q=60+12.5*i
        for a,b in(((194,q),(206,q)),((276,q),(288,q)),((156+q,38),(156+q,50)),((156+q,120),(156+q,132))): d.line(a,b)
    d.text(241,82,'Chip',c='#fff',b=1);d.text(241,100,'inside',c='#fff',size=13)
def dial(d,cx,cy,r,deg):
    d.circ(cx,cy,r,fill='#fff');
    for a in range(-210,31,30): c,s_=math.cos(math.radians(a)),math.sin(math.radians(a));d.line((cx+c*(r-5),cy+s_*(r-5)),(cx+c*(r-15),cy+s_*(r-15)),w=2)
    a=math.radians(deg);d.line((cx,cy),(cx+math.cos(a)*(r-14),cy+math.sin(a)*(r-14)),c=ROSE,w=4);d.circ(cx,cy,6,fill=INK)
def art_analog(d):
    dial(d,86,84,62,-60);d.text(86,128,'km/h',size=13)
    rr(d,186,16,16,112,'#fff',8);d.circ(194,136,16,fill=ROSE);d.raw(f'<rect x="190" y="58" width="8" height="70" fill="{ROSE}"/>')
    for i in range(7): d.line((206,26+14*i),(214,26+14*i),w=1.6)
    d.path('M232 84C244 34 256 34 266 84S288 134 300 84',c=ROSE,w=3);d.text(266,164,'Smooth signal',size=12,b=1);d.text(194,170,'°C',size=13)
def art_digital(d):
    rr(d,30,12,96,154,BLUE,8);rr(d,40,22,76,30,DARK,3);d.text(110,44,'1024','end',c='#fff',b=1,size=20)
    for j in range(4):
        for i in range(4): rr(d,41+19.5*i,62+25*j,16,18,'#fff' if i<3 else '#fbd9e6',3,sw=1.3)
    b='0110100';x=164;p=[]
    for i,v in enumerate(b): y=60 if v=='1' else 100;p+=[(x+19*i,y),(x+19*i+19,y)];d.text(x+19*i+9.5,130,v,b=1)
    d.line(*p,c=ROSE,w=3);d.text(230,164,'Only 0 and 1',size=12,b=1)
def art_hybrid(d):
    rr(d,18,16,176,122,DARK,8);d.raw(f'<rect x="28" y="26" width="112" height="102" fill="#fff"/><rect x="146" y="26" width="38" height="102" fill="{SCR}"/>')
    d.path('M32 66H52L57 58L62 66L68 72L75 36L83 86L89 66H106L111 58L116 66H136',c=ROSE,w=2.5);d.path('M32 108Q42 92 52 108T72 108T92 108T112 108T132 108',c=GREEN,w=2.5)
    d.text(165,60,'72',b=1,size=22);d.text(165,76,'beats',size=11);d.text(165,108,'36.8',b=1,size=15);d.text(165,121,'°C',size=11)
    d.path('M194 84H222Q236 84 236 100V136',w=3);d.path('M222 136H250L244 152H228Z',fill=GREY);d.text(106,160,'Smooth wave and exact number',size=12,b=1);d.text(254,34,'Measures',size=13,b=1,c=ROSE);d.text(254,51,'and',size=13);d.text(254,68,'calculates',size=13,b=1,c=ROSE)
def art_general(d):
    laptop(d,70,14,180,116)
    for i,(t,k) in enumerate((('Write','#fbd9e6'),('Sums','#fff'),('Web','#fbd9e6'),('Film','#fff'),('Game','#fbd9e6'),('Mail','#fff'))): d.box(84+52*(i%3),30+42*(i//3),46,34,t,fill=k,size=13)
def art_special(d):
    rr(d,92,10,136,156,BLUE,6);d.box(104,20,112,20,'CASH',fill=DARK,size=13);d.raw('<text x="160" y="35" text-anchor="middle" font-size="13" font-weight="600" fill="#fff">CASH</text>')
    rr(d,106,48,66,46,SCR,3);d.text(139,76,'PIN ****',size=13,b=1);rr(d,182,50,34,8,DARK,2,sw=1)
    for j in range(3):
        for i in range(3): rr(d,182+12*i,66+10*j,9,7,'#fff',1,sw=1)
    rr(d,108,112,104,14,DARK,2);d.path('M124 120H196V146H124Z',fill='#dff2e8',c=GREEN);d.text(160,138,'₹ 500',size=13,b=1,c=GREEN)
ART=[('analog','Analog computer: a needle speedometer, a thermometer and a smooth signal'),('digital','Digital computer: a calculator, and a signal that is only 0 or 1'),('hybrid','Hybrid computer: a hospital patient monitor that shows a smooth heartbeat wave and exact numbers'),
('micro','Microcomputers: a desktop, a laptop, a tablet and a phone'),('mini','Minicomputer: one cabinet with lights, switches and tape reels, beside a person'),('mainframe','Mainframe: a row of tall cabinets beside a person'),('super','Supercomputer: many rows of cabinets that fill a hall; a person looks small beside them'),
('workstation','Workstation: a strong tower with two screens showing a 3D shape and a graph'),('server','Servers: racks of many thin computers beside a person'),('embedded','Embedded computer: a small chip inside a washing machine'),('general','General-purpose computer: one laptop that runs many different programs'),('special','Special-purpose computer: a cash machine')]
for k,alt in ART: d=D('computer-'+k,320,180,alt);globals()['art_'+k](d)
# all types on one sheet
d=D('computer-types-sheet',500,770,'Types of computer in one picture. By working: analog, digital, hybrid. By size: micro, mini, mainframe, super. By purpose: general, special. Other names: workstation, server, embedded')
y=0
for head,row in(('By how they work',['analog','digital','hybrid']),('By size and power',['micro','mini']),('',['mainframe','super']),('By purpose',['general','special']),('Other names you will meet',['workstation','server','embedded'])):
    if head: d.raw(f'<rect x="0" y="{y}" width="500" height="26" fill="{TINT}"/>');d.text(10,y+18,head,'start',b=1,c=ROSE);y+=34
    n_=len(row);w=500/n_;k=.47 if n_==3 else .56
    for i,a in enumerate(row):
        d.raw(f'<g transform="translate({w*i+(w-320*k)/2:g} {y}) scale({k})">');globals()['art_'+a](d);d.raw('</g>');d.text(w*i+w/2,y+180*k+15,{'super':'Supercomputer','micro':'Microcomputer','mini':'Minicomputer','general':'General purpose','special':'Special purpose'}.get(a,a.capitalize()),b=1,size=14)
    y+=180*k+28
d.h=round(y)-8
