# The sign that gives exclusion: one cell with no unit (X7), star of four with two units (X8), the unit's bands (Y1-Y3).
import numpy as np, itertools, json, math
from br_dress import PINV, A_CUBE, bloch_vec, build
from sg_algebra import setup, marking, hop, ident, cell_list, Op
ALPHA=7.2973525693e-3; G2=4*math.pi*ALPHA; KAPPA=1/(math.sqrt(32)*G2); H2RHO=G2/math.sqrt(32)
out={}
S=setup(4); cells=cell_list(S)
# ---------- X7: one cell, no unit
def cell_levels(kind,cell,cut=6,seed=7):
    T=marking(S,kind,seed); hub,chains=cell
    hops=[hop(c,T) for c in range(S['NL'])]
    cc=[c for ch in chains for c,s in ch]; inside=set(cc)
    def along(ch):
        P=ident()
        for c,s in ch: P=(hops[c] if s>0 else hops[c].dag())*P
        return P
    def back(ch):
        P=ident()
        for c,s in reversed(ch): P=(hops[c].dag() if s>0 else hops[c])*P
        return P
    ringops=[(0,1,back(chains[1])*along(chains[0])),(1,2,back(chains[2])*along(chains[1])),(2,0,back(chains[0])*along(chains[2]))]
    states=[(f0,f1) for f0 in range(-cut,cut+1) for f1 in range(-cut,cut+1) if abs(f0+f1)<=cut]
    idx={s:i for i,s in enumerate(states)}; n=len(states); H=np.zeros((n,n))
    def pushes(f):                     # push on each contact of the cell for flows f along the three chains
        E={}
        for i,ch in enumerate(chains):
            for c,s in ch: E[c]=s*f[i]
        return E
    for (f0,f1),i in idx.items():
        f=[f0,f1,-f0-f1]; E=pushes(f)
        H[i,i]+=H2RHO/2*sum(v*v for v in E.values())
        for (u,d,Bop) in ringops:
            g=list(f); g[u]+=1; g[d]-=1
            # check the step is what the operator does
            for c,v in Bop.a.items(): assert pushes(g)[c]-E[c]==v
            if (g[0],g[1]) in idx:
                sg=Bop.s*(-1)**(sum(E[c] for c in Bop.b if c in inside)%2)
                j=idx[(g[0],g[1])]; H[j,i]+=-KAPPA/2*sg; H[i,j]+=-KAPPA/2*sg
    assert np.allclose(H,H.T)
    return np.linalg.eigvalsh(H), n, [(len([c for c in Bop.b if c in inside]),Bop.s) for (_,_,Bop) in ringops]
x7={}
for ci in (0,37,101):
    ev0,n,_=cell_levels('none',cells[ci]); row={'states':n,'lowest_plain':float(ev0[0])}
    for kind in ('cycle','random'):
        ev,n,info=cell_levels(kind,cells[ci]); row[kind+'_max_difference_of_forty_lowest']=float(np.abs(ev[:40]-ev0[:40]).max()); row[kind+'_signs_on_own_contacts_and_front_sign']=info
    x7[f'cell_{ci}']=row
out['X7']=x7
# ---------- X8: star of four, two units
def star_levels(order,U=1.0,t=0.001):
    # order: for each pair (i,j) of the hub's three contacts, which is in whose set: Tset[i] = set of j in i's set
    Tset=order
    states=[n for n in itertools.product(range(3),repeat=3) if sum(n)<=2]      # leaf counts; hub holds the rest
    idx={s:i for i,s in enumerate(states)}; H=np.zeros((10,10))
    for n,i in idx.items():
        nh=2-sum(n); H[i,i]=U/2*(nh*nh+sum(v*v for v in n))
        for l in range(3):
            if nh>=1:                                   # hop hub -> leaf l : X_l with the rule's sign
                m=list(n); m[l]+=1; m=tuple(m)
                sg=(-1)**(sum(n[j] for j in Tset[l])%2)
                j=idx[m]; H[j,i]+=-t*sg; H[i,j]+=-t*sg
    assert len(states)==10 and np.allclose(H,H.T)
    ev=np.linalg.eigvalsh(H); low=ev[:6]; return ((low-low.mean())/t).tolist(), (ev[6:]).tolist(), float(low.mean())
