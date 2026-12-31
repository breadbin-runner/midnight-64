from c64 import *
from math import *
from random import Random
# Sloped bevel type cut on a 16 by 24 unit grid. Contours clockwise; extra contours carve counters.
glyphs={
'M':(20,'0 24 0 0 6 0 10 10 14 0 20 0 20 24 15 24 15 10 10 21 5 10 5 24'),
'I':(5,'0 0 5 0 5 24 0 24'),
'D':(16,'0 0 11 0 16 6 16 18 11 24 0 24','5 5 9 5 11 8 11 16 9 19 5 19'),
'N':(16,'0 24 0 0 5 0 11 13 11 0 16 0 16 24 11 24 5 11 5 24'),
'G':(16,'16 0 16 5 7 5 5 8 5 17 7 19 11 19 11 14 8 14 8 10 16 10 16 24 4 24 0 19 0 5 4 0'),
'H':(16,'0 0 5 0 5 9 11 9 11 0 16 0 16 24 11 24 11 14 5 14 5 24 0 24'),
'T':(15,'0 0 16 0 16 5 10 5 10 24 5 24 5 5 0 5'),
'U':(16,'0 0 5 0 5 17 7 19 9 19 11 17 11 0 16 0 16 19 12 24 4 24 0 19'),
'L':(14,'0 0 5 0 5 19 14 19 14 24 0 24'),
'A':(16,'0 24 0 5 4 0 12 0 16 5 16 24 11 24 11 16 5 16 5 24','5 11 5 7 7 5 9 5 11 7 11 11'),
'E':(14,'14 0 14 5 5 5 5 10 12 10 12 14 5 14 5 19 14 19 14 24 0 24 0 0'),
'6':(16,'16 0 16 5 7 5 5 7 5 9 13 9 16 13 16 20 13 24 3 24 0 20 0 6 5 0','5 14 10 14 11 15 11 18 10 19 6 19 5 18'),
'4':(17,'5 0 11 0 5 14 10 14 10 8 15 8 15 14 17 14 17 19 15 19 15 24 10 24 10 19 0 19 0 13'),
'2':(16,'0 8 0 4 4 0 12 0 16 4 16 11 13 14 5 17 5 19 16 19 16 24 0 24 0 16 3 13 11 10 11 6 10 5 6 5 5 6 5 8'),
'0':(16,'0 5 4 0 12 0 16 5 16 19 12 24 4 24 0 19','5 7 7 5 9 5 11 7 11 17 9 19 7 19 5 17'),
'7':(16,'0 0 16 0 16 6 8 24 2 24 11 5 0 5')}
def bevel(im,s,y,w,h,gold=False,slant=.19,cx=80,depth=5):
 m=Image.new('1',im.size); d=ImageDraw.Draw(m)
 sw=sum(glyphs[g][0]+2 for g in s)-2
 a=0
 for g in s:
  gw,*polys=glyphs[g]
  for k,poly in enumerate(polys):
   pp=list(map(int,poly.split()))
   d.polygon([(round(cx-w/2+w*(a+x)/sw+(12-b)*slant*h/24),round(y+b*h/24)) for x,b in zip(pp[::2],pp[1::2])],fill=int(k==0))
  a+=gw+2
 coords=[(i,j) for i in range(160) for j in range(200) if m.getpixel((i,j))]
 p=im.load()
 for i,j in coords:
  for dx,dy in [(0,-1),(1,0),(-1,0),(0,depth+1),(-1,depth+1),(1,depth+1),(-1,depth//2),(-2,depth//2),(-2,depth)]:
   if 0<=i+dx<160 and 0<=j+dy<200:p[i+dx,j+dy]=0
 for dz in range(depth,0,-1):
  for i,j in coords:
   p[i-dz//4,j+dz]=(9 if dz>depth*.42 else 8) if gold else (6 if dz>2 else 14)
 for i,j in coords:
  yy=(j-y)/h
  scale=[1,7,7,8,8,8,7,7,7,1,1,9,8,8,8,7,7,1,7,8,9,8,7,1] if gold else [1,3,14,14,6,6,14,14,3,3,1,1,6,6,6,14,14,3,3,1,3,14,14,1]
  c=scale[round(yy*23)]
  if not m.getpixel((i,j-1)):c=1
  elif not m.getpixel((i-1,j)):c=1 if yy<.5 else (7 if gold else 3)
  elif not m.getpixel((i+1,j)):c=8 if gold else 6
  elif not m.getpixel((i,j+1)):c=7 if gold else 3
  p[i,j]=c
def shine(im,x,y,r=3,col=3):
 d=ImageDraw.Draw(im); d.line((x-r,y,x+r,y),col);d.line((x,y-2*r,x,y+2*r),col)
 if r>2:
  for i in (-1,1):
   for j in (-1,1):d.point((x+i*2,y+3*j),col)
 d.line((x,y-r,x,y+r),1);d.line((x-1,y,x+1,y),1)
font=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!-. ',
['7e1111117e','7f49494936','3e41414122','7f4141221c','7f49494941','7f09090901','3e4149497a','7f0808087f','41417f4141','2040413f01','7f08142241','7f40404040','7f020c027f','7f0408107f','3e4141413e','7f09090906','3e4151215e','7f09192946','2649494932','01017f0101','3f4040403f','1f2040201f','7f2018207f','6314081463','0304780403','6151494543','3e4141413e','00427f4000','6251494946','2241494936','1814127f10','2745454539','3e49494932','0161110907','3649494936','264949493e','005f00','08080808','006000','0000']))
def letters(im,s,y,gap=2,scale=1,cl=(1,1,7,7,8,7,7),wave=0,center=80,phase=0):
 cols=[i for c in s for i in list(bytes.fromhex(font[c]))+[0]*gap][:-gap]
 x=center-len(cols)//2
 d=ImageDraw.Draw(im)
 for i,b in enumerate(cols):
  for j in range(7):
   if b&(1<<j):
    yy=y+scale*j+round(wave*sin((i-10)/14+phase))
    d.line((x+i,yy,x+i,yy+scale-1),cl[j%len(cl)])
def stars(im,n=220,seed=64,h=200):
 r=Random(seed);d=ImageDraw.Draw(im)
 for i in range(n):d.point((r.randrange(160),r.randrange(h)),r.choice([6,6,14,3,15,1]))
def wings(im,x,y):
 d=ImageDraw.Draw(im)
 for k,c in enumerate([2,8,7,5,14]):
  for a in range(2):
   x0=x+7*k;x1=52+(-k)
   for yy in range(4):
    xx=x0+yy
    if a:d.line((159-x1,y+k*5+yy,159-xx,y+k*5+yy),c)
    else:d.line((xx,y+k*5+yy,x1,y+k*5+yy),c)
def opening():
 im=Image.open(BASE/'winter3.png').copy()
 ImageDraw.Draw(im).line((105,143,103,137),0)
 stars(im,156,62,110)
 for x,y in [(4,14),(111,75),(24,67),(80,9),(146,103),(31,16),(68,70),(140,11)]:shine(im,x,y,2)
 wings(im,10,71)
 bevel(im,'MIDNIGHT',21,143,39,False,.21,79,6)
 bevel(im,'64',60,52,43,True,.23,80,5)
 for x,y in [(11,22),(55,39),(130,21),(142,60),(39,60),(94,60),(57,96)]:shine(im,x,y,3)
 # Put subtitle between mountains and horizon.
 for y in range(110,123):
  ImageDraw.Draw(im).line((14,y,145,y),0)
 letters(im,'ULTIMATE EDITION',113,3)
 save(im,'intro')
def bread():
 im=Image.open(BASE/'ultimate.png').copy();d=ImageDraw.Draw(im)
 for k,c in enumerate([2,8,7,5,14]):
  d.line((6,6+2*k,30,6+2*k),c);d.line((129,6+2*k,153,6+2*k),c)
 letters(im,'COMMODORE 64',7,3)
 bevel(im,'ULTIMATE',19,131,28,False,.23,80,4)
 for x,y in [(18,19),(44,46),(90,32),(147,19)]:shine(im,x,y,2)
 save(im,'bread')
def final(f=0):
 im=Image.open(BASE/'winter3.png').copy();stars(im,100,5,104)
 # curved ribbons of light behind a small heart
 d=ImageDraw.Draw(im)
 for j,c in enumerate([2,8,7,5,14]):
  for x in range(160):
   y=24+round(10*sin((x-79)/17+f)) + j*2
   if x<59 or x>99:d.line((x,y,x,y+1),c)
 for t in range(320):
  a=t*2*pi/320;x=16*sin(a)**3; y=13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a)
  d.line((round(80+x),round(21-1.3*y),round(80+x),round(21-1.3*y)+2),10)
 letters(im,'64',22,1,2,(1,1,7,7,7,8,7))
 letters(im,'HAPPY NEW YEAR!',53,3,2,(1,1,3,3,14,3,1))
 letters(im,'KEEP THE C64 ALIVE!',84,2,2,wave=5,phase=f)
 for x,y in [(17,55),(142,82),(92,9),(66,105),(34,93),(109,54)]:shine(im,x,y,2)
 return im
def years():
 import winter as w
 w.init(2);im=w.im;stars(im,240)
 for x,y,r,colors in [(4,48,31,[1,7,10,8]),(66,15,26,[1,3,14,6]),(144,26,32,[1,7,10,8]),(135,171,44,[1,10,4,2]),(16,171,43,[1,3,14,6]),(75,182,21,[1,7,8,10])]:
  w.boom(x,y,r,colors,38,1,x+1,True)
 bevel(im,'2027',58,133,61,True,.18,80,8)
 for x,y in [(20,58),(43,91),(63,119),(99,58),(122,91),(147,58)]:shine(im,x,y,3,7)
 d=ImageDraw.Draw(im)
 d.rectangle((17,136,143,154),0)
 letters(im,'HAPPY NEW YEAR',139,4,2,(1,1,3,3,14,3,1))
 save(im,'year')
if __name__=='__main__':opening();bread();save(final(),'outro');years()
