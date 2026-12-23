# Ring signs other than rest: one unit's levels for each of the thirty-two patterns, kinds, checks, and the sea on the grid.
import numpy as np, itertools, json, pickle, math, time
from br_dress import PRIM, PINV
D=pickle.load(open('rs_list.pkl','rb')); pats=D['pats']; tail,head,pos=D['tail'],D['head'],D['pos']
L=4; N=len(pos); NL=len(tail); NG=6
d=pos[head]-pos[tail]; f=d@PINV/L; f-=np.round(f); d=(f*L)@PRIM
assert np.allclose(np.linalg.norm(d,axis=1),1)
Bblock=2*np.pi*PINV.T/L                         # rows: reciprocal vectors of the block of 256
grid=np.array(list(itertools.product(range(NG),repeat=3)))
K=(grid/NG)@Bblock
def H256(k,sg):
    H=np.zeros((N,N),complex); ph=-sg*np.exp(1j*(d@k))
    H[tail,head]+=ph; H[head,tail]+=ph.conj(); return H
def levels(sg):
    E=np.zeros((len(K),N))
    for i,k in enumerate(K): E[i]=np.linalg.eigvalsh(H256(k,sg))
    return E
if __name__=='__main__':
    out={}; t0=time.time(); EE=[]
    for p in pats: EE.append(levels(1.0-2.0*p['A256']))
    EE=np.array(EE); np.save('rs_E.npy',EE); out['seconds_for_levels']=time.time()-t0
    # ---- kinds
    fp=[np.sort(E.ravel()) for E in EE]; kinds=[]; lab=[-1]*len(pats)
    for i in range(len(pats)):
        for kq,members in enumerate(kinds):
            if np.abs(fp[i]-fp[members[0]]).max()<1e-9: members.append(i); lab[i]=kq; break
        else: kinds.append([i]); lab[i]=len(kinds)-1
    out['kinds']=[dict(kind=kq,patterns=m,how_many=len(m),in_the_eight=[bool(pats[i]['in8']) for i in m],
                       share_of_rings_at_half_turn=sorted(set(round(float(pats[i]['F'].mean()),6) for i in m))) for kq,m in enumerate(kinds)]
    eight=[i for i in range(len(pats)) if pats[i]['in8']]
    out['L4_kinds_among_the_eight']=sorted([sum(1 for i in eight if lab[i]==kq) for kq in set(lab[i] for i in eight)])
    # largest difference between the sorted levels of two patterns of different kinds (how well separated the kinds are)
    reps=[m[0] for m in kinds]
    out['least_difference_between_kinds']=float(min(np.abs(fp[a]-fp[b]).max() for a in reps for b in reps if a<b)) if len(reps)>1 else None
    out['largest_difference_within_a_kind']=float(max([np.abs(fp[i]-fp[m[0]]).max() for m in kinds for i in m]))
    # ---- C1: rest against the plain four bands on 24 a side
    rest=[i for i in range(len(pats)) if pats[i]['F'].sum()==0][0]
    nb=[]
    BASE=np.array([[1,1,1],[3,7,5],[5,3,7],[7,5,3]])/8.0*(2*math.sqrt(2))
    for s in range(4):
        lst=[]
        for s2 in range(4):
            for T in itertools.product(range(-2,3),repeat=3):
                r=BASE[s2]+np.array(T)@PRIM-BASE[s]
                if abs(np.linalg.norm(r)-1)<1e-9: lst.append((s2,r))
        nb.append(lst)
    Brec=2*np.pi*PINV.T; plain=[]
    for m in itertools.product(range(24),repeat=3):
        k=(np.array(m)/24)@Brec; M=np.zeros((4,4),complex)
        for s in range(4):
            for (s2,r) in nb[s]: M[s,s2]+=np.exp(1j*np.dot(k,r))
        plain.append(-np.linalg.eigvalsh(M))
    plain=np.sort(np.array(plain).ravel())
    out['C1']=dict(lowest_level=float(EE[rest].min()),largest_difference_from_plain=float(np.abs(fp[rest]-plain).max()))
    # ---- C2: a second set of signs for one pattern of each kind (the signs repeating with the block of 32, then also a random flip of spheres and of three sheets)
    rng=np.random.default_rng(11); c2=[]
    cell=np.arange(NL)//6; n0=cell//16; n1=(cell//4)%4; n2=cell%4
    tcell=tail//4; hcell=head//4
    def nn(c): return np.stack([c//16,(c//4)%4,c%4],axis=1)
    wrap=(nn(hcell)-nn(tcell))                    # a contact crosses the sheet in direction i if its head's repeat wraps past the block's edge
    for kq,m in enumerate(kinds):
        i=m[0]; A=pats[i]['A32'].astype(int)
        E2=levels(1.0-2.0*A); dif1=float(np.abs(np.sort(E2.ravel())-fp[i]).max())
        g=rng.integers(0,2,N); A3=(pats[i]['A256'].astype(int)+g[tail]+g[head])%2
        for ax in range(3): A3=(A3+((np.abs(wrap[:,ax])>1).astype(int)))%2
        E3=levels(1.0-2.0*A3); dif2=float(np.abs(np.sort(E3.ravel())-fp[i]).max())
        c2.append(dict(kind=kq,pattern=i,signs_differ_on_contacts=[int((A!=pats[i]['A256']).sum()),int((A3!=pats[i]['A256']).sum())],largest_difference=[dif1,dif2]))
    out['C2']=c2
    # ---- C3
    out['C3']=dict(largest_sum_of_levels=float(max(abs(E.sum()) for E in EE)),largest_departure_of_squares_per_sphere_from_3=float(max(abs((E**2).sum()/(E.size)-3) for E in EE)))
    # ---- the sea on the grid, all thirty-two
    sea=[]
    for i,E in enumerate(EE):
        top=E[:,:-1].max(axis=0); bot=E[:,1:].min(axis=0); gap=bot-top       # index j: n=j+1 filled levels
        cand=[(int(j+1),float(gap[j])) for j in range(N-1) if gap[j]>=-1e-6]
        low=float(E.min()); mult=int((E<low+1e-9).sum())
        sea.append(dict(pattern=i,kind=lab[i],fillings_without_a_surface_on_the_grid=cand,lowest_level=low,states_at_lowest_level_in_block_grid=mult,
                        least_overlap_on_grid=float((-gap).min()),highest_level=float(E.max())))
    out['sea_on_grid']=sea
    json.dump(out,open('rs_levels.json','w'),indent=1)
    print(json.dumps({k:v for k,v in out.items() if k not in ('sea_on_grid',)},indent=1))
    for kq,m in enumerate(kinds):
        s=sea[m[0]]; print('kind',kq,'patterns',len(m),'lowest',round(s['lowest_level'],6),'states at lowest',s['states_at_lowest_level_in_block_grid'],'no-surface fillings',s['fillings_without_a_surface_on_the_grid'],'least overlap',round(s['least_overlap_on_grid'],6))
    # are the candidates the same within a kind?
    print('same candidates within kinds:',all([ [c[0] for c in sea[i]['fillings_without_a_surface_on_the_grid']]==[c[0] for c in sea[m[0]]['fillings_without_a_surface_on_the_grid']] for m in kinds for i in m]))
