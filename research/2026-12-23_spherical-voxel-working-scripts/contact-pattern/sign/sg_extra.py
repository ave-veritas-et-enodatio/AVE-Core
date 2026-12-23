# Extra, not frozen: (a) is the one-cell test able to fail?  (b) how many matrix elements does the rule change on one cell?
import numpy as np, math, json
import sg_levels as sl
from sg_algebra import marking, hop, ident
S=sl.S; cell=sl.cells[0]; out={}
def mats(kind,flip=None,cut=6):
    T=marking(S,kind); hub,chains=cell; hops=[hop(c,T) for c in range(S['NL'])]
    inside=set(c for ch in chains for c,s in ch)
    def along(ch):
        P=ident()
        for c,s in ch: P=(hops[c] if s>0 else hops[c].dag())*P
        return P
    def back(ch):
        P=ident()
        for c,s in reversed(ch): P=(hops[c].dag() if s>0 else hops[c])*P
        return P
    ringops=[(0,1,back(chains[1])*along(chains[0])),(1,2,back(chains[2])*along(chains[1])),(2,0,back(chains[0])*along(chains[2]))]
    states=[(f0,f1) for f0 in range(-cut,cut+1) for f1 in range(-cut,cut+1) if abs(f0+f1)<=cut]; idx={s:i for i,s in enumerate(states)}; n=len(states); H=np.zeros((n,n))
    def pushes(f):
        E={}
        for i,ch in enumerate(chains):
            for c,s in ch: E[c]=s*f[i]
        return E
    for (f0,f1),i in idx.items():
        f=[f0,f1,-f0-f1]; E=pushes(f); H[i,i]+=sl.H2RHO/2*sum(v*v for v in E.values())
        for ri,(u,d,Bop) in enumerate(ringops):
            g=list(f); g[u]+=1; g[d]-=1
            if (g[0],g[1]) in idx:
                sg=Bop.s*(-1)**(sum(E[c] for c in Bop.b if c in inside)%2)
                if flip==ri: sg=-sg
                j=idx[(g[0],g[1])]; H[j,i]+=-sl.KAPPA/2*sg; H[i,j]+=-sl.KAPPA/2*sg
    return H
H0=mats('none'); H1=mats('cycle'); H2=mats('cycle',flip=0)
off=np.triu(np.abs(H0)>0,1)
out['off_diagonal_elements']=int(off.sum()); out['elements_whose_sign_the_rule_changes']=int((np.sign(H0)!=np.sign(H1))[off].sum())
e0=np.linalg.eigvalsh(H0); e1=np.linalg.eigvalsh(H1); e2=np.linalg.eigvalsh(H2)
out['max_difference_rule_vs_plain_all_levels']=float(np.abs(e1-e0).max())
out['lowest_plain']=float(e0[0]); out['lowest_with_one_ring_turned_to_half_a_turn']=float(e2[0]); out['shift_of_lowest_level']=float(e2[0]-e0[0])
out['max_difference_forty_lowest_one_ring_turned']=float(np.abs(e2[:40]-e0[:40]).max())
json.dump(out,open('sg_extra.json','w'),indent=1); print(json.dumps(out,indent=1))
# (c) the two matrices differ only by a relabelling of the signs of the states: find it
n=H0.shape[0]; D=np.zeros(n); D[0]=1; stack=[0]
while stack:
    i=stack.pop()
    for j in np.nonzero(H0[i])[0]:
        if j==i: continue
        r=np.sign(H1[i,j])*np.sign(H0[i,j])*D[i]
        if D[j]==0: D[j]=r; stack.append(j)
        elif D[j]!=r: out['relabelling_consistent']=False
out.setdefault('relabelling_consistent',True); out['states_reached']=int((D!=0).sum()); out['states_relabelled_minus']=int((D<0).sum())
out['max_abs_of_D_H0_D_minus_H1']=float(np.abs(D[:,None]*H0*D[None,:]-H1).max())
json.dump(out,open('sg_extra.json','w'),indent=1); print({k:out[k] for k in ('relabelling_consistent','states_reached','states_relabelled_minus','max_abs_of_D_H0_D_minus_H1')})
