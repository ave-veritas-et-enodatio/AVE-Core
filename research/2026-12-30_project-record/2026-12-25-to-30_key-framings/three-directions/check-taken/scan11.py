import subprocess,re,os
from concurrent.futures import ThreadPoolExecutor
D='/home/user/work/d53/'
def want(f):
    for l in open(D+f):
        if l.startswith(' 1 sweeps'): return re.search(r'voxels.*',l).group(0).strip()
def run(j):
    k,kc,ec,sd=j
    r=subprocess.run(['timeout','20','./nets','0','0','0','3000',str(-k),str(kc),'0',str(ec),'0','5.1043','0','14','2','500','1',str(sd)],capture_output=True,text=True)
    for l in r.stdout.splitlines():
        if l.startswith(' 1 sweeps'): return re.search(r'voxels.*',l).group(0).strip()
for f,k in (('pr_3.8_up.txt',3.8),):
    w=want(f); jobs=[(k,kc,ec,sd) for ec in (0.001,0.002,0.0005,0.005) for kc in (0,1,1.5,2,1.9,2.2,2.5) for sd in (1,2,3,5,7,11,21,31,41)]
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(run,jobs))
    print(f,w); print('hits (k, kc, well, seed)',[j for j,r in zip(jobs,res) if r==w])
    for j,r in list(zip(jobs,res))[:63:9]: print(j,(r or '')[:60])
