"""Own quick check: is Kelvin's foam (14 walls) or the foam with 12 walls lower, for 12 light-like kinds, 4 plain ones and 24 filled electron-like kinds?
Levels only, standing nets. One voxel of room 1 per place; beats. Light: capacitor on each wall (area over gap), coil round each seam (length over area).
Electron-like: step over a wall = its area over the room, tie r by area.  Stretch s along one cube edge, room kept: s=1 Kelvin, s=2^(1/3)=1.26 twelve walls
(taken a hair before, with the two walls that vanish left out)."""
import numpy as np, itertools, sys
from scipy.spatial import Delaunay
from scipy.linalg import eigh
def build(pts,A):
    n=len(pts); sh=np.array(list(itertools.product((-1,0,1),repeat=3)))
    P=np.concatenate([pts+s for s in sh]); idx=[(i,tuple(s)) for s in sh for i in range(n)]
    X=P@A; D=Delaunay(X)
    def canon(vs):
        vs=sorted(vs,key=lambda v:(v[0],v[1])); s0=np.array(vs[0][1]); return tuple((v[0],tuple(np.array(v[1])-s0)) for v in vs)
    tets={}
    for t in D.simplices:
        c=X[t].mean(0)@np.linalg.inv(A)
        if np.all(c>-1e-9) and np.all(c<1-1e-9):
            tets[canon([idx[j] for j in t])]=1
    pos=lambda v:(pts[v[0]]+np.array(v[1]))@A
    edges={};tris={};corners=list(tets)
    ccs=[]
    def cc(vs):
        p=np.array([pos(v) for v in vs]); M=2*(p[1:]-p[0]); b=(p[1:]**2).sum(1)-(p[0]**2).sum(); return np.linalg.solve(M,b)
    star2={};star1={}
    for t in corners:
        c3=cc(t); 
        for f in itertools.combinations(t,3):
            p=np.array([pos(v) for v in f]); a=p[1]-p[0]; b=p[2]-p[0]; nrm=np.cross(a,b); area=np.linalg.norm(nrm)/2
            c2=p[0]+(np.dot(b,b)*np.cross(np.cross(a,b),a)+np.dot(a,a)*np.cross(b,np.cross(a,b)))/(2*np.dot(nrm,nrm))
            o=[v for v in t if v not in f][0]; u=nrm/np.linalg.norm(nrm); u*=np.sign(np.dot(u,pos(o)-p[0]))
            h=np.dot(c3-c2,u); k=canon(f); star2[k]=star2.get(k,0)+h/area
            for e in itertools.combinations(f,2):
                q=np.array([pos(v) for v in e]); L=np.linalg.norm(q[1]-q[0]); c1=q.mean(0)
                w=[v for v in f if v not in e][0]; d=pos(w)-c1; d-=np.dot(d,(q[1]-q[0])/L)*(q[1]-q[0])/L; d/=np.linalg.norm(d)
                h2=np.dot(c2-c1,d); k1=canon(e); star1[k1]=star1.get(k1,0)+0.5*h*h2/L
    return corners,star1,star2,pos
def cell(s):
    a=2**(1/3); return np.array([[0,0,0],[.5,.5,.5]]), np.diag([a/np.sqrt(s),a/np.sqrt(s),a*s])
def light_and_plain(s,N):
    pts,A=cell(s); corners,s1,s2,pos=build(pts,A); n=len(pts)
    E=[e for e in sorted(s1) if abs(s1[e])>1e-6]; T=[t for t in sorted(s2) if abs(s2[t])>1e-3]; ei={e:i for i,e in enumerate(E)}
    M1=np.array([s1[e] for e in E]); M2=np.array([s2[t] for t in T])
    B=2*np.pi*np.linalg.inv(A).T; g=(np.arange(N)+.5)/N-.5; L=P=0.; cnt=0
    for x in g:
        for y in g:
            for z in g:
                k=np.array([x,y,z])@B; ph=lambda t:np.exp(1j*np.dot(np.array(t)@A,k))
                d0=np.zeros((len(E),n),complex)
                for i,e in enumerate(E): d0[i,e[0][0]]-=1; d0[i,e[1][0]]+=ph(e[1][1])
                d1=np.zeros((len(T),len(E)),complex); ok=True
                for i,t in enumerate(T):
                    for (a,b),sg in (((0,1),1),((1,2),1),((0,2),-1)):
                        s0=np.array(t[a][1]); e=((t[a][0],(0,0,0)),(t[b][0],tuple(np.array(t[b][1])-s0)))
                        if e in ei: d1[i,ei[e]]+=sg*ph(s0)
                        else:
                            s0=np.array(t[b][1]); e=((t[b][0],(0,0,0)),(t[a][0],tuple(np.array(t[a][1])-s0)))
                            if e in ei: d1[i,ei[e]]-=sg*ph(s0)
                w2=eigh(d1.conj().T@(M2[:,None]*d1),np.diag(M1),eigvals_only=True); L+=.5*np.sqrt(np.clip(w2,0,None)).sum()/n
                wp=np.linalg.eigvalsh(d0.conj().T@(M1[:,None]*d0)); P+=.5*np.sqrt(np.clip(wp,0,None)).sum()/n; cnt+=1
    return L/cnt,P/cnt,len(E)/n*2,len(T)/n
def seas(s,r,N,gap=False):
    pts,A=cell(s); _,s1,_,pos=build(pts,A)
    # wall areas = star1*gap, for one voxel of the two (alike): steps from voxel 0
    st={}
    for e,v in s1.items():
        if abs(v)<1e-6: continue
        d=pos(e[1])-pos(e[0]); g=np.linalg.norm(d); st[tuple(np.round(d,9))]=st.get(tuple(np.round(d,9)),0)+v*g/len(pts)
    D=np.array(list(st)); S=np.array(list(st.values())); g=np.linalg.norm(D,axis=1)
    B=2*np.pi*np.linalg.inv(np.array([A[0],A[1],(A[0]+A[1]+A[2])/2])).T; q=(np.arange(N)+.5)/N-.5
    K=np.stack(np.meshgrid(q,q,q,indexing='ij'),-1).reshape(-1,3)@B; f=K@D.T
    a=(np.sin(f)*S)@(D/g[:,None]); W=S/g if gap else S
    b=r*((1-np.cos(f))*W).sum(1)
    return -2*np.sqrt((a**2).sum(1)+b**2).mean(), S.sum()*2, D.shape[0]*2
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 6
    base=None
    for s in (1.0,1.2,1.222,2**(1/3)-1e-5):
        L,P,wl,tr=light_and_plain(s,N)
        row=[]
        for r,gap in ((.30,0),(.50,0),(.812,0),(.30,1),(.50,1),(.70,1)): row.append(24*seas(s,r,24,gap)[0])
        tot=[12*L+4*P+x for x in row]
        if base is None: base=(12*L+4*P,tot)
        print(f"stretch {s:.4f}: walls {wl:.0f}, light {L:.3f}, plain {P:.3f} a voxel; 12 and 4 together {12*L+4*P:.1f} ({12*L+4*P-base[0]:+.1f}); with the 24, less Kelvin's:",' '.join(f"{t-u:+.1f}" for t,u in zip(tot,base[1])),f' wall in all {seas(s,.3,4)[1]:.4f}',' seas a kind',' '.join(f"{x/24:.3f}" for x in row),flush=True)
