import csv,collections
K=['smooth','ours','rows','flashes','readings','links','strings']
def marks(p):
    d={}
    for r in csv.DictReader(open(p),delimiter='\t'):
        for k in K: d[(r['id'].strip(),k)]=r[k].strip().lower()
    return d
g1=marks('run/G1/marks.tsv'); g2=marks('run/G2/marks.tsv')
au={}; line={}
for r in csv.DictReader(open('src59/graded-by-readings/marks-by-reading.tsv'),delimiter='\t'):
    k=r['kind'].strip()
    au[(r['reading'].strip(),k)]=r['mark'].strip().lower(); line[r['reading'].strip()]=r['line']
print(sorted(set(k for _,k in au)), len(au), collections.Counter(au.values()))
def boxes(p):
    d={}
    for r in csv.DictReader(open(p),delimiter='\t'):
        for k in K: d[(r['line'].strip(),k)]=r[k].strip().lower()
    return d
b1=boxes('run/G1/boxes.tsv'); b2=boxes('run/G2/boxes.tsv')
ab={}
rows=list(csv.reader(open('src59/graded-by-readings/lines.tsv'),delimiter='\t')); print(rows[:3])
S={'comes out':'itself','itself':'itself','put in':'in','in':'in','by hand':'hand','hand':'hand','open':'open','fails':'fails','fails (this version)':'fails'}
for r in rows[1:]: ab[(r[0],r[1])]=r[2]
import collections
def runs(m): return m in('itself','in','hand') and m!='hand'
ag=dis=0; both=0; tab=[]
for l in map(str,range(1,17)):
    for k in K:
        a=S[ab[(l,k)]]; x=S[b1[(l,k)]]; y=S[b2[(l,k)]]
        tag='all' if a==x==y else ('A=G1' if a==x else 'A=G2' if a==y else 'G1=G2' if x==y else 'three')
        tab.append((l,k,a,x,y,tag))
c=collections.Counter(t[-1] for t in tab); print(c)
nn=[t for t in tab if int(t[0])<15]; print('lines1-14',len(nn),collections.Counter(t[-1] for t in nn))
print('G1 vs G2 same',sum(t[3]==t[4] for t in nn),'A vs G1',sum(t[2]==t[3] for t in nn),'A vs G2',sum(t[2]==t[4] for t in nn))
for t in nn:
    if t[-1]!='all': print(*t,sep='\t')
for nm,i in(('A',2),('G1',3),('G2',4)):
    print(nm,{k:sum(1 for t in tab if t[1]==k and t[i] in('itself','in')) for k in K})
# softer view: runs / part / open / fails
G={'itself':'runs','in':'runs','hand':'part','open':'open','fails':'fails'}
print('coarse', 'G1G2',sum(G[t[3]]==G[t[4]] for t in nn),'AG1',sum(G[t[2]]==G[t[3]] for t in nn),'AG2',sum(G[t[2]]==G[t[4]] for t in nn))
# readings
ids=sorted(set(i for i,_ in g1)); 
tot=same=ag1=ag2=0; miss=set()
R=collections.Counter()
for i in ids:
    for k in K:
        x=g1[(i,k)]; y=g2.get((i,k)); a=au.get((i,k))
        if a is None: miss.add(i); continue
        tot+=1; same+=x==y; ag1+=a==x; ag2+=a==y
        if x==y!=a: R[(line[i],k,a,x)]+=1
print('readings',tot,'G1=G2',same,'A=G1',ag1,'A=G2',ag2,'missing',miss)
for q,n in sorted(R.items(),key=lambda z:(int(z[0][0]),z[0][1])): print(q,n)
