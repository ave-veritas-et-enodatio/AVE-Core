# The least miss of a shell that reads the energy inside, if the reading at the shell is a reading of its own.
# Units: hbar = 1. rho = state of the inside on its own, H = energy inside, E = reading at the shell (commutes with all inside).
# Claim: least rms miss^2 = min over all ways to split rho into pure states of the mean variance of H = F/4,
# F = quantum Fisher information of rho for shifts in time (theorem in print: Yu 1302.5311). Best single timing: dt = 1/sqrt(F). So miss*dt = 1/2.
import numpy as np
rng=np.random.default_rng(7)
def F(rho,H):
    w,v=np.linalg.eigh(rho); Hm=v.conj().T@H@v
    s=w[:,None]+w[None,:]; d=w[:,None]-w[None,:]
    m=np.where(s>1e-14,d**2/np.where(s>1e-14,s,1),0)
    return 2*np.sum(m*np.abs(Hm)**2).real
def best_split(rho,H):
    w,v=np.linalg.eigh(rho); k=w>1e-12; w=w[k]; v=v[:,k]
    Hm=v.conj().T@H@v
    Y=2*np.sqrt(w[:,None]*w[None,:])/(w[:,None]+w[None,:])*Hm
    _,U=np.linalg.eigh(Y)
    psi=v@np.diag(np.sqrt(w))@U.conj()   # columns: unnormalised pure states; check both conventions below
    return psi
def mean_var(psi,H):
    tot=0
    for a in psi.T:
        p=np.vdot(a,a).real
        if p<1e-14: continue
        a=a/np.sqrt(p); e=np.vdot(a,H@a).real; tot+=p*(np.vdot(a,H@(H@a)).real-e**2)
    return tot
print("1) formula against splits: F/4, the split that the theorem names, best of 4000 random splits")
for d in (2,3,4,5):
    A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); rho=A@A.conj().T; rho/=np.trace(rho).real
    B=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); H=(B+B.conj().T)/2
    w,v=np.linalg.eigh(rho); Hm=v.conj().T@H@v
    Y=2*np.sqrt(np.outer(w,w))/(w[:,None]+w[None,:])*Hm
    _,U=np.linalg.eigh(Y)
    opts=[]
    for W in (U,U.conj()):
        psi=v@np.diag(np.sqrt(w))@W; assert np.allclose(psi@psi.conj().T,rho); opts.append(mean_var(psi,H))
    best=9e9
    for _ in range(4000):
        n=d+rng.integers(0,4); G=rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)); Q,_=np.linalg.qr(G)
        psi=v@np.diag(np.sqrt(w))@Q.conj().T; best=min(best,mean_var(psi,H))
    print(f"   d={d}: F/4={F(rho,H)/4:.6f}  named split={min(opts):.6f}  random best={best:.6f}  plain variance={(np.trace(rho@H@H)-np.trace(rho@H)**2).real:.4f}")
print("2) one clock with two levels a step 1 apart: least miss for a swing v (1 = full)")
for vis in (1,.9,.5,.1,0):
    rho=np.array([[.5,vis/2],[vis/2,.5]]); H=np.diag([0,1.])
    print(f"   swing {vis}: least miss {np.sqrt(F(rho,H))/2:.3f} of a step")
print("3) heat at rest: rho = exp(-H/T)/Z, any H: least miss")
B=rng.normal(size=(6,6)); H=(B+B.T)/2; w,v=np.linalg.eigh(H); p=np.exp(-w/.7); p/=p.sum(); rho=v@np.diag(p)@v.T
print(f"   F={F(rho,H):.1e}, so none, though the energy is spread by {np.sqrt((p@w**2)-(p@w)**2):.2f}")
print("4) N clocks, full swing each. Each one locked to the outside by itself, or all with a common slip of time s (in beats/2pi)")
def spin(N):
    m=np.arange(N+1)-N/2; from math import lgamma
    lb=np.array([lgamma(N+1)-lgamma(k+1)-lgamma(N-k+1) for k in range(N+1)]); a=np.exp(.5*(lb-N*np.log(2))); return m,a
for s in (0,.05,.2):
    row=[]
    for N in (1,10,100,1000):
        m,a=spin(N); rho=np.outer(a,a)*np.exp(-.5*s**2*(m[:,None]-m[None,:])**2)
        row.append(f"N={N}: miss {np.sqrt(F(rho,np.diag(m)))/2:.3f}, one clock's swing {np.exp(-s*s/2):.3f}")
    print(f"   slip {s}: "+"; ".join(row)+(f"; 1/(2 slip) = {1/(2*s):.1f}" if s else "; root N / 2 = 0.5, 1.58, 5, 15.8"))
