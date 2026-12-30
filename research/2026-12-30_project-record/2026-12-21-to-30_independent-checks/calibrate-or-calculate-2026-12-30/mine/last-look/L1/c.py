import json,collections as C,re,csv
d=json.load(open('/home/user/audit63/src3/out/data.json')); K={k['id']:k for k in d['kinds']}
def merge(k):
    if not k.get('base'): return k
    b=K[k['base']]; r=dict(k)
    for f in ('settings','lines','boxes','tests'): r[f]={**b.get(f,{}),**k.get(f,{})}
    return r
kept=[k['id'] for k in d['kinds'] if k['group']=='kept']; n26=[n['id'] for n in d['numbers']]
print(d.keys()); print(K['smooth']['boxes']['me'], K['smooth']['settings'][K['smooth']['boxes']['me']['by']])
tot=0
sets={}
for k in kept:
    m=merge(K[k]); bl=[n for n in n26 if m['boxes'][n]['f']=='c']
    by=[(n,m['boxes'][n].get('by'),m['settings'].get(m['boxes'][n].get('by'),{}).get('name')) for n in bl]
    print(k,len(bl),by)
print({k:merge(K[k])['boxes']['x_strong'] for k in kept})
print({k:[ (o['name'],o['cls'],o.get('value')) for o in K[k]['own']+K[k]['own_hand'] if o['cls'] in('new','nought','likely') or 'trough' in o['name']] for k in kept})
for a in d['ave_core']: print(a)
for k in d['kinds']:
    if k['group'] in('kept','out'): print(k['id'],k['energy'])
# tests duplicates
t=[r for r in csv.reader(open('/home/user/audit63/src3/out/tests.tsv'),delimiter='\t')]
R={r[0]:r[1:] for r in t[1:]}
rows=R['Neat rows with depth']; ours=R['Our voxels']; real=[k['name'] for k in d['kinds'] if k['group']=='real']
s=0;per={}
for n,v in R.items():
    if n in('Neat rows with depth','Our voxels'): continue
    c=sum(1 for a,b,e in zip(v,rows,ours) if a.startswith('pass') and (a==b or a==e)); per[n]=c
print(per, sum(per.values())); 
v26=[k['name'] for k in d['kinds'] if k['group'] in('trick','out')]; print(sum(per[n] for n in v26),len(v26))
