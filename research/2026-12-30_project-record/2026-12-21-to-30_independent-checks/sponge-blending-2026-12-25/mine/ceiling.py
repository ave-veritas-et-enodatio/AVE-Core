# Two ceilings of the motor view on the sponge, 25 Dec 2026. (a) zero waves: hand c, speed al, law al=(2+c)/3. (b) give it a weight (offset d) and motion k, diagonalize the full block near 0
import numpy as np, sys
from share import *
from scipy.sparse.linalg import LinearOperator, lobpcg
import share
def run(name,x,n,k,d):
    S,s=pattern(name,n); M0=x/s; N=n**3; T=S+d
    q=2*np.pi*np.fft.fftfreq(n,1/n); K=np.stack(np.meshgrid(q,q,q,indexing='ij'))+np.array(k,float).reshape(3,1,1,1)
    def H(v):
        v=v.reshape(4,n,n,n); F=np.fft.fftn(v,axes=(1,2,3)); o=0
        for a in range(3): o=o+np.einsum('ij,jxyz->ixyz',AL[a],K[a]*F)
        return (np.fft.ifftn(o,axes=(1,2,3))+M0*T*np.einsum('ij,jxyz->ixyz',BE,v)).ravel()
    M=lambda V:np.stack([H(H(V[:,i])) for i in range(V.shape[1])],1)
    A=LinearOperator((4*N,4*N),matvec=lambda v:H(H(v.ravel())),matmat=M,dtype=complex)
    den=1/((K**2).sum(0)+M0**2+1)
    pre=lambda v: np.fft.ifftn(den*np.fft.fftn(v.reshape(4,n,n,n),axes=(1,2,3)),axes=(1,2,3)).ravel()
    Mp=LinearOperator((4*N,4*N),matvec=lambda v:pre(v.ravel()),matmat=lambda V:np.stack([pre(V[:,i]) for i in range(V.shape[1])],1),dtype=complex)
    rng=np.random.default_rng(1); m=8; X0=.01*(rng.normal(size=(4*N,m))+1j*rng.normal(size=(4*N,m)))
    for i in range(4): X0[i*N:(i+1)*N,i]+=1
    w,V=lobpcg(A,X0,M=Mp,largest=False,tol=1e-6,maxiter=300)
    Z,_=np.linalg.qr(V[:,np.argsort(w)[:4]]); h=Z.conj().T@np.stack([H(Z[:,i]) for i in range(4)],1); e,U=np.linalg.eigh((h+h.conj().T)/2); Z=Z@U
    g=np.concatenate([Z[:2*N],-Z[2*N:]]); az=np.stack([np.einsum('ij,jx->ix',AL[2],Z[:,i].reshape(4,N)).ravel() for i in range(4)],1); sz_=np.stack([np.einsum('ij,jx->ix',np.kron(s0,sz),Z[:,i].reshape(4,N)).ravel() for i in range(4)],1)
    P=slice(2,4); # two positive waves; split by helicity (motion along z): diagonalize spin
    sp=Z[:,P].conj().T@sz_[:,P]; _,W=np.linalg.eigh(sp); Y=Z[:,P]@W
    ex=lambda B: np.real(np.diag(W.conj().T@(Z[:,P].conj().T@B[:,P])@W))
    return e,ex(g),ex(az)
db=lambda r:10*np.log10((1+r)/(1-r))
import warnings; warnings.filterwarnings('ignore')
for name,x in (('D',2.),('cube',2.)):
    n=15
    e0,c0,a0=run(name,x,n,(0,0,1e-3),0)
    c,al=abs(c0).max(),abs(a0).max()
    print(name,x,'zero wave: hand',round(c,5),'speed',round(al,5),'E/k',round(e0[3]/1e-3,5),'(2+c)/3',round((2+c)/3,5),'dB hand',round(db(c),2),'dB speed',round(db(al),2),flush=True)
    em,_,_=run(name,x,n,(0,0,0),.002); off=0
    mean=pattern(name,n)[0].mean()
    for kk in (.02,.1,.5):
        e,cc,aa=run(name,x,n,(0,0,kk),-mean+.002 if False else .002)
        r=al*kk/e[3]
        print('   weight',round(em[3],5),'k',kk,'E',round(e[3],5),'own ratio al k/E',round(r,5),'own front-to-back dB',round(db(min(r,1-1e-12)),2),'true hand',np.round(cc,4),'dB',np.round(db(abs(cc)),2),'true flow',np.round(aa,4),'dB',np.round(db(abs(aa)),2),flush=True)
