import csv,json,sys
from collections import Counter
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from count import rd,pile
import tracker_codes as T, strict as X
W=HERE+'/'; O='/mnt/project-files/existing-work-by-hardware-kind/tables/'
strike={}
for n,s in X.S.items():
    for r in s.split(): strike[r]=n
sec={}
K={}
for l in open(W+'sample_key.tsv'):
    n,t,k,a,b=l.rstrip('\n').split('\t'); K[n]=(t,k)
for x in csv.DictReader(open('/mnt/project-files/existing-work-by-hardware-kind/second-reader/answers.tsv'),delimiter='\t'):
    sec[K[x['row']]]=(x['need'].strip(),x['bite'].strip())
def clean(s): return ' '.join((s or '').replace('\t',' ').split())
R={x['id']:x for x in csv.DictReader(open('/mnt/project-files/proof-methods/dependency-map/leans_on.tsv'),delimiter='\t')}
B={x['num']:x for x in csv.DictReader(open(W+'branch_rows.tsv'),delimiter='\t')}
C={x['num']:x for x in csv.DictReader(open(W+'closed_rows.tsv'),delimiter='\t')}
KK=[json.loads(l) for l in open('/home/user/ave-veritas-et-enodatio/ave-core/manuscript/ave-kb/.index/claims.jsonl')]
KK={r['id'][4:]:r for r in KK if r.get('node_type')=='claim'}
br=rd(W+'branch_codes.txt'); c0=rd(W+'closed_codes.txt'); k0=rd(W+'claims_codes.txt')
def out(name,items):
    # items: id, key for second reader, strike key, first(need,bite,why), strict(need,bite), text
    rows=[]
    for i,sk,kk,f,s,t in items:
        r2=sec.get(sk,('',''))
        rows.append([i,pile(*s),s[0],s[1],strike.get(kk,'') if pile(*s)=='narrowing' else '',pile(*f[:2]),f[0],f[1],pile(*r2) if r2[0] else '',r2[0],r2[1],clean(f[2]) if len(f)>2 else '',clean(t)])
    with open(O+name,'w') as h:
        h.write('\t'.join('id pile need bite strike pile_first need_first bite_first pile_second_reader need_second_reader bite_second_reader why text'.split())+'\n')
        for r in rows: h.write('\t'.join(r if isinstance(r,str) else str(r) for r in r)+'\n')
    nar=[r for r in rows if r[1]=='narrowing']
    miss=[r[0] for r in nar if r[4]=='']
    print(name,len(rows),dict(Counter(r[1] for r in rows)),'| first pass:',dict(Counter(r[5] for r in rows)),'| narrowing without strike:',miss)
    return rows
it=[]
for i,x in R.items():
    if x['kind'] in('out','half'):
        f=('any','none') if i in T.soft else T.nar.get(i) or T.trait.get(i) or ('design','none')
        it.append((i,('T',i),i,tuple(f[:2])+('',),tuple(f[:2]),x['name']))
a=out('rules-tracker.tsv',it)
it=[]
for n,f in br.items():
    s=('design',f[1]) if n in X.D_F else f[:2]
    it.append((n,('F',n),'F'+n,f,s,B[n]['finding']))
b=out('voxel-findings.tsv',it)
it=[]
for n,x in C.items():
    f=c0.get(n,('design','out',''))
    s=('design',f[1]) if n in X.D_C else ('any',f[1]) if n in X.S_C else f[:2]
    it.append((n,('A',n),n,f,s,'TRIED: '+x['tried']+' || OUTCOME: '+x['outcome']))
c=out('voxel-closed-attempts.tsv',it)
it=[]
for n,r in KK.items():
    f=k0.get(n,('book','none',''))
    s=('book',f[1]) if n in X.B_K else f[:2]
    it.append(('clm-'+n,('B',n),'K:'+n,f,s,r['title']))
d=out('ave-core-claims.tsv',it)
used={r for r in strike}
seen={('F'+r[0]) for r in b if r[1]=='narrowing'}|{r[0] for r in a+c if r[1]=='narrowing'}|{'K:'+r[0][4:] for r in d if r[1]=='narrowing'}
print('strike ids that match no narrowing row:',sorted(used-seen))
print('strikes by size',Counter(strike[r] for r in seen))
