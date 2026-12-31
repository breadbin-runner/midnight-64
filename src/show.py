"""Compile the 15037-frame show. The register file, strip atlas, and sprite
choreography remain independently editable; there is no video decoder."""
from packgfx import *
import effects
def play():
 effects.pieces()
 directory=table()
 b.lookup={}
 music=(ROOT/'music.bin').read_bytes()
 assert len(music)==N*50
 def ptr(s,n):return directory[s][int(n)%len(directory[s])]
 def frame(s,j,t):
  if s=='uhr2' and t>=8:return 'vortex',ptr('vortex',(t-8)*20)
  if s=='cube' and 10<=t<20:return 'vector',ptr('vector',(t-10)*25)
  if s=='count':return s,ptr(s,min(249,int(t*25)))
  if s=='time':
   # Independent clock, skyline and water tracks. Drift into the city as the
   # clock approaches zero; the bridge remains in the foreground.
   tick=min(53,int(t))
   h=ptr('seconds',tick)
   x=t*5.2+t*t*.062
   a=ptr('pan',x);w=ptr('pan',t*18.2)
   return s,h+a[:18]+w[18:]
  if s=='uhr1':idx=t*10+t*t*.47
  elif s=='winter2':idx=t*25+8*sin(tau*t/6)
  elif s=='cube':idx=(t if t<10 else t-20)*25
  elif s=='bread':idx=t*20.833333
  elif s=='fahrt':idx=t*21+4*sin(t*.54)
  elif s=='year':idx=t*25
  elif s=='winter1':idx=t*20
  elif s=='uhr2':idx=t*18.75
  else:idx=t*25
  return s,ptr(s,idx)
 # Fade a strip's colour sources through graded VIC colours. Slot 00 stays
 # black, so even the short midnight flash retains silhouettes.
 fade=[[0]*16,[0,6,0,6,0,0,0,6,0,0,0,0,0,6,0,6],
       [0,14,9,6,6,11,11,8,9,0,2,0,11,5,6,12],
       [0,15,2,14,4,5,6,10,8,9,2,11,12,3,14,12],
       list(range(16)),[0,1,10,1,14,13,14,1,7,8,7,12,15,1,3,1],
       [0,1,7,1,3,1,3,1,7,7,1,15,1,1,1,1]]
 tables=[bytes(colors[i&15]+16*colors[i>>4] for i in range(256)) for colors in fade]
 def shade(raw,levels):
  if all(v==4 for v in levels):return raw
  q=bytearray(raw)
  for band,level in enumerate(levels):
   if level==4:continue
   for off in [band*9+3,band*9+6]:
    src=int.from_bytes(raw[off:off+3],'little')
    q[off:off+3]=add(bytes(b.buf[src:src+200]).translate(tables[level]))
  return bytes(q)
 # Cell-aligned optical wipes with a one-cell illuminated edge.
 def wipe(old,new,k,r):
  result=bytearray()
  for band in range(5):
   for j,sz in enumerate((8,1,1)):
    p=9*band+3*j
    start=int.from_bytes(old[p:p+3],'little')
    source=int.from_bytes(new[p:p+3],'little')
    cells=bytearray(b.buf[start:start+200*sz])
    for cell in range(200):
     x=cell%40+.5;y=cell//40+.5+band*5
     if k==2:d=hypot(x-26,(y-10)*1.2)/32
     elif k==3:d=hypot(x-20,(y-12.5)*1.2)/25
     elif k==4:d=abs(y-12.5)/13
     elif k==5:d=(abs(x-20)*.87+y)/43
     elif k==10:d=(abs(x-20)+abs(y-12.5))/33
     else:d=(x+.32*y)/48
     i=cell*sz
     if d<r:cells[i:i+sz]=b.buf[source+i:source+i+sz]
     elif d<r+.023:
      cells[i:i+sz]=[b'\x55'*8,bytes([0x70 if k in (2,10) else 0x30]),b'\0'][j]
    result+=add(bytes(cells))
  return bytes(result)
 transitions={1:12,2:15,3:14,4:12,5:14,10:14}
 meter=[0]*8
 for k,s in enumerate(names):
  begin=cut(starts[k]);end=cut(starts[k+1]);print(begin,end,s,len(b.buf))
  for j in range(end-begin):
   f=j+begin
   t=j*(starts[k+1]-starts[k])/(end-begin)
   typ,packet=frame(s,j,t)
   sid=music[50*f:50*f+50]
   for i in range(8):
    v=[7,0,14,25,32,39,14,7][i]
    if sid[v+4]&1:meter[i]=max(1,7-((sid[v+1]//4+i)%4))
    else:meter[i]=max(0,meter[i]-.33)
   levels=[min(7,max(0,int(u+sin(t*12+i)))) for i,u in enumerate(meter)]
   sprites=effects.objects(typ,t,j,levels)
   phase=[4]*5
   left=end-begin-1-j
   for h in range(5):
    delay=[h,4-h,abs(2-h),2-abs(2-h)][k%4]
    if k==0:phase[h]=min(4,max(0,(j-3*h)//7))
    elif k==9 and j<10:phase[h]=6 if j<3 else 5
    elif k not in (8,9) and k not in transitions:phase[h]=min(4,max(0,(j-2*delay)//3)+1)
    if k==11:phase[h]=min(phase[h],min(4,max(0,(left-3*(4-h))//11)))
    elif k==8 and left<22:phase[h]=min(4,left//5)
    elif k not in (7,8) and k+1 not in transitions:phase[h]=min(phase[h],max(0,(left-2*(4-delay))//3)+1)
    if k==3 and abs(t-8)<.14:phase[h]=5
    if k==6 and min(abs(t-10),abs(t-20))<.10:phase[h]=5
   if not j and k>0:anchor=old
   old=packet
   if k in transitions and j<2*transitions[k]:
    ix=j//2
    if j%2==0:composite=wipe(anchor,packet,k,(ix+.5)/transitions[k])
    packet=composite
    sprites=bytes(33)
   if min(phase)<3:sprites=bytes(33)
   packet=shade(packet,phase)
   tick=sid+packet+sprites
   assert len(tick)==128
   b.buf[256+128*f:384+128*f]=tick
 done(DST/'MID64.REU')
if __name__=='__main__':play()
