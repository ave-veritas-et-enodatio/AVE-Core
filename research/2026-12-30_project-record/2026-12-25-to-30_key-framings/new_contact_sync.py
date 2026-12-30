"""Does a contact that opens in foam come up in phase by itself? (Dec 25, 10:44 Pacific; one contact, everything round it
held still; an estimate on paper, not a result.)
A three-sided wall of side s opens between two voxels a distance d apart. It stores by area over gap, C = eps0*a/d with
a = sqrt(3)/4 s^2, and it closes three new rings, one round each side of the wall. A ring round a seam of length s holds
flux with stiffness s/(mu0*A), with A about d^2/2. Charge comes in whole units n of e. The angle across the contact is q.
In units of hbar*c/d:  H(s) = Ec n^2 + K (1 - cos q),  Ec = g/(2*0.433*s^2), K = 3 s/(0.5 g), g = e^2/(eps0 hbar c) = 4 pi/137.
Start: s = 0, where only n = 0 is allowed and the angle is not set at all."""
import cmath
from math import sqrt, pi
g=4*pi/137.036
def par(s): return g/(2*sqrt(3)/4*s*s), 3*s/(0.5*g)
def lowest(s,N=14):
    # ground and first even level of the tridiagonal matrix by power/Sturm iteration (small, so plain Jacobi-free method)
    Ec,K=par(s); D=[Ec*n*n+K for n in range(-N,N+1)]; o=-K/2
    def count(x):
        c=0; q=1.0
        for i,d in enumerate(D):
            q=d-x-(o*o/q if i else 0.0)
            if q==0: q=1e-300
            if q<0: c+=1
        return c
    def level(k):
        lo,hi=-1.0,max(D)+2*K
        for _ in range(200):
            m=(lo+hi)/2
            if count(m)>k: hi=m
            else: lo=m
        return (lo+hi)/2
    return level(0),level(1),level(2)
print("side s/d   energy of one unit left on it   stiffness of the angle   quiet state   first two steps above it")
for s in (.01,.03,.05,.1,.12,.2,.3,.5,1.0):
    Ec,K=par(s); a,b,c=lowest(s); print("  %-6g %14.3g %24.3g %16.3g %12.3g %.3g"%(s,Ec,K,a,b-a,c-a))
def run(v,s0=0.01,s1=0.5,N=10):
    M=2*N+1; psi=[0j]*M; psi[N]=1+0j; s=s0; t=0
    def evolve(psi,Ec,K,h):
        # Crank-Nicolson on a tridiagonal H (shifted by K), unitary for any step
        o=-K/2; d=[Ec*(i-N)**2 for i in range(M)]
        r=[psi[i]*(1-0.5j*h*d[i])-0.5j*h*o*((psi[i-1] if i else 0)+(psi[i+1] if i<M-1 else 0)) for i in range(M)]
        a=0.5j*h*o; b=[1+0.5j*h*x for x in d]; cp=[0j]*M; rp=[0j]*M
        cp[0]=a/b[0]; rp[0]=r[0]/b[0]
        for i in range(1,M):
            m=b[i]-a*cp[i-1]; cp[i]=a/m; rp[i]=(r[i]-a*rp[i-1])/m
        out=[0j]*M; out[-1]=rp[-1]
        for i in range(M-2,-1,-1): out[i]=rp[i]-cp[i]*out[i+1]
        return out
    while s<s1:
        Ec,K=par(s); w=sqrt(2*Ec*K); h=min(0.02/max(w,K),0.004*s/v); 
        Ec,K=par(s+v*h/2); psi=evolve(psi,Ec,K,h); s+=v*h
    Ec,K=par(s); a,b,c=lowest(s,N)
    E=sum((Ec*(i-N)**2+K)*abs(psi[i])**2 for i in range(M))+sum(-K/2*2*(psi[i].conjugate()*psi[i+1]).real for i in range(M-1))
    return E-a, b-a, sum(abs(x)**2 for x in psi)
for v in (0.01,0.03,0.1,0.3,1.0):
    ex,step,norm=run(v); print("wall side grows at %.2f c: energy left over %.2e hbar c/d, against a step of %.1f (norm %.6f)"%(v,ex,step,norm))
