"""Weaire and Phelan's foam, own construction: cells round the A15 points (Voronoi, straight seams), 46 corners, 92 seams, 54 walls a box (48 with five sides, 6 with six). Exclusion exact over many wave vectors."""
import numpy as np, itertools
from scipy.spatial import Voronoi
from ed import sig, isy
P=np.array([[0,0,0],[.5,.5,.5],[.25,.5,0],[.75,.5,0],[0,.25,.5],[0,.75,.5],[.5,0,.25],[.5,0,.75]])
def foam(P=P):
    sh=np.array(list(itertools.product((-2,-1,0,1,2),repeat=3))); X=(P[None]+sh[:,None]).reshape(-1,3); vo=Voronoi(X); key=lambda v: tuple(np.round(np.mod(v+1e-7,1),5)); ids={}; pos=[]
    seams={}; walls=0; sides=[]
    def cid(v):
        k=key(v)
        if k not in ids: ids[k]=len(ids); pos.append(np.mod(v+1e-7,1)-1e-7)
        return ids[k],np.round(v-pos[ids[k]]).astype(int)
    for (a,b),r in zip(vo.ridge_points,vo.ridge_vertices):
        if -1 in r: continue
        V=vo.vertices[r]; m=V.mean(0)
        if not np.all((m>=-1e-6)&(m<1-1e-6)): continue
        sides.append(len(r))
        for p,q in zip(V,np.roll(V,-1,0)):
            (i,ci),(j,cj)=cid(p),cid(q)
            if (i,*ci)>(j,*cj): i,j,ci,cj,p,q=j,i,cj,ci,q,p
            e=(i,j,*(cj-ci)); f=(j,i,*(ci-cj))
            if f in seams or e in seams: continue
            seams[e]=(q-p)
    return np.array(pos),seams,sides
def level(pos,S,x,t,eta,nk=4,shift=.5,sg=None):
    N=len(pos); tot=0; gap=9; g=(np.arange(nk)+shift)/nk*2*np.pi
    for k in itertools.product(g,repeat=3):
        h=np.zeros((4*N,4*N),complex)
        for q,((i,j,*c),d) in enumerate(S.items()):
            n=d/np.linalg.norm(d); M=np.tensordot(n,sig,1)@isy; b=np.zeros((4,4),complex); b[:2,:2]=-t*np.eye(2); b[2:,2:]=eta*t*np.eye(2); b[:2,2:]=M; b[2:,:2]=(-M).conj().T
            b=b*np.exp(1j*np.dot(k,c))*(1 if sg is None else sg[q]); h[4*i:4*i+4,4*j:4*j+4]+=b; h[4*j:4*j+4,4*i:4*i+4]+=b.conj().T
        for i in range(N): h[4*i:4*i+4,4*i:4*i+4]+=np.diag([x,x,-x,-x])
        w=np.linalg.eigvalsh(h); tot+=(w[w<0].sum()+2*x*N)/N; gap=min(gap,np.abs(w).min())
    return tot/nk**3,gap
if __name__=="__main__":
    pos,S,sides=foam(); deg=np.zeros(len(pos),int); 
    for (i,j,*c) in S: deg[i]+=1; deg[j]+=1
    ang=[]; nb=[[] for _ in pos]
    for (i,j,*c),d in S.items(): n=d/np.linalg.norm(d); nb[i].append(n); nb[j].append(-n)
    ang=np.degrees([np.arccos(a@b) for v in nb for a,b in itertools.combinations(v,2)])
    print("corners",len(pos),"seams",len(S),"walls by sides",{k:sides.count(k) for k in set(sides)},"seams a corner",set(deg.tolist()),"angles %.1f to %.1f, spread %.1f"%(ang.min(),ang.max(),ang.std()))
    for x in (3.,6.):
        for eta in (1,-1):
            print("x",x,"eta",eta,*["mesh %d: %.5f gap %.3f |"%((n,)+level(pos,S,x,.75,eta,n)) for n in (1,2,3)],flush=True)
