# Q5: net count of hands at each gap for rules U(k); and that any pump made of finite hermitian H(k,t) winds nought times.
import numpy as np, itertools
from scipy.linalg import expm
pi=np.pi
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]; I2=np.eye(2)
# (a) the work's rule: hands by hand: at a corner with j turns the hand is (-1)^j, times sign(n0) twice = +1
for m in (-2.0,2.0,0.5,-0.5):
    z={+1:[],-1:[]}
    for p in itertools.product((0,1),repeat=3):
        n0=m+sum(1-2*q for q in p); dn=np.prod([1-2*q for q in p])
        # U = sgn(n0)(1 + i dn.sigma/|n0| sgn(n0)): hand = sgn(n0)^3 * dn
        z[int(np.sign(n0))].append(int(np.sign(n0)*dn))
    print("m=%+.1f: at beat nought %s net %+d ; at half the beat %s net %+d"%(m,z[1],sum(z[1]),z[-1],sum(z[-1])))
# (b) W3 by an integral with exact derivatives by spectral differences on the grid (needs smooth U)
def W3(U):
    n=U.shape[0]; q=np.fft.fftfreq(n)*n; Ud=np.conj(np.swapaxes(U,-1,-2)); A=[]
    for ax in range(3):
        sh=[1]*5; sh[ax]=n; A.append(Ud@np.fft.ifft(1j*q.reshape(sh)*np.fft.fft(U,axis=ax),axis=ax))
    t=np.einsum('...ij,...jk,...ki->...',A[0],A[1],A[2])-np.einsum('...ij,...jk,...ki->...',A[0],A[2],A[1])
    return (3*t).sum()*(2*pi/n)**3/(24*pi**2)
n=32; q=np.arange(n)*2*pi/n; k=np.stack(np.meshgrid(q,q,q,indexing='ij'),-1)
def rule(m):
    n0=m+np.cos(k).sum(-1); v=np.sin(k); N=np.sqrt(n0**2+(v**2).sum(-1))
    return (n0[...,None,None]*I2+1j*sum(v[...,i,None,None]*S[i] for i in range(3)))/N[...,None,None]
print("work's rule m=-2: winding %s ; with an overall phase exp(i sin k1): %s"%(np.round(W3(rule(-2.)),4),np.round(W3(rule(-2.)*np.exp(1j*np.sin(k[...,0]))[...,None,None]),4)))
rng=np.random.default_rng(3)
def randH(L):
    H=np.zeros(k.shape[:3]+(L,L),complex)
    for R in itertools.product((-1,0,1),repeat=3):
        if R<(0,0,0): continue
        T=(rng.normal(size=(L,L))+1j*rng.normal(size=(L,L)))*0.12; ph=np.exp(1j*(k@np.array(R)))[...,None,None]
        H=H+ph*T+np.conj(ph)*T.conj().T
    return H
def ex(H,t):
    e,v=np.linalg.eigh(H); return (v*np.exp(-1j*e*t)[...,None,:])@np.conj(np.swapaxes(v,-1,-2))
for L in (2,3,4):
    U=np.broadcast_to(np.eye(L,dtype=complex),k.shape[:3]+(L,L))
    for j in range(3): U=ex(randH(L),1.0)@U
    e=np.angle(np.linalg.eigvals(U[::4,::4,::4])); print("pump of 3 random kicks, %d levels a place: winding %s, levels go all round the pump's beat: %s"%(L,np.round(W3(U),5),(e.min()<-3 and e.max()>3)))
# (c) low part winds +1, high part must wind -1: block U = diag(u,u^dagger) is a smooth pump: exp(-iH) with u u^dagger trick (Whitehead): product of 4 finite kicks
u=rule(-2.); ud=np.conj(np.swapaxes(u,-1,-2)); Z=np.zeros_like(u)
B=lambda a,b,c,d: np.concatenate([np.concatenate([a,b],-1),np.concatenate([c,d],-1)],-2)
W=B(u,Z,Z,ud); print("four levels, diag(u, u^-1): whole %s, low part %s, high part %s"%(np.round(W3(W),4),np.round(W3(u),4),np.round(W3(ud),4)))
