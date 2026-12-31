from math import *
from random import Random
from PIL import Image,ImageDraw
from c64 import new,save

k=3/5
gold=(0,9,8,7,1)
cold=(0,6,14,3,1)
steel=(0,11,12,15,1)
pink=(0,6,4,10,1)
X,Y=79.5,99.5
def begin():
 global im,p,d,rand
 im=new(160,200); p=im.load();d=ImageDraw.Draw(im); rand=Random(64)
def xy(x,y,r,a):
 return round(x+k*r*cos(a)),round(y+r*sin(a))
def disk(x,y,r,c):
 d.ellipse((round(x-k*r),round(y-r),round(x+k*r),round(y+r)),c)
def line(x,y,r1,r2,a,c,w=1):
 d.line([xy(x,y,r1,a),xy(x,y,r2,a)],fill=c,width=w)
def pixels(x,y,r):
 for j in range(max(0,ceil(y-r)),min(200,floor(y+r)+1)):
  for i in range(max(0,ceil(x-k*r)),min(160,floor(x+k*r)+1)):
   yield i,j,hypot((i-x)/k,j-y),atan2(j-y,(i-x)/k)
def shade(a):
 return .07+.77*abs(cos(a+.82))**5+.36*abs(cos(2*a-.06))**12+.12*cos(a+2.25)
def light(i,j,v,pal):
 return pal[min(4,max(1,floor(v+(.15 if (i+j)%2 else -.15))))]
def rim(x,y,r0,width,pal=gold,phase=0):
 for i,j,r,a in pixels(x,y,r0):
  if r0-width<=r<=r0:
   h=(r0-r)/width
   s=shade(a+phase)
   edge=1 if h<.22 else -1 if h>.75 else .18
   v=(1.68+1.98*s+edge*1.35*cos(a+2.16)-.3*sin(6.28*h))
   p[i,j]=light(i,j,v,pal)
def spark(x,y,r=5,f=7):
 for a in range(4):
  line(x,y,0,r*(.75 if a%2==0 else 1.1),a*pi/2,f)
  line(x,y,0,r*.5,a*pi/2,1)
 if r>=4:
  for a in range(4):
   line(x,y,1,1.8,a*pi/2+pi/4,f)
 if r>=7:disk(x,y,1,1)
def bolt(x,y,pal=gold,r=3):
 disk(x,y,r+1,0);disk(x,y,r,pal[3]);disk(x+1,y+1,r-1,pal[1]);disk(x,y,r-1,pal[2]);d.line((x-1,y+1,x+1,y-1),0)
def gear(x,y,r,teeth,pal,phase=0,spokes=6,t=None):
 shimmer=phase
 if t is not None:
  teeth=3*round(teeth/3)
  direction=-1 if (x+y)%3==0 or pal==gold else 1
  phase=phase+direction*tau*t/3
  shimmer+=.12*sin(tau*t+phase*0+0.07*x)

 # angular distances in pixels to the tooth edge, ring bevel and hub
 for depth in (4,3,2,1,0):
  for i,j,rho,a in pixels(x,y+depth,r):
   pitch=((a+phase)/tau*teeth+.5)%1-.5
   tooth=(.25-abs(pitch))*tau*r/teeth
   spoke=(.077*r-abs(((a+.25+phase)*spokes/tau+.5)%1-.5)*rho*tau/spokes)
   side=r-rho
   edge=min(max(side-r*.16,min(tooth,side)),max(.27*r-side,spoke,.24*r-rho))
   if edge>=0:
    if depth:
     p[i,j]=pal[0 if depth==4 else 1 if tooth<1 else 2 if (i%2>0 and depth<3) else 1]
    else:
     v=1.65+shade(a+shimmer)*1.95
     if edge<1.12:
      dir=1 if side<.22*r else -1
      if tooth<1 and side<.16*r: a+=copysign(pi/2,pitch)
      if spoke<1 and side>.27*r and rho>.24*r: a+=copysign(pi/2,((a+.25+phase)*spokes/tau+.5)%1-.5)
      v+=1.45*cos(a+2.34)*dir
     elif abs(side-.208*r)<.65: v-=1
     p[i,j]=light(i,j,v,pal)
 bolt(x,y,pal,max(2,round(r*.145)))
def roman(n,x,y,c=7):
 figures=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']
 widths={'I':3,'V':5,'X':5}
 st=figures[n];w=sum(widths[q] for q in st)
 x=round(x-(w-1)/2);y=round(y-5)
 for q in st:
  if q=='I':
   d.line((x+1,y,x+1,y+10),c)
   d.line((x,y,x+2,y),c)
   d.line((x,y+10,x+2,y+10),c)
  if q=='V':
   d.line((x,y,x+2,y+10),c)
   d.line((x+4,y,x+2,y+10),c)
   d.line((x+1,y+8,x+3,y+8),c)
  if q=='X':
   d.line((x,y,x+4,y+10),c)
   d.line((x+4,y,x,y+10),c)
  x+=widths[q]
