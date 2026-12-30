# own check of what the ring signs are worth on Kelvin's corners (sodalite, 12 corners a cube, straight seams), exclusion = free ends in a background of signs
import numpy as np, itertools
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def kelvin(L):
    base=[]
    for p in itertools.permutations((0,.25,.5)):
        for a,b in ((1,1),(1,-1),(-1,1),(-1,-1)):
            v=[0,0,0]; k=0
            for i in range(3):
                if p[i]==0: v[i]=0
                else: v[i]=p[i]*(a if k==0 else b); k+=1
            base.append(tuple(np.round(np.mod(v,1),6)))
    base=sorted(set(base)); idx={}; pos=[]
    for c in itertools.product(range(L),repeat=3):
        for b in base: idx[tuple(np.round(np.add(c,b),4))]=len(pos); pos.append(np.add(c,b))
    pos=np.array(pos); s=[]
    for i in range(len(pos)):
        d=pos-pos[i]; d-=L*np.round(d/L); r=np.linalg.norm(d,axis=1)
        for j in np.nonzero(abs(r-2**.5/4)<1e-6)[0]:
            if i<j: s.append((i,j,d[j]/r[j]))
    return len(pos),s
def E(N,s,g,x,t,eta,ph=1.):
    H=np.zeros((4*N,4*N),complex)
    for (i,j,n),q in zip(s,g):
        n=np.einsum('i,ijk',n,S)
        H[2*i:2*i+2,2*j:2*j+2]+=t*q*np.eye(2); H[2*(N+i):2*(N+i)+2,2*(N+j):2*(N+j)+2]+=eta*t*q*np.eye(2)
        H[2*i:2*i+2,2*(N+j):2*(N+j)+2]+=q*n; H[2*(N+i):2*(N+i)+2,2*j:2*j+2]-=q*n
    H=H+H.conj().T; H[np.arange(2*N),np.arange(2*N)]+=x; H[np.arange(2*N,4*N),np.arange(2*N,4*N)]-=x
    w=np.linalg.eigvalsh(H); return w[w<0].sum()/N+2*x,w[w>0].min()
N,s=kelvin(2); print("corners",N,"seams",len(s)); rng=np.random.default_rng(1)
for x in (3.,6.):
    for eta in (-1,1):
        u=E(N,s,np.ones(len(s)),x,.75,eta); r=[E(N,s,rng.choice([-1,1],len(s)),x,.75,eta)[0] for _ in range(5)]
        g=rng.choice([-1.,1.],len(s)); b=E(N,s,g,x,.75,eta)[0]
        for sweep in range(3):   # downhill from noise, to see whether anything lies below all plus
            ch=0
            for k in rng.permutation(len(s))[:len(s)]:
                g[k]*=-1; e=E(N,s,g,x,.75,eta)[0]
                if e<b-1e-9: b=e; ch=1
                else: g[k]*=-1
            if not ch: break
        print("x %g eta %+d all plus %.5f (gap %.3f), downhill from noise %.5f, random %.5f: worth %.4f"%(x,eta,*u,b,np.mean(r),np.mean(r)-min(b,u[0])),flush=True)
