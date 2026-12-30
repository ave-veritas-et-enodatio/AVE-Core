# My own check of the simple numbers of an electron at the corners of Kelvin's foam (section 9CW, question 155).
# Corners = sodalite net; each corner touches 4 voxels; a seam has 3 voxels round it.
# H on (corner, voxel) x spin x particle/antiparticle. Units: pair amplitude 1 on a seam, seam length L=1.
import numpy as np, itertools
A=1/ (np.sqrt(2)/4)               # cube edge for seam length 1
prim=np.array([[-.5,.5,.5],[.5,-.5,.5],[.5,.5,-.5]])*A     # bcc primitive vectors
W=[]
for p in itertools.permutations((0,.25,.5)):
    for s in (1,-1):
        v=np.array([x if x!=.25 else s*.25 for x in p])%1
        if not any(np.allclose(v,w) for w in W): W.append(v)
W=np.array(W)*A                   # 12 in the cubic cell
def modprim(x):
    c=np.linalg.solve(prim.T,x); f=np.floor(c+1e-9); return x-prim.T@f, f
corners=[]
for w in W:
    y,_=modprim(w)
    if not any(np.allclose(y,c) for c in corners): corners.append(y)
corners=np.array(corners); n=len(corners); assert n==6
lat=[prim.T@np.array(t) for t in itertools.product(range(-3,4),repeat=3)]
nb=[]                              # neighbours: (index, displacement)
for i in range(n):
    l=[]
    for j in range(n):
        for t in lat:
            d=corners[j]+t-corners[i]
            if abs(np.linalg.norm(d)-1)<1e-6: l.append((j,d))
    assert len(l)==4; assert np.allclose(sum(d for _,d in l),0); nb.append(l)
# voxels round a corner: lattice points at distance sqrt(10)/2 (centres of truncated octahedra)
R=np.sqrt(10)/2
def voxels(x):
    y=[t for t in (prim.T@np.array(t) for t in itertools.product(range(-6,7),repeat=3)) if abs(np.linalg.norm(t-x)-R)<1e-6]
    assert len(y)==4; return y
vox=[voxels(corners[i]) for i in range(n)]
s0=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1.]).astype(complex)
sig=lambda v: v[0]*sx+v[1]*sy+v[2]*sz
def bare(q,r,M,p=1.):
    H=np.zeros((4*n,4*n),complex)
    for i in range(n):
        H[4*i:4*i+4,4*i:4*i+4]+=M*np.kron(sz,s0)
        for j,d in nb[i]:           # from j (at +d) to i
            H[4*i:4*i+4,4*j:4*j+4]+=np.exp(1j*q@d)*(-r*np.kron(sz,s0)-1j*p*np.kron(sx,sig(d)))
    return H
def comp(q,r,M,p=1.,own=1.,oth=1.,rw=0.,pw=0.,mode='alike'):
    """charge in one of the 4 voxels round the corner. Along with the half: matrix over the 3 voxels round the seam,
    weight own if it stays, oth if it changes, scaled so that an even spread steps with strength r. rw: steps of the charge by itself over a wall."""
    N=16*n; H=np.zeros((N,N),complex); idx=lambda i,a:4*(4*i+a)
    norm=own+2*oth
    for i in range(n):
        for a in range(4):
            H[idx(i,a):idx(i,a)+4,idx(i,a):idx(i,a)+4]+=M*np.kron(sz,s0)
            for b in range(4):
                if a!=b and rw: H[idx(i,a):idx(i,a)+4,idx(i,b):idx(i,b)+4]+=-rw*np.kron(sz,s0)
        for j,d in nb[i]:
            vj=[v+ (d+corners[i]-corners[j]) for v in vox[j]]   # voxels round the neighbour corner, in place
            for a,va in enumerate(vox[i]):
                if not any(np.allclose(va,x) for x in vj): continue      # voxel a not at this seam
                for b,vb in enumerate(vj):
                    if not any(np.allclose(vb,x) for x in vox[i]): continue
                    w=(own if np.allclose(va,vb) else oth)/norm
                    H[idx(i,a):idx(i,a)+4,idx(j,b):idx(j,b)+4]+=w*np.exp(1j*q@d)*(-r*np.kron(sz,s0)-1j*p*np.kron(sx,sig(d)))
    return H
if __name__=='__main__':
    e=lambda H: np.sort(np.abs(np.linalg.eigvalsh(H)))
    u=np.array([1.,0,0]); q=1e-4
    r=.75
    print('bare half: price 4r, nought', e(bare(0*u,r,4*r))[:5].round(6), 'speed over 4/3:', e(bare(q*u,r,4*r))[0]/q/(4/3))
    M=(4*r+np.sqrt(25*r*r-9))/3
    H=comp(0*u,r,M); assert np.allclose(H,H.conj().T)
    print('along: price',M,'levels at rest',e(H)[:6].round(6),'speed over 4/3:',e(comp(q*u,r,M))[0]/q/(4/3))
    k=1/(M+r/3); print('by hand',.75*(1-2*k*r/3+k*k/9)/(1+k*k))