x8={}
x8['no_rule']=star_levels({0:set(),1:set(),2:set()})
x8['rule_cycle']=star_levels({0:{1},1:{2},2:{0}})
x8['rule_other']=star_levels({0:{1,2},1:{2},2:set()})
x8['rule_other2']=star_levels({0:set(),1:{0},2:{0,1}})
x8['targets']={'with':[-math.sqrt(3),-math.sqrt(3),0,0,math.sqrt(3),math.sqrt(3)],'without':[-2,-1,-1,1,1,2]}
out['X8']=x8
# ---------- Y1-Y3: bands of a lone unit with every ring at rest (all ring signs +1): the plain hop
B=build(3); nb=B['nb']; Brec=2*np.pi*PINV.T; Ng=24
b1=[];b2=[];dets=[]; kmin=None; emin=9; mins=[]
allE=np.zeros((Ng**3,4)); kk=np.zeros((Ng**3,3)); q=0
for m in itertools.product(range(Ng),repeat=3):
    k=(np.array(m)/Ng)@Brec
    M=np.zeros((4,4),complex)
    for s in range(4):
        for (s2,T,r) in nb[s]: M[s,s2]+=np.exp(1j*np.dot(k,r))
    ev=np.sort(-np.linalg.eigvalsh(M))                 # levels in units of t: -t * (eigenvalues of the hop pattern)
    allE[q]=ev; kk[q]=m; q+=1
out['Y1']={'lowest_level':float(allE[:,0].min()),'grid_points_at_lowest':int((allE[:,0]<allE[:,0].min()+1e-9).sum()),'where':kk[allE[:,0].argmin()].tolist(),
           'next_level_there':float(allE[allE[:,0].argmin(),1])}
i1=allE[:,0].argmax(); i2=allE[:,1].argmin()
out['Y2']={'highest_of_lowest_band':float(allE[:,0].max()),'at_grid':(kk[i1]/Ng).tolist(),'lowest_of_second_band':float(allE[:,1].min()),'at_grid2':(kk[i2]/Ng).tolist(),
           'overlap':float(allE[:,0].max()-allE[:,1].min()),
           'grid_points_lowest_band_above_two_part_level':int((allE[:,0]>-math.sqrt(3)+1e-9).sum()),'grid_points_second_band_below_minus_t':int((allE[:,1]<-1-1e-9).sum()),'grid_points':Ng**3}
det=np.prod(allE,axis=1)
out['Y3']={'product_positive':int((det>1e-9).sum()),'product_negative':int((det<-1e-9).sum()),'product_zero':int((np.abs(det)<=1e-9).sum()),
           'at_zone_centre':float(det[0]),'at_P':float(np.prod(allE[(kk==Ng//4).all(axis=1)][0])),'levels_at_P':allE[(kk==Ng//4).all(axis=1)][0].tolist(),
           'levels_at_H':allE[(kk==Ng//2).all(axis=1)][0].tolist() if ((kk==Ng//2).all(axis=1)).any() else None,
           'levels_at_centre':allE[0].tolist()}
# where is H in these coordinates: fractional (1/2,1/2,1/2)?  report levels at the three candidates
cands={}
for m in ((Ng//2,0,0),(Ng//2,Ng//2,0),(Ng//2,Ng//2,Ng//2)):
    cands[str(tuple(x/Ng for x in m))]=allE[(kk==np.array(m)).all(axis=1)][0].tolist()
out['levels_at_half_points']=cands
# share of the zone inside the zero-level surface
out['Y3']['share_negative']=out['Y3']['product_negative']/Ng**3
json.dump(out,open('sg_levels.json','w'),indent=1)
print(json.dumps(out,indent=1))
