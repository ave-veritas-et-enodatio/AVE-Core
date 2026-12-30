import numpy as np
from math import *
exec(open('/home/user/audit61/sk/T3/pattern.py').read().split('if __name__')[0])
G=6.6743e-11;c=2.99792458e8;hb=1.0545718e-34;M=5.972e24;J=5.86e33;R=6.371e6;s=1e-31
Lt=4*G*J/(c**3*R**2); Lr=8*G*M*3.7e5/(c**3*R)
print("lean (pace one way minus the other) of the turning Earth %.2e, of the Earth running at 370 km/s past rows at rest %.2e"%(Lt,Lr))
for L in (Lt,Lr):
    for b in (0.5,0.1): 
        a=sqrt(L*(1-b*b)/b); print("  L=%.1e b=%.1f: swing %.2e; there-and-back pace uneven by L/(4b) = %.1e; light and electron may differ in it by 1e-21: patterns alike to %.0e"%(L,b,a,L/(4*b),1e-21/(L/(4*b))))
b=.5;a=sqrt(Lt*1.5)
# edges: a smooth edge of thickness l puts exp(-K(1-b) l) of the swing (Gaussian even less) into beats faster than light
cap=4.7e13; 
for p in (16,): 
    K=2*pi/p/s; W=b*K*c; d_allowed=sqrt(cap/(4/3*pi*R**3)/(hb*(W/2)**5/(4*pi*c**3))); print("pattern 16 parts long: stray swing allowed all through the Earth %.1e, so 1 part in %.0e of the pattern; e-folds %.0f; edge soft over %.1e m = %.0f parts"%(d_allowed,a/d_allowed,log(a/d_allowed),log(a/d_allowed)/(K*(1-b)),log(a/d_allowed)/(K*(1-b))/s))
    v=(W*s/c)**3; print("one flaw of one part's size (by head, 1e-3 hbar W^2 a^2 (Ws/c)^6): %.0e W against the Earth's 4.7e13 W"%(1e-3*hb*W**2*a*a*v*v))
# light's own noise: mean shift of the levels over the zone, rows, matched pattern
def shift(p,b,a,n=250,M=5,seed=0):
    rng=np.random.default_rng(seed);K=2*pi/p;f=lambda q:2*np.sin(q/2);tot=0;W0=0;m=np.arange(-M,M+1);L=2*M+1
    N=np.eye(L)+a/2*(np.eye(L,k=1)+np.eye(L,k=-1))
    for _ in range(n):
        k=rng.uniform(-pi,pi,3); C=np.zeros((3*L,3*L),complex)
        for j,mm in enumerate(m):
            cu=1j*curl([f(k[0]+mm*K),f(k[1]),f(k[2])])
            for x in range(3):
                for y in range(3): C[x*L+j,y*L+j]=cu[x,y]
        NN=np.kron(np.eye(3),N);D=np.tile(m*b*K,3); A=np.linalg.solve(NN,C-D[:,None]*NN); e,v=np.linalg.eig(A)
        w=sqrt(sum(f(q)**2 for q in k)); idx=np.arange(3)*L+M; ov=(abs(v[idx,:])**2).sum(0)/(abs(v)**2).sum(0); ov=ov*(abs(e.real-w)<0.3*w); i=np.argmax(ov); tot+=e[i].real-w; W0+=w
    return tot/W0/a**2
for p in (16,24): print("rows, matched pattern %d parts long, b=1/2: light's noise shifts by %.2f, %.2f a^2 of itself (swing 0.03, 0.02)"%(p,shift(p,.5,.03),shift(p,.5,.02)))
x=755000*a*a; print("a^2 of light's noise: %.1e J a cube = %.0e J/m3; the Earth's own mass holds %.0e J/m3"%(x,x/s**3,M*c*c/(4/3*pi*R**3)))
