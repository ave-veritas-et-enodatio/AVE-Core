# Extras, off the frozen list: what the loops of 14 are, and what their slip is when the
# ring energy sits on the ten-rings only (as assumption P has it).
import json, math, itertools, numpy as np
from br_dress import build
out={}
al=1/137.035999177; PI4A=math.pi/(4*al)
L=6
Bk=build(L); R=Bk['R'].toarray().astype(float); tail,head=Bk['tail'],Bk['head']; nr,nc=R.shape
G=R@R.T
vals,counts=np.unique(np.round(G[0]).astype(int),return_counts=True)
out['overlaps_of_one_ring_with_all_rings']={int(v):int(c) for v,c in zip(vals,counts)}
# loops of 14 through contact 0, as contact sets, by search on the block
at=[[] for _ in range(Bk['N'])]
for c in range(nc): at[tail[c]].append((c,head[c])); at[head[c]].append((c,tail[c]))
def loops(c0,n):
    a,b=int(tail[c0]),int(head[c0]); res=[]
    def dfs(node,path,seen):
        if len(path)==n-1:
            for (c,v) in at[node]:
                if v==a and c!=path[-1] and c not in path: res.append(frozenset(path+[c]))
            return
        for (c,v) in at[node]:
            if v in seen or c in path: continue
            dfs(v,path+[c],seen|{v})
    dfs(b,[c0],{a,b})
    return res
l14=loops(0,14); l10=loops(0,10)
out['loops_of_10_through_contact']=len(l10); out['loops_of_14_through_contact']=len(l14)
ringsets=[frozenset(np.nonzero(R[r])[0].tolist()) for r in range(nr)]
ringidx={s:i for i,s in enumerate(ringsets)}
assert all(s in ringidx for s in l10)
dec=[]
for s in l14:
    found=None
    for i,j in itertools.combinations(range(nr),2):
        if abs(G[i,j])<0.5: continue
        if ringsets[i]^ringsets[j]==s:
            found=(i,j,len(ringsets[i]&ringsets[j]),int(round(G[i,j]))); break
    dec.append(found)
out['each_loop_of_14_is_two_rings_sharing']=sorted({d[2] for d in dec if d}) if all(dec) else 'not all decomposed'
out['all_decomposed']=all(d is not None for d in dec)
# the slip of such a pair
i,j,sh,g=dec[0]
jv=np.zeros(nr); jv[i]=1; jv[j]=-np.sign(g)        # shared contacts cancel
loopvec=jv@R
out['pair_loop_contacts']=int(np.abs(loopvec).sum()); out['pair_loop_entries']=sorted(set(np.abs(loopvec).astype(int).tolist()))
G2=np.array([[10,g],[g,10]],float); w,V=np.linalg.eigh(G2)
j2=np.array([1,-np.sign(g)],float)
S_pair_alone=PI4A*float(j2@(V@np.diag(w**-0.5)@V.T)@j2)
out['S_two_rings_alone']=S_pair_alone; out['S_lone_ring_10']=PI4A/math.sqrt(10); out['S_lone_ring_14_formula']=PI4A/math.sqrt(14)
# inside the medium: static cost of that pair slip, and of one ring
U,sv,Vt=np.linalg.svd(R,full_matrices=False); rank=int((sv>1e-9*sv[0]).sum()); Ur=U[:,:rank]
def cost(j): 
    res=j-Ur@(Ur.T@j); return 2*math.pi**2*float(res@res)
e1=np.zeros(nr); e1[i]=1
out['cost_one_ring_kappa']=cost(e1); out['cost_pair_of_14_kappa']=cost(jv)
# the least static cost over slips of one or two rings (any signs), to see whether any small set is free
best=(1e9,None)
for jj in range(nr):
    if jj==i: continue
    for sgn in (1,-1):
        v=e1.copy(); v[jj]=sgn; c=cost(v)
        if c<best[0]: best=(c,(int(round(G[i,jj])),sgn))
out['least_cost_two_rings_kappa']=best[0]; out['least_cost_two_rings_overlap_sign']=best[1]
# the three rings of one cell: their signed sum is identically zero as a ring-sum pattern? cost of slipping all three
# prefactor sensitivity of the 10/14 figure
def S(n): return PI4A/math.sqrt(n)
ex=math.exp(S(10)-S(14))
out['ratio_exp_only']=ex; out['ratio_times_omega']=ex*math.sqrt(14/10); out['ratio_times_sqrtS']=ex*math.sqrt(S(14)/S(10)); out['ratio_full']=ex*math.sqrt(14/10)*math.sqrt(S(14)/S(10))
ex18=math.exp(S(10)-S(18)); out['ratio_18_full']=ex18*math.sqrt(18/10)*math.sqrt(S(18)/S(10))
# loops of 14 per repeat
out['loops_of_14_per_repeat']=len(l14)*6/14; out['rings_per_repeat']=nr/L**3
# weight = overlap x hop: overlap that would put the lone ring exactly at the bound
o=json.load(open('br_tests.json'))
out['overlap_for_bound']=1/o['K3b']['hop_over_R_max']
out['exp_minus_S_c']=math.exp(-o['K3e']['blocks'][1]['S_c'])
out['d_alpha_sensitivity_of_ratio']=-(S(10)-S(14))
json.dump(out,open('br_extra.json','w'),indent=1)
print(json.dumps(out,indent=1))
