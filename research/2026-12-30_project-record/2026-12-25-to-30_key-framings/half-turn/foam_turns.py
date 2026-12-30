"""Own check, second part: what turns do filled levels choose on a foam without a pattern, one plain state a voxel?
Descent: for a given filling, turn every wall so that its hop is worth the most; fill again; repeat. The energy can only fall."""
import sys,math,itertools,os
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,'/home/user/work')
import numpy as np
from scipy.spatial import Voronoi,ConvexHull
from foam_light_waves import build
def lloyd(p,steps):
    n=len(p); sh=np.array(list(itertools.product((-1,0,1),repeat=3)),float); sh=sh[np.argsort((sh**2).sum(1),kind='stable')]
    for _ in range(steps):
        V=Voronoi(np.concatenate([p+s for s in sh])); q=np.empty_like(p)
        for i in range(n):
            v=V.vertices[V.regions[V.point_region[i]]]; h=ConvexHull(v); c0=v.mean(0); vol=0; m=np.zeros(3)
            for f in h.simplices:
                a,b,c=v[f]-c0; w=abs(np.dot(a,np.cross(b,c)))/6; vol+=w; m+=w*(a+b+c)/4
            q[i]=c0+m/vol
        p=q%1
    return p
def foam(n,seed):
    rng=np.random.default_rng(seed); p=lloyd(rng.random((n,3)),3); A=np.eye(3)
    tets,s1,s2,pos=build(p,A); E=sorted(s1); L=np.array([np.linalg.norm(pos(b)-pos(a)) for a,b in E]); ar=np.array([s1[e] for e in E])*L
    return p,E,ar/ar.mean(),sorted(s2),L,tets
def run(n,seed,starts,mode):
    p,E,t,T,L,tets=foam(n,seed); ei={e:i for i,e in enumerate(E)}
    I=np.array([e[0][0] for e in E]); J=np.array([e[1][0] for e in E]); S=np.array([e[1][1] for e in E],float)
    ks=np.array(list(itertools.product((-.25,.25),repeat=3)))*2*math.pi
    kp=np.exp(1j*ks@S.T)                      # 8 x walls
    tri=np.array([[ei[(a,b)],ei[((b[0],(0,0,0)),(c[0],tuple(np.array(c[1])-np.array(b[1]))))],ei[(a,c)]] for a,b,c in T])
    def fill(h):
        H=np.zeros((8,n,n),complex)
        for q in range(8):
            np.add.at(H[q],(I,J),h*kp[q]); np.add.at(H[q],(J,I),np.conj(h*kp[q]))
        w,v=np.linalg.eigh(H); allw=np.sort(w.ravel()); m=len(allw)//2; mu=(allw[m-1]+allw[m])/2; occ=(w<mu)
        R=np.zeros(len(E),complex)
        for q in range(8):
            vo=v[q][:,occ[q]]; rho=vo@vo.conj().T; R+=np.conj(rho[J,I])*np.conj(kp[q])  # <J|rho|I>* ; weight of h
        return allw[:m].sum()/8/n, R/8, allw[m]-allw[m-1], w
    out=[]
    rng=np.random.default_rng(1000+seed)
    for st in range(starts):
        if mode=='free':
            h=-t*np.exp(2j*math.pi*rng.random(len(E)))
            e0,R,g,w=fill(h); last=e0
            for it in range(600):
                h=-t*R/np.abs(R); e,R,g,w=fill(h)
                if it>50 and last-e<1e-7: break
                last=e
        out.append((e,h,g,it))
    e,h,g,it=min(out,key=lambda x:x[0])
    turn=(np.angle(h[tri[:,0]]*h[tri[:,1]]*np.conj(h[tri[:,2]])*-1)/(2*math.pi))%1   # hops are minus t: leave out the sign once per hop (three hops, one minus)
    d=np.minimum(turn,1-turn)   # 0 none, .25 quarter, .5 half
    e_none=fill(-t.astype(complex)); 
    rnd=np.mean([fill(-t*np.exp(2j*math.pi*rng.random(len(E))))[0] for _ in range(5)])
    width=math.sqrt(2*(t**2).sum()/n)
    print(f'{n} voxels, seed {seed}: walls a voxel {2*len(E)/n:.2f}, seams a wall {3*len(T)/len(E):.2f}; best {e:.4f} (all starts {" ".join("%.4f"%o[0] for o in out)}), no turn {e_none[0]:.4f}, chance {rnd:.4f}; evenness {-2*e/width:.3f}; gap {g:.2f} hops (no turn {e_none[2]:.3f})')
    print(f'   seams within .05 of a quarter {100*np.mean(abs(d-.25)<.05):.0f} in 100, of none or half {100*np.mean((d<.05)|(d>.45)):.0f} in 100, mean {d.mean():.3f}; chance gives 20, 20, .25',flush=True)
if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),'free')
