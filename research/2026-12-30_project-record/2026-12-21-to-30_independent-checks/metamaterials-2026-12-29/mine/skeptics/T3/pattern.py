# Q3, Q4 (i),(iv): matched or unmatched pattern running along x, smooth line, Floquet matrix (one beat, no stepping). c=1.
# fields (E,H); eps = n/Z, mu = n Z ; n=1+a cos(Kx-Wt), Z=1+z cos(Kx-Wt)
import numpy as np
from math import pi, sqrt
def toep(f,M):
    q=np.arange(256)*2*pi/256; F=np.fft.fft(f(q))/256
    m=np.arange(-M,M+1); return np.real(F[(m[:,None]-m[None,:])%256])
def curl(k): return np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]],complex)
def omega(k,K,W,a,z,M,rows=False):
    f=lambda q:2*np.sin(q/2) if rows else q
    m=np.arange(-M,M+1); L=2*M+1
    ne=toep(lambda q:(1+a*np.cos(q))/(1+z*np.cos(q)),M); nm=toep(lambda q:(1+a*np.cos(q))*(1+z*np.cos(q)),M)
    N=np.zeros((6*L,6*L)); 
    for i in range(3): N[i*L:(i+1)*L,i*L:(i+1)*L]=ne; N[(i+3)*L:(i+4)*L,(i+3)*L:(i+4)*L]=nm
    Cr=np.zeros((6*L,6*L),complex)
    for j,mm in enumerate(m):
        cu=curl([f(k[0]+mm*K),f(k[1]),f(k[2])])
        for p in range(3):
            for r in range(3):
                Cr[p*L+j,(r+3)*L+j]=-cu[p,r]     # w D = -k x H
                Cr[(p+3)*L+j,r*L+j]=cu[p,r]      # w B =  k x E
    D=np.tile(m*W,6)
    return np.linalg.eigvals(np.linalg.solve(N,Cr)-np.linalg.solve(N,D[:,None]*N))
if __name__=="__main__":
    print("Q3 matched (z=0), W>cK: growth of the slanted pair w1=w2=W/2 against (aW/4)(cK/W)^2")
    a=0.02
    for r in (0.0,0.3,0.6,0.9):
        W=1.0;K=r*W; kx=K/2; kp=sqrt(W*W/4-kx*kx); g=max(omega([kx,kp*y,0],K,W,a,0,3).imag.max() for y in np.linspace(0.995,1.005,41)); print("  cK/W=%.1f: %.6f, formula %.6f"%(r,g,a*W/4*r*r))
    print("  other shares of the beat at cK/W=0.6 (formula (a/2) sqrt(w1 w2)(1+cos)/2):")
    for w1 in (0.5,0.4,0.3,0.22,0.2001):
        W=1;K=.6;w2=1-w1; kx=(w1*w1-w2*w2+K*K)/(2*K); kp=sqrt(max(w1*w1-kx*kx,0)); cs=(K*K-w1*w1-w2*w2)/(2*w1*w2)
        g=max(omega([kx,kp*y+dy,0],K,W,a,0,3).imag.max() for y in np.linspace(0.99,1.01,81) for dy in (0,)); print("   w1=%.3f angle to K %.0f deg: %.6f, formula %.6f"%(w1,np.degrees(np.arccos(kx/w1)),g,a/2*sqrt(w1*w2)*(1+cs)/2))
    g=max(omega([x,0,0],.6,1.0,a,0,3).imag.max() for x in np.linspace(-1,1.6,400)); print("  waves along the line only (one dimension), cK/W=0.6: largest growth %.1e"%g)
    print("  slower patterns, cK/W=2, matched and not: largest growth over 400 dice waves")
    rng=np.random.default_rng(1)
    for a_,z_ in ((0.2,0),(0,0.2),(0.1,0.15)):
        g=max(omega(list(rng.normal(size=3)*1.0),2.0,1.0,a_,z_,5).imag.max() for _ in range(400)); print("   a=%.2f z=%.2f: %.1e"%(a_,z_,g))
    print("\nQ4(i) lean of long waves, pace along minus pace against; formula (z^2-a^2) b/(1-b^2)")
    def paces(dirn,K,W,a,z,M=8,k=1e-3):
        w=omega(list(np.array(dirn)*k),K,W,a,z,M); w=w[np.abs(w.imag)<1e-9].real; w=np.sort(w[(w>0.5*k)&(w<1.6*k)])/k; return w
    for b in (0.25,0.5,-0.5,0.8):
        for a_,z_ in ((0.05,0),(0,0.05),(0.05,0.05),(0.05,0.03)):
            p=paces([1,0,0],1.0,b,a_,z_).mean(); m=paces([-1,0,0],1.0,b,a_,z_).mean(); ys=paces([0,1,0],1.0,b,a_,z_)
            print("  b=%.2f a=%.2f z=%.2f: lean %+.5e formula %+.5e | there-and-back along minus across %+.3e, a^2/(4(1-b^2)) = %.3e | across, two polarisations split %.1e"%(b,a_,z_,p-m,(z_**2-a_**2)*b/(1-b*b),2/(1/p+1/m)-ys.mean(),a_*a_/(4*(1-b*b)),ys.max()-ys.min()))
