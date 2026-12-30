import numpy as np, sys
def load(f):
    return np.loadtxt(f,dtype=int)
def parts(T):
    vs=np.unique(T); m={v:i for i,v in enumerate(vs)}; T=np.vectorize(m.get)(T); n0=len(vs)
    E={}; F={}; q=[]; 
    for t in T:
        a=sorted(t)
        for i in range(4):
            for j in range(i+1,4):
                k=(a[i],a[j]); 
                if k not in E: E[k]=len(E); q.append(0)
                q[E[k]]+=1
        for i in range(4):
            k=tuple(a[:i]+a[i+1:]); 
            if k not in F: F[k]=len(F)
    B=np.zeros((len(F),len(E)))
    for (x,y,z),f in F.items():
        B[f,E[(x,y)]]=1; B[f,E[(y,z)]]=1; B[f,E[(x,z)]]=-1
    return n0,len(T),len(E),len(F),B,np.array(q,float)
def noise(T,mode):
    n0,n3,n1,n2,B,q=parts(T)
    if mode=='equal': C=np.ones(n1)          # the same capacitor on every wall, the same coil round every seam
    else: C=q/5.1043                          # each corner brings its own share of capacitor (equal blocks), the same coil round every seam
    A=B/np.sqrt(C)[None,:]
    lam=np.linalg.eigvalsh(A.T@A); lam=np.clip(lam,0,None); w=np.sqrt(lam); nz=(lam>1e-8)
    return n0,n3,n1,n2,nz.sum(),lam.sum(),0.5*w.sum(),np.sort(w[nz])[:6],w.max()
if __name__=='__main__':
    for f in sys.argv[1:]:
        T=load(f)
        for mode in ('equal','blocks'):
            n0,n3,n1,n2,k,tr,e,low,mx=noise(T,mode)
            print("%-12s %-6s voxels %d corners %d walls %d seams %d | waves %d (corners+1=%d) sum of squares/wave %.3f | noise per voxel %.3f, per corner %.4f | lowest %.3f highest %.2f"%(f,mode,n0,n3,n1,n2,k,n3+1,tr/k,e/n0,e/n3,low[0],mx),flush=True)
