import csv,sys,collections
sys.dont_write_bytecode=True; S='/home/user/audit63/src3'; sys.path.insert(0,S)
exec(open('recount.py').read().split("print(len(B)")[0])
def key(k):
    for a,b in K.items():
        if a.lower()==k.lower(): return b
    k=k.lower()
    return {'links laid on a space':'links_on','links, nothing under':'links','strings':'strings'}.get(k, k)
for g in ('A1','A2'):
    r=list(csv.DictReader(open('/home/user/audit63/run/%s/boxes.tsv'%g),delimiter='\t')); d=0; miss=[]; toss=collections.Counter()
    for x in r:
        q=(key(x['kind']),ids.get(x['number'])); v=x['verdict'].lower().replace('no place for it','no place')
        if x['sure or toss-up']!='sure': toss[q[0]]+=1
        if q not in B: miss.append((x['kind'],x['number'])); continue
        if B[q]!=v: d+=1; print(g,q,B[q],v)
    print(g,len(r),'differ',d,'not matched',miss[:3],len(miss),'toss',dict(toss),sum(toss.values()))
