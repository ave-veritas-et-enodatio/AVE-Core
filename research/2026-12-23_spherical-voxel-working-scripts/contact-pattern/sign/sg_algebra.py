# The sign that gives exclusion on the srs net: exact sign algebra on closed blocks.
# Frozen in research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_prereg.md
# Every operator is  sign * prod X_c^{a_c} * prod Z_c^{b_c}  (X powers left of Z's), a in Z, b in GF(2).
# Z_c X_c = - X_c Z_c.   (s1,a1,b1)*(s2,a2,b2) = s1*s2*(-1)^{b1.a2} , a1+a2 , b1^b2
import numpy as np, itertools, json, sys, random
from br_dress import build
class Op:
    __slots__=('s','a','b')
    def __init__(self,s,a,b): self.s=s; self.a=a; self.b=b       # a: dict contact->int ; b: frozenset of contacts
    def __mul__(self,o):
        sg=self.s*o.s
        par=sum(o.a.get(c,0) for c in self.b)
        if par%2: sg=-sg
        a=dict(self.a)
        for c,v in o.a.items():
            a[c]=a.get(c,0)+v
            if a[c]==0: del a[c]
        return Op(sg,a,self.b^o.b)
    def dag(self):
        # (s X^a Z^b)^dag = s Z^b X^-a = s (-1)^{b.a} X^-a Z^b
        par=sum(self.a.get(c,0) for c in self.b)
        return Op(self.s*(-1 if par%2 else 1),{c:-v for c,v in self.a.items()},self.b)
    def key(self): return (self.s,tuple(sorted(self.a.items())),tuple(sorted(self.b)))
def comm_sign(A,B):
    # A B = sigma B A
    p=sum(B.a.get(c,0) for c in A.b)+sum(A.a.get(c,0) for c in B.b)
    return -1 if p%2 else 1
def ident(): return Op(1,{},frozenset())
def setup(L):
    B=build(L); N,NL=B['N'],B['NL']; tail,head,R=B['tail'],B['head'],B['R'].tocsr()
    at=[[] for _ in range(N)]
    for c in range(NL): at[tail[c]].append(c); at[head[c]].append(c)
    assert all(len(x)==3 for x in at)
    lid={}
    for c in range(NL): lid[(tail[c],head[c])]=c
    # rings as ordered sphere paths, rebuilt from the ring-sum matrix
    rings=[]
    for r in range(R.shape[0]):
        cols=R.indices[R.indptr[r]:R.indptr[r+1]]; sg=R.data[R.indptr[r]:R.indptr[r+1]]
        nxt={}
        for c,s in zip(cols,sg):
            u,v=(tail[c],head[c]) if s>0 else (head[c],tail[c]); nxt[u]=(v,c,int(s))
        u0=next(iter(nxt)); path=[]; u=u0
        for _ in range(10):
            v,c,s=nxt[u]; path.append((c,s)); u=v
        assert u==u0
        rings.append(path)
    return dict(L=L,N=N,NL=NL,tail=tail,head=head,at=at,rings=rings,B=B)
def marking(S,kind,seed=7):
    # T[c] = set of contacts marked in c's set. Of every two contacts sharing a sphere exactly one is in the other's set.
    T=[set() for _ in range(S['NL'])]; rng=random.Random(seed)
    for s in range(S['N']):
        c1,c2,c3=S['at'][s]
        if kind=='none': continue
        if kind=='cycle': pairs=[(c1,c2),(c2,c3),(c3,c1)]        # x -> y means y is in x's set
        else: pairs=[(x,y) if rng.random()<0.5 else (y,x) for (x,y) in ((c1,c2),(c2,c3),(c1,c3))]
        for x,y in pairs: T[x].add(y)
    return T
