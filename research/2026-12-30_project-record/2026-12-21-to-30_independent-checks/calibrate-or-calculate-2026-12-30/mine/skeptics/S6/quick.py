import sys,os,json
b=sys.argv[1]; sys.path.insert(0,'/home/user/audit63/sk/S6/'+b); os.chdir('/home/user/audit63/sk/S6/'+b)
import numpy as np, thelist as L, tests as Te
from kinds import VACUUMS
from engine import judge as Jd, sweep as W
crit=json.load(open('criterion.json')); by={m['id']:m for m in VACUUMS}
Te.bench('cubes'); Te.bench('foam')
for k in ('smooth','rows','ours','readings'):
    g,_=Jd.computed(by[k],crit); r=[i for i,x in enumerate(g['ids']) if x in L.BY]; M=g['J'][r]; rk=W.rank(M)
    t=Te.run(by[k],crit,brute=dict(sets=2**26,sets_that_give_more=0 if rk==len(r) else 1),fresh=True); B=Jd.judge(by[k],crit)['boxes']
    print(b,k,'rank',rk,'fails',{x:v[1][:130] for x,v in t.items() if v[0]=='fail'},'| of the 26 now follow:',[(i,B[i]['from_']) for i in L.BY if B[i]['final'] in('follows','calculate')],flush=True)
