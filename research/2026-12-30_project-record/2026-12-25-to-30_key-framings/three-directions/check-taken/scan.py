# which price on each corner (kc), well and seed did my averages use? Match the first printed look of a 128-voxel run, exactly
import subprocess,re,os,sys
from concurrent.futures import ThreadPoolExecutor
D='/home/user/work/d53/'
def want(f):
    for l in open(D+f):
        if l.startswith(' 1 sweeps'):
            return int(re.search(r'sweeps (\d+)',l).group(1)), re.search(r'corners.*',l).group(0).strip()
def run(b,g,sw,kc,ec,sd,pre,env,L,mv=1):
    e=dict(os.environ); e.update(env)
    if pre: e['PRE']=str(pre)
    V=2*L**3
    r=subprocess.run(['./nets','1',str(L),str(V),str(6*V),'0',str(kc),'0',str(ec),str(b),'5.1043',str(g),'14',str(mv),str(sw),'1',str(sd)],capture_output=True,text=True,env=e)
    for l in r.stdout.splitlines():
        if l.startswith(' 1 sweeps'): return re.search(r'corners.*',l).group(0).strip()
def scan(f,b,g,kcs,seeds,pre=0,env={},ecs=(0.005,),L=4):
    sw,w=want(f); jobs=[(kc,ec,sd) for ec in ecs for kc in kcs for sd in seeds]
    with ThreadPoolExecutor(4) as ex:
        res=list(ex.map(lambda j:run(b,g,sw,j[0],j[1],j[2],pre,env,L),jobs))
    hit=[j for j,r in zip(jobs,res) if r==w]
    print(f,'rounds to the first look',sw,'| hits (kc, well, seed):',hit,flush=True)
    return hit
if __name__=='__main__':
    kc=[round(0.05*i,2) for i in range(0,61)]
    scan('fs_4_0_400_41.txt',0,0,kc,[41],pre=400)
    scan('fs_4_0.2_400_41.txt',0.2,0,kc,[41],pre=400)
    scan('fs_4_0.2_0_42.txt',0.2,0,kc,[42])
