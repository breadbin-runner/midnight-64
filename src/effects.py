"""Generate 24 x 21 hires sprite definitions, scroll font and choreography."""
from blocks import *
from math import *
from PIL import Image,ImageDraw
from logo import font
def pieces():
 sb=bytearray()
 for n in range(32):
  pic=Image.new('1',(24,21)); d=ImageDraw.Draw(pic)
  if 0<n<=9:
   r=n
   d.line((11-r,10,11+r,10),1);d.line((11,10-r,11,10+r),1)
   if r>3:d.polygon([(11,10-r//2),(9,10),(11,10+r//2),(13,10)],1)
   if r>6:
    for s in (-1,1):
     d.line((11+r//2*s,10+r//2,11-r//2*s,10-r//2),1)
  elif n in (10,11,12):
   d.ellipse((10,9,12,11),1)
   if n>10:
    for j in range(6):
     a=j*pi/3+n
     x=round(cos(a)*(n-7));y=round(sin(a)*(n-7))
     d.line((11,10,11+x,10+y),1)
  elif n==13:
   d.polygon([(1,10),(20,9),(23,11),(20,12)],1)
   d.line((6,12,14,12),1)
  elif 14<=n<=21:
   q=(n-14)*pi/4
   d.line((11,10,11+round(10*cos(q)),10+round(10*sin(q))),1,width=2)
  elif n==22:
   d.line((2,12,19,7),1);d.ellipse((17,6,20,9),1)
  elif n==23:
   d.line((5,11,17,11),1);d.line((10,9,12,9),1);d.line((9,10,13,10),1)
  elif n>=24:
   v=round((n-23)*2.5)
   for i in range(0,v,3):d.rectangle((7,19-i,16,20-i),1)
  sb+=pic.tobytes()+bytes(1)
 (DST/'sprites.bin').write_bytes(sb)
 fb=bytearray(7*256)
 for char,hexstr in font.items():
  for j in range(7):
   fb[256*j+ord(char)]=sum((1<<(6-i)) for i,k in enumerate(bytes.fromhex(hexstr)) if k&(1<<j))
 (DST/'font.bin').write_bytes(fb)
 (DST/'wave.bin').write_bytes(bytes(round(4+4*sin(tau*i/256)) for i in range(256)))
 (DST/'colors.bin').write_bytes(bytes([7,7,1,1,3,3,1,1][i//32] for i in range(256)))
def scroller(s,age,y):
 line=' '*23+s+' '*24
 idx=age//8
 if idx>len(line)-24:return None
 return line[idx:idx+24].encode('ascii')+bytes([16-(age%8)*2,(age*3)&255,y])+bytes(5)+b'\xff'
def objects(s,t,frame,levels):
 # Coordinates measured in 320 x 200. VIC adds 24/50 before clipping.
 if s=='time':
  for start,msg in [(3,'AS THE LAST LIGHTS OF 2026 FADE ...   A SALUTE TO THE PEOPLE WHO KEEP THESE MACHINES ALIVE.'),(25,'TO THE CODERS ... THE PIXEL ARTISTS ... THE SID MUSICIANS ... AND TO YOU.    THANK YOU!')]:
   f=frame-start*50
   if f>=0:
    txt=scroller(msg,f,119)
    if txt:return txt
 if s=='outro':
  line='KEEP THE C64 ALIVE!    HERE IS TO NEW FRIENDS AND NEW ADVENTURES IN 2027 ...    HAPPY NEW YEAR!'
  txt=scroller(line,frame,129)
  if txt:return txt
 packet=bytearray(33)
 def put(i,x,y,shape,c):
  x=round(x)+13;y=round(y)+40
  if not (0<=x<344 and 43<=y<=234 and shape):return
  packet[4*i:4*i+4]=bytes((x&255,y,shape|((x>>8)<<7),c))
  packet[32]|=1<<i
 pulse=(1-(t*2)%1)**4
 for i in range(8):
  q=t*tau+i*2.39
  c=(1,3,7,1,14,3,7,1)[i]
  k=round(7*max(0,sin(q*.69))**4)
  if s in ('intro','year','outro'):
   x,y=([(22,21),(76,60),(152,22),(219,39),(292,21),(177,73),(115,93),(281,55)] if s=='intro' else [(29,118),(62,80),(120,60),(280,59),(168,91),(85,112),(247,104),(113,140)] if s=='year' else [(23,58),(265,44),(213,115),(43,30),(274,74),(117,13),(195,12),(9,101)])[i]
   put(i,x,y,k,c)
  if s=='winter1':
   y=-6+((i*79+t*(25+i*5))%206)
   x=19+i*39+12*cos(q*.28)+5*sin(q*.65)
   put(i,x,y,10 if i%2 else 11+int(sin(q*.33)>0),1 if i%3 else 3)
  if s in ('uhr1','uhr2','vortex','vector','cube'):
   a=(i/8+t*(.07 if s=='uhr1' else .2))*tau
   if s=='uhr1':rx=112+8*sin(q*.25);ry=83+4*sin(q*.25)
   else:rx=170*((t*.53+i*.125)%1);ry=rx*.75
   x=159+rx*cos(a);y=99+ry*sin(a)
   if s in ('cube','vector') and rx<97:continue
   put(i,x,y,1+round(pulse*4) if s=='uhr1' else 1+int(rx/35),c if s!='uhr1' else 7)
  if s=='bread':
   # Eight small spectrum columns on the circuit-board floor.
   col=[2,10,8,7,5,3,14,4][i]
   put(i,95+i*19,183,24+levels[i],col)
  if s=='fahrt':
   z=(i//2/4+t*1.1)%1
   put(i,160+(1 if i%2 else -1)*(59+110*z*z),117+87*z*z,15 if i%2 else 17,3 if t%2<1 else 10)
  if s=='time':
   if i<5:
    put(i,(i*69+27)%320,69+7*cos(q*.15),k,c)
   else:
    put(i,(t*48-18*(i-5))%385-31,88-20*sin(t*.84+i*.02),22 if i==5 else 1,1 if i==5 else 14)
  if s=='count':
   a=(i/8+t*.23)*tau
   put(i,160+99*cos(a),101+86*sin(a),1+round(pulse*6),7 if i%2 else 1)
  if s=='winter2':
   a=i/8*tau+.4*int(t)
   z=t%1;r=(1-(1-z)**3)*66
   x=(54,170,267,122,211)[int(t)%5];y=36+12*sin(int(t))
   put(i,x+cos(a)*r,y+sin(a)*.70*r+36*z*z,9-round(8*z),[7,3,10,1,14][int(t)%5])
 if packet[32]==254:packet[32]=252
 elif packet[32]==255:packet[32]=254
 return bytes(packet)
if __name__=='__main__':pieces()
