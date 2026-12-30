# 1) A foam (Kelvin cells, 14 neighbors) whose voxels are plus or minus at random:
#    do the walls between unlike voxels ever end or fork, and how many separate sheets run through?
import numpy as np, itertools, sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
rng=np.random.default_rng(3)
def foam(L):
    # bcc sites: (x,y,z) all even or all odd, period 2L
    P=2*L
    pts=[(x,y,z) for x in range(P) for y in range(P) for z in range(P) if x%2==y%2==z%2]
    idx={p:i for i,p in enumerate(pts)}
    nb=[np.array(v) for v in itertools.product((-1,1),repeat=3)]+[np.array(v) for v in ((2,0,0),(-2,0,0),(0,2,0),(0,-2,0),(0,0,2),(0,0,-2))]
    pts=np.array(pts); n=len(pts)
    code=lambda q:(q%P)[:,0]*P*P+(q%P)[:,1]*P+(q%P)[:,2]
    lut=-np.ones(P**3,int); lut[code(pts)]=np.arange(n)
    N=np.stack([lut[code(pts+v)] for v in nb],1)           # n x 14 neighbors
    # walls: unordered pairs, id by (site, direction) with direction in a half set
    half=[i for i,v in enumerate(nb) if tuple(v)>(0,0,0)]
    opp=[next(j for j,w in enumerate(nb) if (w==-v).all()) for v in nb]
    wid=-np.ones((n,14),int)
    for h,i in enumerate(half):
        wid[:,i]=np.arange(n)*7+h
        wid[N[:,i],opp[i]]=np.arange(n)*7+h
    wa=np.empty(7*n,int); wb=np.empty(7*n,int)
    for h,i in enumerate(half): wa[np.arange(n)*7+h]=np.arange(n); wb[np.arange(n)*7+h]=N[:,i]
    # seams: triples of voxels that all touch each other
    seams=[]
    for i,j in itertools.combinations(range(14),2):
        d=nb[j]-nb[i]
        k=next((k for k,w in enumerate(nb) if (w==d).all()),None)
        if k is None: continue
        a=np.arange(n); b=N[:,i]; c=N[:,j]
        keep=(a<b)&(a<c)
        # 0-b wall, 0-c wall, b-c wall
        seams.append(np.stack([wid[a,i],wid[a,j],wid[b,k]],1)[keep])
    seams=np.concatenate(seams)
    return n,N,wa,wb,seams
n,N,wa,wb,seams=foam(20)
print('voxels',n,'walls a voxel',len(wa)/n,'seams a voxel',len(seams)/n)
def look(p):
    s=rng.random(n)<p                         # True = minus
    cut=s[wa]!=s[wb]                          # walls between unlike voxels
    c=cut[seams]; cnt=c.sum(1)
    ends_or_forks=np.isin(cnt,(1,3)).sum()
    two=seams[cnt==2]; cc=c[cnt==2]
    pair=np.sort(np.where(cc,two,-1),1)[:,1:]
    W=len(wa); g=coo_matrix((np.ones(len(pair)),(pair[:,0],pair[:,1])),shape=(W,W))
    _,lab=connected_components(g,directed=False)
    sizes=np.sort(np.bincount(lab[cut]))[::-1]
    same=s[wa]&s[wb]
    gg=coo_matrix((np.ones(same.sum()),(wa[same],wb[same])),shape=(n,n)); _,l2=connected_components(gg,directed=False)
    big=np.bincount(l2[s]).max()/max(1,s.sum())
    return ends_or_forks,cut.sum(),sizes[:3],big
for p in (0.10,0.14,0.16,0.18,0.20,0.25,0.5):
    e,tot,sz,big=look(p)
    print(f'minus share {p:.2f}: seams where a wall ends or forks {e}, largest sheet has {sz[0]/tot:.3f} of all plus|minus walls, next {(sz[1]/tot if len(sz)>1 else 0):.4f}; largest minus lump holds {big:.2f} of the minus voxels')
