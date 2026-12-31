from logo import *
from random import Random
def vortex(n,length=100):
 # A twisted 3D tube with travelling bands of coloured projected light.
 im=new(160);d=ImageDraw.Draw(im); t=n/length
 ramp=(6,6,14,3,1,3,14,6,0,6,4,10,7,10,4,6)
 p=im.load()
 for y in range(200):
  for x in range(160):
   u=x-80-15*cos(t*tau); v=(y-99-19*sin(t*tau))*.74
   r=hypot(u,v)
   a=atan2(v,u)
   if r<6:continue
   depth=212/(r+3)
   phase=(a/tau*8+2*t+.45*sin(a*3+tau*t+depth*.65))
   j=int(phase%2*8)
   h=(depth-t*8+.35*cos(a*4+tau*t))
   col=ramp[(j+int(h//2)*8)%16]
   if r<13:col=6 if (x+y)%2==1 or r<9 else 14
   if h%1<.072:col=1 if (x+y)%2==0 else 3
   elif h%1<.22:col=0
   elif h%1<.3 and j%2==1:col=6
   if r>94 and (x+y)%2==0:col=6
   p[x,y]=col
 for i in range(45):
  a=i*2.39996; r=7+90*((t*2+i*.369)%1)**2
  x=80+15*cos(t*tau)+cos(a)*r;y=99+19*sin(t*tau)+sin(a)*r*1.35
  d.line((x,y,x+.064*cos(a)*r,y+.086*sin(a)*r),1)
 return im
def vector(n,length=125):
 im=new(160);d=ImageDraw.Draw(im);t=n/length
 # aurora and a moving perspective floor
 for x in range(160):
  h=129+round(9*sin(x/16+t*tau)+9*sin(x/9-t*tau))
  for j in range(0,42):
   y=h+j
   if y>=159:break
   c=[6,6,14,4,10,4,6][j//6]
   if j>12 or ((x+y)%2 and j>4):d.point((x,y),c)
 stars(im,138,88,135)
 for x in range(-260,439,25):d.line((80+int((x-80)*.105),158,x,201),6)
 for i in range(13):
  y=158+41*((i+2*t)%13/13)**3
  d.line((0,y,159,y),14 if y<176 else 4)
 # A nested pair of wireframe cubes and a crystalline octahedron.
 def pt(i,j,k,s,q,off):
  a=q*tau*2+off;b=.3+q*tau;c=q*tau+.4
  u=cos(a)*i-sin(a)*k;v=sin(a)*i+cos(a)*k
  w=j*cos(b)+v*sin(b);z=v*cos(b)-j*sin(b)
  x=cos(c)*u-sin(c)*w;y=sin(c)*u+cos(c)*w
  return (round(80+13*sin(q*tau)+s*x/(1-.15*z)),round(81+8*cos(q*tau*2)+1.4*s*y/(1-.15*z)),z)
 for step in (7,5,3,0):
  pts=[pt(2*(k&1)-1,2*(k>>1&1)-1,2*(k>>2)-1,30+6*sin(2*tau*t),t-step/length,0) for k in range(8)]
  for i,(x,y,z) in enumerate(pts):
   for j in (1,2,4):
    if i&j:continue
    u,v,w=pts[i|j]
    c=6 if step==7 else 4 if step==5 else 14 if step==3 else 3 if z+w<0 else 1
    d.line((x,y,u,v),c)
    if not step and z+w>0:d.line((x,y+1,u,v+1),3)
  if not step:
   for x,y,z in pts:shine(im,x,y,2 if z>0 else 1,3)
 pts=[pt(*k,25,-t,.8) for k in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
 faces=[(i,j,k) for i in (0,1) for j in (2,3) for k in (4,5)]
 for f in sorted(faces,key=lambda f:sum(pts[i][2] for i in f)):
  a,b,c=f;points=[pts[j][:2] for j in f]
  d.polygon(points,[9,8,7,10,2,8,7,9][faces.index(f)],outline=1 if sum(pts[i][2] for i in f)>1 else 7)
 return im
def build(pair):
 name,func,num=pair
 buf=bytearray()
 for n in range(num):
  im=limit(func(n,num))
  if n==20:im.resize((800,600),0).save(name+'_view.png')
  buf.extend(im.tobytes())
 (BASE/'frames'/(name+'.bin')).write_bytes(buf)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(build,[('vortex',vortex,100),('vector',vector,125)]))
