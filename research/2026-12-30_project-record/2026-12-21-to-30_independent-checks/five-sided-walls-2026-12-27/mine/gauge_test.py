"""Is the quarter a matter of which way a seam is drawn? Path of 4 corners, crooked (not in one plane), all states; two forms of the pair term with the quarter."""
from ed import *
rng=np.random.default_rng(3); N=4
def K(w,i,j,n,t,form):
    M=np.tensordot(np.array(n,float),sig,1)@isy; K=sp.csr_matrix((w.D,w.D),dtype=complex)
    h,p1,p2={"real":(1,1,-1),"same":(1j,1j,-1j),"other":(1j,1j,1j)}[form]      # hop i to j, pair e_i p_j, pair e_j p_i, each times M (n from i to j)
    for m in range(4): K=K+w.term([(j,m,1),(i,m,-1)],-t*h*(1 if m<2 else w.eta))
    for x in (0,1):
        for y in (0,1): K=K+w.term([(i,x,1),(j,2+y,1)],p1*M[x,y])+w.term([(j,x,1),(i,2+y,1)],p2*M[x,y])
    return K+K.getH()
dirs=[v/np.linalg.norm(v) for v in rng.normal(size=(3,3))]
for way in [(-1,-1,-1),(1,-1,1),(-1,-1,1),(1,-1,-1)]:
    for eta in (1,-1):
        w=Way(N,*way,eta); X=sp.diags(3.*w.num); out=[]
        for form in ("real","same","other"):
            for flip in ((0,0,0),(0,1,0),(1,0,1)):
                H=X.copy().astype(complex)
                for k,n in enumerate(dirs): H=H+(K(w,k+1,k,-n,.75,form) if flip[k] else K(w,k,k+1,n,.75,form))
                out.append(sla.eigsh(H,k=1,which='SA',return_eigenvectors=False,tol=1e-10)[0])
        print("".join("+-"[z<0] for z in way),eta,"real %.5f %.5f %.5f | quarter, pairs as in the code %.5f %.5f %.5f | quarter, pairs the other way %.5f %.5f %.5f"%tuple(out),flush=True)
