from math import *
from random import Random
from PIL import Image,ImageDraw
from c64 import new,save

im=new(160,200)
p=im.load()
d=ImageDraw.Draw(im)
rand=Random(81)
r=rand.randint
def rect(x,y,x1,y1,c):
 d.rectangle((x,y,x1,y1),c)
def line(x,y,x1,y1,c):
 d.line((x,y,x1,y1),c)
def poly(a,c):
 d.polygon(a,c)
def clear(x,y,w,h,c):
 rect(x,y,x+w-1,y+h-1,c)
def dot(x,y,c):
 d.point((x,y),c)
def star(x,y,f=3,s=3):
 line(x-s//2,y,x+s//2,y,f)
 line(x,y-s,x,y+s,f)
 dot(x,y,1)
def grad(x,y,v,cols):
 order=(0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5)
 th=order[(x%4)+4*(y%4)]
 idx=max(0,min(len(cols)-1,floor(v+th/16)))
 return cols[idx]
def sky(timing=None):
 for y in range(120):
  for x in range(160):
   v=3*(y/109)**.86
   v+=abs(x-80)/380-0.24
   p[x,y]=grad(x,y,v,[0,6,4,10,8,7])
 for t in range(86):
  x=r(0,159);y=r(0,65)
  dot(x,y,rand.choice((1,1,14,14,14,3,7)))
 for x,y,s in [(54,15,4),(40,32,3),(105,10,2),(110,39,4),(134,24,3),(73,26,2),(84,18,3)]:
  star(x,y,3,s if timing is None else round(s*(.55+.45*sin(tau*timing*2+x))))
 # sun
 for y in range(28,114):
  for x in range(48,113):
   dist=hypot((x-79.5)/.6,y-78)
   if dist>49:continue
   if y in (56,62,63,69,70,76,77,78,84,85,86,87,93,94,95,96,97,103,104,105,106,107):
    p[x,y]=6 if y>61 else 4
    continue
   if y<40: c=1
   elif y<54:c=7
   elif y<67:c=8
   elif y<81:c=10
   elif y<96:c=2
   else:c=4
   if y<62:c=grad(x,y,(y-31)/19,[1,7,8]) if not 42<y<52 else 7
   if y>61 and y<74:c=8 if y<65 else 10
   p[x,y]=c
 # upper atmosphere streaks
 for t in range(30):
  x=r(0,45)
  if rand.random()>.5:x=158-x
  y=r(57,92)
  length=r(2,13)
  line(x,y,x+length,y,rand.choice((4,4,10,2)))
 # meteor
 for x,y,l in [(122,4,18),(56,21,9)]:
  if timing is not None:
   a=(timing+x*.031)%1
   offset=round(84*a)-40
   x-=offset
   y+=offset
   if y+l>37:continue
  line(x,y,x-l,y+l,6)
  line(x-l//2,y+l//2,x-l,y+l,14)
  line(x-l+3,y+l-3,x-l,y+l,3)
  dot(x-l,y+l,1)
def tower(x,y,w,kind=1):
 top=rand.random()
 c=0 if kind else 6
 if top<.22 and abs(x-80)>20:
  rect(x+1,y-4,x+w-2,y,c)
  line(x+w//2,y-14,x+w//2,y,c)
  dot(x+w//2,y-15,10)
 if .22<=top<.42 and abs(x-80)>20:
  poly([(x,y),(x+w-1,y-r(5,13)),(x+w-1,y)],c)
 rect(x,y,x+w-1,114,c)
 if not kind:
  for j in range(y+1,114,3):
   for i in range(x+1,x+w,2):
    if rand.random()<.25:dot(i,j,4)
  return
 side=x+w-1 if x<80 else x
 col=rand.choice((14,3,4,6,10))
 if rand.random()<.8:line(side,y,side,114,col)
 stripe=rand.choice((6,6,4,14))
 a=r(1,6)
 for j in range(y+2,112,3):
  if a==1:line(x+1,j,x+w-2,j,stripe)
  else:
   if w>3:
    for i in range(x+1,x+w-1,2):
     if rand.random()<.47:dot(i,j,rand.choice((14,stripe,3,7)) if rand.random()<.55 else stripe)
 if w>6:
  if a==3:rect(x+1,y+1,x+1,108,6)
  if a==4:line(x+1,y+1,x+w-2,y+1,col)
def city(timing=None):
 for k in range(2):
  x=-6
  while x<160:
   dist=abs(x-78)/80
   h=round(4+dist*43+r(0,int(dist*23+2))+(5 if k==0 else 0))
   w=r(3,5)+round(dist*r(3,9))
   tower(x,110-h,w,k)
   x+=w-r(0,1)
 # Landmark towers
 for cx,cy,c1,c2 in [(45,63,4,10),(113,56,6,3)]:
  rect(cx-4,cy+9,cx+4,114,0)
  rect(cx-3,cy+3,cx+3,cy+9,0)
  rect(cx-1,cy-5,cx+1,cy+7,0)
  line(cx,cy-17,cx,cy-5,0)
  dot(cx,cy-17,1)
  line(cx+1,cy-4,cx+1,cy+2,c2)
  line(cx-3,cy+4,cx+3,cy+4,c1)
  line(cx-4,cy+9,cx+4,cy+9,c2)
  line(cx-3,cy+6,cx+3,cy+6,c2)
  for yy in range(cy+12,111,3):
   line(cx-3,yy,cx+3,yy,c1 if timing is None or (yy+timing*54)%27>4 else c2)
   if rand.random()<.3:dot(cx-1,yy,c2)
  line(cx-4,cy+11,cx-4,112,c1)
 for x,w,y in [(27,8,75),(36,7,82),(51,6,98),(103,6,96),(120,8,81),(132,15,82),(7,10,80)]:
  tower(x,y,w)
 # glowing signs
 for x,y,c in [(29,67,10),(125,73,3),(7,80,3),(148,87,10)]:
  if timing is not None and sin(timing*tau*2+x)>.56:c=7 if c==10 else 1
  rect(x-1,y-1,x+7,y+27,0)
  d.rectangle((x,y,x+6,y+26),outline=4 if c==10 else 14)
  for j,b in enumerate((2,4,6,10,14,20,23)):
   line(x+2,y+b,x+4,y+b,c)
  line(x+3,y+1,x+3,y+7,c)
  line(x+2,y+10,x+2,y+14,c)
  line(x+4,y+10,x+4,y+14,c)
  line(x+4,y+17,x+2,y+21,c)
  line(x+3,y+19,x+3,y+24,c)
 # viaduct
 rect(0,109,159,115,0)
 for y,c in [(109,4),(111,14),(114,3)]:
  line(0,y,159,y,c)
 for x in range(2,158,5):
  rect(x,111,x+1,113,0)
def palm(x,y,root,h):
 w=round(h/15)
 for offset in range(114-y):
  t=offset/(114-y)
  a=round((x-root)*(1-t)**1.35+root)
  ww=round(1+(w-1)*t)
  line(a-ww,offset+y,a+ww,offset+y,0)
  if offset%6<5:dot(a+(ww if x<80 else -ww),offset+y,2 if offset%4>0 else 10)
 # each frond is a smooth curved midrib and individual pinnae
 for sign in (-1,1):
  for length,rise,end,offset in [(1,.54,.06,0),(.81,1.14,-.38,1),(.96,.22,.52,2),(.58,-.12,.99,4),(.4,1.28,-.66,1)]:
   l=length*h*rand.uniform(.85,1.04)
   steps=round(.67*l)
   last=(x,y)
   for i in range(steps+1):
    t=i/steps
    px=round(x+sign*.6*l*t)
    py=round(y+h*(-2*t*(1-t)*rise+t*t*end)+offset)
    line(last[0],last[1],px,py,0)
    if t<.7:line(last[0],last[1]+1,px,py+1,0)
    last=(px,py)
    if t<.98:
     size=(.04+.18*sin(t*3.14))*h*rand.uniform(.5,1.23)
     if i%3==0:size*=.25
     off=round((.88-t)*size*.6*sign)
     line(px,py,px+off,py+round(size),0)
     if t<.5:line(px,py,px+off,py+round(size*.6),0)
def road(timing=None):
 flow=0 if timing is None else timing*7
 rect(0,115,159,199,0)
 for j in range(7 if timing is None else 10):
  dist=j+1.12-(flow%1)
  y=round(109+84/dist)
  line(0,y,159,y,4 if dist<5 else 6)
  if timing is not None and y>161:line(0,y+1,159,y+1,14)
 for i in range(-11,12):
  line(79,110,79+47*i,203,4 if i%2==0 else 14)
 # roadway, vanishing point 80, 110
 for y in range(115,200):
  w=round((y-110)*.94)
  for i in range(max(-80,-w),min(80,w+1)):
   if y<121:p[80+i,y]=6 if (y+i)%2 else 14
   elif i>0:p[80+i,y]=6 if rand.random()<.07 else 0
   else:p[80+i,y]=6 if rand.random()<.07 else 0
  for s in (-1,1):
   x=round(79.5+s*w)
   line(x,y,x+s*(w//10),y,6)
   line(x+s*(w//10),y,x+s*(w//10+1),y,3 if y>140 else 14)
   dot(x,y,14)
   if sin(400/(y-102)+flow*tau)>0:
    line(x+s*2,y,x+s*(3+w//35),y,4)
   if cos(750/(y-104)+flow*tau)>0:
    line(80+s*round(.65*w),y,80+s*round(.72*w),y,3)
 # horizon light
 line(70,114,90,114,7)
 line(74,115,86,115,1)
def car(timing=None):
 flow=0 if timing is None else timing*2
 # neon pool of light
 for s in (-1,1):
  for t in range(150):
   x=round(rand.gauss(80+s*28,7))
   y=r(170,204)
   if timing is not None:y=170+round((y-170+flow*35)%35)
   c=rand.choice((2,2,4,2,6,4,0,10) if y<191 else (4,2,0,0))
   line(x-r(0,4),y,x+r(0,4),y,c)
 d.ellipse((34,164,125,179),0)
 for x in (47,52,61,97,104,111):
  for y in range(178,200):
   xx=x+(-1 if x<80 else 1)*round((y-176)/5)
   if ((y-floor(flow*35))*3+x*7)%7<4:line(xx-1,y,xx+1,y,10 if y<184 else 2 if y<192 else 4)
 # shared silhouette
 def L(x,y,a,b,c):line(mx(x),y,mx(a),b,c)
 def R(x,y,a,b,c):rect(min(mx(x),mx(a)),y,max(mx(x),mx(a)),b,c)
 def P(pts,c):poly([(mx(x),y) for x,y in pts],c)
 def B(x,y,c):dot(mx(x),y,c)
 for side in (-1,1):
  def mx(q):
   return q if side<0 else 159-q
  R(40,154,53,177,0)
  R(41,160,52,173,11)
  L(40,166,40,175,6)
  for x in range(42,53,2):L(x,158,x,174,0)
  # roof and shoulder
  P([(37,151),(43,142),(51,138),(59,124),(64,121),(79,121),(79,175),(54,174),(40,171)],0)
  P([(37,149),(44,139),(51,137),(59,123),(64,122),(79,122),(79,152)],6)
  L(62,121,79,121,7)
  L(58,124,62,121,10)
  L(50,137,58,124,4)
  L(48,138,52,137,10)
  L(60,124,79,123,14)
  P([(45,139),(51,137),(59,125),(79,125),(79,149),(42,149)],6)
  P([(52,137),(60,125),(79,125),(79,141)],0)
  # louvred back window
  for j,y in enumerate((125,127,130,133,136,140)):
   L(60-j,y,79,y,(7,10,4,6,14,6)[j])
   if j>1:L(61-j,y+1,79,y+1,0)
  L(58,125,51,138,14)
  L(59,127,53,138,4)
  L(58,128,55,138,0)
  # side mirrors
  R(38,134,43,139,0)
  R(39,134,44,138,6)
  L(44,137,47,139,0)
  L(39,134,43,134,3)
  L(38,135,38,137,14)
  # bumper, body contour
  P([(37,150),(39,145),(45,139),(79,144),(79,171),(52,171),(38,167)],6)
  P([(38,150),(44,140),(53,138),(55,143),(79,143),(79,149)],14)
  L(44,140,51,138,3)
  L(38,149,44,140,3)
  L(52,139,59,145,4)
  L(49,141,52,143,1)
  L(45,144,79,145,4)
  L(41,146,79,147,6)
  # intakes
  P([(38,150),(79,150),(79,166),(39,166)],0)
  L(38,149,79,149,3)
  L(39,165,79,166,4)
  L(38,164,38,151,14)
  L(39,167,79,168,14)
  L(42,169,72,170,6)
  L(50,172,78,172,4)
  L(44,171,54,173,14)
  R(41,151,66,163,2)
  R(42,152,65,161,10)
  R(42,154,65,159,2)
  L(42,156,65,156,10)
  L(42,158,65,158,10)
  L(42,161,65,161,8)
  for off in [7,15]:R(42+off,151,42+off,161,0)
  R(43,153,47,154,7)
  R(51,153,55,154,1)
  R(59,153,63,154,7)
  for y in (153,156,159,162):L(68,y,78,y,11)
  # exhaust pair
  for x in (56,61):
   R(x,169,x+3,174,12)
   R(x,169,x+3,170,15)
   R(x+1,171,x+2,173,0)
   L(x+1,174,x+2,174,11)
  # reflective lacquer
  L(39,163,40,164,10)
  L(49,165,60,165,10)
  L(40,151,42,149,1)
  L(63,143,79,143,3)
 # plate
 rect(72,155,87,165,0)
 rect(73,156,86,164,7)
 for y,st in enumerate(['011100010','100000110','111101010','100101111','111100010']):
  for x,bit in enumerate(st):
   if bit=='1':dot(75+x,158+y,0)
 if timing is not None:
  for i in range(40,120):
   for j in range(122,151):
    if (i+j*.6-flow*110)%110<8:
     if p[i,j]==14:p[i,j]=3
     elif p[i,j]==3:p[i,j]=1
     elif p[i,j]==6:p[i,j]=14
  star(46,141,3,round(2+2*sin(tau*flow)))
  star(115,152,10,round(2+2*cos(tau*flow)))
  star(41+round(77*(flow%1)),149,3,4)
 else:
  star(46,141,3)
  star(115,152,10)
  star(94,149,3,2)
def render(t=None):
 global im,p,d,rand,r
 im=new(160,200);p=im.load();d=ImageDraw.Draw(im)
 rand=Random(81);r=rand.randint
 sky(t);city(t);palm(21,35,9,40);palm(138,32,151,38)
 palm(37,71,34,25);palm(118,82,121,22)
 road(t);car(t)
 return im
if __name__=="__main__":save(render(),'fahrt')
