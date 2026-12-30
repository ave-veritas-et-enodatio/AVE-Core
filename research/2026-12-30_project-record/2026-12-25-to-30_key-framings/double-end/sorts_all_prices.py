# The full table of the double-end model on the corners of Kelvin's foam, at rest, over ALL prices, and what comes to nought there.
# four kinds at a corner, two directions each: double end / its opposite, and a missing one of each. My own code; the terms are the ones of the note.
import numpy as np
exec(open('/mnt/project-files/key-framings/double-end/scan.py').read().split("eps=1j*sy")[0])
one=np.eye(2,dtype=complex); X=sx; Z=sz
low=np.array([[0,1],[0,0]],complex)
K=lambda *a: np.kron(np.kron(a[0],a[1]),a[2])
def sd(R): return R[0]*sx+R[1]*sy+R[2]*sz
# second neighbours: the two corners that face each other across a small wall
far=[]
for i,r in enumerate(sites):
    for d in itertools.product((0,.5,-.5),repeat=3):
        d=np.array(d)
        if abs(np.linalg.norm(d)-.5)<1e-9 and red(r+d) in key:
            far.append((i,key[red(r+d)],d))
# keep only diagonals of small walls: both ends share two neighbour corners
nb={}
for i,j,d in bonds: nb.setdefault(i,[]).append((j,d))
def shared(i,j,d): return sum(1 for (a,x) in nb[i] for (b,y) in nb[j] if a==b and np.allclose(x,d+y))
far=[b for b in far if shared(*b)==2]
def table(k,mu,S,cut,p,farpair=0.0,own=0.0):
    s,t=np.sqrt(p)*S,np.sqrt(1-p)*S
    n=6; H=np.zeros((8*n,8*n),complex)
    for i in range(n): H[8*i:8*i+8,8*i:8*i+8]+=mu*K(Z,one,one)
    A=np.zeros_like(H)
    for i,j,d in bonds:
        ph=np.exp(1j*k@d); R=d/np.linalg.norm(d)
        H[8*i:8*i+8,8*j:8*j+8]+=-ph*K(Z,one,one)
        A[8*i:8*i+8,8*j:8*j+8]+=ph*(cut*K(low,one,sd(R))+K(low,X,s*one+t*sd(R))+own*K(low,one,one))
    for i,j,d in far:
        A[8*i:8*i+8,8*j:8*j+8]+=np.exp(1j*k@d)*farpair*K(low,X,one)
    return H+A+A.conj().T
if __name__=="__main__":
    print("corners facing each other across a small wall, ways per corner:",len(far)/6)
    M=table(rng.normal(size=3),.7,.3,.5,.5); print("hermitian",np.allclose(M,M.conj().T))
    z=np.zeros(3)
    for S in (.1,.3,1.):
        for cut in (0,.5,1.):
            for p in (.5,.0946):
                mus=np.arange(-6,8.0001,.01)
                w=np.array([np.min(abs(np.linalg.eigvalsh(table(z,m,S,cut,p)))) for m in mus])
                zero=[(round(m,2),int((abs(np.linalg.eigvalsh(table(z,m,S,cut,p)))<1e-7).sum())) for m,x in zip(mus,w) if x<1e-7]
                i4=np.argmin(np.where(mus>2,w,9))
                print("strength %.1f cut %.1f plain %.2f: near price 4 least %.4f (sum of plain pairs %.4f); at nought at price/levels %s"%(S,cut,p,w[i4],4*np.sqrt(p)*S,zero))
    print("with pairs that also reach across a small wall (a tenth as strong), strength 1, cut .5:")
    for f in (0,.01,.1): 
        mus=np.arange(-1,1.0001,.002); w=min(np.min(abs(np.linalg.eigvalsh(table(z,m,1.,.5,.5,farpair=f)))) for m in mus); print("  reach",f,"least level near price 0: %.4f"%w)