def hands(a,l,w):
 def pt(r,b,offset=0):
  return (round(X+k*(r*cos(a)-b*sin(a))+offset),round(Y+r*sin(a)+b*cos(a)+offset*2))
 for off in [1,0]:
  d.polygon([pt(r,b,off) for r,b in [(-14,0),(-9,-w),(-6,-1.7),(l*.54,-w*.75),(l*.68,-w),(l,0),(l*.68,w),(l*.54,w*.75),(-6,1.7),(-9,w)]],0 if off else 8,outline=0 if off else 9)
  if not off:
   d.polygon([pt(l,0),pt(.68*l,-w),pt(2,-1),pt(2,0)],7)
   d.line([pt(l,0),pt(l*.68,-w*.6),pt(5,-1)],1)
   d.line([pt(-12,0),pt(-6,-2),pt(1,0)],7)
   d.line([pt(l*.68,0),pt(l*.82,0)],0)
def outer():
 rim(X,Y,86,3,gold)
 rim(X,Y,82,6,gold,.12)
 rim(X,Y,75,2,gold,.28)
 for t in range(60):
  a=t*tau/60
  x,y=xy(X,Y,79,a)
  if t%5==0:
   disk(x,y,2.7,9);disk(x,y,1.8,7);d.point((x,y-1),1)
  elif t%5==2: 
   d.point((x,y),9)
def clock(t=None):
 begin()
 # A bed of shafts, screws and moving machinery
 for y in range(200):
  for x in range(160):
   if ((x+2*y)%13==0 or (3*x-y)%23==0) and rand.random()<.5:p[x,y]=11
 for x,y,r,n,ph in [(9,7,31,16,0),(113,6,20,14,.2),(159,55,47,19,.3),(32,76,45,19,.2),(2,125,23,10,.5),(155,132,27,17,.4),(129,205,41,20,.8),(77,192,25,11,.2),(34,192,32,12,.2)]:
  gear(x,y,r,n,(0,11,6,14,12),ph,t=t)
 for x,y,r,n,pal,ph in [(21,67,26,11,steel,.23),(143,64,17,9,gold,.12),(148,100,23,12,cold,0),(114,-3,24,12,gold,.42),(51,-12,28,12,steel,.1),(36,33,23,11,cold,.4),(4,28,42,19,gold,.35),(143,22,32,14,steel,.57),(-6,100,23,12,cold,.21),(10,122,29,12,gold,.52),(37,186,35,16,steel,.31),(145,155,43,17,gold,.43),(108,205,28,12,cold,.64),(8,168,27,12,cold,.53),(60,193,21,11,gold,.83)]:
  gear(x,y,r,n,pal,ph,t=t)
 # cast shadows
 disk(X+2,Y+4,87,0);rim(X+1,Y+3,86,7,steel)
 disk(X,Y,87,0)
 outer()
 for i,j,r,a in pixels(X,Y,72):
  if r<=72:
   if r<47 and j<130 and (r>42 or (j>90 and ((i+j)%2 or j>114))):p[i,j]=6
   if 69<=r<=70.5:p[i,j]=9
   if 49<=r<=50:p[i,j]=8
   if 46<=r<=47:p[i,j]=9
 for i in range(60):
  a=i*tau/60
  line(X,Y,66 if i%5 else 65,69,a,7 if i%5==0 else 8)
  if i%5==0:
   x,y=xy(X,Y,67,a)
   disk(x,y,1,7)
 for i in range(12):
  x,y=xy(X,Y,57,-pi/2+i*tau/12)
  roman(i,x,y)
 # starlight
 rr=Random(5)
 for i in range(75):
  a=rr.uniform(0,tau)
  x,y=xy(X,Y,rr.uniform(13,42),a)
  d.point((x,y),rr.choice((3,14,14,14,6,7)))
 # crescent moon in the lower sky with a bed of clouds
 disk(79,125,12,7);disk(84,121,11,6)
 for x,y,r in [(65,137,5),(70,140,8),(63,136,3),(86,139,4),(92,137,6),(96,134,3),(87,136,3)]:
  disk(x,y,r,14);disk(x,y+2,r,6)
 for x,y in [(100,108),(57,96),(85,118),(68,118),(98,81)]:
  spark(x,y,3 if t is None else 2+1.5*sin(t*tau+x),3)
 # red sweeping seconds hand
 a=-pi/2+tau*19/60+tau*(t or 0)
 line(X,Y,-21,65,a,2)
 line(X,Y,18,57,a,10)
 disk(*xy(X,Y,-19,a),3,2)
 disk(*xy(X,Y,-19,a),1,0)
 hands(-pi/2-tau*4/60,49,3.8)
 hands(-pi/2-tau*4/720,38,4)
 disk(80,100,6,0)
 rim(80,100,5,4,gold)
 disk(80,100,2,7)
 d.point((79,99),1)
 for x,y,r in [(45,42,7),(126,121,5),(90,177,6),(30,116,3),(146,29,4),(56,21,4),(31,165,3),(116,43,3)]:
  spark(x,y,r if t is None else max(0,r*(.66+.6*sin(2*tau*t+x*.17+y*.56))))
 if t is not None:return im
 save(im,'uhr1')
