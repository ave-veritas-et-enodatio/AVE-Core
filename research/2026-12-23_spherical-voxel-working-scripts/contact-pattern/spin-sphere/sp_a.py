# A spin on each sphere, reading A: the spin as the source of the sign.  Frozen note: commit 1d65bcb.
import numpy as np, itertools, json, sys
from sg_algebra import setup, cell_list
def pc(x): return bin(x).count('1')
class P:            # i^ph X^x Z^z on the spheres (bit masks)
    __slots__=('x','z','ph')
    def __init__(s,x=0,z=0,ph=0): s.x=x; s.z=z; s.ph=ph%4
    def __mul__(a,b): return P(a.x^b.x,a.z^b.z,a.ph+b.ph+2*pc(a.z&b.x))
    def commutes(a,b): return (pc(a.x&b.z)+pc(a.z&b.x))%2==0
    def is_identity(a): return a.x==0 and a.z==0 and a.ph==0
    def hermitian(a): return (a.ph-pc(a.x&a.z))%2==0
def sig(axis,s):
    if axis==0: return P(1<<s,0,0)
    if axis==2: return P(0,1<<s,0)
    return P(1<<s,1<<s,1)                 # sigma_y = i X Z
def gf2_null_left(M):
    """basis of row vectors v with v M = 0 mod 2"""
    A=(np.array(M,dtype=np.uint8)%2).T.copy(); m,n=A.shape; piv=[]; r=0
    for c in range(n):
        rows=np.nonzero(A[r:,c])[0]
        if len(rows)==0: continue
        p=r+rows[0]
        if p!=r: A[[r,p]]=A[[p,r]]
        o=np.nonzero(A[:,c])[0]; o=o[o!=r]; A[o]^=A[r]; piv.append(c); r+=1
        if r==m: break
    free=[c for c in range(n) if c not in piv]; null=[]
    for f in free:
        v=np.zeros(n,dtype=np.uint8); v[f]=1
        for i,c in enumerate(piv): v[c]=A[i,f]
        null.append(v)
    return null
def rank2(rows):
    A=np.array(rows,dtype=np.uint8)%2; r=0; m,n=A.shape
    for c in range(n):
        rr=np.nonzero(A[r:,c])[0]
        if len(rr)==0: continue
        p=r+rr[0]
        if p!=r: A[[r,p]]=A[[p,r]]
        o=np.nonzero(A[:,c])[0]; o=o[o!=r]; A[o]^=A[r]; r+=1
        if r==m: break
    return r
