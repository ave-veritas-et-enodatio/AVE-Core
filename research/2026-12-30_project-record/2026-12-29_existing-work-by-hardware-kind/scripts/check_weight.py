# own check, written before reading the other thread's program closely: how strongly does light's noise on cubic rows resist a stretch of the same volume?
import numpy as np
hbar=1.054571817e-34; c=2.99792458e8; G=6.67430e-11; e=1.602176634e-19; me=9.1093837015e-31
def E(h,n):
    k=(np.arange(n)+0.5)/n*np.pi            # half the zone is enough, midpoint
    s=np.sin(k/2)**2
    A=np.exp(2*h)*s[:,None,None]+np.exp(-2*h)*s[None,:,None]+s[None,None,:]
    return (2*np.sqrt(A)).mean()            # two waves of light, half a quantum each, units hbar c/a
for n in (60,120,240):
    d=0.02
    e0=E(0,n); e2=(E(d,n)-2*e0+E(-d,n))/d**2
    d2=0.01; e22=(E(d2,n)-2*e0+E(-d2,n))/d2**2
    epp=(4*e22-e2)/3
    print(n,'noise a cube %.5f'%e0,' mu = E\'\'/4 = %.5f'%(epp/4))
mu=epp/4
for a in (3.5e-29,3.7e-31,1e-31):
    m=hbar*np.sqrt(16*np.pi*G*mu*hbar*c/a**4)/c/e
    print('a=%.1e m: weight %.2e eV, over 1.9e-23 eV by %.1e, stiffness by %.1e'%(a,m,m/1.9e-23,(m/1.9e-23)**2))
for a in (3.5e-29,1e-31):
    q=0.0116*hbar*c/a
    print('a count held on one part, a=%.1e m: %.4g J, %.3g electron weights'%(a,q,q/(me*c*c)))
