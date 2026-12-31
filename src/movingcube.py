from logo import *
def render(t):
 im=new(160)
 d=ImageDraw.Draw(im)
 r=Random(64)
 for x in range(160):
  for y in range(153):
   phase=(y+11*sin(x/13+.1*y+tau*t)+16*sin(x/23-y*.03+tau*t)+3*sin(y/7))/160
   v=phase+.025*((x+y)%2)
   if v>.35: im.putpixel((x,y),[6,6,6,14,4,10,4,4,6,6,14][int((v-.35)*14)%11])
 stars(im,166,96,98)
 for x,y in [(86,8),(20,13),(142,45),(12,73),(118,28),(53,31)]:shine(im,x,y,2)
 for i in range(90):
  a=r.uniform(0,tau);rr=(r.uniform(0,70)+t*140)%70+40
  x=80+rr*cos(a);y=86+rr*sin(a)*1.45
  d.line((x,y,x+10*cos(a),y+14*sin(a)),r.choice([6,14,3,1]))
 # cloth checkerboard with perspective
 def pos(i,j):
  j+=t*2
  z=1/(1.06-j*.050)
  return 81+i*z*4.4,110+22*z+8*cos(i*.45+j*.45+tau*t)+4*sin(.81*j+i*.12)
 for j in range(19):
  for i in range(-23,23):
   p=[pos(i,j),pos(i+1,j),pos(i+1,j+1),pos(i,j+1)]
   c=0 if (i+j)%2 else [6,14,3,14,6,4,10,4][int(2.5+sin(i*.45+j*.45+tau*t)*2+j/5)%8]
   d.polygon(p,fill=c)
   if c==0:d.line(p[:2],6)
 # projected faces
 def vertex(x,y,z):
  theta=.70+.53*sin(tau*t)
  ax=.42+.16*cos(tau*t*2)
  az=-.17-.24*sin(tau*t)
  u=x*cos(theta)-z*sin(theta)
  v=x*sin(theta)+z*cos(theta)
  w=y*cos(ax)+v*sin(ax)
  dist=v*cos(ax)-y*sin(ax)
  sc=32.4/(1-.093*dist)
  return round(80+sc*(u*cos(az)-w*sin(az))),round(83+5*sin(tau*t)+sc*1.35*(u*sin(az)+w*cos(az)))
 A,B,C,D,E,F,G=[vertex(*pt) for pt in ((-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1),(1,-1,-1),(1,1,-1),(-1,-1,-1))]
 def plane(corners,colors):
  def coord(u,v):
   a,b,c,d=corners
   return tuple(round((1-v)*((1-u)*a[k]+u*b[k])+v*((1-u)*d[k]+u*c[k])) for k in range(2))
  def patch(poly,c):d.polygon([coord(*v) for v in poly],fill=c)
  def rect(x,y,w,h,c):patch([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c)
  for k,c in enumerate(colors):
   q=k*.027;rect(q,q,1-2*q,1-2*q,c)
  return patch,rect,coord
 for off in range(4):d.polygon([(x,y+off) for x,y in [A,G,E,F,C,D]],0)
 p,b,pt=plane((A,G,E,B),[1,6,3,14,6])
 for j,c in enumerate([2,8,7,5,14]):
  b(.14,.16+.14*j,.71,.12,c)
 p,b,pt=plane((B,E,F,C),[3,6,14,6,0])
 for digit,col in [('6',.18),('4',.555)]:
  for i,n in enumerate(bytes.fromhex(font[digit])):
   for j in range(7):
    if n&(1<<j):b(col+i*.059,.26+.068*j,.065,.067,7 if j<4 else 8)
 for k in range(3):b(.17,.79+k*.025,.64,.014,14)
 p,b,pt=plane((A,B,C,D),[1,6,3,14,0])
 b(.127,.12,.74,.76,1)
 def arc(radius,a):return (.467+radius*cos(a),.505+radius*sin(a))
 p([arc(.296,radians(i)) for i in range(305,54,-3)]+[arc(.163,radians(i)) for i in range(55,306,3)],6)
 p([(.48,.39),(.83,.39),(.73,.48),(.48,.48)],6)
 p([(.48,.525),(.73,.525),(.83,.615),(.48,.615)],2)
 d.line([D,C,B,E],14)
 for x,y in (A,B,C,E):shine(im,x,y,3)
 return im
