"""S2. How well rows keep momentum. S7. What light's noise does to a lean and to a stretch. Closed sums only."""
import numpy as np
G=6.67430e-11;c=2.99792458e8;hb=1.054571817e-34;eV=1.602176634e-19
print('S2. Momentum on rows')
print('  What rows keep in a hit is the count k (up to a whole turn), what has a place on a link is the flow of energy, momentum = sin(sk)/s.')
print('  In a hit k1+k2 -> k3+k4 the sum of k stays, the sum of sin(sk)/s misses by about (sk)^2/6 of itself.')
for nm,E in (('LHC, 1e4 GeV',1e13),('Oh-my-God cosmic ray, 3e20 eV',3e20),('hardest light seen, 1.4e15 eV',1.4e15),('atoms at rest, 1e9 eV',1e9)):
    for s in (1e-31,1.616e-35):
        x=E*eV*s/(hb*c); print('   %-32s s=%.3g m: sk=%.1e, miss (sk)^2/6=%.0e'%(nm,s,x,x*x/6))
print()
print('S7. Noise of light on straight rows (cubes), two waves for each count, half a quantum each. Units hbar c/s^4')
def grid(n): 
    k=(np.arange(n)+0.5)*2*np.pi/n; return np.meshgrid(k,k,k,indexing='ij')
for n in (64,128,200):
    KX,KY,KZ=grid(n); sx,sy,sz=[4*np.sin(q/2)**2 for q in (KX,KY,KZ)]
    w=np.sqrt(sx+sy+sz); e0=w.mean()              # 2 waves x 1/2 x w
    # stretch: g^xx=e^{h}, g^yy=e^{-h}: second order
    h=1e-3; e=lambda a,b:np.sqrt(np.exp(a)*sx+np.exp(b)*sy+sz).mean()
    curv=(e(h,-h)+e(-h,h)-2*e0)/h**2
    # lean: w -> w + v.sin k, summed over all counts, exact while every beat stays positive
    v=np.array([0.5,0.3,0.1]); wl=w+v[0]*np.sin(KX)+v[1]*np.sin(KY)+v[2]*np.sin(KZ)
    print('  %d^3 counts: noise %.6f; even lean (0.5,0.3,0.1): change %.1e, smallest beat %.3g (>0); stretch along x, squeeze along y by h: energy changes by %.6f h^2/2'%(n,e0,wl.mean()-e0,wl.min(),curv))
print('  first order in a stretch at fixed volume: nought by symmetry. Second order found above. The note of the old work has 0.7117, with its own way of writing the stretch (volume read only).')
# with the old work's writing
import importlib
print()
print('  Weight from a stiffness K (J/m^3) against stretch: (m c^2)^2 = hbar^2 16 pi G K / c^2')
mlim=1.9e-23*eV; K=mlim**2*c**2/(16*np.pi*G*hb**2); print('  limit 1.9e-23 eV -> K <= %.2e J/m^3 = %.1f GPa (aluminum has 26 GPa against shear)'%(K,K/1e9))
for s in (3.5e-29,1e-31,1.616e-35):
    N=0.7117*hb*c/s**4; print('  parts %.3g m: noise %.2e J/m^3, times the limit %.1e -> %.0f digits; weight %.1e eV'%(s,N,N/K,np.log10(N/K),np.sqrt(16*np.pi*G*N/c**2)*hb/eV))
sF=hb*c/(1.4e15*eV); N=0.7117*hb*c/sF**4; print('  coarsest rows that still carry the 1.4e15 eV light seen (sk=1): s=%.1e m, noise over the limit %.1e -> %.0f digits'%(sF,N/K,np.log10(N/K)))
M=1e12*eV; print('  a partner for every wave, partners 1 TeV heavier: left over (1 TeV)^4/(hbar c)^3 = %.1e J/m^3 -> %.0f digits'%(M**4/(hb*c)**3,np.log10(M**4/(hb*c)**3/K)))
