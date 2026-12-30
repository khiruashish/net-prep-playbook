import math
from html import escape
INK='#1c2552';ROSE='#b02a69';TINT='#fdf3f7';BLUE='#e9ecf8';GREEN='#17734a'
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','assets','diagrams','')
class D:
    all=[]
    def __init__(s,name,w,h,alt):
        s.n,s.w,s.h,s.alt=name,w,h,alt;s.b=[];s.wires=[];s.dots=[];s.g=[];s.io={};D.all.append(s)
    def raw(s,x): s.b.append(x)
    def text(s,x,y,t,a='middle',size=15,c=INK,b=0,i=0):
        s.raw(f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" font-size="{size}" fill="{c}"'+(' font-weight="600"' if b else '')+(' font-style="italic"' if i else '')+f'>{escape(str(t))}</text>')
    def path(s,d,c=INK,w=2,fill='none',dash=0,arrow=0):
        s.raw(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#a)"' if arrow and c==INK else ' marker-end="url(#r)"' if arrow else '')+'/>')
    def line(s,*p,**k): s.path('M'+'L'.join(f'{x:g} {y:g}' for x,y in p),**k)
    def wire(s,*p,**k): s.wires.append(list(p));s.line(*p,**k)
    def dot(s,x,y,r=3.5,c=INK): s.dots.append((x,y));s.raw(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{c}"/>')
    def circ(s,x,y,r,fill='#fff',c=INK,w=2,o=1): s.raw(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"'+(f' fill-opacity="{o}"' if o<1 else '')+'/>')
    def box(s,x,y,w,h,t='',sub='',fill=TINT,c=INK,size=15,b=1,dash=0):
        s.raw(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="{c}" stroke-width="1.8"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
        if t!='': s.text(x+w/2,y+h/2+(5 if not sub else -2),t,b=b,size=size)
        if sub: s.text(x+w/2,y+h/2+15,sub,size=size-2)
    def inp(s,n,x,y,t=None): s.io.setdefault('in',{})[n]=(x,y);s.text(x-7,y+5,t or n,'end',b=1)
    def out(s,n,x,y,t=None): s.io.setdefault('out',{})[n]=(x,y);s.text(x+7,y+5,t or n,'start',b=1)
    def gate(s,k,x,y,n=2,h=None):
        """input pins on the left edge x; returns ([pins],out)"""
        h=h or max(36,16*n); m=y+h/2; inv=k in('NAND','NOR','XNOR','NOT')
        P=[(x,y+h*(i+.5)/n) for i in range(n)]; w=44
        if k=='NOT': h=30;m=y;P=[(x,y)];w=28;s.path(f'M{x} {y-14}L{x+28} {y}L{x} {y+14}Z',fill=TINT)
        elif k in('AND','NAND'): s.path(f'M{x} {y}H{x+w-h/2 if h<=60 else x+16}A{h/2 if h<=60 else 28} {h/2} 0 0 1 {x+w-h/2 if h<=60 else x+16} {y+h}H{x}Z',fill=TINT)
        else:
            for p in P: 
                t=(p[1]-y)/h; s.line(p,(x+(10 if k=='OR' or k=='NOR' else 5)*4*t*(1-t)*.75+(0),p[1]))
            o=6 if k in('XOR','XNOR') else 0
            s.path(f'M{x+o} {y}Q{x+w*.62} {y} {x+w} {m}Q{x+w*.62} {y+h} {x+o} {y+h}Q{x+o+16} {m} {x+o} {y}Z',fill=TINT)
            if o: s.path(f'M{x} {y}Q{x+16} {m} {x} {y+h}')
        e=x+w
        if inv: s.circ(e+4.5,m,4.5);e+=9
        s.g.append((k,P,(e,m)));return P,(e,m)
    def save(s):
        o=f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{escape(s.alt)}" font-family="\'Source Sans 3\',\'Segoe UI\',Roboto,Helvetica,Arial,sans-serif"><defs>'
        for i,c in(('a',INK),('r',ROSE)): o+=f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="{c}"/></marker>'
        open(OUT+s.n+'.svg','w').write(o+f'</defs><rect width="100%" height="100%" fill="#fff"/>'+''.join(s.b)+'</svg>\n')
    # ---- check the drawing by following its wires
    def sim(s,vals):
        R=lambda p:(round(p[0],1),round(p[1],1)); par={}
        def f(a):
            par.setdefault(a,a)
            while par[a]!=a:a=par[a]
            return a
        def u(a,b): par[f(a)]=f(b)
        for w in s.wires:
            for a,b in zip(w,w[1:]): u(R(a),R(b))
        def on(p,w):
            return any(min(a[0],b[0])-.6<=p[0]<=max(a[0],b[0])+.6 and min(a[1],b[1])-.6<=p[1]<=max(a[1],b[1])+.6 and abs((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))<30 for a,b in zip(w,w[1:]))
        for d in s.dots:
            for w in s.wires:
                if on(d,w): u(R(d),R(w[0]))
        v={}
        for n,p in s.io['in'].items():
            if n in('0','1'): v[f(R(p))]=int(n)
            else: v[f(R(p))]=vals[n]
        F=dict(AND=all,OR=any,NAND=lambda q:not all(q),NOR=lambda q:not any(q),XOR=lambda q:sum(q)%2,XNOR=lambda q:1-sum(q)%2,NOT=lambda q:not q[0])
        for _ in range(12):
            for k,P,o in s.g:
                q=[v.get(f(R(p))) for p in P]
                if None in q:
                    if 1 in q and k in('OR','NOR'): q=[1]
                    elif 0 in q and k in('AND','NAND'): q=[0]
                    else: continue
                x=int(F[k](q)); z=f(R(o)); v[z]=x
        for k,P,o in s.g:
            for p in P: assert f(R(p)) in v,(s.n,k,'pin not wired',p)
        return {n:v[f(R(p))] for n,p in s.io['out'].items()}