def hop(c,T): return Op(1,{c:1},frozenset(T[c]))
def checks(L):
    S=setup(L); N,NL=S['N'],S['NL']; out=dict(L=L,spheres=N,contacts=NL,rings=len(S['rings']))
    share=np.zeros((NL,NL),bool)
    for s in range(N):
        for x in S['at'][s]:
            for y in S['at'][s]:
                if x!=y: share[x,y]=True
    for kind in ('none','cycle','random'):
        T=marking(S,kind); o={}
        # W2: the marking is as the rule says
        ok_pair=True; ok_local=True
        for x in range(NL):
            for y in T[x]:
                if not share[x,y]: ok_local=False
        for s in range(N):
            for x,y in itertools.combinations(S['at'][s],2):
                if kind!='none' and ((y in T[x])+(x in T[y])!=1): ok_pair=False
        o['marking_one_of_each_pair']=ok_pair; o['marking_local']=ok_local
        hops=[hop(c,T) for c in range(NL)]
        # GF(2) matrices for all-pairs commutation
        M=np.zeros((NL,NL),np.uint8)
        for c in range(NL):
            for y in T[c]: M[c,y]=1
        Acomm=(M+M.T)%2                                    # hops c,c' anticommute iff 1
        o['hop_pairs']=NL*(NL-1)//2
        o['hops_anticommute_iff_share_sphere']=bool(np.array_equal(Acomm.astype(bool),share)) if kind!='none' else None
        o['all_hops_commute']=bool(Acomm.sum()==0)
        # spot-check the matrix rule against the operator class on 2000 random pairs
        rng=random.Random(1); bad=0
        for _ in range(2000):
            x,y=rng.randrange(NL),rng.randrange(NL)
            if x==y: continue
            if (comm_sign(hops[x],hops[y])==-1)!=bool(Acomm[x,y]): bad+=1
        o['matrix_vs_operator_mismatches']=bad
        # ring variables: ordered product of dressed hops once round
        def ringop(path,start=0):
            P=ident()
            for k in range(10):
                c,s=path[(start+k)%10]; h=hops[c] if s>0 else hops[c].dag()
                P=h*P                                         # later hops act on the left
            return P
        RB=[ringop(p) for p in S['rings']]
        nr=len(RB)
        # symplectic vectors of ring variables
        XA=np.zeros((nr,NL),np.uint8); ZB=np.zeros((nr,NL),np.uint8)
        for i,Bop in enumerate(RB):
            for c,v in Bop.a.items(): XA[i,c]=v%2
            for c in Bop.b: ZB[i,c]=1
        RR=(XA.astype(np.int32)@ZB.T.astype(np.int32)+ZB.astype(np.int32)@XA.T.astype(np.int32))%2
        o['ring_pairs']=nr*(nr-1)//2; o['ring_ring_anticommuting_pairs']=int(np.triu(RR,1).sum())
        HX=np.eye(NL,dtype=np.int32); HZ=M.astype(np.int32)
        RH=(XA.astype(np.int32)@HZ.T+ZB.astype(np.int32)@HX.T)%2
        o['ring_hop_pairs']=nr*NL; o['ring_hop_anticommuting_pairs']=int(RH.sum())
        # X5 support and start independence
        sup_ok=True; start_ok=True; minus=0
        for i,p in enumerate(S['rings']):
            own=set(c for c,s in p); sph=set()
            for c,s in p: sph.add(S['tail'][c]); sph.add(S['head'][c])
            legs=set(c for v in sph for c in S['at'][v])-own
            if not set(RB[i].b)<=own|legs: sup_ok=False
            if set(RB[i].a)!=own or any(abs(v)!=1 for v in RB[i].a.values()): sup_ok=False
            if RB[i].s<0: minus+=1
            for st in (3,7):
                if ringop(p,st).key()!=RB[i].key(): start_ok=False
        o['ring_support_own_contacts_and_legs_only']=sup_ok; o['ring_same_from_any_start']=start_ok; o['rings_with_minus_sign_in_front']=minus
        o['rings_with_any_sign_factor']=int(sum(1 for Bop in RB if len(Bop.b)>0))
        # X3 exchange test at every sphere: hop l->j, hop k->l, hop l->i  against the reverse order
        ex=[]
        for l in range(N):
            ci,cj,ck=S['at'][l]
            def out_(c): return hops[c] if S['tail'][c]==l else hops[c].dag()      # hop away from l
            def in_(c): return hops[c].dag() if S['tail'][c]==l else hops[c]       # hop into l
            A=out_(cj)*in_(ck)*out_(ci); Bm=out_(ci)*in_(ck)*out_(cj)
            assert A.a==Bm.a and A.b==Bm.b
            ex.append(A.s*Bm.s)
        o['exchange_plus']=int(sum(1 for e in ex if e==1)); o['exchange_minus']=int(sum(1 for e in ex if e==-1))
        # X4 cells: ordered product of the three ring variables of every cell is the identity
        # a cell = two hub spheres joined by three chains of five contacts; found from each sphere as hub
        cells=cell_list(S)
        cell_ok=0; cell_bad=0
        for (hub,chains) in cells:
            # chain: list of (contact, sign along chain from hub to the far hub)
            def along(ch):
                P=ident()
                for c,s in ch: P=(hops[c] if s>0 else hops[c].dag())*P
                return P
            def back(ch):
                P=ident()
                for c,s in reversed(ch): P=(hops[c].dag() if s>0 else hops[c])*P
                return P
            r12=back(chains[1])*along(chains[0]); r23=back(chains[2])*along(chains[1]); r31=back(chains[0])*along(chains[2])
            tot=r31*r23*r12
            if tot.s==1 and not tot.a and not tot.b: cell_ok+=1
            else: cell_bad+=1
            # each of the three is a ring variable of the block up to nothing: check against the list
        o['cells']=len(cells); o['cells_product_identity']=cell_ok; o['cells_product_not_identity']=cell_bad
        out[kind]=o
    # X6 convention: one sign depending on the pushes alone carries the hops of one marking into the other's
    Tc=marking(S,'cycle'); Tr=marking(S,'random')
    Mc=np.zeros((NL,NL),np.uint8); Mr=np.zeros((NL,NL),np.uint8)
    for c in range(NL):
        for y in Tc[c]: Mc[c,y]=1
        for y in Tr[c]: Mr[c,y]=1
    D=(Mc+Mr)%2
    out['convention_difference_symmetric']=bool(np.array_equal(D,D.T)); out['convention_difference_zero_diagonal']=bool(D.diagonal().sum()==0)
    # explicit: V = (-1)^{sum_{c<c'} D[c,c'] E_c E_c'} ;  V X_c V^-1 = X_c * prod_{c'} Z_{c'}^{D[c,c']}  (exact, no extra sign, as D[c,c]=0)
    # so V t_c(cycle) V^-1 = X_c Z^{Mc[c]+D[c]} = X_c Z^{Mr[c]} = t_c(random)
    out['convention_rows_match']=bool(np.array_equal((Mc+D)%2,Mr))
    # numeric check of that statement on random push configurations
    rng=np.random.default_rng(3); okV=True
    iu=np.triu_indices(NL,1)
    for _ in range(20):
        E=rng.integers(-3,4,NL); c=int(rng.integers(NL))
        def f(Ev): return int((Ev[:,None]*Ev[None,:]*D)[iu].sum())%2
        E2=E.copy(); E2[c]+=1
        lhs=(f(E2)+f(E))%2                                   # sign picked up by V X_c V^-1 relative to X_c on state E
        rhs=int((D[c]*E).sum())%2
        if lhs!=rhs: okV=False
    out['convention_sign_check_on_random_pushes']=okV
    return out
