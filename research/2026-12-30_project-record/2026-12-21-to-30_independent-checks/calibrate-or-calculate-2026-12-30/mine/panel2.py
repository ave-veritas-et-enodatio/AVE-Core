import sys,json,itertools,collections; sys.path.insert(0,'/home/user/audit63/src3')
import numpy as np, thelist as L, kinds
from engine import judge as Jd, sweep as W, vacuum as V
crit=json.load(open('criterion.json'))
tot=bad=0
for m in kinds.KINDS:
    r=Jd.judge(m,crit); st={s.id:s for s in m['settings']}; b=0;t=0;lst=[]
    for k,o in r['boxes'].items():
        if o['kind']=='26' and o['final']=='calibrate':
            t+=1; s=st[o['by']]; ownset = s.si==k or (k=='dark' and s.id in('level','throw','middle')) 
            if not ownset: b+=1; lst.append((k,s.id))
    tot+=t;bad+=b; print(m['id'],t,b,lst)
print(tot,bad)
# per-input table on smooth
m=kinds.KINDS[0]; g,base=Jd.computed(m,crit); ids=g['ids']; w=g['w']; J=g['J']
rows26=[i for i,k in enumerate(ids) if Jd.KIND.get(k)=='26']; un=[J[i] for i,k in enumerate(ids) if Jd.KIND.get(k,'unit')=='unit']
print([ids[i] for i in range(len(ids)) if Jd.KIND.get(ids[i],'unit')=='unit'], [s.id for s in g['settings']][:6])
fol=[i for i,k in enumerate(ids) if k.startswith('f_')]
v=g['verdicts']
for i in fol: print(ids[i], v[ids[i]]['verdict'], v[ids[i]]['from_'], v[ids[i]].get('powers'), 'off', v[ids[i]]['off'])
# steepness at one part
for a in (1e-31,3.5e-29,1e-25,1.6e-35): 
    q=V.local(a); print(a,'q',q['q'],'steep',q['steep'],'balance',q['balance'],'alpha',1/q['alpha'],'share',q['share'],'color',q['color'],'top tie',q['z']['y_top'])
