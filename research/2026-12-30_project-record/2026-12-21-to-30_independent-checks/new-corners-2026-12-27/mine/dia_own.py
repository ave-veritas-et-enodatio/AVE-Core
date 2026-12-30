# own check of what the signs of the rings are worth on a net of four ports without doubled seams (diamond, 128 and 250 corners), exclusion = free ends in a background of signs
import numpy as np,itertools,sys
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); D=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5
def net(L):   # fcc cells L^3, two corners each; closed on itself
    idx={}; 
    for c in itertools.product(range(L),repeat=3): idx[c]=len(idx)
    M=len(idx); seams=[]
    for c in idx:
        for a in range(4):
            e=[0,0,0]
            if a: e[a-1]=1
            d=tuple((c[i]-e[i])%L for i in range(3)); seams.append((idx[c],M+idx[d],a))
    return 2*M,seams
def level(N,seams,s,x,t,eta,tw=None):
    H=np.zeros((4*N,4*N),complex)
    for k,(i,j,a) in enumerate(seams):
        n=np.einsum('i,ijk',D[a],S); g=s[k]
        H[2*i:2*i+2,2*j:2*j+2]+=t*g*np.eye(2); 
        H[2*(N+i):2*(N+i)+2,2*(N+j):2*(N+j)+2]+=eta*t*g*np.eye(2)
        H[2*i:2*i+2,2*(N+j):2*(N+j)+2]+=g*n; H[2*(N+i):2*(N+i)+2,2*j:2*j+2]+=g*n   # upper j, lower i: n turns over; herm. part added below
    # hermitian; sign of the second pair block fixed by n -> -n
    for k,(i,j,a) in enumerate(seams):
        n=np.einsum('i,ijk',D[a],S); g=s[k]; H[2*(N+i):2*(N+i)+2,2*j:2*j+2]-=2*g*n
    H=H+H.conj().T
    H[np.arange(2*N),np.arange(2*N)]+=x; H[np.arange(2*N,4*N),np.arange(2*N,4*N)]-=x
    w=np.linalg.eigvalsh(H); return w[w<0].sum()/N+2*x, w[w>0].min()
rng=np.random.default_rng(5); L=int(sys.argv[1]); N,seams=net(L)
for x in (3.,6.):
    for eta in (1,-1):
        u,g=level(N,seams,np.ones(len(seams)),x,.75,eta)
        r=[level(N,seams,rng.choice([-1,1],len(seams)),x,.75,eta) for _ in range(6)]
        s=np.ones(len(seams)); s[0]=-1; o,_=level(N,seams,s,x,.75,eta)
        print("corners %d x %.0f eta %+d uniform %.6f (gap %.3f) random %.6f +- %.6f (gap %.2f) one seam turned costs %.4f"%(N,x,eta,u,g,np.mean([a for a,_ in r]),np.std([a for a,_ in r]),np.mean([b for _,b in r]),(o-u)*N),flush=True)
