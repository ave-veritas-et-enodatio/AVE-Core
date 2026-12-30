# One gap for each wall sets its capacitor (C ~ 1/gap) and a third of the coil of each seam it borders (L ~ mean of the three gaps). How stiff must a hold on ln(gap) be, so that light's hum doesn't roughen the foam?
# Own set-up: box of m^3 cubic cells of Kelvin's foam, averaged over a few phases round the box. Walls alike in their hold.
import numpy as np, itertools, sys, time
from foam_kappa import d1,d2,half,C,key,tri
m=int(sys.argv[1]) if len(sys.argv)>1 else 2; ALIKE=len(sys.argv)>2 and sys.argv[2]=='alike'
vox=[np.array((2*i+c,2*j+c,2*k+c)) for i in range(m) for j in range(m) for k in range(m) for c in (0,1)]; ix={tuple(v):i for i,v in enumerate(vox)}; n=len(vox); hk=[key(h) for h in half]
wall={}; c0=np.zeros(7*n)
for i in range(n):
    for a,h in enumerate(half): wall[i,hk[a]]=7*i+a; c0[7*i+a]=(1. if ALIKE else C[round(h@h)])
rows=[]
for i,v in enumerate(vox):
    for t in tri:
        ps=[v+np.round(p-t[0]).astype(int) for p in t]; e=[]
        for p,r in ((ps[0],ps[1]),(ps[1],ps[2]),(ps[2],ps[0])):
            d=tuple(r-p); sg=1
            if d not in hk: p,d,sg=r,tuple(-np.array(d)),-1
            b=tuple(np.array(p)%(2*m)); e.append((wall[ix[b],d],sg,np.array(p)-np.array(b)))
        rows.append(e)
R=np.array([[x[0] for x in e] for e in rows]); SG=np.array([[x[1] for x in e] for e in rows]); SH=np.array([[x[2] for x in e] for e in rows],float); S=len(rows); W=7*n
assert S==12*n and (np.bincount(R.ravel()).reshape(n,7)==np.array([[ (6 if round(h@h)==3 else 4) for h in half]])).all()
def E_grad(x,k):
    """hum and its slope in x = ln(gap)"""
    g=np.exp(x); L=2.*g[R].mean(1); T=np.zeros((S,W),complex)
    for a in range(3): T[np.arange(S),R[:,a]]+=SG[:,a]*np.exp(1j*(SH[:,a]@k))/np.sqrt(L)*np.sqrt(g[R[:,a]]/c0[R[:,a]])
    U,s,V=np.linalg.svd(T,full_matrices=False); keep=s>1e-7*s[0]
    P=(U[:,keep]@V[keep]).conj(); Y=np.real(P*T)             # d(sum s) = sum Re(P dT)
    col=Y.sum(0); row=Y.sum(1); dx=.5*col                    # C part: T ~ gap^(1/2)
    dL=-.5*row/L                                             # d sum s / d L
    np.add.at(dx,R.ravel(),np.repeat(dL*2/3,3)*g[R.ravel()])
    return s.sum()/2,dx/2
def speed(k):
    x=np.zeros(W); g=np.exp(x); L=2.*g[R].mean(1); T=np.zeros((S,W),complex)
    for a in range(3): T[np.arange(S),R[:,a]]+=SG[:,a]*np.exp(1j*(SH[:,a]@k))/np.sqrt(L)*np.sqrt(g[R[:,a]]/c0[R[:,a]])
    s=np.sort(np.linalg.svd(T,compute_uv=False)); s=s[s>1e-6]; print('two slowest',s[:3]/np.linalg.norm(k)); return s[:2].mean()/np.linalg.norm(k)
if __name__=='__main__':
    k0=np.array((.02,.03,.01)); T0=None
    d=4**(1/3); beat=903.; t0=time.time(); rng=np.random.default_rng(3)
    ks=[np.array(q)*np.pi/m for q in ((.25,.25,.25),(.75,.25,.25),(.75,.75,.25),(.75,.75,.75))]; wt=(1,3,3,1)
    U=speed(k0); d=d/U; print('light runs at',round(U,4),'before scaling')
    E0=sum(w*E_grad(np.zeros(W),k)[0] for w,k in zip(wt,ks))/8/n*d; print('voxels',n,'hum a voxel',round(E0,3),'beats =',round(E0*beat),'J')
    # test of the slope
    x=.1*rng.standard_normal(W); e,gx=E_grad(x,ks[1]); y=rng.standard_normal(W); h=1e-5; print('slope test',(E_grad(x+h*y,ks[1])[0]-E_grad(x-h*y,ks[1])[0])/2/h,gx@y)
    # lowest curvature: power iteration on -(Hessian) by differences of slopes; average over phases round the box
    def Hv(v,h=1e-3): return sum(w*(E_grad(h*v,k)[1]-E_grad(-h*v,k)[1])/2/h for w,k in zip(wt,ks))/8
    # Lanczos
    v=rng.standard_normal(W); v/=np.linalg.norm(v); Q=[v]; al=[]; be=[]
    for it in range(40):
        w=Hv(Q[-1]); a=w@Q[-1]; al.append(a); w=w-a*Q[-1]-(be[-1]*Q[-2] if be else 0)
        for q in Q: w-=(w@q)*q
        b=np.linalg.norm(w); ev=np.linalg.eigvalsh(np.diag(al)+np.diag(be,1)+np.diag(be,-1)) if len(al)>1 else np.array(al)
        if it%8==7 or time.time()-t0>95: print(it+1,'lowest curvature',round(ev[0]*d,4),'beats a wall per ln(gap)^2 =',round(ev[0]*d*beat,1),'J; highest',round(ev[-1]*d,4),f'{time.time()-t0:.0f}s',flush=True)
        if b<1e-9 or time.time()-t0>95: break
        be.append(b); Q.append(w/b)
    K=-ev[0]*d*beat; print('hold needed: more than',round(K),'J a wall per ln(gap)^2; 10 per cent thicker costs more than',round(K*.1**2/2,2),'J')
