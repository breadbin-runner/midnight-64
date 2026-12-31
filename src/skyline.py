from logo import *
r=Random(2027)
def begin():
 global im,d
 im=new(160)
 d=ImageDraw.Draw(im)
def rect(a,b,c,f,v):d.rectangle((a,b,c,f),v)
def h(x,y,l,c):d.line((x,y,x+l-1,y),c)
def v(x,y,l,c):d.line((x,y,x,y+l-1),c)
def sky():
 for x in range(160):
  for y in range(150):
   q= y - 64 + 9*cos(x*.088)+3*cos(x*.25)+1.4*cos(x*.87)+4*sin(.28*y)
   f=int((q+4*((x+y)%2))/12)
   if f>=1:d.point((x,y),[0,6,6,14,4,10,4,6,4,6][min(f,9)])
 stars(im,123,33,83)
 for x,y in [(17,13),(66,73),(152,63),(121,8),(53,18),(82,5)]:shine(im,x,y,2)
def far():
 for i in range(45):
  x=r.randrange(-6,160); y=r.randrange(93,126); w=r.randrange(4,11)
  rect(x,y,x+w,144,6);h(x,y,w,r.choice((14,6,6)))
  for k in range(y+3,130,4):
   if r.random()<.54:h(x+1,k,w//2,r.choice([14,4]))
def building(x,y,w,base=149,c=14,windows=1,spire=0):
 g=6 if c in [14,3,1] else 4
 if spire:
  a=x+w//2
  v(a,y-spire,spire,0);v(a+1,y-spire,spire,c)
  d.point((a+1,y-spire-1),10)
  rect(a-1,y-spire*.53,a+2,y,0)
  rect(x+2,y-spire*.28,x+w-2,y,0)
  h(x+2,y-spire*.28,w-3,c)
 rect(x,y,x+w,base,0);v(x+w,y,base-y,g);h(x,y,w,c);h(x+1,y+1,w-2,g)
 if windows==0:
  for i in range(x+2,x+w,2):
   v(i,y+3,base-y-5,r.choice([g,c,0,g]))
 elif windows==1:
  for j in range(y+4,base-1,4):
   for i in range(x+1,x+w-1,2):
    if r.random()<.47:v(i,j,2,r.choice([c,c,g,7 if c==10 else 14]))
 else:
  for j in range(y+4,base-1,4):h(x+1,j,w-2,r.choice([c,g,0]))
def reflection(base):
 for j in range(base,200):
  k=j-base; x=0
  while x<160:
   w=r.randint(1,4+k//12)
   off=r.randint(-2-k//10,2+k//10)
   yy=base-1-k-r.randrange(0,4)
   for xx in range(x,min(x+w,160)):
    c=im.getpixel(((xx+off)%160,yy))
    if r.random()<.32:c=0
    d.point((xx,j),c)
   x+=w
  if k%4==0:h(r.randrange(140),j,r.randint(7,22),6)
def bridge():
 for x in range(160):
  j=round(131-22*((x-80)/54)**2) if 26<=x<=134 else round(109+19*(1-((x if x<80 else 160-x)/26)**2))
  v(x,j,2,0)
  if x%4==0:v(x,j+2,134-j,0);d.point((x,j),7)
  else:d.point((x,j),8)
 for x in [26,134]:
  rect(x-3,106,x+3,151,0);v(x-2,108,39,14);v(x+2,108,39,6);h(x-3,106,7,3)
  for y in (111,120,128):h(x-3,y,7,6)
  v(x,102,3,10)
 rect(0,134,159,139,0)
 for k in range(160):
  d.point((k,135),r.choice([7,8,7,7,0,10]));d.point((k,138),14)
 for x in range(5,160,20):rect(x,139,x+2,150,0)
def clock(sec=56):
 digit={'9':'abcdfg','7':'abc','2':'abdeg','3':'abcdg','5':'acdfg','8':'abcdefg','6':'acdefg'}
 for x,n in zip([12,32,63,83,114,134],'2358'+str(sec)):
  y=24
  for s in digit[n]:
   if s in 'agd':
    j=y+2+18*'agd'.index(s)
    for k in range(-2,3):h(x+1+abs(k),j+k,14-2*abs(k),[14,3,1,3,14][2+k])
   else:
    i=x+(1 if s in 'ef' else 14)
    j=y+(4 if s in 'fb' else 22)
    for k in range(-1,2):v(i+k,j+abs(k),15-2*abs(k),[14,1,3][1+k])
 for x in (55,106):
  for y in (35,53):rect(x-1,y-2,x+1,y+2,7)
def panorama(sec=56):
 global r
 r=Random(2027)
 begin();sky();far()
 for i in range(23):
  x=r.randrange(-4,152); y=round(r.uniform(75,117)+28*(1-abs(x-80)/80))
  building(x,y,r.randrange(6,14),150,r.choice([3,14,4,10]),r.randrange(3),r.choice([0,5,12]))
 for x,y,w,c,m,sp in [(-2,76,12,3,1,11),(12,90,8,10,2,0),(33,89,13,14,1,16),(50,110,7,3,0,0),(92,100,10,10,2,8),(115,77,10,3,0,10),(140,91,9,10,2,13),(150,71,12,14,1,7)]:
  building(x,y,w,150,c,m,sp)
 bridge();reflection(151)
 clock(sec)
 rect(12,5,148,17,0)
 letters(im,str(120-sec)+' SECONDS TO MIDNIGHT',8,1,1)
 return im
def count(n):
 global r
 r=Random(1701)
 begin();sky();far()
 # copper lookout on either side
 for x,y,w,c,m,sp in [(2,77,13,3,2,24),(26,60,10,14,2,14),(142,60,12,4,0,9),(10,95,13,4,1,16),(-4,121,18,3,1,0),(129,91,16,14,1,13),(15,111,12,14,2,0),(147,118,19,10,2,22),(25,87,16,3,1,9),(120,72,16,10,1,19)]:
  building(x,y,w,172,c,m,sp)
 for x,y,c in [(4,46,3),(154,36,14),(42,21,3),(132,15,3)]:shine(im,x,y,2,c)
 for k in range(5):
  x=41+k*16; y=[45,34,25,34,45][k]
  building(x,y,15,172,14,1,19 if k==2 else 11)
  rect(x+1,y+3,x+14,171,0)
  v(x,y+1,165-y,6)
  v(x+14,y+3,163-y,6)
  h(x,y+3,14,3)
  for t in range(y+7,51,5):
   for j in range(4):h(x+j*3+2,t,2,r.choice([6,14,0]))
  h(x+1,54,13,14);h(x+1,156,13,14)
  for j in range(4):
   v(x+j*3+2,161,9,6)
   if r.random()<.54:v(x+j*3+2,162,4,3)
 for i in range(25):
  x=42+i*3+i//5
  for j in range(21):
   y=58+j*4+j//6*4
   if n!=10:
    ix=(i-5)//3; iy=j//3;lit=0<=ix<5 and bytes.fromhex(font[str(n)])[ix]&(1<<iy)
   else:
    ix=i//2;lit=(0<=ix<5 or 6<=ix<11) and bytes.fromhex(font['1' if ix<5 else '0'])[ix%6]&(1<<(j//3))
   c=r.choice([6,11,0,11,11]) if not lit else r.choice([7,7,7,1])
   rect(x,y,x+1,y+2,c)
   if lit:h(x,y+2,2,8 if j%3==2 else 7)
 rect(0,170,159,174,0)
 for i in range(0,160,2):h(i,170,1,r.choice((7,7,3,14,10)))
 reflection(173)
 return im
if __name__=='__main__':save(panorama(),'time');save(count(3),'count')