def checks(L):
    S=setup(L); N,NL=S['N'],S['NL']; tail,head,rings,at=S['tail'],S['head'],S['rings'],S['at']; NR=len(rings)
    o=dict(L=L,spheres=N,contacts=NL,rings=NR)
    # ---- A1: axes from the three ways of pairing the four kinds of sphere
    match={frozenset((0,1)):0,frozenset((2,3)):0,frozenset((0,2)):1,frozenset((1,3)):1,frozenset((0,3)):2,frozenset((1,2)):2}
    axis=np.array([match[frozenset((tail[c]%4,head[c]%4))] for c in range(NL)])
    kinds_axis={}
    for c in range(NL): kinds_axis.setdefault(c%6,set()).add(int(axis[c]))
    o['A1_each_kind_of_contact_one_axis']=all(len(v)==1 for v in kinds_axis.values())
    o['A1_kinds_of_contact_per_axis']=[sum(1 for v in kinds_axis.values() if v=={a}) for a in range(3)]
    o['A1_three_different_axes_at_every_sphere']=all(sorted(axis[c] for c in at[s])==[0,1,2] for s in range(N))
    # ---- hops
    Sc=[sig(axis[c],int(tail[c]))*sig(axis[c],int(head[c])) for c in range(NL)]
    X=np.zeros((NL,N),dtype=np.uint8); Z=np.zeros((NL,N),dtype=np.uint8)
    for c in range(NL):
        for s in (tail[c],head[c]):
            if axis[c] in (0,1): X[c,s]=1
            if axis[c] in (1,2): Z[c,s]=1
    anti=((X.astype(int)@Z.T.astype(int))+(Z.astype(int)@X.T.astype(int)))%2
    share=np.zeros((NL,NL),dtype=int)
    for s in range(N):
        for a in at[s]:
            for b in at[s]:
                if a!=b: share[a,b]=1
    o['A2_pairs_of_hops']=NL*(NL-1)//2; o['A2_mismatches']=int((np.triu(anti!=share,1)).sum())
    # direct check of the matrix rule against the operator class on random pairs
    rng=np.random.default_rng(3); bad=0
    for _ in range(2000):
        a,b=rng.integers(0,NL,2)
        if a==b: continue
        if (not Sc[a].commutes(Sc[b]))!=bool(anti[a,b]): bad+=1
    o['A2_matrix_rule_against_operator_mismatches']=bad
    # ---- ring variables: spin part W_r = ordered product of S_c once round (the hop part is the plain ring variable)
    W=[]
    for path in rings:
        w=P()
        for c,s in path: w=Sc[c]*w
        W.append(w)
    o['A3_ring_spin_parts_hermitian']=all(w.hermitian() for w in W); o['A3_ring_spin_parts_with_minus_in_front']=sum(1 for w in W if (w.ph-pc(w.x&w.z))%4==2)
    WX=np.zeros((NR,N),dtype=np.uint8); WZ=np.zeros((NR,N),dtype=np.uint8)
    for r,w in enumerate(W):
        for s in range(N):
            if (w.x>>s)&1: WX[r,s]=1
            if (w.z>>s)&1: WZ[r,s]=1
    rr=((WX.astype(int)@WZ.T.astype(int))+(WZ.astype(int)@WX.T.astype(int)))%2
    rh=((WX.astype(int)@Z.T.astype(int))+(WZ.astype(int)@X.T.astype(int)))%2
    o['A3_ring_pairs']=NR*(NR-1)//2; o['A3_ring_ring_anticommuting_pairs']=int(np.triu(rr,1).sum())
    o['A3_ring_hop_pairs']=NR*NL; o['A3_ring_hop_anticommuting_pairs']=int(rh.sum())
    o['A3_spheres_touched_by_a_ring_spin_part']=sorted(set(int(x) for x in (WX|WZ).sum(axis=1)))
    # exchange test at every sphere: (hop out along 2)(hop in along 3)(hop out along 1) against the reverse order; the hop parts commute, so the sign is that of the spin parts
    ex=[]
    for s in range(N):
        c1,c2,c3=at[s]; a=Sc[c2]*Sc[c3]*Sc[c1]; b=Sc[c1]*Sc[c3]*Sc[c2]
        assert a.x==b.x and a.z==b.z; ex.append(+1 if a.ph==b.ph else -1)
    o['A3_exchange_plus']=ex.count(1); o['A3_exchange_minus']=ex.count(-1)
    # ---- A4: cells
    cells=cell_list(S); good=0
    for hub,chains in cells:
        def along(ch):
            w=P(); xp={}
            for c,s in ch: w=Sc[c]*w; xp[c]=xp.get(c,0)+s
            return w,xp
        def back(ch):
            w=P(); xp={}
            for c,s in reversed(ch): w=Sc[c]*w; xp[c]=xp.get(c,0)-s
            return w,xp
        tot=P(); xs={}
        for (i,j) in ((0,1),(1,2),(2,0)):          # ring (i,j): out along chain i, back along chain j
            wa,xa=along(chains[i]); wb,xb=back(chains[j]); w=wb*wa
            tot=w*tot
            for d in (xa,xb):
                for c,v in d.items(): xs[c]=xs.get(c,0)+v
        if tot.is_identity() and all(v==0 for v in xs.values()): good+=1
    o['A4_cells']=len(cells); o['A4_cells_product_identity']=good
    # ---- A6: sheets that wrap right round the block
    R2=np.zeros((NR,NL),dtype=np.uint8)
    for r,path in enumerate(rings):
        for c,s in path: R2[r,c]^=1
    ring_id={frozenset(c for c,s in path):i for i,path in enumerate(rings)}
    C2=np.zeros((len(cells),NR),dtype=np.uint8)
    for q,(hub,chains) in enumerate(cells):
        for i,j in ((0,1),(1,2),(2,0)):
            C2[q,ring_id[frozenset([c for c,s in chains[i]]+[c for c,s in chains[j]])]]^=1
    null=gf2_null_left(R2); o['A6_closed_sets_of_rings_log2']=len(null); rc=rank2(C2); o['A6_of_which_made_of_cells_log2']=rc
    basis=[row for row in C2]; cur=rc; sheets=[]
    for v in null:
        if rank2(basis+[v])>cur: basis.append(v); cur+=1; sheets.append(v)
    o['A6_sheets_found']=len(sheets)
    def prod_over(v):
        w=P()
        for r in np.nonzero(v)[0]: w=W[r]*w
        return w
    sgn=[]
    for v in sheets:
        w=prod_over(v); sgn.append(dict(rings_in_sheet=int(v.sum()),proportional_to_identity=bool(w.x==0 and w.z==0),sign=(+1 if w.ph==0 else (-1 if w.ph==2 else None))))
    o['A6_sheets']=sgn
    # all seven combinations
    combos=[]
    for bits in itertools.product((0,1),repeat=len(sheets)):
        if not any(bits): continue
        v=np.zeros(NR,dtype=np.uint8)
        for b,sv in zip(bits,sheets):
            if b: v^=sv
        w=prod_over(v); combos.append(dict(combination=bits,sign=(+1 if (w.x==0 and w.z==0 and w.ph==0) else (-1 if (w.x==0 and w.z==0 and w.ph==2) else None))))
    o['A6_all_combinations']=combos
    # cells as a check of the same machinery
    o['A6_check_cells_give_plus']=all(prod_over(row).is_identity() for row in C2)
    # independent ring spin parts
    o['extra_independent_ring_signs']=rank2(np.concatenate([WX,WZ],axis=1))
    return o
