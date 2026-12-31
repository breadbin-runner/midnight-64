from logo import *
import skyline
from random import Random
from math import *
from PIL import ImageChops
# The clock and the city use separate banks of strips. The skyline travels
# independently while the 6510 plays the ticker and the star sprites.
def top(n):
 skyline.begin()
 pic=skyline.im
 stars(pic,120,33,76)
 d=ImageDraw.Draw(pic)
 d.rectangle((8,5,152,17),0)
 letters(pic,str(n)+' SECONDS TO MIDNIGHT',8,1,1)
 sex='2358'+str(120-n) if n>60 else '2359%02d'%(60-n)
 segments=['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg']
 for x,n0 in zip([12,32,63,83,114,134],sex):
  y=24
  for s in segments[int(n0)]:
   if s in 'agd':
    j=y+2+18*'agd'.index(s)
    for k in range(-2,3):skyline.h(x+1+abs(k),j+k,14-2*abs(k),[14,3,1,3,14][2+k])
   else:
    i=x+(1 if s in 'ef' else 14)
    j=y+(4 if s in 'fb' else 22)
    for k in range(-1,2):skyline.v(i+k,j+abs(k),15-2*abs(k),[14,1,3][1+k])
 for x in (55,106):
  for y in (35,53):skyline.rect(x-1,y-2,x+1,y+2,7)
 for x,y in [(5,42),(118,20),(35,73),(151,64),(84,72)]:shine(pic,x,y,2)
 return limit(pic).tobytes()[:12800]
def landscape():
 skyline.begin()
 r=skyline.r=Random(7004)
 skyline.far()
 for x in range(-8,160,9):
  y=r.randint(99,131)
  skyline.building(x,y,r.randint(6,15),155,r.choice([3,14,4,10]),r.randrange(3),r.choice([0,5,12]))
 for x,y,w,c,m,sp in [(-2,102,12,3,1,11),(12,106,8,10,2,0),(33,99,13,14,1,14),(50,121,7,3,0,0),(64,119,10,3,2,13),(92,113,10,10,2,8),(115,103,10,3,0,9),(140,115,9,10,2,14),(150,104,12,14,1,7)]:
  skyline.building(x,y,w,156,c,m,sp)
 town=skyline.im.copy()
 skyline.begin();skyline.bridge()
 bridge=skyline.im.copy()
 return town,bridge
def panorama():
 town,bridge=landscape()
 for i in range(160):
  r=skyline.r=Random(60)
  skyline.begin();im=skyline.im
  for x in range(160):
   z=x*.03927;w=tau*i/160
   for y in range(80,146):
    t=y-91+6*cos(2*z+w)+4*sin(5*z-w)+2*cos(9*z+w)+((x+y)%2)*4
    if t>0:im.putpixel((x,y),[6,6,14,4,4,10,4,6,14][min(8,int(t/6))])
   j=next((y for y in range(84,150) if town.getpixel(((x+i)%160,y))),149)
   for y in range(j,151):im.putpixel((x,y),town.getpixel(((x+i)%160,y)))
  for x in range(160):
   for y in range(102,151):
    c=bridge.getpixel((x,y))
    if c or 134<=y<=139 or 134<=y<=150 and x%20 in (5,6,7):im.putpixel((x,y),c)
  for j in range(7):
   x=round((i*3+j*21.5)%160);skyline.h(x,133,2,[7,1,10][j%3])
  skyline.reflection(151)
  for y in range(151,200):
   dx=round((.95+.026*(y-151))*sin(y*2.35+tau*11*i/160))
   row=im.crop((0,y,160,y+1));im.paste(ImageChops.offset(row,dx,0),(0,y))
  yield limit(im).tobytes()[12800:]
if __name__=='__main__':
 path=BASE/'frames'
 (path/'seconds.bin').write_bytes(b''.join(top(n) for n in range(64,10,-1)))
 (path/'pan.bin').write_bytes(b''.join(panorama()))
