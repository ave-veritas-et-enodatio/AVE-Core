import csv,sys
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from count import pile
K={}
for l in open(HERE+'/sample_key.tsv'):
    n,t,k,a,b=l.rstrip('\n').split('\t'); K[int(n)]=(t,k,a,b)
A={}
for x in csv.DictReader(open('/mnt/project-files/existing-work-by-hardware-kind/second-reader/answers.tsv'),delimiter='\t'):
    A[int(x['row'])]=(x['need'].strip(),x['bite'].strip(),x['why'])
T={int(x['row']):x['text'] for x in csv.DictReader(open('/mnt/project-files/existing-work-by-hardware-kind/second-reader/sample.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
print(len(K),len(A),len(T))
same=need=nar=0; from collections import Counter; c=Counter(); by=Counter(); tot=Counter()
dis=[]
for n in sorted(K):
    t,k,a,b=K[n]; a2,b2,w=A[n]
    p1=pile(a,b); p2=pile(a2,b2); c[(p1,p2)]+=1; tot[t]+=1
    if p1==p2: same+=1; by[t]+=1
    else: dis.append(n)
    if a==a2: need+=1
    if (p1=='narrowing')==(p2=='narrowing'): nar+=1
print('same pile',same,'same need',need,'agree on narrowing yes/no',nar)
for k,v in sorted(c.items()): print(k,v)
print(dict(by),dict(tot))
if len(sys.argv)>1:
    for n in dis:
        t,k,a,b=K[n]; print('---',n,t,k,'| me',a,b,'| other',A[n][0],A[n][1],'|',A[n][2]); print('   ',T[n][:int(sys.argv[1])])
