from logo import *
import motion1,motion2,motion3,movingcube,skyline,winter
import subprocess,os,sys,functools
from concurrent.futures import ProcessPoolExecutor

names=['intro','winter1','uhr1','uhr2','bread','fahrt','cube','time','count','winter2','year','outro']
secs=[5,5,5,3,5,5,5,4,10,6,6,5]
fps=25
def water(im,t,y0):
 for y in range(y0,200):
  dx=round((.85+1.6*(y-y0)/(201-y0))*sin(y*2.35+6*t+sin(y*.43+4*t)))
  if dx:
   row=im.crop((0,y,160,y+1))
   im.paste(row,(dx,y));im.paste(row,(dx-160 if dx>0 else dx+160,y))
def sweep(im,t,lo,hi):
 p=im.load(); pos=244*((t+.04)%1)-26
 for j in range(lo,hi):
  x=round(pos-(j-lo)*.49)
  for i in range(max(0,x-6),min(160,x+9)):
   if p[i,j]:
    c=p[i,j];u=abs(i-x)
    if 1<=u<4 or i-x==6:p[i,j]={6:14,14:3,3:1,8:7,9:8,7:1}.get(c,c)
    elif u<1:p[i,j]=1
 for x,y in ([(12,21),(43,59),(76,22),(108,39),(146,21),(90,72),(59,93)] if lo==19 else [(14,118),(34,80),(61,59),(141,59),(84,91)]):
  q=max(0,1-abs(x+(y-lo)*.49-pos)/22)
  if q>.3:shine(im,x,y,round(5*q),3 if y<60 else 7)
@functools.lru_cache(maxsize=24)
def city(name,n):
 return skyline.count(n) if name=='count' else skyline.panorama(n)
def draw(name,t):
 if name=='bread':im=motion3.render(t/5)
 if name in ['uhr1','uhr2','fahrt']:im=motion1.render(name,t/(3 if name=='uhr2' else 5))
 if name in ['winter1','winter2']:im=motion2.render(name,t/5+(.82 if name=='winter2' else 0))
 if name=='cube':im=movingcube.render(t/5)
 if name=='intro':
  im=Image.open('intro.png').copy()
  sweep(im,t/2.6,19,108);water(im,t,179)
 if name in ('count','time'):
  im=city(name,10-int(t) if name=='count' else 56+int(t)).copy()
  water(im,t,173 if name=='count' else 151)
  for k,(x,y) in enumerate([(7,25),(138,24),(16,51),(93,8),(63,37)] if name=='count' else [(15,74),(98,21),(149,60),(37,73)]):
   q=sin(t*3+k*9.)
   if q>0:shine(im,x,y,round(2*q))
 if name=='year':
  winter.init(2);im=winter.im;stars(im,240)
  for i,(x,y,rad,cc) in enumerate([(4,48,31,[1,7,10,8]),(66,15,26,[1,3,14,6]),(144,26,32,[1,7,10,8]),(135,171,44,[1,10,4,2]),(16,171,43,[1,3,14,6]),(75,182,21,[1,7,8,10])]):
   motion2.burst(x,y,rad,cc,48,1,i*.17,.75,True,t/2.8,i)
  bevel(im,'2027',58,133,61,True,.18,80,8)
  sweep(im,t/2.6,58,120)
  d=ImageDraw.Draw(im);d.rectangle((17,136,143,154),0)
  letters(im,'HAPPY NEW YEAR',139,4,2,(1,1,3,3,14,3,1))
 if name=='outro':
  im=final(t*2.5)
  water(im,t,179)
  for x,y in [(9,42),(43,105),(140,22),(102,47),(112,104)]:
   if sin(t*3+x)>.25:shine(im,x,y,round(3*sin(t*3+x)))
 return limit(im)
def job(i):
 name=names[i]
 dst=BASE/'frames';dst.mkdir(exist_ok=True)
 frames=bytearray()
 for n in range(secs[i]*fps):
  im=draw(name,n/fps)
  frames.extend(im.tobytes())

 (dst/(name+'.bin')).write_bytes(frames)
 print(name,len(frames),flush=True)

if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as pool:list(pool.map(job,[i for i in range(12) if i!=7]))
