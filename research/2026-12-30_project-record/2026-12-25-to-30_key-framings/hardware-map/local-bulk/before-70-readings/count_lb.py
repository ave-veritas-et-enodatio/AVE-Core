# Local or bulk, fundamental or emergent: counts and cross-checks. Usage: python3 -I count_lb.py cells-local-bulk.tsv ../cells.tsv
import csv,sys
from collections import Counter
new={(int(r['line']),r['kind']):r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t')}
old={(int(r['line']),r['kind']):r['mark'] for r in csv.DictReader(open(sys.argv[2],encoding='utf-8'),delimiter='\t')}
kinds=['smooth','ours','rows','flashes','readings','links','strings']
assert set(new)==set(old) and len(new)==112   # 91 until 2026-12-30, 16:43 UTC: lines 14 to 16 are new
W={'part','bulk','edge','whole','everywhere','open'}; F={'fundamental','half','emergent','open','fails'}
for k,r in new.items(): assert r['where'] in W and r['from'] in F and (r['where']=='open')==(r['from']=='open'),(k,r)
# the old mark says open or fails exactly where the new one does, with one exception since the check (2026-12-30, 14:36 UTC):
# line 8 on strings follows from lines 2 and 7, and no version has both. The map says by hand, readings are open here for the same reason
EXC={(8,'strings')}
for k in new:
    assert (new[k]['from']=='open')==(old[k]=='open') or k in EXC,k
    assert (new[k]['from']=='fails')==(old[k]=='fails'),k
assert all(new[k]['from']=='open' and old[k]=='hand' for k in EXC)
# "comes out by itself" should be emergent: which boxes break that?
print('comes out by itself on the map, but not emergent here:',[(k,new[k]['from']) for k in new if old[k]=='itself' and new[k]['from']!='emergent'])
print('emergent here, by the old mark:',Counter(old[k] for k in new if new[k]['from']=='emergent'))
print('"put in" on the map, and where it comes from here:',Counter(new[k]['from'] for k in new if old[k]=='in'))
print()
print('%-9s %s'%('kind',' '.join('%11s'%f for f in ('fundamental','half','emergent','open','fails'))),'|',' '.join('%10s'%w for w in ('part','bulk','edge','whole','everywhere')))
for k in kinds:
    f=Counter(new[l,k]['from'] for l in range(1,17)); w=Counter(new[l,k]['where'] for l in range(1,17))
    print('%-9s %s'%(k,' '.join('%11d'%f[x] for x in ('fundamental','half','emergent','open','fails'))),'|',' '.join('%10d'%w[x] for x in ('part','bulk','edge','whole','everywhere')))
print()
for l in range(1,17): print('%2d'%l,' | '.join('%s, %s'%(new[l,k]['where'],new[l,k]['from']) if new[l,k]['from']!='open' else 'open' for k in kinds))
