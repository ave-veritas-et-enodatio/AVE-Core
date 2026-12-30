"""Exact check on small grids: how many levels does a moving hole have below K = 0?  Plane, straight rows, lopsided offset of the middle, no absorber (closed box), nothing stepped in time.
Energy form  a pi^2/2 + pi B phi + phi L phi/2  with a = N/sqrt(det g_ij), B = lean.(centered step) - u D, D = momentum along the way (sum of a_d sin(d k), true to 1e-4 up to 2.4 per part).
Number of waves with K < 0 = half the number of negative squares of L - B^T a^-1 B (Sylvester), counted with an LDL^T of PARDISO. Compared with the volume count of mov_shell.py."""
import sys, time, numpy as np, scipy.sparse as sp
from pypardiso import PyPardisoSolver
from mov_shell import fields
def dcoef(p=8,kc=2.5):
    k=np.linspace(0,kc,400); M=np.array([np.sin(d*k) for d in range(1,p+1)]).T; a,*_=np.linalg.lstsq(M,k,rcond=None); return a,abs(M@a-k).max()
def grid(W,u,form=0,off=(0.,0.),L=1.55,vmax=1.5,t0=1.05,t1=1.45,dim=2,p=8):
    n=2*int(np.ceil(L*W)); ax=np.arange(n)-(n-1)/2.; sh=(n,)*dim; N=n**dim
    X=np.stack(np.meshgrid(*[ax-off[i] for i in range(dim)],indexing='ij'),-1).reshape(-1,dim)/W
    e=sp.identity(n,format='csr'); T=lambda d: sp.diags(np.ones(n-d),d,shape=(n,n),format='csr')
    def on(op,i):
        M=op if i==0 else e
        for j in range(1,dim): M=sp.kron(M,op if j==i else e,format='csr')
        return M
    G=[on(T(1)-e,i) for i in range(dim)]; C=[on(0.5*(T(1)-T(1).T),i) for i in range(dim)]; a,_=dcoef(p); D=on(sum(a[d-1]*0.5*(T(d)-T(d).T) for d in range(1,p+1)),dim-1)
    def F(Y):
        r=np.sqrt((Y[:,:-1]**2).sum(1)+Y[:,-1]**2/(1-u*u)); N2,b,g=fld(Y,u,dim,vmax,t0,t1); return N2,b,g
    N2,b,g=F(X); det=1/np.linalg.det(g); A=np.sqrt(N2)/np.sqrt(det); s=np.sqrt(N2*det)      # a = N/sqrt(det), s = N sqrt(det)
    Ls=sp.csr_matrix((N,N)); B=-u*D
    for i in range(dim):
        h=np.zeros(dim); h[i]=.5/W; N2m,bm,gm=F(X+h); dm=1/np.linalg.det(gm); keep=np.ones(sh); idx=[slice(None)]*dim; idx[i]=-1; keep[tuple(idx)]=0; keep=keep.ravel()
        if form==0: Ls=Ls+G[i].T@sp.diags(np.sqrt(N2m*dm)*gm[:,i,i]*keep)@G[i]
        # lean on links as in rows2d.py: mean of pi times step of phi
        B=B+(0.5*(abs(G[i])*1.0)).T@sp.diags(bm[:,i]*keep)@G[i]
        for j in range(dim):
            if i!=j: Ls=Ls+C[i].T@sp.diags(s*g[:,i,j])@C[j]
    M=(Ls-B.T@sp.diags(1/A)@B).tocsr(); return 0.5*(M+M.T)
def fld(Y,u,dim,vmax,t0,t1):
    """fields of mov_shell with the lean faded out between t0 and t1 edge radii"""
    import mov_shell as S
    old=S.lean
    def lean2(r,**k):
        v=old(r,vmax=vmax); x=np.clip((r-t0)/(t1-t0),0,1); return v*(0.5+0.5*np.cos(np.pi*x))
    S.lean=lean2
    try: return S.fields(Y,u,dim)
    finally: S.lean=old
def negs(M):
    M=sp.triu(M,format='csr'); M=(M+sp.diags(np.full(M.shape[0],1e-300))).tocsr(); M.sort_indices()
    so=PyPardisoSolver(mtype=-2); so.iparm[0]=1; so.iparm[1]=2; so.iparm[9]=8; so.iparm[10]=1; so.iparm[12]=1; so.iparm[20]=1; so.iparm[17]=0
    so.set_phase(12); so._call_pardiso(M,np.zeros((M.shape[0],1))); r=(int(so.iparm[21]),int(so.iparm[22])); so.free_memory(everything=True); return r
if __name__=='__main__':
    W=float(sys.argv[1]); us=[float(x) for x in sys.argv[2].split(',')]; no=int(sys.argv[3]) if len(sys.argv)>3 else 3; print('momentum stencil off by at most %.1e'%dcoef()[1]); rng=np.random.default_rng(5)
    offs=rng.uniform(-.5,.5,(no,2)); 
    for u in us:
        t=time.time(); c=[]
        for o in offs: pn=negs(grid(W,u,off=tuple(o))); c.append(pn[1]/2)
        print('W=%g pace %.2f: levels below 0: %s mean %.2f  (n=%d, %.0fs)'%(W,u,' '.join('%.1f'%x for x in c),np.mean(c),sum(pn),time.time()-t),flush=True)
