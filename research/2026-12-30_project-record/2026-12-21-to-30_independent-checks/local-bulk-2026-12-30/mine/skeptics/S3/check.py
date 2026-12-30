# static sums only, nothing stepped in time. python3 -I check.py
import numpy as np, math
N=96; q=2*np.pi*np.fft.fftfreq(N); K=np.stack(np.meshgrid(q,q,q,indexing='ij'),-1)
bonds1=[np.array(b,float) for b in [(1,0,0),(0,1,0),(0,0,1)]]
bonds2=[np.array(b,float) for b in [(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]]
def dyn(k1,k2):
    D=np.zeros(K.shape+(3,))
    for bs,s in ((bonds1,k1),(bonds2,k2)):
        for b in bs: n=b/np.linalg.norm(b); D+=(2*s*(1-np.cos(K@b)))[...,None,None]*np.outer(n,n)
    return D
def solve(D,f):
    D=D.copy(); D[0,0,0]=np.eye(3); u=np.linalg.solve(D,f[...,None])[...,0]; u[0,0,0]=0; return u
print("1. two flaws in a spring solid at rest: tie energy at distance r (cells) along a row, times r^3 (steady = 1/r^3)")
for name,k1 in (("alike in all directions",1.),("k1=2k2, uneven by direction",2.),("k1=k2/2",.5)):
    D=dyn(k1,1.)
    f=np.stack([-2j*np.sin(K[...,i]) for i in range(3)],-1)      # six neighbours pushed out: forces cancel
    for lab,g in (("extra bead",f),("stretch along the row",np.stack([f[...,0],0*f[...,0],0*f[...,0]],-1))):
        W=-np.fft.ifftn(np.sum(np.conj(g)*solve(D,g),-1)).real
        print("  %-30s %-22s"%(name,lab),["r=%d %.4f"%(r,W[r,0,0]*r**3) for r in (3,4,6,8,12)])
g=np.zeros(K.shape,complex); g[...,1]=1.
W=-np.fft.ifftn(np.sum(np.conj(g)*solve(dyn(1.,1.),g),-1)).real; print("  net push held from outside (not allowed in a free solid), W(r)-W(24), x 1/(1/r-1/24):",["%.3f"%((W[r,0,0]-W[24,0,0])/(1/r-1/24)) for r in (3,4,6,8,12)])
k2=np.sum(2-2*np.cos(K),-1); k2[0,0,0]=1; G=1/k2; G[0,0,0]=0; G=np.fft.ifftn(G).real
print("  needles on links with charge at the ends:                 same:",["%.3f"%((G[r,0,0]-G[24,0,0])/(1/r-1/24)*4*np.pi) for r in (3,4,6,8,12)])
print("2. free solid, K>=0: push-pull pace over sideways pace at least sqrt(4/3) =",round(math.sqrt(4/3),4),"; springs at rest sqrt(3) =",round(math.sqrt(3),3))
print("   leak of light into push-pull if both couple alike (cT/cL)^3/2 at 5e6 c: %.1e"%(.5/(5e6)**3))
print("3. stretch: today 1e-31 m, first minutes 3e-40 m: ratio %.2e; widest still part 3.7e-31 m then %.2e m = Planck/%d; Planck-size parts then now %.1e m, %.0f times over 3.7e-31"%(1e-31/3e-40,3.7e-31*3e-9,1.616e-35/(3.7e-31*3e-9),1.616e-35*1e-31/3e-40,1.616e-35*1e-31/3e-40/3.7e-31))
print("4. gyroscope: 37.2/7.2 = %.1f sigma"%(37.2/7.2))
