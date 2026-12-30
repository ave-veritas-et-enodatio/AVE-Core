import csv,sys
from collections import Counter
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
def pile(n,b):
    if n=='any': return 'software'
    if n in('design','book'): return 'one design'
    if n=='note': return 'note'
    return 'narrowing' if b in('out','limit','bill') else 'trait'
def rd(p):
    d={}
    for l in open(p):
        q=l.rstrip('\n').split(None,3)
        if q: d[q[0]]=(q[1],q[2],q[3] if len(q)>3 else '')
    return d
if __name__=='__main__':
    cl=rd(HERE+'/closed_codes.txt')
    nums=[x['num'] for x in csv.DictReader(open(HERE+'/closed_rows.tsv'),delimiter='\t')]
    assert not [k for k in cl if k not in nums]
    full={n:cl.get(n,('design','out','')) for n in nums}
    print('closed',len(full),Counter(pile(*v[:2]) for v in full.values()))
    print(Counter(v[0] for v in full.values() if pile(*v[:2])=='narrowing'))
    br=rd(HERE+'/branch_codes.txt')
    print('findings',len(br),Counter(pile(*v[:2]) for v in br.values()))
