# The same count with the check's four changed marks (T6), and the tallies per kind.
import csv, itertools
K=['smooth','ours','rows','flashes','readings','links','strings']
M={}
for r in csv.DictReader(open('/mnt/project-files/key-framings/hardware-map/check-taken/cells_before_the_check.tsv',encoding='utf8'),delimiter='\t'):
    M[int(r['line']),r['kind']]=r['mark']
N=dict(M)
N[3,'links']='in'; N[4,'readings']='in'; N[13,'links']='open'; N[13,'strings']='hand'
runs={'in':1,'itself':1,'hand':0,'fails':0,'open':0,'notlooked':0}
def show(D,name):
    print('==',name)
    for l in range(1,14):
        w=['open' if D[l,k]=='notlooked' else D[l,k] for k in K]
        anyd=sum(x!=y for x,y in itertools.combinations(w,2))
        filled=[x for x in w if x!='open']
        fd=sum(x!=y for x,y in itertools.combinations(filled,2))
        s=sum(runs[x] for x in w); print('%3d  runs %d  any difference %2d  both filled %2d  runs-or-not %2d'%(l,s,anyd,fd,s*(7-s)))
    for k in K:
        c={m:sum(D[l,k]==m for l in range(1,14)) for m in ['itself','in','hand','fails','open','notlooked']}
        print('  %-9s runs %2d (itself %d, put in %d) hand %d fails %d open %d notlooked %d'%(k,c['itself']+c['in'],c['itself'],c['in'],c['hand'],c['fails'],c['open'],c['notlooked']))
show(M,'as written'); show(N,'with the four changes')
