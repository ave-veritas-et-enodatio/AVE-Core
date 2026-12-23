# Ring signs other than rest: the list of patterns (exact arithmetic mod 2) and their hop signs.  Frozen note: commit 3deeb3d.
import numpy as np, itertools, json, pickle
from sg_algebra import setup, cell_list
L=4
S=setup(L); N,NL=S['N'],S['NL']; tail,head=S['tail'],S['head']; rings=S['rings']; NR=len(rings)
cells=cell_list(S); NC=len(cells)
out={'spheres':N,'contacts':NL,'rings':NR,'cells':NC}
# ---------- GF(2) tools
def gf2_solve(Ain,b):
    """particular solution of A x = b mod 2 (or None) and a basis of the null space"""
    A=(np.array(Ain,dtype=np.uint8)%2).copy(); m,n=A.shape; b=(np.array(b,dtype=np.uint8)%2).copy()
    piv=[]; r=0
    for c in range(n):
        rows=np.nonzero(A[r:,c])[0]
        if len(rows)==0: continue
        p=r+rows[0]
        if p!=r: A[[r,p]]=A[[p,r]]; b[[r,p]]=b[[p,r]]
        others=np.nonzero(A[:,c])[0]; others=others[others!=r]
        A[others]^=A[r]; b[others]^=b[r]
        piv.append(c); r+=1
        if r==m: break
    if b[r:].any(): x=None
    else:
        x=np.zeros(n,dtype=np.uint8)
        for i,c in enumerate(piv): x[c]=b[i]
    free=[c for c in range(n) if c not in piv]; null=[]
    for f in free:
        v=np.zeros(n,dtype=np.uint8); v[f]=1
        for i,c in enumerate(piv): v[c]=A[i,f]
        null.append(v)
    return x,null,len(piv)
# ---------- incidences
ring_contacts=[frozenset(c for c,s in path) for path in rings]
ring_id={k:i for i,k in enumerate(ring_contacts)}; assert len(ring_id)==NR
R2=np.zeros((NR,NL),dtype=np.uint8)
for r,path in enumerate(rings):
    for c,s in path: R2[r,c]^=1
C2=np.zeros((NC,NR),dtype=np.uint8); cell_rings=[]
for q,(hub,chains) in enumerate(cells):
    rs=[]
    for i,j in ((0,1),(1,2),(2,0)):
        key=frozenset([c for c,s in chains[i]]+[c for c,s in chains[j]]); rs.append(ring_id[key]); C2[q,ring_id[key]]^=1
    cell_rings.append(rs)
