"""Cross-build for 64tass, Python 3.9+ and Pillow. No network required."""
from pathlib import Path
import subprocess,sys,os,argparse
p=argparse.ArgumentParser()
p.add_argument('--tass',default='64tass',help='Name or absolute path of 64tass')
p.add_argument('--graphics',action='store_true',help='Regenerate all indexed source animations')
p.add_argument('--asm-only',action='store_true',help='Reassemble both PRGs using the included binary tables')
a=p.parse_args()
os.chdir(Path(__file__).resolve().parent)
def run(name):subprocess.run([sys.executable,name+'.py'],check=True)
if not a.asm_only:
 if a.graphics:
  for f in ('winter','ultimate','logo','graphics','times','bonus'):run(f)
 run('music')
 run('show')
for n,fn in [(1,'MID64'),(0,'MONO')]:
 subprocess.run([a.tass,'-a','-B','-D','stereo='+str(n),'--cbm-prg','-o',fn+'.PRG','show.asm'],cwd='release',check=True)
