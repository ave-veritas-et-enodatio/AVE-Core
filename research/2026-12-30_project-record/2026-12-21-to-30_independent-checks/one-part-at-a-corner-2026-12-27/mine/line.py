"""Part 5: two straight lines of wrong walls through Kelvin's foam, one kind, exact rule everywhere (free ends in a background of signs). price x, step .75, pull 1. Own code."""
import numpy as np, itertools, sys, time
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def kelvin(D):      # box of D=(Lx,Ly,Lz) cubes; seams with the box step
    base=sorted({tuple(np.round(np.mod(v,1),6)) for p in set(itertools.permutations((0,.25,.5))) for sg in itertools.product((1,-1),repeat=3) for v in [np.array(p)*sg]}); assert len(base)==12
    D=np.array(D); pos=np.array([np.add(c,b) for c in itertools.product(*map(range,D)) for b in base]); s=[]
    for i in range(len(pos)):
        for sh in itertools.product((-1,0,1),repeat=3):
            d=pos+np.array(sh)*D-pos[i]; r=np.linalg.norm(d,axis=1)
            for j in np.nonzero(abs(r-2**.5/4)<1e-6)[0]:
                if tuple(np.round(d[j],5))>(0,0,0): s.append((i,j,d[j],np.array(sh)))
    assert len(s)==2*len(pos); return pos,s
def H0(pos,s,g,x,t,k):
    N=len(pos); H=np.zeros((4*N,4*N),complex)
    for (i,j,d,sh),q in zip(s,g):
        n=np.einsum('i,ijk',d/np.linalg.norm(d),S); f=q*np.exp(1j*(k@sh))
        for A,B,M in ((i,j,t*np.eye(2)),(N+i,N+j,t*np.eye(2)*ETA),(i,N+j,n),(N+i,j,-n)): H[2*A:2*A+2,2*B:2*B+2]+=f*M
    H=H+H.conj().T; r=np.arange(2*N); H[r,r]+=x; H[r+2*N,r+2*N]-=x; return H
def E(pos,s,g,x,nk):
    e=0; gap=9; ks=list(itertools.product(*[2*np.pi*(np.arange(n)+.5)/n for n in nk]))
    for k in ks:
        w=np.linalg.eigvalsh(H0(pos,s,g,x,.75,np.array(k))); e+=w[w<0].sum(); gap=min(gap,abs(w).min())
    return e/len(ks),gap
if __name__=="__main__":
    t0=time.time()
    for ETA in (1,-1):
        for D,nk in (((1,1,1),(4,4,4)),((4,3,1),(2,2,4)),((6,4,1),(1,1,4)),((8,4,1),(1,1,4))):
            pos,s=kelvin(D); g=np.ones(len(s)); w=D[0]/2; e=.013
            # flip seams that cross the half plane y=e, 0<x<w (two lines along z at x=0 and x=w, y=0: both pass through cells and their square walls when w whole)
            h=g.copy(); Dn=np.array(D)
            for l,(i,j,d,sh) in enumerate(s):
                a=pos[i]; y0=a[1]-e; y1=y0+d[1]
                for m in (-1,0,1):
                    Y=m*D[1]
                    if (y0-Y)*(y1-Y)<0:
                        X=(a+d*(Y-y0)/d[1])[0]%D[0]
                        if 0.001<X<w: h[l]*=-1
            for x in (3.,6.):
                a,ga=E(pos,s,g,x,nk); line='eta %+d cubes %s price %g level a corner %.5f gap %.3f'%(ETA,D,x,a/len(pos)+2*x,ga)
                if D[0]>1: b,gb=E(pos,s,h,x,nk); line+=' | one line, for each cube edge: %.4f pairs (flipped %d seams, lowest state %.3f)'%((b-a)/2,int((h<0).sum()),gb)
                print(line,'%d s'%(time.time()-t0),flush=True)
