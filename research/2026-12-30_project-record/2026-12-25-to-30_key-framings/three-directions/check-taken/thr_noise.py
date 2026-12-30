# light's noise on the threads of the dice against the laid-out net at the same settings (coil and capacitor held fixed)
import subprocess,os,sys,numpy as np
sys.path.insert(0,'/mnt/project-files/key-framings/three-directions/scripts')
from concurrent.futures import ThreadPoolExecutor
import importlib.util
sp=importlib.util.spec_from_file_location('noise_','/mnt/project-files/key-framings/three-directions/scripts/noise.py'); noise_=importlib.util.module_from_spec(sp); sp.loader.exec_module(noise_)
U=501861.0
def dump(name,L,g,b,kc,sw,sd,pre=0,preg='0.1'):
    e=dict(os.environ); e['DUMP']=name
    if pre: e['PRE']=str(pre); e['PREG']=preg
    V=2*L**3
    r=subprocess.run(['./nets','1',str(L),str(V),str(6*V),'0',str(kc),'0','0.005',str(b),'5.1043',str(g),'14','1',str(sw),'1',str(sd)],capture_output=True,text=True,env=e)
    l=[x for x in r.stdout.splitlines() if x.startswith(' 1 sweeps')][0]
    return l[:l.index('| walls')]
jobs=[]
for g,b,kc in ((1,0,1.9),(0.3,0,1.9),(0.3,0.2,0),(0.1,0.3,0),(0.3,0.4,0)):
    for sd in (1,2):
        jobs.append((f'laid_{g}_{b}_{sd}.txt',4,g,b,kc,3000,sd,0)); jobs.append((f'thr_{g}_{b}_{sd}.txt',4,g,b,kc,6000,sd,20000))
with ThreadPoolExecutor(4) as ex: out=list(ex.map(lambda j:dump(*j),jobs))
os.environ['OPENBLAS_NUM_THREADS']='4'
flat=None
for j,o in zip(jobs,out):
    T=np.loadtxt(j[0],dtype=int); r=noise_.noise(T,'equal'); r2=noise_.noise(T,'blocks'); n0,n3=r[0],r[1]
    print('%-18s corners/voxel %.3f | noise a voxel %.0f J, a corner %.0f J (capacitor by sides: %.0f J a corner) |%s'%(j[0],n3/n0,r[6]/n0*U,r[6]/n3*U,r2[6]/n3*U,o[o.index('mean way'):]))
