# A steady pattern of swinging links that runs along x at b times light's pace (slower than light). Long waves, exact averages over one pattern.
# n = local slowness, y = local ohms. In coordinates that run with the pattern the fields along the layers and the flows across them stay even.
import numpy as np
t=(np.arange(4000)+0.5)*2*np.pi/4000; av=lambda f:f.mean()
def paces(z,a,b,ph=0.0):
    n=1+a*np.cos(t+ph); y=1+z*np.cos(t); eps=n/y; mu=n*y; g=1-b*b*eps*mu
    A,M,X=av(eps/g),av(mu/g),b*av(eps*mu/g); S=np.sqrt(A*M)
    fwd=b+1/(X+S); bwd=-(b+1/(X-S))                                   # along and against the pattern
    ac1=np.sqrt(av(1/mu)/(A-X*X/M)); ac2=np.sqrt(av(1/eps)/(M-X*X/A)) # straight across it, light's two sideways waves
    return fwd,bwd,ac1,ac2
print('z, a, b | difference of the two ways | formula (z^2-a^2) b/(1-b^2) | there and back along, less across (two sideways waves) | share of the difference')
for z,a,b in ((.01,0,.1),(.01,0,.5),(.01,0,.9),(.02,.01,.5),(0,.01,.5),(.01,.005,.9)):
    f,k,c1,c2=paces(z,a,b); two=2/(1/f+1/k); d=f-k
    print(f'{z}, {a}, {b} | {d:+.3e} | {(z*z-a*a)*b/(1-b*b):+.3e} | {two-c1:+.2e} {two-c2:+.2e} | {abs(two-c1)/abs(d):.3f} {abs(two-c2)/abs(d):.3f}   1/(4b)={1/(4*b):.3f}')
best=9
rng=np.random.default_rng(1)
for _ in range(20000):
    z,a=rng.uniform(0,.02,2); b=rng.uniform(.01,.98); ph=rng.uniform(0,2*np.pi)
    if abs(z*z-a*a)<1e-5: continue
    f,k,c1,c2=paces(z,a,b,ph); two=2/(1/f+1/k); best=min(best,max(abs(two-c1),abs(two-c2))/abs(f-k))
print('smallest share found for the worse of the two sideways waves, 20,000 random patterns:',round(best,3))
lean=2*7.0e-16
print(f'the Earth\'s turning, difference of the two ways at the equator {lean:.1e}: a quarter is {lean/4:.1e}; measured 9.2 +- 10.7 parts in 10^19: {lean/4/(9.2e-19+2*10.7e-19):.0f} times the upper end (two sigma)')
