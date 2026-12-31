"""The Ultimate chapter. One seamless, three-second phase in C64 indices."""
from math import sin, tau
from PIL import Image,ImageDraw
from c64 import BASE

still=Image.open(BASE/'bread.png').copy()


def uv(x,y,z=0):
    a=x/20.25
    b=y/9.6
    return round(30-26*b+(123+13*b)*a),round(59+80*b+(18+7*b)*a-z)


def contour(z):
    return [uv(x,y,z) for x,y in [(.45,0),(19.8,0),(20.25,.38),(20.25,9.22),
                                    (19.8,9.6),(.45,9.6),(0,9.22),(0,.38)]]


def masks():
    m=Image.new("L",still.size)
    d=ImageDraw.Draw(m)
    for z in range(-16,1):
        d.polygon(contour(z),1)
    for x0,y0,x1,y1 in [(.83,3.35,17.1,7.78),(4.29,7.65,13.63,8.88)]:
        d.polygon([uv(x0,y0),uv(x1,y0),uv(x1,y1),uv(x0,y1)],2)
    d.polygon([uv(1,1.66),uv(7.36,1.66),uv(7.36,2.77),uv(1,2.77)],3)
    p=still.load()
    case,keys,logo=[],[],[]
    for y in range(200):
        for x in range(160):
            v=p[x,y]
            if not v: continue
            region=m.getpixel((x,y))
            if region==2 and v in (6,3,14,4,10):
                keys.append((x,y,v))
            elif region==1 and v in (6,14,3,11):
                case.append((x,y,v))
            elif 19<=y<=50 and 10<=x<=150 and v in (6,14,3):
                logo.append((x,y,v))
    return m,case,keys,logo


mask,case,keys,logo=masks()
traces=[]
def trace(points):
    out=[]
    for (x,y),(u,v) in zip(points,points[1:]):
        n=max(abs(x-u),abs(y-v))
        for i in range(n):
            a=round(x+i*(u-x)/n)
            b=round(y+i*(v-y)/n)
            if 0<=a<160 and 0<=b<200 and not mask.getpixel((a,b)):
                out.append((a,b))
    if out: traces.append(out)


for i in [-1,0,1]:
    trace([(15,90+i*7),(8,76+i*7),(-1,76+i*7)])
    trace([(58+i*4,78),(58+i*4,64),(53+i*4,54)])
    trace([(86+i*4,94),(86+i*4,75),(93+i*4,61)])
    trace([(115+i*4,90),(115+i*4,80),(125+i*4,60),(149,60)])
    trace([(137,125+i*7),(152,125+i*7),(161,107+i*7)])
    trace([(126,152+i*7),(151,152+i*7),(161,172+i*7)])
    trace([(65+i*4,148),(65+i*4,173),(80+i*4,203)])
    trace([(35+i*4,151),(35+i*4,163),(25+i*4,183),(25+i*4,204)])
for route in [[(39,77),(32,63),(20,63)],[(78,80),(78,59)],[(17,108),(10,108),(3,94)],
              [(27,131),(15,155),(4,155)],[(45,150),(45,175),(38,189)],[(48,155),(48,182)],
              [(90,155),(90,177),(99,195)],[(98,155),(98,179),(103,189)],[(108,167),(108,184)],
              [(135,83),(143,67),(154,67)],[(136,105),(154,105)],[(142,143),(155,143)],
              [(22,163),(14,179),(4,179)]]:
    trace(route)


def star(d,x,y,r,tint=3):
    r=round(r)
    if r<1: return
    d.line((x-r,y,x+r,y),tint)
    d.line((x,y-2*r,x,y+2*r),tint)
    if r>=4:
        for i in (-2,2):
            for j in (-3,3):
                d.point((x+i,y+j),tint)
    d.line((x-r//2,y,x+r//2,y),1)
    d.line((x,y-r,x,y+r),1)


# Dark key edge, lifted face and illuminated key rim.
ramp=[(6,14,3),(6,3,1),(5,3,1),(5,13,7),(8,7,1),(2,8,7),(2,10,7),(4,10,1),(6,4,10),(6,14,1)]


def render(t):
    t%=1
    im=still.copy()
    p=im.load()
    d=ImageDraw.Draw(im)
    for j,path in enumerate(traces):
        # The lead white dot runs towards the end of each blue trace.
        front=int(((t*2+j*.392)%1)*(len(path)+16))
        for i,col in enumerate((1,1,3,3,14,14,14)):
            if 0<=front-i<len(path):
                x,y=path[front-i]
                p[x,y]=col
        if front==len(path):
            star(d,*path[-1],1)
    # RGB sweep. Match the physical key grid to avoid changing random pixels.
    for x,y,v in keys:
        phase=(x+(y-104)*.53)/134-t
        shade=ramp[int(10*(phase%1))%10]
        if v==6:
            p[x,y]=shade[0]
        elif v in (14,4):
            p[x,y]=shade[1]
        else:
            p[x,y]=shade[2]
    # Two narrow stripes reflected from the clear shell.
    for x,y,v in case:
        u=(x+.41*y-53-181*t)%181
        if u<6 or 11<u<13:
            p[x,y]={6:14,14:3,3:1,11:6}[v]
        elif 6<=u<=10 and (x+y)%2==1:
            p[x,y]={6:14,14:3,3:1,11:6}[v]
    # Chrome title glints.
    for x,y,v in logo:
        u=(x+.5*(y-19)-179*t)%179
        if u<6:
            p[x,y]=1
        elif u<12 or 16<u<19 or u>175:
            p[x,y]=3 if v==14 else 14 if v==6 else 1
    for x,y in [(18,19),(44,46),(73,19),(90,32),(118,46),(147,19)]:
        phase=abs((x+.5*(y-19)-179*t-3+89.5)%179-89.5)
        star(d,x,y,4.4*max(0,1-phase/15))
    for x,y,phase in [(9,124,.12),(33,60,.75),(43,146,.55),(148,184,.32),
                      (155,84,.58),(108,55,.15),(48,182,.41),(135,163,.9)]:
        star(d,x,y,4*max(0,sin(tau*(2*t+phase)))**4)
    for sign in (-1,1):
        x=round(6+24*(1-abs(2*t-1)))
        if sign>0:x=159-x
        for y in range(6,15,2):
            p[x,y]=1
    return im
