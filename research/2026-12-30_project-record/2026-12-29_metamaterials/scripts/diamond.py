# Three light electrons on a net where every place has four ports (diamond), and what weighs them.
# Fu, Kane, Mele 2007 rule: hop t_p through port p, spin-steered hop lam to second neighbors. One small matrix per wave, nothing stepped in time.
import numpy as np, itertools as it
s0=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex); S=[sx,sy,sz]
a=1.0; D=a/4*np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)   # the four ports
def H(k,t=(1,1,1,1),lam=0.25):
    f=sum(tp*np.exp(1j*k@d) for tp,d in zip(t,D))
    h=np.zeros((4,4),complex); h[:2,2:]=f*s0; h[2:,:2]=np.conj(f)*s0
    g=np.zeros((2,2),complex)
    for p,q in it.permutations(range(4),2):        # out through port p of an A place, back through port q: step d_p - d_q
        c=np.cross(D[p],-D[q]); g+=8j*lam/a**2*sum(c[i]*S[i] for i in range(3))*np.exp(1j*k@(D[p]-D[q]))
    h[:2,:2]+=g; h[2:,2:]-=g
    return h
X=2*np.pi/a*np.eye(3); name='xyz'
def gap(k,**kw):
    e=np.linalg.eigvalsh(H(k,**kw)); return e[2]-e[1]
def check():
    k=np.random.default_rng(1).uniform(-9,9,3); h=H(k); return abs(h-h.conj().T).max()
print("matrix equals its own mirror (must be 0): %.1e"%check())
print("four ports alike: gap at the three X places:",["%.1e"%gap(x) for x in X])
def Hmany(K,t=(1,1,1,1),lam=0.25):                # the same matrix for many waves at once
    f=sum(tp*np.exp(1j*K@d) for tp,d in zip(t,D)); h=np.zeros((len(K),4,4),complex)
    h[:,:2,2:]=f[:,None,None]*s0; h[:,2:,:2]=np.conj(f)[:,None,None]*s0; g=np.zeros((len(K),2,2),complex)
    for p,q in it.permutations(range(4),2):
        c=np.cross(D[p],-D[q]); g+=8j*lam/a**2*np.exp(1j*K@(D[p]-D[q]))[:,None,None]*sum(c[i]*S[i] for i in range(3))
    h[:,:2,:2]+=g; h[:,2:,2:]-=g
    return h
g=np.linspace(-1,1,41); N=np.array(list(it.product(g,g,g))); e=np.linalg.eigvalsh(Hmany(2*np.pi/a*N)); gp=e[:,2]-e[:,1]
near=np.unique(np.sort(np.abs(np.round(N[gp<0.02],2)),axis=1),axis=0)
print("places with gap under 0.02 on a grid of 41^3:",int((gp<0.02).sum()),"all of the sorts",near.tolist(),"= the three X places and their repeats")
def pace(x,u,**kw):
    q=1e-4; e=np.linalg.eigvalsh(H(x+q*np.array(u,float)/np.linalg.norm(u),**kw)); return (e[2]-e[1])/2/q
for lam in (0.125,0.25,0.5):
    print("lam=%.3f: pace of copy x along x %.4f, along y %.4f, along z %.4f, along (1,1,1) %.4f"%(lam,*[pace(X[0],u,lam=lam) for u in ((1,0,0),(0,1,0),(0,0,1),(1,1,1))]))
print("weights when the ports differ a little (1+d1..1+d4), half the gap against sum of d_p*sign:")
for d in ((1e-3,0,0,0),(1e-3,-1e-3,0,0),(4e-3,1e-3,-2e-3,-3e-3)):
    t=1+np.array(d); w=[gap(x,t=t)/2 for x in X]; f=[abs(sum(dd*np.sign(D[p]@x) for p,dd in enumerate(d))) for x in X]
    print("  d=%s -> weights %s, rule %s"%(d,["%.4e"%v for v in w],["%.4e"%v for v in f]))
# pick port strengths that give weights 1 : 206.77 : 3477 (small, scale 1e-6)
mx,my,mz=np.array([1,206.77,3477.])*1e-6; sg=np.array([[np.sign(D[p]@x) for p in range(4)] for x in X]); d=np.linalg.pinv(sg)@np.array([mx,my,mz])
print("ports for electron, muon, tau (scale 1e-6 a unit): d=",["%.3e"%v for v in d]," sum %.1e"%d.sum()," weights",["%.4e"%(gap(x,t=1+d)/2) for x in X])
# does uneven porting skew the pace? metric G: E^2 = m^2 + q.G.q for each copy, to first order in d
def metric(x,t,lam=0.25,q=1e-2):
    E2=lambda v:(np.linalg.eigvalsh(H(x+v,t=t,lam=lam))[2:]**2).mean()-0
    G=np.zeros((3,3)); e=np.eye(3)*q; E0=E2(np.zeros(3))
    for i in range(3):
        for j in range(3): G[i,j]=(E2(e[i]+e[j])-E2(e[i]-e[j])-E2(-e[i]+e[j])+E2(-e[i]-e[j]))/(8*q*q)
    return G
for lab,dv in (("only z-weight",np.linalg.pinv(sg)@np.array([0,0,1e-3])),):
    for i,x in enumerate(X):
        G=metric(x,1+dv)-metric(x,np.ones(4)); print("  %s 1e-3 of the hop: change of copy %s's pace-squared matrix (units a^2 t^2/16... raw), xy %.2e xz %.2e yz %.2e diag %s"%(lab,name[i],G[0,1],G[0,2],G[1,2],["%.1e"%v for v in np.diag(G)]))
print("  pace squared itself:",["%.4f"%v for v in np.diag(metric(X[0],np.ones(4)))])
# how big is that skew for the measured weights, parts 1e-31 m apart (cubic cell 4/sqrt(3) of it)?
hc=1.973269804e-7; s=1e-31; tt=hc/(4*s/3**.5); lim=1e-21
print("hop %.2e eV"%tt)
for n,m in (("electron",0.51099895e6),("muon",105.6583755e6),("tau",1776.86e6)): print("  %s: pace differs between two diagonals by %.1e"%(n,m/tt/4))
own=2*0.51099895e6/tt/4
print("best case, light skewed like the other two copies: the electron's own weight still leaves %.1e, limit about %.0e, so parts under %.0e m"%(own,lim,s*lim/own))
