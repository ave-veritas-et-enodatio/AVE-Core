"""S5: which setting does the panel name, and is it the number's own? Run from S5/src with HARDWARE_MAP set."""
import sys, json, numpy as np
sys.path.insert(0,'/home/user/audit63/sk/S5/src')
from kinds import KINDS
from engine import judge as Jd
import thelist as L
crit=json.load(open('/home/user/audit63/sk/S5/src/criterion.json'))
D=json.load(open('/home/user/audit63/src3/out/data.json')); K={k['id']:k for k in D['kinds']}
ids=[n['id'] for n in L.N]; ex=[x['id'] for x in L.EXACT]
tot=dict(blue=0,other=0,other_strict=0); rows=[]
for m in KINDS:
    r=Jd.judge(m,crit); S={s.id:s for s in m['settings']}; g=r['grade']; names=[s.id for s in g['settings']]
    J={k:g['J'][i] for i,k in enumerate(g['ids'])}
    b=o=os_=0; det=[]
    for i in ids+ex:
        x=r['boxes'][i]; pg=K[m['id']]['boxes'][i]
        assert pg.get('by')==x.get('by'),(m['id'],i,pg,x.get('by'))
        if x['final']!='calibrate': continue
        top=S[x['by']]; mine=[s.id for s in m['settings'] if s.si==i or getattr(s,'moves',None)==i]
        both=mine+(['cap'] if i=='alpha' and 'cap' in S else [])
        if i in ids: b+=1; o+= x['by'] not in both; os_+= x['by'] not in mine
        det.append((i,x['by'],mine,[(n,round(float(J[i][names.index(n)]),3)) for n in x['movers'] if n in names]))
    # not-shown boxes also show a setting in the panel
    ns=[i for i in ids if r['boxes'][i]['final']=='not shown' and r['boxes'][i].get('by')]
    nsb=[i for i in ns if r['boxes'][i]['by'] not in [s.id for s in m['settings'] if s.si==i]+(['cap'] if i=='alpha' else [])]
    print(m['id'],'blue',b,'names another setting',o,'(with cap counted as another too:',os_,') | not shown but names a setting',len(ns),'another',len(nsb))
    rows.append((m['id'],det)); tot['blue']+=b; tot['other']+=o; tot['other_strict']+=os_
print(tot)
for k,det in rows:
    print('==',k)
    for d in det: print('  ',d[0],'by',d[1],'own',d[2],'movers',d[3])
