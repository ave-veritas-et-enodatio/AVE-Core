"""Which medium without a third wave sends light back from glass as light does? 2026-12-30, after a point of the audit thread, worked out on its own here.
Three media, all smooth, lossless, small signal, index n = 1.5, a sharp and welded surface. u = how far the medium moves.
  twist  : energy only in curl u (MacCullagh 1839), same density everywhere, glass softer by n^2.
  dense  : an elastic solid that can't be squeezed, same stiffness everywhere, glass denser by n^2 (Green 1838).
  soft   : the same solid, same density everywhere, glass softer by n^2.
Light's own law (Fresnel): sway across the plane of incidence and in it. Energy: back + through = 1, printed."""
import numpy as np
from math import *
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.6g (wanted %.6g)'%(g,w))
N=1.5
def fresnel(th):
    q1,q2=cos(th),sqrt(N*N-sin(th)**2); return ((q1-q2)/(q1+q2))**2,((N*N*q1-q2)/(N*N*q1+q2))**2           # one with no dark angle, one with it
def solid(th,mu2,rho2):                                                # first medium mu = rho = k = omega = 1 ; returns share back for sway across the plane and in it, and the books of the second
    k2=sqrt(rho2/mu2); kx=sin(th); q1=cos(th); q2=sqrt(k2*k2-kx*kx); a=((q1-mu2*q2)/(q1+mu2*q2))**2
    def col(s,q,mu,rho,kind):                                          # u = curl(psi y) + grad(phi), psi ~ exp(i s q z), phi ~ exp(s kx z): ux, uz, side stress, push on the face
        if kind=='psi':
            ux,uz=-1j*s*q,1j*kx; dux,duz=1j*s*q*ux,1j*s*q*uz; p=0
        else:
            ux,uz=1j*kx,s*kx; dux,duz=s*kx*ux,s*kx*uz; p=rho
        return np.array([ux,uz,mu*(dux+1j*kx*uz),-p+2*mu*duz])
    if kx<1e-9: return a,a,1.
    M=np.array([col(-1,q1,1,1,'psi'),col(1,0,1,1,'phi'),-col(1,q2,mu2,rho2,'psi'),-col(-1,0,mu2,rho2,'phi')]).T
    r,_,t,_=np.linalg.solve(M,-col(1,q1,1,1,'psi')); return a,abs(r)**2,abs(r)**2+rho2*q2/q1*abs(t)**2
def twist(th):                                                         # tangential u and tangential mu*curl u carry over; sway across: u=y ; sway in the plane: curl u = y
    mu2=1/N**2; q1,q2=cos(th),sqrt(N*N-sin(th)**2); a=(q1-mu2*q2)/(q1+mu2*q2); b=(q1-q2)/(q1+q2)              # in the plane: u_x ~ q/k * amplitude, mu*curl u ~ mu*k ; same as light's magnetic field
    A=np.array([[-q1/1,-q2/N],[1.,-mu2*N]]); r=np.linalg.solve(A,np.array([-q1/1,-1.]))[0]; return a*a,r*r
TH=np.radians(np.arange(1,90,1.))
print('1. TWIST ONLY'); d=max(max(abs(twist(t)[0]-fresnel(t)[1]),abs(twist(t)[1]-fresnel(t)[0])) for t in TH); check('  largest difference from light\'s own law, 1 to 89 degrees, both ways to sway',d,0,1e-12)
print('  dark angle %.2f degrees, as light has'%degrees(atan(N)))
fine=np.radians(np.arange(.5,89.9,.01))
print('2. A SOLID THAT CAN\'T BE SQUEEZED, glass denser'); s=[solid(t,1.,N*N) for t in fine]; check('  books, worst angle',max(abs(x[2]-1) for x in s),0,1e-9)
i=int(np.argmin([x[1] for x in s])); j=int(np.argmin([x[0] for x in s])); print('  sway in the plane: least share back %.4f at %.1f degrees ; sway across: least %.4f at %.1f degrees. Light: one of the two is dark at %.1f'%(s[i][1],degrees(fine[i]),s[j][0],degrees(fine[j]),degrees(atan(N))))
print('3. THE SAME SOLID, glass softer'); s=[solid(t,1/N**2,1.) for t in fine]; check('  books, worst angle',max(abs(x[2]-1) for x in s),0,1e-9)
v=[x[1] for x in s]; mins=[(degrees(fine[k]),v[k]) for k in range(1,len(v)-1) if v[k]<v[k-1] and v[k]<v[k+1]]; print('  sway across: dark at %.1f degrees, as light\'s ; sway in the plane: dips '%degrees(fine[int(np.argmin([x[0] for x in s]))])+', '.join('%.1e at %.1f degrees'%(b,a) for a,b in mins)+' ; light\'s other sway never sends back less than %.3f'%min(fresnel(t)[0] for t in fine))
f=[fresnel(t)[0] for t in fine]; k=int(np.argmax([abs(a-b) for a,b in zip(v,f)])); print('  furthest from light\'s law at %.1f degrees: %.3f against %.3f'%(degrees(fine[k]),v[k],f[k])); print('  at 45 degrees: %.4f against %.4f'%(solid(pi/4,1/N**2,1.)[1],fresnel(pi/4)[0]))
print('4. NO OTHER MIX OF DENSITY AND STIFFNESS HELPS: sway across gives (mu1 q1 - mu2 q2)/(mu1 q1 + mu2 q2). That is light\'s law only for mu2 = mu1 or mu2 = mu1/n^2, the two cases above')
print('\n%d of %d checks pass'%tuple(ok))
