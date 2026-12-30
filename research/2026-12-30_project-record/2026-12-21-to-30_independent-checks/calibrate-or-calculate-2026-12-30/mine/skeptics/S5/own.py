"""S5: is `si` the right setting? Second way: ask the table which settings turn when ONE number moves and the units and all other live numbers stay."""
import sys, json, numpy as np
sys.path.insert(0,'/home/user/audit63/sk/S5/src')
from kinds import KINDS, VACUUMS
from engine import judge as Jd
import thelist as L
crit=json.load(open('src/criterion.json')) if False else json.load(open('/home/user/audit63/sk/S5/src/criterion.json'))
ids=[n['id'] for n in L.N]; ex=[x['id'] for x in L.EXACT]
print('-- turned settings when one number moves alone (new ones held)')
for m in KINDS:
    g,base=Jd.computed(m,crit); S=g['settings']; 
    if not S: continue
    # keep fixed: units, all live 26, exact. c is a row, h e G are not in the table
    rowids=[k for k in g['ids'] if k in ids+ex+['c']]; R=np.array([g['J'][g['ids'].index(k)] for k in rowids])
    use=[j for j,s in enumerate(S) if not s.new]; R=R[:,use]; nm=[S[j].id for j in use]
    bad=[]; al=None
    for i,k in enumerate(rowids):
        if k not in ids: continue
        t=np.zeros(len(rowids)); t[i]=1; x,*_=np.linalg.lstsq(R/np.maximum(np.abs(R).max(0),1e-30),t,rcond=1e-12); x=x/np.maximum(np.abs(R).max(0),1e-30)
        res=np.abs(R@x-t).max(); o=np.argsort(-np.abs(x)); big=[(nm[j],round(float(x[j]),4)) for j in o if abs(x[j])>0.05*abs(x[o[0]])][:4]
        own=[s.id for s in m['settings'] if s.si==k]
        if k in('alpha','me','bias','dark','higgs'): print(m['id'],k,big,'miss %.0e'%res)
        if not own or own[0] not in [b[0] for b in big]: bad.append((k,big,own))
    print(m['id'],'numbers whose si setting is not among those that turn:',bad)
print('-- does every blue box have a setting tagged as its own (si or moves)?')
for m in VACUUMS:
    r=Jd.judge(m,crit)
    for k in ids+ex:
        b=r['boxes'][k]
        if b['final'] not in('calibrate','not shown') or not b.get('by'): continue
        si=[s.id for s in m['settings'] if s.si==k]; mv=[s.id for s in m['settings'] if getattr(s,'moves',None)==k]
        if not si: print(m['id'],k,b['final'],'by',b['by'],'si none, moves',mv)
        if len(si)+len(mv)>1: print(m['id'],k,b['final'],'MORE THAN ONE',si,mv)
print('-- tally on all 26 vacuums'); T={}
for m in VACUUMS:
    r=Jd.judge(m,crit)
    c=[0,0,0,0]; w={}
    for k in ids:
        b=r['boxes'][k]; si=[s.id for s in m['settings'] if s.si==k]
        if b.get('by') and b['final'] in('calibrate','not shown'):
            z=0 if b['final']=='calibrate' else 2; c[z]+=1; o=b['by'] not in si; c[z+1]+=o
            if o: w.setdefault((b['final'],b['by']),[]).append(k)
    print(m['id'],m['group'],'blue %d other %d | not shown with a setting %d other %d'%tuple(c), {'/'.join(a):v for a,v in w.items()} if m['group']=='kept' else '')
