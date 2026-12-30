# second program for K5's way out: neat rows, every pair tied by a smooth function of true distance. Stiffness of the noise against a stretch of the same volume.
import numpy as np
# w^2(k;h) = sum_R J(d_h(R)) (1-cos k.R) * norm, d_h^2 = e^h x^2 + e^-h y^2 + z^2; two waves, half a quantum each -> E = <w>
def E(h,s,n=48,hard=False):
    m=int(np.ceil(7*s))+1; r=np.arange(-m,m+1)
    X,Y,Z=np.meshgrid(r,r,r,indexing='ij'); d2=np.exp(h)*X**2+np.exp(-h)*Y**2+Z**2
    if hard: J=((d2<=(s*2.5)**2)&(d2>0)).astype(float)
    else: J=np.exp(-d2/(2*s*s)); J[m,m,m]=0
    # norm so that long waves run at pace 1 in the continuum limit: sum J (k.R)^2/2 = k^2 at h=0
    J0=np.exp(-(X**2+Y**2+Z**2)/(2*s*s)); norm=1/(0.5*(J0*X**2).sum())
    k=(np.arange(n)+0.5)*2*np.pi/n
    c=np.exp(1j*np.outer(k,r))
    F=np.einsum('ijk,ai->ajk',J,c); F=np.einsum('ajk,bj->abk',F,c); F=np.einsum('abk,ck->abc',F,c).real
    w2=norm*(J.sum()-F); return np.sqrt(np.maximum(w2,0)).mean()
def nn(h,n=96):
    k=(np.arange(n)+0.5)*2*np.pi/n; S=4*np.sin(k/2)**2; X,Y,Z=np.meshgrid(S,S,S,indexing='ij'); return np.sqrt(np.exp(-h)*X+np.exp(h)*Y+Z).mean()
d=0.05
print('nearest neighbors only: K=%.4f'%((nn(d)+nn(-d)-2*nn(0))/d**2))
for s in(0.6,0.7,0.8,1.0,1.2):
    print('smooth ties, spread %.1f: K=%.3e'%(s,(E(d,s)+E(-d,s)-2*E(0,s))/d**2), ' noise E0=%.3f'%E(0,s))
