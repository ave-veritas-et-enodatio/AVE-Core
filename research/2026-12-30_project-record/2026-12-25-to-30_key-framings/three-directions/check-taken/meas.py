# how many looks (MEAS) and how many rounds between them (EVERY) did my averages use? Match the AVERAGE line exactly
import subprocess,re,os,sys
from concurrent.futures import ThreadPoolExecutor
D='/home/user/work/d53/'
def avg(txt):
    for l in txt.splitlines():
        if l.startswith('AVERAGE'): return l.strip()
def last(f):
    s=0;p=0
    for l in open(D+f):
        m=re.match(r'\s*(\d+) sweeps (\d+)',l)
        if m: p=int(m.group(1)); s=int(m.group(2))
    return s,p
def go(f,L,b,g,kc,sd,env,combos):
    sw,pr=last(f); w=avg(open(D+f).read())
    def run(c):
        e=dict(os.environ); e.update(env); e['MEAS']=str(c[0]); e['EVERY']=str(c[1]); V=2*L**3
        r=subprocess.run(['./nets','1',str(L),str(V),str(6*V),'0',str(kc),'0','0.005',str(b),'5.1043',str(g),'14','1',str(sw),str(pr),str(sd)],capture_output=True,text=True,env=e)
        return avg(r.stdout)
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(run,combos))
    print(f,'rounds',sw,'looks printed',pr,'| (MEAS, EVERY):',[c for c,r in zip(combos,res) if r==w],flush=True)
C=[(m,e) for m in (30,40,50,60,100,20) for e in (20,25,30,40,50,100,200)]
which=sys.argv[1] if len(sys.argv)>1 else ''
if which=='a':
    go('eq_4_0_0.txt',4,0,0,1.92,21,{},C); go('eq_4_0.2_0.txt',4,0.2,0,1.3,21,{},C); go('nb_4_1_0.txt',4,0,1,1.9,61,{},C)
if which=='b':
    go('fs_4_0_400_41.txt',4,0,0,1.92,41,{'PRE':'400'},C); go('eq_4_0.4_0.txt',4,0.4,0,0.75,21,{},C)
if which=='c':
    go('np_4_0.3_2_a.txt',4,0,0.3,1.9,91,{'NONECK':'2'},[(m,e) for m in (30,40,20,60) for e in (20,50,100,200)])
