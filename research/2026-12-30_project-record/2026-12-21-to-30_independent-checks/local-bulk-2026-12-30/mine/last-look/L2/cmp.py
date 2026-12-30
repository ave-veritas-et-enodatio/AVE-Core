import csv
def rd(p):
    r={}
    for x in csv.DictReader(open(p),delimiter='\t'): r[(x['line'],x['kind'])]=x
    return r
S=rd('src/local-bulk/cells-local-bulk.tsv');A=rd('run/B1/boxes.tsv');B=rd('run/B2/boxes.tsv')
mv={('1','smooth'):'emergent',('1','links'):'emergent',('1','strings'):'emergent',('5','readings'):'half',('5','strings'):'half',('5','links'):'half',('6','smooth'):'half',('6','ours'):'half',('7','links'):'half',('7','readings'):'fundamental',('8','strings'):'open'}
for k in S:
    a,b,s=A[k]['from'],B[k]['from'],S[k]['from']
    if a!=s or b!=s: print(k,'step',s,'| B1',a,A[k]['confidence'],'| B2',b,B[k]['confidence'],'| check',mv.get(k,'(left)'))
from collections import Counter
N={k:mv.get(k,S[k]['from']) for k in S}
for kd in ['smooth','ours','rows','flashes','readings','links','strings']:
    print(kd,Counter(S[k]['from'] for k in S if k[1]==kd),Counter(N[k] for k in N if k[1]==kd))
