# S4: X6, X7 bookkeeping. python3 -I sums.py
import numpy as np, itertools as it
B=dict(smooth=(43,43,43),links_on=(45,43,43),strings=(45,43,44),readings=(52,49,52),rows=(53,52,52),flashes=(52,50,53),ours=(56,52,54)) # step 15: first, R1, R2
def show(t,D):
    print(t)
    for k,v in B.items():
        w=[x+d for x,d in zip(v,D.get(k,(0,0,0)))]; print('  %-9s %s  range %d to %d'%(k,w,min(w),max(w)))
show('draft, sure',dict(strings=(1,0,0),rows=(-1,0,0),ours=(-1,-1,-2)))
show('mine: a off rows+ours (first); m off ours (R1,R2); c off ours (R2, line 3 marked hand); own 2 = l (R1,R2); i back on strings (first)',dict(strings=(1,0,0),rows=(-1,0,0),ours=(-1,-2,-3)))
show('mine + toss-ups (own 1 out of own 6 in the first; six color waves in R2)',dict(strings=(1,0,0),rows=(-1,0,0),ours=(-2,-2,-4)))
# if 'nobody has it costs no more than by hand' were a rule for all: owed lines of the first count on which one of the 17 stays charged for the same job
ow=dict(readings='c c h o'.split(),rows='m h'.split(),flashes='a p m k h o'.split(),ours=['h'])   # readings 2,3: c counts once -> 3; line 7, 1 left alone
print('owed taken off as well, first count:',{k:(B[k][0]+{'rows':-1,'ours':-1}.get(k,0)-len(set(v))) for k,v in ow.items()})
print('sketch only: strings would be',46-1,'(j on line 6)')
# does 'only differences count' follow from energy on squares? 3x3x3 ring of places, energy = sum over squares of (loop sum)^2
L=3; P=list(it.product(range(L),repeat=3)); ix={p:i for i,p in enumerate(P)}
sh=lambda p,m:tuple((p[i]+(i==m))%L for i in range(3)); lk=lambda p,m:3*ix[p]+m
C=[];G=np.zeros((81,27))
for p in P:
    for m in range(3): G[lk(p,m),ix[sh(p,m)]]+=1; G[lk(p,m),ix[p]]-=1
    for m,n in((0,1),(1,2),(0,2)):
        r=np.zeros(81); r[lk(p,m)]+=1; r[lk(sh(p,m),n)]+=1; r[lk(sh(p,n),m)]-=1; r[lk(p,n)]-=1; C.append(r)
C=np.array(C); K=C.T@C
print('squares: energy of a shift of any place alone',abs(C@G).max(),'| free directions',81-np.linalg.matrix_rank(K),'= 26 shifts + 3 round the ring')
print('kept current: what light can answer has div J =',abs(G.T@K).max(),' (J=K a for any a)')
print('energy on the links themselves: free directions',81-np.linalg.matrix_rank(K+0.01*np.eye(81)))
# X7
o15=dict(part='abi',everywhere='dehlpq',bulk='cfgjmno',whole='k'); D1=dict(P='ab',E='de',W='k',B='cfghijlmnopq'); D2=dict(P='abgi',E='del',W='k',B='cfhjmnopq')
own15={'o18','o19','o22','o23'}; own1={'o5','o18','o22','o23'}; own2={'o5','o17','o18','o22','o23'}
s=set(o15['bulk'])|own15; a=set(D1['B'])|own1; b=set(D2['B'])|own2
print('step 15 bulk',len(s),'D1',len(a),'D2',len(b),'| all three',sorted(s&a&b),len(s&a&b),'| both readers',len(a&b),'| both readers, not step 15',sorted((a&b)-s),'| step 15, not both readers',sorted(s-(a&b)))
print('told to a place: tracker voxel 2 + wall 2 of the 17 =4, but parts in the table',len(o15['part']),'+ whole',len(o15['whole']),'-> 23-1 =',23-1,'sum',22+1+6+11)
print('like for like: the 17: ours',len(o15['bulk']),'(',len(o15['bulk'])-1,'if g "follows" as on rows) against rows 4 (hijm); same depth: ours 9 of 25, rows 4 of 20; page: 11 of 40 against 4 of 20')
print('readers on the 17: ours',len(D1['B']),len(D2['B']),'rows bulk or missing 6 6')
