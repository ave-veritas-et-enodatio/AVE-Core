import subprocess,re,os
from concurrent.futures import ThreadPoolExecutor
def run(j):
    kc,sd=j; e=dict(os.environ); e['PRE']='400'
    r=subprocess.run(['./nets','1','4','128','768','0',str(kc),'0','0.005','0.6','5.1043','0','14','1','1','1',str(sd)],capture_output=True,text=True,env=e)
    for l in r.stdout.splitlines():
        if l.startswith('after'): return re.search(r'corners.*',l).group(0).strip()
w=None
for l in open('/home/user/work/d53/eq_4_0.6_400.txt'):
    if l.startswith('after'): w=re.search(r'corners.*',l).group(0).strip()
jobs=[(round(-0.5+0.01*i,2),sd) for i in range(0,201) for sd in (21,22,23,31,32,41)]
with ThreadPoolExecutor(4) as ex: res=list(ex.map(run,jobs))
print('b=0.6 from a crumpled start, hits (kc, seed):',[j for j,r in zip(jobs,res) if r==w])
