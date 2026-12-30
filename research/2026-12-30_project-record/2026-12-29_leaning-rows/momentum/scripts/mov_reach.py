"""Does it help the moving hole if the links reach further, or if there's a cap instead of rows?  Same count as mov_shell.py.
reach 1: S = sin k, H = 2 sin(k/2).  reach 2, 3: S, H true to one, two more orders.  cap: waves exactly as in smooth space, but none shorter than |k| = kc (a cap at rest in the rows' frame).
Units: hbar/(c s) for rows, hbar kc/c for the cap."""
import numpy as np, sys, mov_shell as M
def SH(k,p):
    s2=np.sin(k/2)**2
    if p==1: return np.sin(k),4*s2
    if p==2: return (8*np.sin(k)-np.sin(2*k))/6,4*s2*(1+s2/3)
    if p==3: return (45*np.sin(k)-9*np.sin(2*k)+np.sin(3*k))/30,4*s2*(1+s2/3+8*s2*s2/45)
P=1
def K(f,k,u,form=0,smooth=False):
    N2,b,G=f; S,H2=SH(k,P); q=np.einsum('ni,nij,nj->n',S,G,S)+np.einsum('nii,ni->n',G,H2-S*S); return (b*S).sum(1)+np.sqrt(N2*np.maximum(q,0))-u*k[:,-1]
if __name__=='__main__':
    old=M.K; M.K=K
    for dim in (3,2):
        for P in (1,2,3):
            r=[M.shell(0.05,2**14,dim,0,seed=s) for s in (1,2,3)]; p=np.array([x[0] for x in r])/0.05
            print('%s, links reach %d: inertia of a lost wave %+.2f +- %.2f hbar/(c s), levels per beat %.3f, largest turn per part %.2f, rays that reach the edge of the rows %.4f'%({3:'space',2:'plane'}[dim],P,p.mean(),p.std()/3**.5,r[0][1],max(x[3] for x in r),r[0][4]),flush=True)
    # cap: volume below K = 0 with |k| < 1, exact boost. G(u) by even points; m = 2 (G(u)-G(0))/(rho u^2)
    from scipy.stats import qmc, norm as nd
    for dim in (3,2):
        out=[]
        for seed in range(1,5):
            Q=qmc.Sobol(2*dim+2,seed=seed).random(2**19); r=1.03*Q[:,0]**(1/dim); e=nd.ppf(np.clip(Q[:,1:1+dim],1e-12,1-1e-12)); y=r[:,None]*e/np.linalg.norm(e,axis=1)[:,None]
            d=nd.ppf(np.clip(Q[:,1+dim:1+2*dim],1e-12,1-1e-12)); k=Q[:,-1][:,None]**(1/dim)*d/np.linalg.norm(d,axis=1)[:,None]
            g=lambda u,z=0.: np.concatenate([(old(M.fields(s*y,u,dim),s*k,u,0,True)<z) for s in (1,-1)]).mean()
            rho=(g(0.,.03)-g(0.,-.03))/.06; out.append([(g(u)-g(0.))*2/(rho*u*u) for u in (.1,.2,.3)])
        out=np.array(out); print('%s, smooth waves with a cap: inertia of a lost wave '%{3:'space',2:'plane'}[dim]+', '.join('%+.2f +- %.2f at %.1f c'%(m,s/2,u) for m,s,u in zip(out.mean(0),out.std(0),(.1,.2,.3)))+' in hbar kc/c',flush=True)
