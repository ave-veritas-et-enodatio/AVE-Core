# Step 14's simple numbers (metamaterials against the 13 lines), worked again apart from its own scripts. Closed formulas and one small matrix. No stepping in time.
import numpy as np
from math import pi,log,log10,sqrt,exp
hb=1.054571817e-34;h=2*pi*hb;c=299792458.;e=1.602176634e-19;s=1e-31
q=hb*c/s/e; print("a part's quantum %.3g eV"%q)
# depth: weight = q (1-w^2) w^N
for name,m in (("electron",0.51099895e6),("muon",105.658e6),("tau",1776.9e6)):
    db=20*log10(q/m); print("  %-8s %.1f dB;"%(name,db),"; ".join("%g dB a stage: %.1f"%(d,(db+20*log10(1-10**(-d/10)))/d) for d in (6,5,4)))
print("  74 stages, a loss off by 3 in 1000: weight times %.3f"%(1.003**74))
# diamond net, published form of Fu, Kane, Mele: five functions; the gap closes where all are nought
def d(x,t=(1,1,1,1),l=0.5):
    x1,x2,x3=x; s_=np.sin; c_=np.cos
    return np.array([t[0]+t[1]*c_(x1)+t[2]*c_(x2)+t[3]*c_(x3), t[1]*s_(x1)+t[2]*s_(x2)+t[3]*s_(x3),
        l*(s_(x2)-s_(x3)-s_(x2-x1)+s_(x3-x1)), l*(s_(x3)-s_(x1)-s_(x3-x2)+s_(x1-x2)), l*(s_(x1)-s_(x2)-s_(x1-x3)+s_(x2-x3))])
g=np.arange(-60,60)/60*pi; X=np.array(np.meshgrid(g,g,g,indexing='ij')); E=np.sqrt((d(X)**2).sum(0))
z=np.argwhere(E<1e-9); print("diamond net: places where the gap closes on a grid of 120^3:",[tuple(np.round(X[:,a,b,c_]/pi,2)) for a,b,c_ in z],"; next smallest level near none: %.3f"%np.sort(E.ravel())[len(z)])
P=[np.array(v)*pi for v in ((0,1,1),(1,0,1),(1,1,0))]
t=1+np.array([4e-3,1e-3,-2e-3,-3e-3]); print("  ports off by 4,1,-2,-3 in 1000: weights in 1000ths:",[round(1000*np.sqrt((d(p,t)**2).sum()),3) for p in P]," (pairs of ports: |4+1+2+3|, |4-1-2+3|... )")
# skew of the pace: with a z-weight m the pace-squared differs between two diagonals; take the change of the metric by numbers
def E2(p,k,t,B): x=p+B@k; return (d(x,t)**2).sum()
a=np.array([[0,1,1],[1,0,1],[1,1,0]])/2.   # net vectors, cell 1
mw=1e-3; dt=np.array([0,0,0,0.]); 
# ports that weigh one copy only: solve signs
S=np.array([[1,np.cos(p[0]),np.cos(p[1]),np.cos(p[2])] for p in P]); dt=np.linalg.pinv(S)@np.array([0,0,mw])
def metric(p,t):
    G=np.zeros((3,3)); u=np.eye(3)*1e-3
    for i in range(3):
        for j in range(3): G[i,j]=(E2(p,u[i]+u[j],t,a)-E2(p,u[i]-u[j],t,a)-E2(p,u[j]-u[i],t,a)+E2(p,-u[i]-u[j],t,a))/8e-6
    return G
l=0.125
for i,p in enumerate(P[:2]):
    G0=metric(p,np.ones(4)); G1=metric(p,1+dt); w0=np.linalg.eigvalsh(G0); D=np.linalg.inv(np.linalg.cholesky(G0)); w=np.linalg.eigvalsh(D@(G1-G0)@D.T)
    print("  copy %d: pace-squared alike when ports are alike: %s ; a weight of 1/1000 hop on another copy changes it by %s"%(i,np.round(w0/w0.max(),4),np.round(w,6)))
hop=q*sqrt(3)/4; k=((w.max()-w.min())/1e-3)/2   # difference of pace between the two worst directions = half of the difference of pace squared
for n,m in (("tau",1776.9e6),("electron",0.51099895e6)): print("  %s's weight in hops %.2e -> pace differs by %.1e"%(n,m/hop,k*m/hop))
print("  electron's own, twice: %.1e ; limit 1e-21 -> parts under %.1e m"%(2*k*0.51099895e6/hop,s*1e-21/(2*k*0.51099895e6/hop)))
# the dark sky and ohms that swing
H=67.7e3/3.0857e22; nu=c/0.608e-6; I=(2.99+4.06)*1e-9; n=I/nu*c**2/(2*h*nu**3); w=2*pi*nu; print("dark sky: %.2e quanta a wave left over -> swing under %.2e at twice the beat"%(n,sqrt(4*H*n/(pi*w))))
# matched pumping: pace n(t) swings, ohms fixed: x'=w y, y'=-w x -> turning only. numbers: product of thin slices
def grow(dz,dn,W=2.0,N=20000):
    M=np.eye(2); T=2*pi/W; dt_=T/N; Z=lambda t:1+dz*np.cos(W*t)
    for i in range(N):
        t0=i*dt_; ph=dt_/(1+dn*np.cos(W*(t0+dt_/2))); r=sqrt(Z(t0+dt_)/Z(t0)); C,S_=np.cos(ph),np.sin(ph); M=np.array([[r,0],[0,1/r]])@np.array([[C,S_],[-S_,C]])@M
    return log(max(abs(np.linalg.eigvals(M))))/T
print("pumped at twice the wave's beat: ohms swing 5 percent, growth %.5f (formula W d/4 = %.5f); pace swings 50 percent, ohms still: %.1e"%(grow(0.05,0),2*0.05/4,grow(0,0.5)))
print("light above %.1e Hz ; 10 TeV keeps pace to %.0e ; noise trim %.0f digits ; reach %.1e m"%(1e-18*e/h,1e13/(10*1.2209e28),log10(0.755e6/s**3/5.25e-10),sqrt(12)*hb*c/e/(6e-8*1.2209e28)))
