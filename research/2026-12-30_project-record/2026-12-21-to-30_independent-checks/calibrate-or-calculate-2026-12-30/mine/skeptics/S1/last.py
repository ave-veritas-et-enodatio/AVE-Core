import sys,csv,collections; sys.dont_write_bytecode=True; sys.path.insert(0,'/home/user/audit63/src3')
exec(open('recount.py').read().split("print(len(B)")[0].replace("import thelist as L","import thelist as L"))
R=[r for r in csv.DictReader(open(S+'/out/boxes.tsv'),delimiter='\t') if r['kind'] in K and r['number'] in ids]
c=collections.Counter((K[r['kind']],'bias' in r['why it is free']) for r in R if r['verdict']=='calibrate' and ids[r['number']] in 'me mu tau up down strange charm bottom top nu1 nu2 nu3'.split()); print('weights boxes, reason text leans on the bias:',c)
print('line 11 mark',{k:M[k,11] for k in K.values()})
print([r['why it is free'] for r in R if K[r['kind']]=='rows' and ids[r['number']]=='me'])
print('not shown, if the line ran:',collections.Counter((K[r['kind']],r['if the line ran']) for r in R if r['verdict']=='not shown'))
from engine import vacuum as V
print('smooth settings',len(V.smooth_settings()),'= 26 + 5 units-ish/angle:',[s.id for s in V.smooth_settings() if s.si in('c','h','e','G','x_strong')])
q=V.local(1e-31); print('1/alpha at one part',1/q['alpha'])
