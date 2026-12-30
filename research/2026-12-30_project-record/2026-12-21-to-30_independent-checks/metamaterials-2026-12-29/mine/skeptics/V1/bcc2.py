import sys; sys.path.insert(0,'/home/user/audit61/sk/V1')
import numpy as np, itertools as it
from bcc import *
A,B=-6.,3.; a,b=1.,-.25
def slabmany(K,m,g,N):
    X=K/2; s,c=np.sin(X),np.cos(X); n=len(K)
    vv=np.stack([s[:,i]*(a*c[:,(i+1)%3]*c[:,(i+2)%3]+2*b*c[:,i]) for i in range(3)],1)
    M=m+A*np.prod(c,1)+B*np.cos(K).sum(1)/3+g*np.sin(K@T.T).sum(1)/4
    H=np.zeros((n,4*N,4*N),complex); on=sum(vv[:,i,None,None]*G[i] for i in range(3))+M[:,None,None]*G[4]
    hop=.5*G[4]+G[3]/2j
    for i in range(N):
        H[:,4*i:4*i+4,4*i:4*i+4]=on
        if i+1<N: H[:,4*i:4*i+4,4*i+4:4*i+8]=hop; H[:,4*i+4:4*i+8,4*i:4*i+4]=hop.conj().T
    e=np.linalg.eigvalsh(H); return e[:,2*N]
# 1. slab, whole zone: where are the lowest levels? grid of 24^3 points of the zone, holds Gamma, H, N, P, P'
n=24; F=np.array(list(it.product(range(n),repeat=3)))/n; K=F@B1
for m,g in ((3.5,0.),(3.5,.3),(3.25,0.),(-9.,0.)):
    e=np.concatenate([slabmany(k,m,g,12) for k in np.array_split(K,60)])
    low=np.where(e<.12)[0]
    print('m=%.2f g=%.1f: %d zone points with level under .12:'%(m,g,len(low)),[(names.get(canon(K[i]),np.round(F[i],2).tolist()),'%.1e'%e[i]) for i in low][:12],'next lowest %.3f'%np.sort(e)[len(low)])
# 2. second count, no zeros used: the whole number of the bulk (degree of the map from the 4-torus to the 4-sphere)
def chern(m,g,n=28,n4=28):
    f=(np.arange(n)+.5)/n; tot=0
    k4=(np.arange(n4)+.5)/n4*2*np.pi
    Kf=np.array(list(it.product(f,f,f)))@B1; e=1e-5
    def D3(K):
        X=K/2; s,c=np.sin(X),np.cos(X)
        vv=[s[:,i]*(a*c[:,(i+1)%3]*c[:,(i+2)%3]+2*b*c[:,i]) for i in range(3)]
        return np.stack(vv+[0*s[:,0],m+A*np.prod(c,1)+B*np.cos(K).sum(1)/3+g*np.sin(K@T.T).sum(1)/4],1)
    d0=D3(Kf); dd=[(D3(Kf+e*u)-D3(Kf-e*u))/(2*e) for u in np.eye(3)]
    for q in k4:
        d=d0.copy(); d[:,3]+=np.sin(q); d[:,4]+=np.cos(q)
        z=np.zeros_like(d); z[:,3]=np.cos(q); z[:,4]=-np.sin(q)
        tot+=(np.linalg.det(np.stack([d]+dd+[z],1))/np.linalg.norm(d,axis=1)**5).sum()
    vol=abs(np.linalg.det(B1))
    return tot*vol/n**3*2*np.pi/n4/(8*np.pi**2/3)
for m,g in ((3.5,0.),(3.5,.3),(-9.,0.),(1.,0.),(6.,0.)): print('whole number of the bulk m=%.1f g=%.1f: %.3f'%(m,g,chern(m,g,36,36)))
# 3. which turns of the cube keep P
rot=[]
for p in it.permutations(range(3)):
    for s in it.product((1,-1),repeat=3):
        R=np.zeros((3,3)); 
        for i in range(3): R[i,p[i]]=s[i]
        if round(np.linalg.det(R))==1: rot.append(R)
keep=[R for R in rot if canon(R@P)==canon(P)]; sw=[R for R in rot if canon(R@P)==canon(-P)]
print('turns of the cube: %d, keep each corner: %d, swap the two corners: %d'%(len(rot),len(keep),len(sw)))
# invariant symmetric tensors (pace squared) and invariant 3x3 (k with spin) under those 12
Pm=sum(np.kron(R,R) for R in keep)/len(keep); print('free 3x3 matrices left by the 12 turns: %d (1 = even pace only)'%round(np.trace(Pm)))
Pm=np.zeros((27,27)); 
for R in keep: Pm+=np.kron(np.kron(R,R),R)/12
print('free second-order terms k k spin left: %d'%round(np.trace(Pm)))
# are scalars r and vector v covariant under the 12, g on, also under the 24?
rng=np.random.default_rng(0); k=rng.uniform(-6,6,3)
print('vector and scalar follow the 12 turns: %.1e'%max(max(abs(v(R@k,a,b)-R@v(k,a,b)).max(),abs(r(R@k,A,B,.3)-r(k,A,B,.3))) for R in keep),' scalar with g under the other 12: %.2f'%max(abs(r(R@k,A,B,.3)-r(k,A,B,.3)) for R in sw))
# 4. skew at the next order near P and near the centre
for nme,k0 in (('centre',np.zeros(3)),('corner P',P),("corner P'",-P)):
    for q in (1e-2,1e-3):
        dirs={'(111)':np.ones(3),'(-1-1-1)':-np.ones(3),'(100)':np.array([1,0,0.])}
        pc={d:np.linalg.norm(v(k0+q*u/np.linalg.norm(u),a,b))/q for d,u in dirs.items()}
        print('  %s turn %.0e: pace'%(nme,q),{d:'%.6f'%x for d,x in pc.items()},'difference/pace/turn %.3f'%((pc['(111)']-pc['(-1-1-1)'])/pc['(100)']/q))
