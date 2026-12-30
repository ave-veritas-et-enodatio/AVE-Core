# How fast is an electron against light if light's noise ends at a shortest wave that is AT REST on the rows?
# Known physics, second order in the charge, no weight, light's waves only up to a turn L in space (Coulomb gauge, energies of states).
# Energy shift of an electron with momentum p: dE = dv*p. With a cutoff that treats all paces alike, dv = 0.
import numpy as np
from numpy.polynomial.legendre import leggauss
alpha=1/137.036; e2=4*np.pi*alpha
x,wx=leggauss(400)
def dE(L,p=1.0,smooth=False):
    # k from tiny to L on a log grid with Gauss points; angle x = cos(k,p)
    edges=np.concatenate([np.geomspace(1e-6,0.5,40),np.linspace(0.5,1.5,81)[1:],np.geomspace(1.5,L*(4 if smooth else 1),120)[1:]])
    u,wu=leggauss(24); tot=0.
    for a,b in zip(edges[:-1],edges[1:]):
        k=(a+b)/2+(b-a)/2*u; wk=(b-a)/2*wu
        K,X=np.meshgrid(k,x,indexing='ij')
        q=np.sqrt(p*p+K*K-2*p*K*X); qk=(p*X-K)/q; pq=(p-K*X)/q   # q^ . k^  and p^ . q^
        T=((1-X*qk)/(p-q-K)+(1+X*qk)/(p+q+K))/(2*K)
        C=0.5*pq/K**2
        f=(np.exp(-(K/L)**4) if smooth else 1.)
        tot+=np.einsum('i,j,ij->',wk,wx,K**2*(T+C)*f)
    return e2*tot*2*np.pi/(2*np.pi)**3
print("closed form, 1/137 over 6 pi: %.4e"%(alpha/(6*np.pi)))
for L in (30,100,300,1000): print("cut at %5d p, sharp: %.4e   smooth: %.4e"%(L,dE(L),dE(L,smooth=True)))
dv=alpha/(6*np.pi); m=0.511e6
print("electrons would give off light above %.0f million eV"%(m/np.sqrt(2*dv)/1e6))
for E in (1e14,1.1e15): print("electrons of %.1e eV that do not: at most %.1e faster, so %.0f digits by hand"%(E,m*m/2/E**2,np.log10(dv/(m*m/2/E**2))))
