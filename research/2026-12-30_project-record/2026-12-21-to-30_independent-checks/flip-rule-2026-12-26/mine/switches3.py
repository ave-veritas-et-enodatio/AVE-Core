"""Second try at the eight switches: a two-coloured piece (three corners in a row, two seams each) and one with a ring of three.
Compared with free ends (exclusion) with real steps, positron with the same / the other sign, and with every seam's moves times i along a direction."""
import switches_lib2 as L, itertools, numpy as np
x,t=3.,.75; rng=np.random.default_rng(3)
def manybody(h_S,h_Sp,B,x):
    """all levels of charge 0 from the free form: x N - sum S_ij e+_i e_j - Sp p+_i p_j + sum B_ij e+_i p+_j + h.c."""
    n=len(h_S); h=np.block([[x*np.eye(n)-h_S,B],[B.conj().T,-(x*np.eye(n)-h_Sp).T]]); assert np.allclose(h,h.conj().T)
    w=np.linalg.eigvalsh(h); c=np.trace(x*np.eye(n)-h_Sp).real   # charge 0 = n of 2n modes filled
    from itertools import combinations
    idx=np.array(list(combinations(range(2*n),n))); return w[idx].sum(1)+c
def exclusion(net,n,N,mode):
    out=[]; tree=net["tree"]; fr=[l for l in range(len(net["s"])) if l not in tree]
    for z in itertools.product((1,-1),repeat=len(fr)):
        u=np.ones(len(net["s"])); u[fr]=z; S=np.zeros((N,2,N,2),complex); P=S.copy(); B=S.copy()
        for l,(i,j) in enumerate(net["s"]):
            M=np.tensordot(n[l],L.sig,1)@L.isy; I=np.eye(2)
            if mode=="i": f=1j*u[l]; S[i,:,j,:]+=t*f*I; S[j,:,i,:]-=t*f*I; P[i,:,j,:]+=t*f*I; P[j,:,i,:]-=t*f*I; B[i,:,j,:]+=f*M; B[j,:,i,:]+=f*M
            else:
                S[i,:,j,:]+=t*u[l]*I; S[j,:,i,:]+=t*u[l]*I; P[i,:,j,:]+=mode*t*u[l]*I; P[j,:,i,:]+=mode*t*u[l]*I; B[i,:,j,:]+=u[l]*M; B[j,:,i,:]-=u[l]*M
        q=2*N; out.append(manybody(S.reshape(q,q),P.reshape(q,q),B.reshape(q,q),x))
    return np.sort(np.concatenate(out))
nets={"two-coloured":dict(s=[(0,1),(0,1),(1,2),(1,2)],tree=[0,2]),"with a ring of three":dict(s=[(0,1),(0,1),(1,2),(0,2)],tree=[0,2])}
E4=[0,1,2,3]; S4=[4,5,6,7]
orders={"ends first":E4+S4,"seams first":S4+E4,"two seams, ends, two seams":[4,5]+E4+[6,7],"a seam between up and down":[0,2,4,1,3,5,6,7],"a seam between electron and positron":[0,1,4,2,3,5,6,7],
 "a seam after the first end":[0,4,1,2,3,5,6,7],"taking turns":[0,4,1,5,2,6,3,7]}
import sys
for name,net in nets.items():
    N=3; n=[v/np.linalg.norm(v) for v in rng.normal(size=(4,3))]
    ref={"same step":exclusion(net,n,N,1),"other step":exclusion(net,n,N,-1),"i along":exclusion(net,n,N,"i")}
    print("==",name,{k:(len(v),round(v[0],5)) for k,v in ref.items()},flush=True)
    for o,v in orders.items():
        for eta in (1,-1):
            S=L.spectrum_rule(net["s"],n,[v]*N,x,t,eta,quarter=True); print("  %-38s with the quarter cycle, bare positron step %+d: "%(o,eta)," ".join("%s %.1e"%(k,abs(S-r).max()) for k,r in ref.items())," lowest %.5f"%S[0],flush=True)
