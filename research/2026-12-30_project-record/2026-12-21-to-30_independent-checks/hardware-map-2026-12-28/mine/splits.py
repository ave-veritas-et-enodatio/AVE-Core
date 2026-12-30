import csv,itertools,json
from collections import Counter
K=['smooth','ours','rows','flashes','readings','links','strings']
A={(int(r['line']),r['kind']):r['mark'] for r in csv.DictReader(open('/home/user/audit49/src/hardware-map/cells.tsv',encoding='utf8'),delimiter='\t')}
def bl(n): return {(b['line'],{'foam':'ours'}.get(b['kind'],b['kind'])):b['mark'] for b in json.load(open(f'/home/user/audit49/run/{n}.json'))['boxes']}
for n,M in (('map',A),('reader A',bl('marks_a')),('reader B',bl('marks_b'))):
    r={}
    for l in range(1,14):
        v=['open' if M[l,k]=='notlooked' else M[l,k] for k in K]
        p=list(itertools.combinations(v,2)); w=[x in('itself','in') for x in v]
        r[l]=(sum(a!=b for a,b in p),sum(a!=b and 'open' not in(a,b) for a,b in p),sum(a!=b for a,b in itertools.combinations(w,2)))
    for i,t in enumerate(('any difference','both boxes filled','runs or not')):
        o=sorted(r,key=lambda l:-r[l][i]); print(f'{n:9} {t:18}',' '.join(f'L{l}:{r[l][i]}' for l in o))
