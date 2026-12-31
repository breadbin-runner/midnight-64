from blocks import *
import blocks as b
from math import *
from pathlib import Path

names='intro winter1 uhr1 uhr2 bread fahrt cube time count winter2 year outro'.split()
def cut(t):return round(t*N/300)
starts=[0,20,48,72,90,114,144,172,226,236,258,280,300]
def table():
 init(); directory={}
 for n in names+['pan','seconds','vortex','vector']:
  if n=='time':continue
  path=ROOT/'frames'/(n+'.bin')
  frames=[]
  width={'seconds':12800,'pan':19200}.get(n,32000)
  with path.open('rb') as f:
   while raw:=f.read(width):
    assert len(raw)==width
    if n=='outro':raw=raw[:160*77]+bytes(160*28)+raw[160*105:]
    frames.append(b''.join(add(comp) for i in range(0,len(raw),6400) for comp in strip(raw[i:i+6400])))
  directory[n]=frames
  print(n,len(frames),len(b.buf),flush=True)
 return directory