def star():
    U=1.0; t=0.001
    states=[n for n in itertools.product(range(3),repeat=3) if sum(n)<=2]; idx={s:i for i,s in enumerate(states)}
    # the sign rule, marking from the order of the contacts: the earlier of two contacts is in the later one's set
    HZ=np.zeros((10,10)); hopX=[np.zeros((10,10)) for _ in range(3)]
    for n,i in idx.items():
        nh=2-sum(n); HZ[i,i]=U/2*(nh*nh+sum(v*v for v in n))
        for l in range(3):
            if nh>=1:
                m=list(n); m[l]+=1; j=idx[tuple(m)]; hopX[l][j,i]=1.0
                sg=(-1)**(sum(n[q] for q in range(l))%2); HZ[j,i]+=-t*sg; HZ[i,j]+=-t*sg
    evZ=np.linalg.eigvalsh(HZ)
    sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex); I2=np.eye(2)
    def on(op,site):          # spheres: 0 = centre, 1..3 = the outer ones
        m=[I2]*4; m[site]=op; out=m[0]
        for x in m[1:]: out=np.kron(out,x)
        return out
    HS=np.kron(np.diag(np.diag(HZ)).astype(complex),np.eye(16))
    for l,s in enumerate((sx,sy,sz)):
        K=on(s,0)@on(s,l+1); T=np.kron(hopX[l],K); HS+=-t*(T+T.conj().T)
    evS=np.linalg.eigvalsh(HS)
    rep=np.repeat(evZ,16)
    low=evZ[:6]
    return dict(levels_sign_rule=evZ.tolist(),six_lowest_from_mean_in_t=((low-low.mean())/t).tolist(),states_with_spins=len(evS),
                largest_difference_from_sixteen_copies=float(np.abs(np.sort(evS)-np.sort(rep)).max()))
if __name__=='__main__':
    out=dict(star=star()); print(json.dumps(out['star'],indent=1)); out['blocks']=[]
    for L in (4,5):
        o=checks(L); out['blocks'].append(o); print(json.dumps(o,indent=1))
    json.dump(out,open('sp_a.json','w'),indent=1)