assert (C2.sum(axis=1)==3).all() and (C2.sum(axis=0)==2).all()
# ---------- L1: each ring crosses each kind of contact an even number of times
kind_counts=[tuple(sorted(np.bincount([c%6 for c in k],minlength=6).tolist())) for k in ring_contacts]
out['L1_ring_counts_by_kind_of_contact']={str(k):kind_counts.count(k) for k in set(kind_counts)}
out['L1_every_count_even']=all(all(x%2==0 for x in k) for k in kind_counts)
# signs that repeat with the net: A depends on the kind of contact only
Q6=np.zeros((NL,6),dtype=np.uint8); Q6[np.arange(NL),np.arange(NL)%6]=1
out['L1_rings_moved_by_signs_repeating_with_the_net']=int(((R2.astype(int)@Q6.astype(int))%2).sum())
# ---------- translations (in repeats of the net)
def cidx(n): return ((n[0]%L)*L+(n[1]%L))*L+(n[2]%L)
def ncell(ci): return (ci//(L*L),(ci//L)%L,ci%L)
def tr_contact(c,n): m=ncell(c//6); return cidx((m[0]+n[0],m[1]+n[1],m[2]+n[2]))*6+c%6
def tr_ring(r,n): return ring_id[frozenset(tr_contact(c,n) for c in ring_contacts[r])]
cell_key=[frozenset(c for ch in chains for c,s in ch) for hub,chains in cells]; cell_id={k:i for i,k in enumerate(cell_key)}
def classes(nitems,tr,gens):
    lab=-np.ones(nitems,int); k=0
    for i in range(nitems):
        if lab[i]>=0: continue
        stack=[i]; lab[i]=k
        while stack:
            x=stack.pop()
            for g in gens:
                y=tr(x,g)
                if lab[y]<0: lab[y]=k; stack.append(y)
        k+=1
    return lab,k
prim=[(1,0,0),(0,1,0),(0,0,1)]; cube=[(0,1,1),(1,0,1),(1,1,0)]      # cube edges in repeats of the net
rc_p,nrp=classes(NR,tr_ring,prim); rc_c,nrc=classes(NR,tr_ring,cube)
out['kinds_of_ring_repeating_with_the_net']=nrp; out['kinds_of_ring_repeating_with_the_cube']=nrc
def patterns(lab,k):
    P=np.zeros((NR,k),dtype=np.uint8); P[np.arange(NR),lab]=1
    M=(C2.astype(int)@P.astype(int))%2
    x,null,rank=gf2_solve(M,np.zeros(NC,dtype=np.uint8))
    pats=[]
    for bits in itertools.product((0,1),repeat=len(null)):
        v=np.zeros(k,dtype=np.uint8)
        for b,nv in zip(bits,null):
            if b: v^=nv
        pats.append((P.astype(int)@v.astype(int))%2)
    return pats,rank,len(null)
pats8,rank8,d8=patterns(rc_p,nrp); pats32,rank32,d32=patterns(rc_c,nrc)
out['L2_patterns_repeating_with_the_net']=len(pats8); out['L2_patterns_repeating_with_the_cube']=len(pats32)
out['L2_rank_of_cell_conditions']={'net':rank8,'cube':rank32}
set8={tuple(p) for p in pats8}; out['the_eight_are_among_the_thirty_two']=all(tuple(p) in {tuple(q) for q in pats32} for p in pats8)
# every cell has none or two
out['L2_cells_with_none_or_two']=all(set(((C2.astype(int)@p)).tolist())<={0,2} for p in pats32)
# ---------- L3: hop signs
def contact_classes(period):          # period: 'block' (none), 2 (block of 32), 'cube2' (block of 64)
    if period=='block': return np.arange(NL),NL
    keys={}; lab=np.zeros(NL,int)
    for c in range(NL):
        m=ncell(c//6)
        if period==2: key=(c%6,m[0]%2,m[1]%2,m[2]%2)
        else:         # two cubes a side: n -> n mod 2 and the parity of the sum of halves
            key=(c%6,m[0]%2,m[1]%2,m[2]%2,(m[0]//2+m[1]//2+m[2]//2)%2)
        lab[c]=keys.setdefault(key,len(keys))
    return lab,len(keys)
def signs_for(F,period):
    lab,k=contact_classes(period)
    Q=np.zeros((NL,k),dtype=np.uint8); Q[np.arange(NL),lab]=1
    M=(R2.astype(int)@Q.astype(int))%2
    y,null,rank=gf2_solve(M,F)
    if y is None: return None
    A=(Q.astype(int)@y.astype(int))%2
    assert (((R2.astype(int)@A)%2)==F).all()
    return A.astype(np.uint8)
res=[]
for i,F in enumerate(pats32):
    F=F.astype(np.uint8)
    A256=signs_for(F,'block'); A64=signs_for(F,'cube2'); A32=signs_for(F,2)
    res.append(dict(index=i,in_the_eight=tuple(F) in set8,half_turn_rings=int(F.sum()),share=float(F.sum()/NR),
                    signs_block_256=A256 is not None,signs_block_64=A64 is not None,signs_block_32=A32 is not None,
                    minus_hops_256=None if A256 is None else int(A256.sum())))
    pats32[i]=dict(F=F,A256=A256,A64=A64,A32=A32,in8=tuple(F) in set8)
out['L3_all_thirty_two_from_signs_on_block_256']=all(r['signs_block_256'] for r in res)
out['L3_the_eight_from_signs_on_block_32']=all(r['signs_block_32'] for r in res if r['in_the_eight'])
out['extra_how_many_of_32_from_signs_on_block_64']=sum(r['signs_block_64'] for r in res)
out['extra_how_many_of_32_from_signs_on_block_32']=sum(r['signs_block_32'] for r in res)
out['patterns']=res
# the whole space of sign patterns on the block that change no ring, as a check of the pencil count
x,null,rank=gf2_solve(R2,np.zeros(NR,dtype=np.uint8)); out['block_256_rank_of_ring_map']=rank; out['block_256_sign_patterns_changing_no_ring_log2']=len(null)
x,null,rankC=gf2_solve(C2,np.zeros(NC,dtype=np.uint8)); out['block_256_allowed_ring_patterns_log2']=len(null)
json.dump(out,open('rs_list.json','w'),indent=1)
pickle.dump(dict(pats=pats32,tail=tail,head=head,pos=S['B']['pos'],cell_rings=cell_rings,ring_contacts=[sorted(k) for k in ring_contacts]),open('rs_list.pkl','wb'))
print(json.dumps({k:v for k,v in out.items() if k!='patterns'},indent=1))
for r in res: print(r)
