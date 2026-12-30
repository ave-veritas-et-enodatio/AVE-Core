"""Own check of the worker's floor. For every sign pattern s: sum sv(q) <= F(s) = 1/2 Tr[f(Y) + B^+B h(Y)], Y = S/14; claim: F(s) a voxel <= F(all plus, endless).
Uses my own table (sea.py), only the coefficients f, h are the worker's."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="4"
import numpy as np, sys
from sea import *
from numpy.polynomial import polynomial as P
r=.85; E=14*r; net=kelvin(int(sys.argv[1])); ph=mesh(int(sys.argv[2]))
def FS(s,f,h):
    F=S=0.
    for p in ph:
        q=net.q(s,r,E,p); A=(q+q.conj().T)/2; B=(q-q.conj().T)/2; Y=(E*np.eye(len(A))-A)/r/14
        w,V=np.linalg.eigh(Y); b2=np.real(np.einsum("ab,bc,ca->a",V.conj().T,B.conj().T@B,V))
        F+=.5*(P.polyval(w,f).sum()+(b2*P.polyval(w,h)).sum())*1.; S+=np.linalg.svd(q,compute_uv=False).sum()
    return F/len(ph)/net.n, S/len(ph)/net.n
for fn in ("lp3_M8.npz","lp3_M8_dense.npz"):
    d=np.load("../run/floor/"+fn); f,h=d["f"],d["h"]
    y=np.linspace(-1,1,400001); a=E-14*r*y; g=P.polyval(y,h); print(fn,"degree",len(f)-1,len(h)-1,"min g",g.min(),"breach",(g*a*a+1/g-P.polyval(y,f)).max())
    one=np.ones(len(net.t)); F1,S1=FS(one,f,h); print("all plus: F %.6f sum %.6f -> floor %.6f level %.6f"%(F1,S1,2*E-F1,2*E-S1))
    rng=np.random.default_rng(3); worst=-9
    for share in (.0,.003,.01,.03,.1,.3,.5):
        for _ in range(3 if share else 1):
            s=np.where(rng.random(len(one))<share,-1.,1.)
            if share==0.: s[0]=-1
            F,S=FS(s,f,h); ws=net.wrong(s).sum()/net.n; assert F>=S-2e-5
            print("minus %.3f wrong seams a voxel %.3f: F-F1 %+.5f (per wrong seam %+.5f) sum-S1 %+.5f"%(share,ws,F-F1,(F-F1)/max(ws,1e-9),S-S1)); worst=max(worst,F-F1)
    # climb on F itself from all plus and from chance: single turns
    for start in range(3):
        s=np.where(rng.random(len(one))<[0,.05,.5][start],-1.,1.); F,_=FS(s,f,h); 
        for sweep in range(int(sys.argv[3])):
            w=rng.integers(len(s)); k=rng.integers(1,4); t=s.copy(); t[w]*=-1
            if k>1: t[rng.integers(len(s))]*=-1
            G,_=FS(t,f,h)
            if G>F: s,F=t,G
        print("climb on F, start",start,"end F-F1 %+.6f wrong seams %d"%(F-F1,net.wrong(s).sum()))
