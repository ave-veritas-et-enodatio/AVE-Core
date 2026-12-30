import sys,os,json
b=sys.argv[1]; sys.path.insert(0,'/home/user/audit63/sk/S6/'+b); os.chdir('/home/user/audit63/sk/S6/'+b)
import numpy as np, thelist as L
from kinds import VACUUMS
from engine import judge as Jd, sweep as W
crit=json.load(open('criterion.json')); by={m['id']:m for m in VACUUMS}
for k in ('smooth','rows','ours'):
    g,_=Jd.computed(by[k],crit); r=[i for i,x in enumerate(g['ids']) if x in L.BY]; M=g['J'][r]; ids=[g['ids'][i] for i in r]
    smp=W.sample_sets(M,400); w=[(S,n,W.one_set(M,list(S))) for S,n in smp.items() if W.one_set(M,list(S))!=n]
    c=M/np.linalg.norm(M,axis=1,keepdims=True); m=np.abs(c).max(0); m[m==0]=1; sv=np.linalg.svd(c/m,compute_uv=False)
    print(b,k,'sampled',len(smp),'two methods differ in',len(w),'rank',W.rank(M),'smallest share of the table that is its own %.1e'%(sv[-1]/sv[0]), [(len(S),n,q) for S,n,q in w[:3]])