def portal(t=None):
 begin()
 animate=t is not None
 u=t or 0
 angle=u*tau

 # distant supernova and twisted tunnel
 for i,j,r,a in pixels(X,Y,172):
  v=sin(5*a+r/9.3+1.6-angle*2)+.18*cos(3*a+r/4-angle)+.1*sin(9*a+r/2.5-angle*4)
  strength=exp(-r/70)
  q=0
  if animate:noise=rand.random()
  if r<96 and v>-.64:
   q=(0,0,6,6,4,14,3,1)[max(0,min(7,int(4.5*strength+1.55*v+.15*(noise if animate else rand.random()))))]
  if r<10:
   q=1 if r<6 else 3
  p[i,j]=q
 for n in range(460):
  a=rand.random()*tau
  r=rand.uniform(8,165)
  if animate:r=8+(r-8+157*u)%157
  length=(r*.31*rand.random()**3)
  c=rand.choice((6,6,6,14,4,6,6,6,6,6,14,14))
  line(X,Y,r,r+length,a,c)
  if rand.random()<.54:d.point(xy(X,Y,r+length,a),rand.choice((14,3,4)))
 # dissipation streams
 for j in range(5):
  side=rand.choice([0,1])
  for n in range(320):
   r=rand.uniform(7,119)
   a=tau*j/5-.0215*r+rand.gauss(0,.035+r*.0009)+angle*2/5
   c=(6,6,6,4,14,3,1)[min(6,max(0,int(3.7+rand.gauss(0,1.1)+16/r)))]
   if j%2==0: c={6:6,14:4,3:10,1:7}.get(c,c)
   d.point(xy(X,Y,r,a),c)
 # clock face unwinding into the portal
 for k1,r in enumerate([20,34,51,74]):
  if animate:
   r=9*pow(10,((k1+u*3+.4)%4)/4)
  xc,yc=X,Y
  for i,j,rho,a in pixels(xc,yc,r+3):
   q=sin(5*a+2*k1-angle*2)
   phase=(a/pi*30)%1
   if -1.35<rho-r<.35:
    p[i,j]= 1 if q>.9 else 3 if q>-.5 else 14
   if 1<rho-r<2 and q<0 and phase<.6: p[i,j]=14
  if r>22:
   for n in range(60):
    a=tau*n/60+.07*k1+angle/6
    line(xc,yc,r-1,r-4 if n%5==0 else r-1,a,3 if n%5==0 else 14)
 # fractured gilded bezel
 for i,j,r,a in pixels(X,Y,88):
  shift=sin(a*8+1-angle*2)+.52*cos(12*a-angle*3)+.3
  if 80<r<85 and shift-.19*(r-82)>rand.random()-.45:
   p[i,j]=light(i,j,2.1+1.5*shade(a)+.9*cos(r*1.3),gold)
  if 76<r<77 and shift>.3: p[i,j]=7
 for n in range(700):
  a=rand.uniform(0,tau)
  r=rand.gauss(84,rand.uniform(2,15))
  if animate:a+=.09*sin(angle*2+a*3+r*.1)
  c=rand.choice((9,8,7,1,7))
  d.point(xy(X,Y,r,a),c)
  if rand.random()<.06:line(X,Y,r,r+rand.uniform(1,14),a,c)
 for n in range(12):
  a=tau*n/12-pi/2
  x,y=xy(X,Y,61+3*sin(angle*2+a*3) if animate else 61,a)
  disk(x,y,9,0)
  roman(n,x,y)
 # meteors streaming into distance
 for t in range(80):
  a=rand.random()*tau
  r=rand.uniform(89,146)
  if animate:r=86+(r-86+228*u)%77
  length=rand.uniform(7,48)
  c=rand.choice((3,4,7,14))
  line(X,Y,r,r+length,a, {3:14,4:6,7:8,14:6}[c])
  line(X,Y,r+length*.4,r+length,a,c)
  line(X,Y,r+length*.91,r+length,a,1 if c!=4 else 10)
 # center flare
 for a in range(4):
  angle=tau*a/4
  length=(47 if a%2==0 else 20)*(1+.22*sin(tau*u*3))
  line(X,Y,0,length,angle,3)
  line(X,Y,0,length*.7,angle,1)
  line(X,Y,0,14,angle+.7854,3)
  line(X,Y,0,9,angle+.7854,1)
 disk(X,Y,6,1)
 for x,y,r,c in [(124,77,8,7),(111,170,7,7),(50,40,5,7),(22,74,6,3),(37,145,5,7),(14,132,4,7),(99,113,4,3),(64,78,3,3),(94,26,4,7),(133,111,4,7),(71,178,4,7)]:
  spark(x,y,max(1,r*(.66+.6*sin(2*tau*u+x*.17+y*.56))) if animate else r,c)
 if animate:return im
 save(im,'uhr2')
if __name__=='__main__':
 clock()
 portal()
