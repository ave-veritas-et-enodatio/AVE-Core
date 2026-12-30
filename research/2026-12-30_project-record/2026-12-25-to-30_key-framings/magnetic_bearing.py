"""A gap held open by trapped flux and pulled shut by charge (12:16): which gap, which ohms, which store?"""
import numpy as np
from scipy.optimize import minimize_scalar
c=2.99792458e8; hbar=1.054571817e-34; h=2*np.pi*hbar; e=1.602176634e-19; eps0=8.8541878128e-12; mu0=1/(eps0*c*c); al=e*e/(4*np.pi*eps0*hbar*c); Z0=mu0*c
s=3.5e-29; beat=hbar*c/s
RK=h/e**2; print("h/e^2 %.1f ohm, over 377: %.3f"%(RK,RK/Z0))
def balance(nPhi,nQ,Zw,epsw):   # square wall of side s, wall stuff with its own ohms
    muw=Zw**2*epsw; P=nPhi*h/e; Q=nQ*e
    E=lambda lg:(Q*Q*np.exp(lg)/(2*epsw*s*s)+P*P/(2*muw*np.exp(lg)))/beat
    r=minimize_scalar(E,bounds=(np.log(1e-6*s),np.log(1e6*s)),method='bounded',options={'xatol':1e-12}); g=np.exp(r.x)
    C=epsw*s*s/g; L=muw*g
    return g/s,np.sqrt(L/C),np.sqrt(2)*Zw*g/s,r.fun
for nP,nQ,Zw in ((1,1,Z0),(1,1,5*Z0),(1,97,Z0),(1,96.9,5*Z0),(.25,24.2,Z0)):
    k,z,zl,E=balance(nP,nQ,Zw,eps0)
    print("flux %.2f h/e, charge %5.1f e, wall %6.0f ohm: gap/spacing %.4g, sqrt(L/C) %.1f = flux/charge %.1f, light would see %.1f ohm"%(nP,nQ,Zw,k,z,nP*RK/nQ,zl))
n=np.sqrt(2)*RK/Z0; print("charges for each whole count of flux to give 377 ohm on cubes: %.2f"%n)
# in units the light sees: C per wall eps0 s, L per wall mu0 s /2 ... stores
C=eps0*s; Q=n*e; print("charge store %.1f beats, flux store %.1f beats, together %.3g J a wall"%(Q*Q/2/C/beat,(h/e)**2/(mu0*s)/beat,2*Q*Q/2/C))
print("voltage across the wall times e: %.2f beats"%(e*Q/C/beat))
U=1.588*al; print("60 to 90 charges on one cube: e phi = %.2f to %.2f beats"%(2*60*U,2*90*U))
for lim in (2*60*U,2*90*U):
    q=lim*beat*C/e/e; print("  wall charge at that voltage %.1f e, flux with it %.2f h/e"%(q,q/n))
