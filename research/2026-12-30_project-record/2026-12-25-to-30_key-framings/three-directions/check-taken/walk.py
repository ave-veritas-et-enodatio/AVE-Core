# directions by a walk at random: how fast the chance of being back where it began falls (lazy walk, averaged over many starts)
import numpy as np, itertools, subprocess, os
from math import log
def dump(name,L,g,b,kc,sw,sd,pre=0):
    e=dict(os.environ); e['DUMP']=name
    if pre: e['PRE']=str(pre); e['PREG']='0.1'
    V=2*L**3
    subprocess.run(['./nets','1',str(L),str(V),str(6*V),'0',str(kc),'0','0.005',str(b),'5.1043',str(g),'14','1',str(sw),'1',str(sd)],capture_output=True,text=True,env=e)
def nbr(T):
    s=set()
    for t in T:
        for a,b in itertools.combinations(t,2): s.add((a,b)); s.add((b,a))
    A=np.array(sorted(s)); return A
def ds(T,starts=300,ts=(6,8,12,16,24,32)):
    T=T.astype(int); v=np.unique(T); m=np.zeros(v.max()+1,int); m[v]=np.arange(len(v)); A=nbr(m[T]); n=len(v)
    deg=np.bincount(A[:,0],minlength=n).astype(float); zmax=deg.max()+1
    rng=np.random.default_rng(1); st=rng.choice(n,min(starts,n),replace=False)
    P=np.zeros((n,len(st))); P[st,np.arange(len(st))]=1; out={}
    for t in range(1,max(ts)+1):
        Q=np.zeros_like(P); np.add.at(Q,A[:,0],P[A[:,1]]); P=P+(Q-deg[:,None]*P)/(2*zmax)      # same rate over every wall, half the time it rests
        if t in ts: out[t]=P[st,np.arange(len(st))].mean()-1.0/n
    k=list(out); return n,[round(-2*log(out[k[i+1]]/out[k[i]])/log(k[i+1]/k[i]),2) for i in range(len(k)-1)]
L=10
dump('k0.txt',L,1,0,1.9,0,1); T=np.loadtxt('k0.txt',dtype=int); print("Kelvin's foam, steps 6-8-12-16-24-32:",ds(T),flush=True)
dump('g1.txt',L,1,0,1.9,3000,5); print('wish alone, g=1, laid out:            ',ds(np.loadtxt('g1.txt',dtype=int)),flush=True)
dump('b4.txt',L,0.3,0.4,0,3000,5); print('both, g=0.3, b=0.4, laid out:         ',ds(np.loadtxt('b4.txt',dtype=int)),flush=True)
dump('f0.txt',L,0,0,1.92,3000,5); print('free swaps, crumpled:                 ',ds(np.loadtxt('f0.txt',dtype=int)),flush=True)
