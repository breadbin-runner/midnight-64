"""Looping native-resolution river, snowfall and pyrotechnics."""
from math import sin, cos, tau, exp, pi
import random
import winter as w
from winter import K,W,RED,C,P,G,B,Y,O,N,S,D,M,L,A,H,dot,box,shine,oval

shells=[
# x, y, radius, colour sequence, rays, drift, burst time, life, falling willow
(35,42,37,(W,Y,O,Y),49,3,.82,.59,True),
(132,36,29,(W,Y,O,S),42,-3,.88,.48,True),
(78,60,25,(W,S,P,S),36,2,.92,.39,False),
(96,19,15,(W,C,A,B),22,-2,.81,.38,False),
(10,66,15,(W,S,P,S),22,1,.08,.36,False),
(149,66,16,(W,C,A,B),23,-1,.115,.35,False),
(57,29,25,(W,C,A,C),36,-3,.23,.47,False),
(115,37,29,(W,S,P,S),36,2,.30,.48,True),
(24,49,26,(W,S,P,S),41,-2,.45,.42,False),
(76,38,33,(W,Y,O,Y),47,4,.52,.52,True),
(141,32,19,(W,C,A,C),28,2,.59,.35,False),
]
def launch(x,y,a,s):
    # Curved ascent with progressively decaying embers
    for j in range(28,-1,-1):
        p=(-a+j*.003)/.205
        if p<0 or p>1:continue
        X=x+s*(14*p*p+1.6*sin(p*6))
        Y0=y+(115-y)*(.50*p+.50*p*p)
        if j<12 or (j+round(a*48))%3!=1:
            dot(X,Y0,W if j<3 else Y if j<11 else O)
        if j>13 and j%2==0:
            dot(X+s*2*sin(220*p),Y0+2,O)
        if not j:shine(round(X),round(Y0),W,Y,1)
def burst(x,y,rad,cc,n,wind,phase,duration,willow,t,k):
    a=(t-phase)%1
    if a>.795 or a<.07:launch(x,y,a-1 if a>.795 else a,1 if x<80 else -1)
    if a>=duration:return
    q=a/duration
    rnd=random.Random(2741+k)
    # Position is the time integral of speed with drag and gravity.
    for j in range(n):
        angle=tau*(j+rnd.random()*.55)/n
        speed=rnd.uniform(.56,1.05)
        vx=cos(angle)*rad*speed
        vy=sin(angle)*rad*speed*1.35
        gravity=(1.68 if willow else .88)*rad*rnd.uniform(.74,1.15)
        limit=rnd.uniform(.67,1.)
        tail=rnd.uniform(.27,.53) if willow else rnd.uniform(.21,.41)
        if q>limit: continue
        def pos(p):
            frac=1-exp(-4.5*p)
            return x+vx*frac+wind*p*p*2,y+vy*frac+gravity*p*p
        # The older sparks behind each bright head turn to embers.
        for u in range(17,-1,-1):
            p=q-u*tail/17
            if p<0:continue
            if u>4 and sin(23*j+u*42.1+t*2*tau)>.7-u*.05: continue
            X,Y0=pos(p)
            if u:
                dot(X,Y0,cc[0] if u<3 and q<.41 else cc[1] if u<8 and q<.65 else cc[2] if u>13 else cc[3])
            else:
                twinkle=sin(j*88+q*48)
                c=cc[0] if twinkle>.35 and q<.7 else cc[1] if q<.82 else cc[2]
                dot(X,Y0,c)
                if j%8==0 and twinkle>.63 and .15<q<.74:
                    shine(round(X),round(Y0),cc[0],cc[1],1)
    if q<.23:shine(x,y,W,cc[1],1+round(3*(1-q/.23)))

def reflection(t,party):
    a=t*tau
    # Fixed window reflections move at different speeds across ripples.
    if party:w.fete=False
    w.water()
    if party:
        w.fete=True
        for y in range(146,200):
            for x in range(31,56):
                if w.im.getpixel((x,y)) in (W,A,C):dot(x,y,B)
    pix=w.im.load()
    for y in range(146,200):
        old=[pix[x,y] for x in range(160)]
        amp=.77+(y-146)*.053
        offset=amp*sin(a*2+y*1.4)+amp*.65*sin(a*3-y*2.7)
        for seg in range(0,160,20):
            dx=round(offset+sin(seg*.17+a+y*.31))
            for x in range(seg,seg+20):
                pix[x,y]=old[(x+dx)%160]
    if party:
        for i,(center,cy,rad,cc,n,wind,phase,duration,willow) in enumerate(shells):
            q=((t-phase)%1)/duration
            if q>=1:continue
            glow=min(1.,(1.-q)*1.45)
            r=random.Random(135+i)
            for y in range(147,200):
                width=rad*(.27+.42*q)
                dx=r.uniform(-width,width)
                value=r.random()
                if value>glow*.84:continue
                length=round(.8+5*glow*(1-abs(dx)/width))
                x=round(center+dx+2.7*sin(a*2+y*1.2)+1.55*sin(a*3-y*.57))
                box(x,y,x+length,y,cc[1 if value<.28 else 2 if value<.59 else 3])
def flakes(t):
    r=random.Random(753)
    for count,bands,brightness in [(190,3,A),(75,2,C),(44,1,W)]:
        for j in range(count//bands):
            x=r.random()*160
            y0=r.uniform(0,200)+t*(200/bands)
            # Phase-shifted duplicate layers cycle exactly after four seconds.
            for k in range(bands):
                y=(y0+k*200/bands)%200
                x2=(x+sin(t*tau+j*.62)*2.8+1.6*sin(t*tau*2+j*2.87)+y*.094+3*sin(y*.074))%160
                if 99<x2<112 and 76<y<90:continue
                dot(x2,y,brightness)
                if bands==1 and j%3==0:dot(x2,y-1,C)
def render(name,t):
    t%=1
    party=name=='winter2'
    w.init(2 if party else 1)
    w.sky()
    if party:
        for j,s in enumerate(shells):burst(*s,t,j)
    else:
        for j,(x,y) in enumerate([(68,17),(14,39),(131,39),(90,13),(81,51),(119,24)]):
            s=sin(t*tau*2+j*1.89)
            if s>.5:shine(x,y,W,C,2)
            elif s<-.60:shine(x,y,C,A,1)
    w.mountains()
    w.town()
    reflection(t,party)
    w.snowbank()
    if not party:
        flakes(t)
    return w.im
