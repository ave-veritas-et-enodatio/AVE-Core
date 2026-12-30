"""Levels near beat 0 of one sign, counted over the whole pattern (every place with its own lean and direction), not with the largest lean everywhere.
beat(k) = 2 sqrt(sum sin^2(k_i/2)) - v sum r_i sin(k_i)   (one sign). Levels for each unit of beat = sum over parts of the share of k-space with beat within +-w, over 2w."""
import numpy as np
rng=np.random.default_rng(1)
def prof(x,vmax=1.5,core=0.3): return np.where(x<core,vmax*x/core,np.minimum(1/np.sqrt(np.maximum(x,1e-9)),vmax))
def rho(dim,vmax=1.5,core=0.3,n=6_000_000,w=0.02):
    x=rng.uniform(0,1,n)**(1/dim); r=rng.normal(size=(n,dim)); r/=np.linalg.norm(r,axis=1)[:,None]
    k=rng.uniform(-np.pi,np.pi,(n,dim)); b=2*np.sqrt((np.sin(k/2)**2).sum(1))-prof(x,vmax,core)*(r*np.sin(k)).sum(1)
    vol={2:np.pi,3:4*np.pi/3}[dim]; h=(abs(b)<w); return vol*h.mean()/(2*w), vol*h.std()/np.sqrt(n)/(2*w)
kap=5.0
for d,nm in ((2,'plane'),(3,'space')):
    a,e=rho(d); print('%s: levels of one sign for each c/R of beat = (%.4f +- %.4f) x (width in parts)^%d ; count by hand: rate = sqrt(kap/(4 pi^2 rho)) = %.3f / width^%.1f'%(nm,a,e,d-1,np.sqrt(kap/(4*np.pi**2*a)),(d-1)/2))
