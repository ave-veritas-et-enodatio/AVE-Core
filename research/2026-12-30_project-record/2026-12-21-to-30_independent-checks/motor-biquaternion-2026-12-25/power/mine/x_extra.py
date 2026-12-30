import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(5)
print("1. first-order boost of E and cB, back EMF alone (E'=E+v x B, B'=B) against the whole boost; |E|=|cB|=1 random")
for b in(1e-3,1e-2,.1):
    g=1/np.sqrt(1-b*b);oE=[];oF=[];oM=[]
    for _ in range(300):
        n=rng.normal(size=3);n/=np.linalg.norm(n);E=rng.normal(size=3);E/=np.linalg.norm(E);B=rng.normal(size=3);B/=np.linalg.norm(B)
        E1=g*(E+b*np.cross(n,B))-(g-1)*(E@n)*n; B1=g*(B-b*np.cross(n,E))-(g-1)*(B@n)*n
        e=E+b*np.cross(n,B)
        oE.append(np.linalg.norm(E1-e));oF.append(np.linalg.norm(B1-B))
        # machine: E ~ v B
        Em=b*E; E1=g*(Em+b*np.cross(n,B))-(g-1)*(Em@n)*n; B1=g*(B-b*np.cross(n,Em))-(g-1)*(B@n)*n; oM.append(np.linalg.norm(B1-B))
    print("  b",b,"miss in E part/b^2 %.3f"%(np.mean(oE)/b**2),"| miss in cB part/b %.3f (first order)"%(np.mean(oF)/b),"| miss in cB if E~vB, /b^2 %.3f"%(np.mean(oM)/b**2))
print("2. ideal transformer in a line against the boost, full standing wave f=b=1/sqrt2")
f=b=2**-.5
for N in(1,2**.5,2.):
    V,I=f+b,f-b;V2,I2=V*N,I/N;f2,b2=(V2+I2)/2,(V2-I2)/2
    print("  real transformer %.3f: f %.3f b %.3f P %.3f |Gamma| %.3f || boost f*n b/n with n=%.3f: P/S %.3f |Gamma| %.3f"%(N,f2,b2,f2**2-b2**2,abs(b2/f2),N,((f*N)**2-(b/N)**2)/((f*N)**2+(b/N)**2),1/N**2))
f,b=np.sqrt(.8),np.sqrt(.2);N=2**.5;V,I=f+b,f-b;V2,I2=V*N,I/N;f2,b2=(V2+I2)/2,(V2-I2)/2
print("  at .6c start: real transformer N=1.414: f %.3f->%.3f b %.3f->%.3f ; f^2-b^2 %.3f->%.3f ; f*b %.3f->%.3f"%(f,f2,b,b2,f*f-b*b,f2*f2-b2*b2,f*b,f2*b2))
print("3. slip pair against boost pair where machines run")
for bb in(.1,.5,.9,.97,.999): g=1/np.sqrt(1-bb*bb);print("  rotor/sync",bb,"slip pair %.3f %.3f  boost %.3f %.3f  common factor %.2f"%(1-bb,1+bb,(1-bb)*g,(1+bb)*g,g))
print("   at synchronous speed: slip pair 0 and 2, no finite factor; above it 1-b<0")
print("4. bench tank Ld .20 Lq .22 mH, 100uF, R")
for R in(0,.01,.05,.1,.2):
    Ld,Lq,C=.2e-3,.22e-3,1e-4;L=np.diag([Ld,Lq]);Li=np.linalg.inv(L)
    A=np.block([[-R*Li,Li],[-np.eye(2)/C,np.zeros((2,2))]]);wd,wq=1/np.sqrt(Ld*C),1/np.sqrt(Lq*C);T=np.pi/(wd-wq)
    x0=np.array([1,0,0,np.sqrt(Lq/C)]) ; x0=np.array([np.sqrt(C/Ld)*0,-1*np.sqrt(C/Lq)*1,1.,0.]) # volts on d, current on q: forward
    W=lambda x:.5*(Ld*x[0]**2+Lq*x[1]**2+C*x[2]**2+C*x[3]**2)
    x=expm(A*T)@x0;wm=(wd+wq)/2;n=400;P=2*np.pi/wm
    def share(t0):
        ts=t0+np.arange(n)*P/n-P/2;xs=np.array([expm(A*t)@x0 for t in ts]);v=xs[:,2]+1j*xs[:,3];F=abs(np.mean(v*np.exp(-1j*wm*ts)))**2;B=abs(np.mean(v*np.exp(1j*wm*ts)))**2;return F/(F+B)
    print("  R %.3f ohm: T %.2f ms, %.1f cycles, Q %.0f, energy left %.4f, first-sense share start %.4f end %.4f"%(R,T*1e3,T/P,wm*.21e-3/R if R else np.inf,W(x)/W(x0),share(P/2),share(T)))
print("6. one axis alone at .6c: share on electron and positron level")
be=.6;F=np.sqrt(.8);Bb=np.sqrt(.2);g=1.25;k=.75
# one axis = (psi+psi_c)/2: contains exp(i k x) and exp(-i k x) parts, each one level
print("   psi/2 (electron) and its mirror psi_c/2 (positron): equal norms -> 0.5/0.5 at every speed")
print("7. chance conditions already in g_lz.out")
