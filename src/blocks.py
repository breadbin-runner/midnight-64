"""Lossless VIC-II strip codec, no dependencies."""
from functools import lru_cache
from pathlib import Path
import struct
ROOT=Path(__file__).resolve().parent
DST=ROOT/'release'
N=15037
def le(v): return v.to_bytes(3,'little')
def init():
 global buf,lookup
 buf=bytearray(0x100+N*128)
 buf[:8]=b'MID64U02'
 lookup={}
def add(b):
 if b not in lookup:
  # Align any straddling transfer at a new 64 KiB bank.
  if (len(buf)&65535)+len(b)>65536:buf.extend(bytes((-len(buf))%65536))
  lookup[b]=le(len(buf));buf.extend(b)
 return lookup[b]
def done(dest):
 assert len(buf)<=2**24-8,len(buf)
 print(len(buf), 'bytes used;', 2**24-8-len(buf),'free',flush=True)
 dest.write_bytes(buf.ljust(2**24-8,b'\0')+b'ULT2027!')
@lru_cache(maxsize=180000)
def tile(raw):
 pens=sorted(set(raw)-{0})
 assert len(pens)<=3
 pens+=[0]*(3-len(pens))
 vals=bytearray(256)
 for i,c in enumerate(pens):
  if c:vals[c]=i+1
 idx=raw.translate(vals)
 return bytes(idx[k]*64+idx[k+1]*16+idx[k+2]*4+idx[k+3] for k in range(0,32,4)), pens[0]*16+pens[1],pens[2]
@lru_cache(maxsize=2048)
def strip(s):
 bits=bytearray();screen=bytearray();cols=bytearray()
 for row in range(0,6400,1280):
  for x in range(row,row+160,4):
   a,b,c=tile(b''.join(s[y:y+4] for y in range(x,x+1280,160)))
   bits.extend(a);screen.append(b);cols.append(c)
 return bytes(bits),bytes(screen),bytes(cols)
