# second program for the leaning chain: own levels only, nothing stepped in time. dphi/dt=pi+D(v d), dpi/dt=div(d+v s). Absorber far outside.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def mat(v,n,absw):
    # v on links 0..n-2
    i=np.arange(n-1); D=sp.csr_matrix((np.r_[-np.ones(n-1),np.ones(n-1)],(np.r_[i,i],np.r_[i,i+1])),(n-1,n))
    A=sp.csr_matrix((np.full(2*(n-1),.5),(np.r_[i,i],np.r_[i,i+1])),(n-1,n)); V=sp.diags(v)
    # H=pi^2/2+(D phi)^2/2+ v (D phi)(A pi): dphi=dH/dpi=pi+A^T V D phi ; dpi=-dH/dphi=-D^T(D phi+V A pi)
    G=sp.diags(absw)
    return sp.bmat([[A.T@V@D-G,sp.identity(n)],[-D.T@D,-D.T@V@A-G]]).tocsc()
def levels(vfun,edge=200,n=1800,k=60,shifts=(0.0,0.1j,0.4j)):
    x=np.arange(n-1)+.5; v=vfun(x); y=np.arange(n); w=np.clip((y-900)/900,0,1)**3*0.15
    # take lean smoothly to nought before the absorber
    v=v*np.where(x<500,1,np.where(x<900,.5*(1+np.cos(np.pi*(x-500)/400)),0))
    M=mat(v,n,w); out=[]
    for s in shifts:
        ev=sl.eigs(M,k=k,sigma=s+0.002,return_eigenvectors=False); out+=list(ev)
    g=sorted({(round(e.real,7),round(abs(e.imag),5)) for e in out if e.real>2e-6},reverse=True); return g
steep=lambda x:np.sqrt(210/(x+10))
def gentle(m): return lambda x:np.where(x>=200,np.sqrt(200/np.maximum(x,1e-9)),np.where(x>=60,np.minimum(np.sqrt(200/x),m),m*x/60))
for nm,f in(('steep',steep),('gentle 1.5',gentle(1.5)),('gentle 1.2',gentle(1.2)),('stops at 1',gentle(1.0))):
    g=levels(f); print(nm,'growing levels seen near rates 0,0.1,0.4:',len(g),' largest:',g[:4])
