import csv
from collections import Counter
rd=lambda p:{(int(r['line']),r['kind'].strip()):r for r in csv.DictReader(open(p,encoding='utf-8'),delimiter='\t')}
M=rd('src/local-bulk/cells-local-bulk.tsv'); a=rd('run/B1/boxes.tsv'); b=rd('run/B2/boxes.tsv')
print(len(a),len(b),list(next(iter(a.values())).keys()))
def f(r): return (r['where'].strip(),r['from'].strip())
nn=[k for k in M if M[k]['from'] not in('open','fails')]
print('boxes to judge',len(nn))
for name,x in(('B1',a),('B2',b)):
    print(name,'where same',sum(f(x[k])[0]==f(M[k])[0] for k in nn),'from same',sum(f(x[k])[1]==f(M[k])[1] for k in nn),'both',sum(f(x[k])==f(M[k]) for k in nn))
print('B1=B2 from',sum(f(a[k])[1]==f(b[k])[1] for k in nn),'where',sum(f(a[k])[0]==f(b[k])[0] for k in nn))
for k in M:
    A,B,C=f(M[k]),f(a[k]),f(b[k])
    if not(A==B==C): print(k,'MAP',A,'B1',B,a[k].get('confidence'),'B2',C,b[k].get('confidence'),'***' if B==C else '')
print('told/half/grows by reader:')
for n,x in(('map',M),('B1',a),('B2',b)):
    print(n,{kd:dict(Counter(x[l,kd]['from'].strip() for l in range(1,14))) for kd in('smooth','ours','rows','links','strings')})
