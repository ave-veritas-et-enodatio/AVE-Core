import sys, numpy as np
from rows2d import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(18,6))
for a,(R,x) in zip(ax,((64,0.0),(96,0.38),(128,0.18))):
    L=4; V,Lp,g,r=quad(R,0,L=L); n=int(L*R); idx=np.arange(n*n).reshape(n,n); i,j=np.tril_indices(n); nc=len(i); off=i!=j
    aa=idx[i,j]; b=idx[j,i]; c=np.arange(nc); q=np.where(off,1/np.sqrt(2),1.0)
    P=sp.csr_matrix((np.concatenate([q,q[off]]),(np.concatenate([aa,b[off]]),np.concatenate([c,c[off]]))),shape=(n*n,nc))
    V=(P.T@V@P).tocsr(); Lp=(P.T@Lp@P).tocsr(); g=np.asarray(P.T.power(2)@g).ravel()
    lam,U=near(V,Lp,g,0.1/R+1j*x/R,k=6,vecs=True); k=np.argmax(lam.real); print(R,lam[k]*R)
    ph=(P@U[:nc,k]).reshape(n,n); m=int(1.3*R); I=abs(ph[:m,:m])**2; I/=I.max()
    a.imshow(np.log10(I.T+1e-6),origin='lower',extent=(0,1.3,0,1.3),vmin=-4,vmax=0,cmap='magma'); t=np.linspace(0,np.pi/2,100); a.plot(np.cos(t),np.sin(t),'c--',lw=.7); a.plot(.3*np.cos(t),.3*np.sin(t),'c:',lw=.7); a.set_title('R=%d, rate %.3f c/R at beat %.2f c/R'%(R,lam[k].real*R,abs(lam[k].imag)*R))
    # share of |phi|^2 within 8 deg of an axis, of the diagonal
    X,Y=np.meshgrid(np.arange(n)+.5,np.arange(n)+.5,indexing='ij'); th=np.degrees(np.arctan2(Y,X)); W=abs(ph)**2; ins=(np.hypot(X,Y)<R)
    print('   share inside the edge %.2f; of that within 5 deg of an axis %.2f, within 5 deg of a diagonal %.2f (even spread: 0.11, 0.11)'%(W[ins].sum()/W.sum(),W[ins&((th<5)|(th>85))].sum()/W[ins].sum(),W[ins&(abs(th-45)<5)].sum()/W[ins].sum()))
plt.tight_layout(); plt.savefig('out/look1.png',dpi=60)