def cell_list(S):
    N=S['N']; at=S['at']; tail,head=S['tail'],S['head']
    def other(c,v): return head[c] if tail[c]==v else tail[c]
    cells={}
    # from hub p: walk five contacts along each of its three contacts, never backtracking; a cell is three such walks ending on one sphere q
    for p in range(N):
        ends={}
        def walk(v,prev_c,path):
            if len(path)==5:
                ends.setdefault((path[0][0],v),[]).append(list(path)); return
            for c in at[v]:
                if c==prev_c: continue
                w=other(c,v); s=1 if tail[c]==v else -1
                walk(w,c,path+[(c,s)])
        walk(p,None,[])
        byq={}
        for (c0,q),paths in ends.items(): byq.setdefault(q,{}).setdefault(c0,[]).extend(paths)
        for q,d in byq.items():
            if len(d)==3 and q!=p:
                for combo in itertools.product(*[d[c0] for c0 in sorted(d)]):
                    cs=[set(c for c,s in ch) for ch in combo]
                    inner=[set() for _ in combo]
                    for i,ch in enumerate(combo):
                        v=p
                        for c,s in ch[:-1]: v=other(c,v); inner[i].add(v)
                    if all(cs[i].isdisjoint(cs[j]) and inner[i].isdisjoint(inner[j]) for i in range(3) for j in range(i+1,3)):
                        key=frozenset(cs[0]|cs[1]|cs[2])
                        if key not in cells: cells[key]=(p,list(combo))
    return list(cells.values())
if __name__=='__main__':
    res=[]
    for L in [int(x) for x in sys.argv[1:]] or [4]:
        o=checks(L); res.append(o); print(json.dumps(o,indent=1))
    json.dump(res,open('sg_algebra.json','w'),indent=1)
