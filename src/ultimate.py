from PIL import Image,ImageDraw
from math import *
from random import Random
from c64 import new,save
rnd=Random(64)
im = new(160,200)
d=ImageDraw.Draw(im)
def pt(x,y,c):d.point((round(x),round(y)),c)
def line(a,b,c):d.line([tuple(map(round,a)),tuple(map(round,b))],fill=c)
def poly(a,c):d.polygon(a,c)
def flare(x,y,n=3):
    for i,c,r in [(1,6,n),(2,14,n-1),(3,3,n//2)]:
        line((x-r,y),(x+r,y),c)
        line((x,y-2*r),(x,y+2*r),c)
    line((x,y-1),(x,y+1),1)
def pcb(path,c,head=True):
    for p,q in zip(path,path[1:]):line(p,q,c)
    if not head:return
    x,y=path[-1]
    d.ellipse((x-1,y-2,x+1,y+2),fill=c)
    line((x,y-1),(x,y+1),0)
    pt(x,y-1,3 if c in [6,14] else 7)
for _ in range(255):
    x=rnd.randrange(160); y=rnd.randrange(200)
    if y<54 and rnd.random()<.78:continue
    pt(x,y,rnd.choice([6,14,14,11,3,1,7]))
# circuit traces
for i in range(-1,2):
    pcb([(15,90+i*7),(8,76+i*7),(-1,76+i*7)],6,False)
    pcb([(58+i*4,78),(58+i*4,64),(53+i*4,54)],6,False)
    pcb([(86+i*4,94),(86+i*4,75),(93+i*4,61)],6)
    pcb([(115+i*4,90),(115+i*4,80),(125+i*4,60),(149,60)],6,False)
    pcb([(137,125+i*7),(152,125+i*7),(161,107+i*7)],6,False)
    pcb([(126,152+i*7),(151,152+i*7),(161,172+i*7)],6,False)
    pcb([(65+i*4,148),(65+i*4,173),(80+i*4,203)],6,False)
    pcb([(35+i*4,151),(35+i*4,163),(25+i*4,183),(25+i*4,204)],6,False)
for path in [[(39,77),(32,63),(20,63)],[(78,80),(78,59)],[(17,108),(10,108),(3,94)],[(27,131),(15,155),(4,155)],[(45,150),(45,175),(38,189)],[(48,155),(48,182)],[(90,155),(90,177),(99,195)],[(98,155),(98,179),(103,189)],[(108,167),(108,184)],[(135,83),(143,67),(154,67)],[(136,105),(154,105)],[(142,143),(155,143)],[(22,163),(14,179),(4,179)]]:
    pcb(path,14 if rnd.uniform(0,1)<.45 else 6)
for x,y,n in [(12,62,3),(57,61,2),(108,55,3),(155,84,3),(9,124,3),(48,182,3),(148,184,4),(86,190,2),(132,64,2)]:
    flare(x,y,n)
# Breadbin shell, in units of one key width
bg=im
im=new(160,200)
d=ImageDraw.Draw(im)
def uv(x,y,z=0):
    a=x/20.25;b=y/9.6
    return round(30-26*b+(123+13*b)*a),round(59+80*b+(18+7*b)*a-z)
def face(p,q,r,s,c,z=0):
    poly([uv(p,q,z),uv(r,q,z),uv(r,s,z),uv(p,s,z)],c)
def seg(p,q,r,s,c,z=0):line(uv(p,q,z),uv(r,s,z),c)
def profile(x0,x1,y0,y1,rx,ry,z=0):
    return [uv(x0+rx,y0,z),uv(x1-rx,y0,z),uv(x1,y0+ry,z),uv(x1,y1-ry,z),uv(x1-rx,y1,z),uv(x0+rx,y1,z),uv(x0,y1-ry,z),uv(x0,y0+ry,z)]
def shell(inp,z,c):poly(profile(*inp,z),c)
p=(0,20.25,0,9.6,.45,.38)
for z in range(-17,1):
    shade = 0 if z<=-15 else 6 if z==-14 else 11 if z<=-8 else 0 if z==-7 else 6 if z<=-4 else 14
    shell(p,z,shade)
    seg(20.24,.42,20.24,9.24,(14 if z in [-12,-6,-2] else (0 if z in [-14,-7] else 6)),z)
# edge highlights
shell(p,0,3)
shell((.14,20.13,.14,9.45,.42,.3),0,14)
# clear polycarbonate moon-reflections
for y in range(60,166):
    for x in range(4,153):
        if im.getpixel((x,y))!=14:continue
        X = x+.41*y
        stipple = (x+y)%2
        if 68<X<82 or 107<X<111 or 117<X<127 or 183<X<188: pt(x,y,3)
        if X<68 or 88<X<94 or 112<X<115 or 127<X<132 or 177<X<=183: 
            if stipple: pt(x,y,3)
        if (135<X<148 or X>191) and stipple:pt(x,y,6)
        if 148<X<157 or X>197:pt(x,y,6)
        if X<61:pt(x,y,3)
for i in range(4):
    seg(.46,9.6,19.77,9.6,[1,3,14,6][i],-i)
seg(.5,9.6,6.6,9.6,1)
seg(.55,9.6,19.8,9.6,6,-5)
seg(.55,9.6,19.8,9.6,14,-8)
seg(.55,9.6,19.8,9.6,6,-13)
seg(.54,9.6,12.1,9.6,14,-14)
seg(.46,9.6,2.7,9.6,3,-14)
# slotted back rim
for i in range(4):
    seg(.5,.3+.335*i,19.77,.3+.335*i,6)
    seg(.5,.19+.335*i,19.77,.19+.335*i,3)
seg(.5,0,19.7,0,1)
# label
face(1.02,1.66,7.36,2.77,0)
seg(1.04,2.88,7.3,2.88,3)
# badge C=
seg(1.45,1.88,1.82,1.88,1)
seg(1.45,2.52,1.82,2.52,1)
seg(1.26,2,1.26,2.38,1)
seg(1.55,2.09,1.92,2.09,14)
seg(1.55,2.34,1.92,2.34,10)
for j in range(9):
    u=2.2+j*.315
    seg(u,2 if j in [0,6] else 2.15,u,2.41,15)
x,y=uv(5.99,2.19)
for i,c in enumerate([10,10,7,7,3,3]): 
    line((x-3,y-3+i),(x+3,y-2+i),c)
seg(6.7,1.98,7,1.98,1)
seg(6.7,2.14,7,2.14,1)
seg(6.7,2.36,7,2.36,1)
# Power led
x,y=uv(18.47,2.22)
x=(x//4)*4+2
d.ellipse((x-2,y-3,x+2,y+3),0)
d.ellipse((x-1,y-2,x+1,y+2),10)
line((x,y-1),(x,y+1),7);pt(x,y-1,7)
# keywell
for off,c in [(.2,3),(.11,6),(0,0)]:
    face(.83-off,3.35-off,17.1+off,7.78+off,c)
    face(4.29-off,7.38,13.63+off,8.88+off,c)
    face(17.59-off,3.35-off,19.52+off,7.78+off,c)
def key(u,v,w,row,l,f=False):
    a,b=u+.09,v+.1; q,r=u+w-.16,v+.95
    # LED key rim
    left,top,facecol,symbol,foot=14,3,0,1,14
    if f:
        left,top,facecol,symbol,foot=7,7,9,1,8
    elif u>10:
        left,top,facecol,symbol,foot=4,10,0,1,4
    elif u>7:
        left,top,facecol,symbol,foot=14,1,0,3,14
    if row==4:
        left,top,facecol,symbol,foot=3,3,6,0,14
    face(a-.06,b-.06,q+.06,r+.05,0)
    if row==4:seg(a,r,q,r,foot)
    face(a,b,q,r-.13,6,1)
    seg(a,r-.13,q,r-.13,6 if not f else 9,1)
    face(a+.06,b,q-.03,r-.22,facecol,2)
    seg(a+.03,b,a+.03,r-.24,left,2)
    seg(a+.14,b,q-.1,b,top,2)
    if row!=4:
        xx,yy=uv((a+q)/2,(b+r)/2,3)
        if w>1.3:line((xx-1,yy),(xx+1,yy),symbol)
        else:
            pt(xx,yy,symbol)
            pt(xx,yy+1,symbol)
for j,widths in enumerate([[1]*16,[1.5]+[1]*13+[1.5],[1]*14+[2],[1,1.5]+[1]*10+[1.5,1,1],[9]]):
    x=.98 if j<4 else 4.5
    for i,w in enumerate(widths):
        key(x,3.64+1.05*j,w,j,i)
        x+=w
    if j<4:key(17.72,3.64+1.05*j,1.69,j,j,True)
# composite the board and the sky
mask=Image.new("L", im.size, 0)
for z in range(-16,1):
    ImageDraw.Draw(mask).polygon(profile(*p,z),255)
bg.paste(im,mask=mask)
im=bg
d=ImageDraw.Draw(im)

for x,y in [(0.8,.0),(6,9.6),(20.19,.47),(13.9,3.2)]:
    X,Y=uv(x,y)
    flare(X,Y,3 if x<10 else 2)
save(im,'ultimate')
