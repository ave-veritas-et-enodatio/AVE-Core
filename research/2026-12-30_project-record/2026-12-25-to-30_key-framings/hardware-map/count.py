# Counts the old five words of the map (by itself, put in, by hand, fails, open). Since 2026-12-30 the map goes by meter readings: the five numbers of each kind are in
# graded-by-readings/counts.tsv, and `graded-by-readings/marks.py` makes them. Usage: python3 -I count.py cells.tsv
import csv,sys,collections
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'))
kinds=['smooth','ours','rows','flashes','readings','links','strings']
marks=['itself','in','hand','fails','open','notlooked']
L=16 if len(rows)==16*7 else 13   # 16 lines since 2026-12-30 (Grant's card tap 15:40Z), 13 before
assert len(rows)==L*7, len(rows)
seen=set()
for r in rows:
    assert r['kind'] in kinds and r['mark'] in marks, r
    k=(int(r['line']),r['kind']); assert k not in seen, k; seen.add(k)
cell={(int(r['line']),r['kind']):r for r in rows}
sh={'itself':'BY ITSELF','in':'put in','hand':'by hand','fails':'FAILS','open':'open','notlooked':'-'}
print('line  '+'  '.join(f'{k:>9}' for k in kinds))
for l in range(1,L+1):
    print(f'{l:>4}  '+'  '.join(f"{sh[cell[l,k]['mark']]:>9}" for k in kinds))
print()
for k in kinds:
    c=collections.Counter(cell[l,k]['mark'] for l in range(1,L+1))
    print(f'{k:>9}: '+', '.join(f'{sh[m]} {c[m]}' for m in marks if c[m]), '| runs (by itself or put in):',c['itself']+c['in'])
print()
for l in range(1,L+1):
    c=collections.Counter(cell[l,k]['mark'] for k in kinds)
    print(l, dict(c))
