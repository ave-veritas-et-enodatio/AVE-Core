import json,csv,itertools,math,collections
from collections import Counter,defaultdict
K7=['smooth','foam','rows','flashes','readings','links','strings']
rows=list(csv.reader(open('/home/user/audit49/src/hardware-map/cells.tsv',encoding='utf8'),delimiter='\t'))
print(rows[0]); 
kinds=[]; 
for r in rows[1:]:
    if r[1] not in kinds: kinds.append(r[1])
print(kinds, Counter(r[2] for r in rows[1:]))
A={(int(r[0]),r[1]):r[2] for r in rows[1:]}
def blind(n):
    x=json.load(open(f'/home/user/audit49/run/{n}.json')); return {(b['line'],{'foam':'ours'}.get(b['kind'],b['kind'])):b['mark'] for b in x['boxes']},x
Ma,xa=blind('marks_a'); Mb,xb=blind('marks_b')
sh={'itself':'SELF','in':'in','hand':'hand','fails':'FAIL','open':'open','notlooked':'-'}
print('line | '+' | '.join(f'{k:^16}' for k in kinds)+'   (map/a/b)')
for l in range(1,14):
    print(f'{l:>4} | '+' | '.join(f"{sh[A[l,k]]:>4}/{sh[Ma[l,k]]:>4}/{sh[Mb[l,k]]:>4}  " for k in kinds))
for n,M in (('map',A),('a',Ma),('b',Mb)):
    print(n,{k:sum(M[l,k] in('itself','in') for l in range(1,14)) for k in kinds}, Counter(M.values()))
def agree(M,N): return sum(M[c]==N[c] for c in M), sum((M[c] in('itself','in'))==(N[c] in('itself','in')) for c in M)
print('same mark, same runs/doesnt: map-a',agree(A,Ma),'map-b',agree(A,Mb),'a-b',agree(Ma,Mb))
def H(v):
    c=Counter(v); n=sum(c.values()); return -sum(x/n*math.log2(x/n) for x in c.values())
def pairs(v): return sum(a!=b for a,b in itertools.combinations(v,2))
for n,M in (('map',A),('a',Ma),('b',Mb)):
    print(n,'line: bits of the full mark, pairs of kinds told apart; same for runs / not; same for four marks with notlooked=open')
    out=[]
    for l in range(1,14):
        v=[M[l,k] for k in kinds]; v=['open' if x=='notlooked' else x for x in v]; w=[x in('itself','in') for x in v]
        out.append((l,round(H(v),2),pairs(v),round(H(w),2),pairs(w),sum(w)))
    for o in sorted(out,key=lambda t:-t[2]): print('  ',o)
# with parts vs without
print('does a line split parts (ours rows flashes readings links) from no parts (smooth strings)?')
P=['ours','rows','flashes','readings','links']; N=['smooth','strings']
for n,M in (('map',A),('a',Ma),('b',Mb)):
    for l in range(1,14):
        p=[M[l,k] in('itself','in') for k in P]; q=[M[l,k] in('itself','in') for k in N]
        if all(q) and not any(p): print('  ',n,'line',l,'splits exactly by parts')
# both blind differ from map in runs/not
print('boxes where both blind readers agree with each other and not with the map (runs/not, or same mark):')
for l in range(1,14):
    for k in kinds:
        a,b,m=Ma[l,k],Mb[l,k],A[l,k]
        r=lambda x: x in('itself','in')
        if r(a)==r(b)!=r(m) : print('  RUNS',l,k,'map',m,'a',a,'b',b)
        elif a==b!=m: print('  mark',l,k,'map',m,'both',a)
