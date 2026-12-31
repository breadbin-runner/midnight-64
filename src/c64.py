from PIL import Image,ImageDraw
from itertools import combinations
from functools import lru_cache
from pathlib import Path
BASE=Path(__file__).absolute().parent
palette='000000 ffffff 9b3b4a 72d6cf a445ad 55b347 3935a4 f4f485 b96532 70431d e87980 343434 787878 a6ef91 7975ee b9b9b9'.split()
rgb=[tuple(bytes.fromhex(c)) for c in palette]
pal=sum((list(c) for c in rgb),[])
def new(w=320,h=200):
 im=Image.new("P",(w,h),0)
 im.putpalette(pal);return im
err=[[sum((a-b)**2*v for a,b,v in zip(c,j,(.32,.42,.26)))**.68 for j in rgb] for c in rgb]
@lru_cache(maxsize=50000)
def choose(data):
 colors=tuple(c for c,n in data if c)
 if len(colors)<=3: return bytes(range(16))
 _,chosen=min((sum(n*min(err[c][v] for v in group+(0,)) for c,n in data if c not in group and c),group) for group in combinations(colors,3))
 return bytes(min((0,)+chosen,key=err[c].__getitem__) for c in range(16))
def limit(im):
 assert im.mode=='P' and im.size in [(160,200),(320,200)]
 if im.width==320:im=im.resize((160,200),0)
 dst=new(160)
 for y in range(0,200,8):
  for x in range(0,160,4):
   tile=im.crop((x,y,x+4,y+8))
   hist=tuple(sorted((i,n) for n,i in tile.getcolors()))
   if len(hist)-(hist[0][0]==0)>3:
    tile=Image.frombytes("P",(4,8),tile.tobytes().translate(choose(hist).ljust(256,b" ")))
    tile.putpalette(pal)
   dst.paste(tile,(x,y))
 return dst
def save(im,name):
 im.save(BASE/(name+'.png'))
 result=limit(im)
 result.resize((800,600),0).save(BASE/(name+'_view.png'))
 return result
