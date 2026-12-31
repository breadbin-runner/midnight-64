from c64 import new, save
from PIL import ImageDraw
import math,random
from math import sin,cos,pi,sqrt
K,W,RED,C,P,G,B,Y,O,N,S,D,M,L,A,H=range(16)
def init(mode):
    global im,d,final,fete,off
    final=mode==3
    fete=mode==2
    im=new(160,200)
    d=ImageDraw.Draw(im)
    off=33 if final else 0
    random.seed(1541)
def dot(x,y,c):
    x=round(x);y=round(y)
    if 0<=x<160 and 0<=y<200: im.putpixel((x,y),c)
def box(x,y,r,b,c):
    if r>=x and b>=y:d.rectangle((x,y,r,b),c)
def poly(p,c):d.polygon(p,c)
def line(a,b,c):d.line((a,b),c)
def oval(x,y,rx,ry,c):
    d.ellipse((round(x-rx),round(y-ry),round(x+rx),round(y+ry)),fill=c)
def shine(x,y,c=W,e=A,q=2):
    line((x-q,y),(x+q,y),e)
    line((x,y-q*2),(x,y+q*2),e)
    dot(x,y-1,c);dot(x,y,c);dot(x,y+1,c)
def sky():
    # Band of blue above the mountain silhouettes
    rain=random.Random(137)
    for x in range(160):
        for y in range(12,154+off):
            z=y-(113 if final else 60 if fete else 32)-sin(x/19)*2-sin(x/8)*1.5
            if z>=1 and (z>=24 or (x+y)%2==0 and z>rain.randint(0,12) or z>rain.randint(16,25)):dot(x,y,B)
            if z>=35 and ((x+y)%2==0 and z>rain.randint(36,52) or z>rain.randint(52,68)):dot(x,y,A)
    for i in range(120 if not final else 43):
        x=rain.randrange(160); y=rain.randrange(96+off)
        dot(x,y,rain.choice((B,B,A,A,C,W,H)))
    if not final:
        for x,y in [(68,17),(14,39),(131,39),(90,13),(81,51),(119,24)]:
            if not fete: shine(x,y,W,A if y<24 else C,1 if x!=68 else 2)
    if not fete and not final:
        # Pale full moon with clustered lunar highlands
        x,y=40,41
        for i in range(-27,28):
            for j in range(-38,39):
                dist=sqrt(i*i+(j*.74)**2)
                if dist<24 and ((i+j)%2==0 and dist<22.5 or dist<20):dot(x+i,y+j,B)
                if dist<18.5 and ((i+j)%2==0 or dist<16):dot(x+i,y+j,A)
        oval(x,y,14,20,C)
        oval(x-1,y-2,13,18,W)
        for ox,oy,r in [(3,-12,2),(4,3,3),(8,5,2),(4,7,2),(9,-6,2),(-7,8,2),(-9,6,1),(3,-3,1),(-7,-12,1),(-2,1,1)]:
            oval(x+ox,y+oy,r,r*1.35,C)
        for yy in (29,46,49,53,55,59,61,64,69):
            length=rain.randint(9,24)
            x=rain.randrange(1,21) if yy in (29,46,49,53) else rain.randrange(36,58)
            box(x,yy,x+length,yy,A if yy>46 else B)
            if yy>46:box(x+length//4,yy-1,x+length*3//4,yy-1,C if yy>55 else A)
        for x,y,l in [(71,62,20),(75,64,23),(126,51,23),(120,53,30),(10,60,16),(3,62,16)]:
            box(x,y,x+l,y,A)
            box(x+3,y-1,x+l-4,y-1,B)

def mountains():
    r=random.Random(1741)
    # Sharp moonlit ridges and dark ravines
    for peak,h,span in ((6,67,24),(26,84,20),(86,70,30),(55,78,26),(146,58,33),(19,70,35),(70,55,34),(115,77,32),(130,69,32),(161,64,27)):
        if fete:h=round(89+(h-65)*.54)
        if final:h=round(125+(h-65)*.55)
        base=116+off
        left=peak-span;right=peak+span
        ys={}
        for x in range(left,right+1):
            t=abs(x-peak)/span
            ys[x]=int(h+t*(base-h)+r.uniform(-1.3,1.3)+sin((x-peak)*.8)*1.9)
            box(x,ys[x],x,base+2,B)
        for x in range(left+1,peak+1):
            if not (fete or final):
                n=round(((x-left)/span)*21)+int(sin(x*1.1)*5)
                for k in range(n):
                    if k<=n*.7 or (x+k)%2==0:
                        dot(x,ys[x]+k,A)
                    if k<=n*.4 and x>peak-13:
                        dot(x,ys[x]+k,C)
        for x in range(left+1,peak+1):
            t=(x-left)/span
            y=ys[x]
            if t<.24:continue
            u=r.randrange(1,5)+round(t*6)
            line((x,y),(x-r.randint(2,7),y+u+4),A)
            if t>.5:
                line((x,y),(x-r.randint(0,4),y+u//2),C if not fete else A)
            if t>.82 and not fete:box(x,y,x,y+1,W)
        for x in range(peak+1,right):
            y=ys[x];ht=base-y
            if ht<0:continue
            if r.random()<.33: 
                line((x,y+1),(x+5,y+ht//2+2),K)
            if r.random()<.6 or x-peak<7:
                line((x,y),(x+r.randint(0,4),y+r.randint(0,4)),A)
        if not (fete or final):
            for a in range(3):
                x=peak-6*a-1
                y=ys[x]+8
                for c in range(3):
                    line((x+c,y+c),(x-10+c,y+23),B)
        for j in range(7):
            x=peak+r.randint(-6,4)
            y=ys[x]+r.randint(5,11)
            if x<peak+1:line((x,y),(x-r.randint(3,10),y+r.randint(5,13)),B)
    for x in range(160):
        h=round(96+sin(x/7)*4+sin(x/11)*6+off+2*r.random())
        if final:h+=3
        box(x,h,x,141+off,B)
        if x%2==0:box(x,h-2,x,h+3,B)
    for x in range(160):
        h=round(108+sin(x/9)*3+sin(x/21)*8+off+4*r.random())
        box(x,h,x,144+off,K)
        if x%2==0:box(x,h-r.randrange(1,8),x,h+3,K)
        for j in range(2):
            if r.random()<.4:dot(x,h+r.randint(1,12),r.choice((O,Y,N)))

def fir(x,y,h,near=False):
    r=random.Random(x*39+h)
    box(x,y-h,x,y,K)
    for i in range(2,h-2, max(2,h//10)):
        w=max(1,int((i**.79)*.56))
        yp=y-h+i
        for s in (-1,1):
            bot=yp+min(h-i,w+4)
            end=x+s*(w+r.randint(-1,1))
            poly([(x,yp-2),(end,bot),(x,bot-2)],K)
            if near or (h>14 and r.random()<.5):
                line((x+s,yp+2),(end,bot-1),B)
                if near and (r.random()<.75 or s==1):
                    line((x+s*max(1,w//2),yp+(bot-yp)//2),(end,bot-1),A)
                    if w>3:
                        box(end,bot-2,end+1,bot-2,C)
                        if near and w>6:
                            line((x+s*max(1,w//2),yp+(bot-yp)//2-1),(end,bot-2),C)
                            box(end-1,bot-2,end+1,bot-2,W)
def window(x,y,lit,r,h=4,w=2):
    box(x-1,y-1,x+w-1,y+h,K)
    if lit:
        box(x,y,x+w-1,y+h-1,O)
        box(x,y,x+w-1,y+max(0,h-2),r.choice([Y,Y,Y,O]))
        if h>4:box(x,y+2,x+w-1,y+2,N)
    elif h>3:box(x,y,x,y+h-3,B)
def house(x,y,w,h,kind,r):
    # Steep roofs with overhanging snow, dormers, chimneys.
    tone=r.choice((D,D,D,B,N))
    yy=y-h;peak=x+w//2
    box(x,yy,x+w,y,tone)
    box(x,yy,x+1,y,B)
    box(x+w,yy,x+w,y,K)
    box(x,yy,x+w,yy+1,K)
    rh=r.randint(6,10)
    if kind==1:
        rh+=3 
        poly([(x,yy+1),(peak,yy-rh),(x+w-1,yy+1)],tone)
        for s in (-1,1):
            for j,c in [(2,K),(1,B),(0,A),(-1,C if s==-1 else A),(-2,W if s==-1 else A)]:
                line((peak,yy-rh+j),(peak+s*(w//2+1),yy+j+1),c)
        window(peak-1,yy-4,True,r,3,2)
    else:
        poly([(x-2,yy-1),(x+1,yy-rh),(x+w-3,yy-rh),(x+w,yy-1)],A)
        for s,c in [(0,W),(1,C),(2,C)]:box(x+1,yy-rh+s,x+w-3,yy-rh+s,c)
        box(x-1,yy-2,x+w-1,yy-2,C)
        box(x+w-4,yy-rh-3,x+w-3,yy-5,K)
        box(x+w-4,yy-rh-4,x+w-3,yy-rh-4,C)
        for j in range(x+3,x+w-3,6):
            if r.random()<.6:
                box(j-1,yy-6,j+1,yy-3,B)
                dot(j,yy-5,Y)
                dot(j,yy-6,W)
    for v in range(yy+4,y-3,7):
        for j in range(x+2,x+w-1,4):
            window(j,v,r.random()<.65,r)
    box(x,y-2,x+w,y-2,K)
    box(x,y-1,x+w,y-1,A)

def church():
    x=106
    y=83+off+(27 if final else 0)
    base=141+off
    top= y-(50 if not final else 16)
    if fete:top+=5
    if final:top=116
    # Nave in shadow behind the belfry
    box(x+4,base-23,x+26,base,K)
    poly([(x+3,base-24),(x+9,base-39),(x+20,base-39),(x+28,base-24)],A)
    for i in range(2):line((x+10,base-39+i),(x+21,base-39+i),C if i else W)
    line((x+10,base-39),(x+22,base-30),B)
    for j in range(x+10,x+26,4):
        box(j,base-20,j+1,base-12,O)
        box(j,base-20,j,base-14,Y)
        dot(j,base-21,Y)
        box(j+2,base-24,j+2,base-4,B)
    # Belfry
    box(x-8,y-10,x+8,base,K)
    box(x-7,y-9,x+4,base,B)
    box(x-6,y-9,x+4,base-5,D)
    box(x+6,y-9,x+6,base-5,B)
    for yy in (y+12,y+30):
        if yy>base-5:continue
        box(x-8,yy,x+8,yy+2,K)
        box(x-8,yy-1,x+6,yy-1,A)
        box(x-7,yy-1,x,yy-1,C)
    for a in range(x-5,x+4,3):
        box(a,y+17,a+1,y+27,K)
        box(a,y+19,a,y+26,O)
        box(a,y+19,a,y+22,Y)
        dot(a+1,y+18,N)
    if base-y>45:
        for a in [-4,0]:
            box(x+a,y+36,x+a+2,y+41,K)
            box(x+a,y+36,x+a+1,y+39,O)
        oval(x-1,y+51,3,5,K)
        box(x-4,y+51,x+2,base,K)
        box(x-3,y+50,x+1,base,O)
        box(x-3,y+49,x+1,y+51,Y)
        box(x-1,y+48,x-1,base,K)
    # Clock, minutes to midnight
    u=x-1
    oval(u,y,6,9,K)
    oval(u,y,5,8,O)
    oval(u,y,4,7,Y)
    for i in range(12):
        t=i*pi/6
        dot(u+3.75*sin(t),y+6.6*cos(t),N)
    line((u,y),(u-2 if not (fete or final) else u,y-6),K)
    line((u,y),(u,y-4),K)

    # Steeple
    eave=y-11
    poly([(x-10,eave),(x-5,eave-10),(x,top),(x+5,eave-10),(x+10,eave)],K)
    poly([(x-9,eave-1),(x-5,eave-11),(x,top+2),(x-2,eave-7)],A)
    line((x-9,eave-1),(x-5,eave-11),C)
    line((x-5,eave-11),(x,top),C)
    line((x+5,eave-10),(x+9,eave-1),B)
    if not final:poly([(x-2,eave-4),(x,eave-16),(x+3,eave-4)],B)
    if not final:box(x-1,eave-10,x,eave-6,Y)
    if not final:dot(x,eave-11,O)
    box(x-10,eave,x+9,eave+1,K)
    box(x-10,eave,x+4,eave,A)
    box(x-10,eave,x-3,eave,C)
    line((x,top-5),(x,top),Y)
    line((x-1,top-4),(x+1,top-4),Y)
    dot(x,top-4,W)
def town():
    r=random.Random(2027)
    for x in range(-3,160,8):
        if not (94<x<125):
            house(x,134+off,9,r.randint(8,18),r.choice([0,1]),r)
    for j in range(44):
        x=r.randrange(3,159)
        fir(x,141+off,r.randrange(10,32))
    church()
    for x in [9,20,36,49,64,77,124,138,150]:
        house(x,143+off, r.choice([13,15,16]),r.randrange(10,21),r.randint(0,1),r)
    for x in [4,29,60,94,117,149]:
        fir(x,143+off,r.randrange(16,36))
    box(0,143+off,159,145+off,B)
    box(0,143+off,159,143+off,A)
    for x in range(0,160,3):
        if r.random()<.5:box(x,143+off,x+r.randrange(1,5),143+off,C)
def water():
    r=random.Random(3017)
    shore=146+off
    for y in range(shore,200):
        k=y-shore
        p=0
        while p<160:
            length=r.randrange(2,7+k//12)
            dx=r.randint(-2-k//9,2+k//9)
            dy=r.randint(-3,4)
            for x in range(p,min(160,p+length)):
                c=im.getpixel(((x+dx)%160,min(shore-1,shore-2-k+dy)))
                if c in [D,M,N]:c=K
                elif c in (W,H,C,A):c=B if r.random()<.54 else K
                if k>20 and k%3==0:c=K
                dot(x,y,c)
            p+=length
        for i in range(r.randrange(3,6)):
            x=r.randint(0,157)
            box(x,y,x+r.randint(0,6),y,r.choice([K,B,B,A if k<25 else B]))
        if not final:
            for center,colors in ([(40,[C,A,W,A]),(105,[Y,O,Y])] if not fete else [(22,[O,Y,S]),(65,[P,A,S]),(129,[O,Y,Y]),(107,[Y,O])]):
                if r.random()<.72:
                    for i in range(r.randint(1,3)):
                        x=center+r.randint(-8,7)
                        box(x,y,x+r.randint(0,6),y,r.choice(colors))
def snowbank():
    y=188
    poly([(0,157),(14,160),(24,166),(31,177),(48,180),(56,186),(73,191),(84,200),(0,200)],B)
    poly([(0,154),(16,159),(23,166),(39,176),(50,178),(64,187),(74,189),(80,192),(58,190),(53,192),(7,187),(0,188)],A)
    poly([(0,153),(14,155),(20,160),(21,165),(26,168),(31,169),(39,175),(51,177),(55,181),(65,184),(78,190),(59,186),(43,180),(36,180),(24,172),(0,173)],C)
    poly([(16,160),(33,169),(42,175),(51,177),(59,183),(42,178),(33,174)],W)
    poly([(0,178),(20,179),(24,182),(40,185),(37,187),(61,191),(70,194),(82,195),(94,200),(0,200)],K)
    poly([(0,177),(18,178),(26,183),(49,187),(57,190),(78,194),(40,192),(27,190),(13,185),(0,187)],B)
    for x,y,h in [(16,159,64),(7,171,99),(-1,180,118),(13,185,53),(22,189,42),(2,199,97)]:
        fir(x,y,h,True)
    # Snow railing
    for j in range(4):
        x=33+j*13;y=179+5*j
        box(x-1,y-14,x+1,y,K)
        box(x-1,y-15,x+1,y-14,C)
        if j<3:
            line((x,y-11),(x+13,y-6),K)
            line((x,y-12),(x+13,y-7),A)
            line((x,y-6),(x+13,y-1),K)
    for x,y,h in [(160,181,64),(153,196,48),(162,201,97),(144,203,24)]:
        fir(x,y,h,True)
    # lantern
    x=33;y=174
    box(x-2,y-9,x+2,y+5,K)
    box(x-1,y-33,x+1,y,K)
    box(x+1,y-30,x+1,y-12,B)
    box(x-4,y-42,x+4,y-30,K)
    poly([(x-5,y-42),(x,y-49),(x+5,y-42)],K)
    line((x-5,y-43),(x,y-49),C)
    line((x,y-49),(x+5,y-43),W)
    box(x,y-51,x,y-48,K)
    box(x-3,y-40,x+3,y-32,O)
    box(x-2,y-40,x+2,y-33,Y)
    box(x-1,y-39,x+1,y-34,W)
    box(x-3,y-31,x+3,y-31,N)
    box(x-2,y-29,x+2,y-29,K)

def boom(x,y,rad,colors,n,drift,seed,willow=False):
    r=random.Random(seed)
    for _ in range(1):
      for j in range(n):
        theta=(j+r.random()*.55)*pi*2/n
        speed=r.uniform(.65,1.08)
        vx=cos(theta)*rad*speed
        vy=sin(theta)*rad*speed*1.35
        span=max(15,int(rad*1.55))
        for i in range(1,span):
            t=i/span
            if r.random()<.17+.42*t:continue
            u=x+vx*t+drift*t*t+r.uniform(-.28,.28)
            v=y+vy*t+rad*(.74 if willow else .35)*t*t+r.uniform(-.35,.35)
            c=colors[0] if t<.24 else colors[1] if t<.56 else r.choice(colors[1:])
            dot(u,v,c)
            if t>.79 and willow and r.random()<.35:
                dot(u,v+2,r.choice(colors[1:]))
        dot(x+vx+drift,y+vy+rad*(.74 if willow else .35),r.choice(colors))
    shine(x,y,colors[0],colors[1],1)
def fireworks():
    r=random.Random(557)
    for x,y in [(38,49),(132,38),(77,64)]:
        for i in range(0,65):
            t=i/64;u=x+8*t*t-4*sin(5*t)
            if r.random()<.64:dot(u,y+76*t,Y if t<.25 else O)
            if r.random()<.22:dot(u+r.randrange(-2,3),y+76*t,S)
    boom(8,68,17,[W,C,A,B],30,1,7)
    boom(93,20,13,[W,C,A,B],24,-2,31)
    boom(131,36,28,[W,Y,O,Y],46,2,2,True)
    boom(78,63,26,[W,S,P,S],34,-1,3)
    boom(35,42,37,[W,Y,S,O],51,3,9,True)
    boom(35,42,14,[W,Y,O,Y],19,1,1)
    boom(149,79,15,[W,S,P,S],26,-2,4)
    for x,y in [(11,42),(56,33),(28,15),(37,67),(74,49),(83,80),(131,23),(144,48),(120,72)]:
        shine(x,y,W,Y if x<70 or x>99 else S,1)
def render(mode):
    init(mode)
    sky()
    if fete:fireworks()
    mountains()
    town()
    water()
    if not final:snowbank()
    else:
        for x,y,h in [(2,199,71),(12,199,46),(26,199,23),(156,201,67),(148,198,40),(139,201,19)]:fir(x,y,h,True)
    if mode==1:
        r=random.Random(9253)
        for i in range(142):
            x=r.randrange(160);y=r.randrange(35,200)
            if (x-106)**2+(y-83)**2<72:continue
            dot(x,y,r.choice([W,A,C]))
    save(im,'winter'+str(mode))
if __name__=='__main__':
    for m in (1,2,3):render(m)
