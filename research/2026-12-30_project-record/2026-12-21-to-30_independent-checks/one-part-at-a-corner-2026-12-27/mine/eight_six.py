"""Own code, after the seal. Eight corners, flat net of four ports, up to six ends at once: the body on its ties at corner 0 among plain or among right corners.
usage: eight_six.py others(plain|right) most eta gears2 T k Jlist degrees seed"""
import time; from rotor import *; from run_star import follow, overlaps; import eight
SIGNS={'plain':(1,1,1,1,1,1,-1,-1,1,-1,1,-1,1,-1,-1,1)}          # best for all plain at eta -1 (eight.py), the same class as the best for one right corner
class Six(Net):
    def __init__(s,others,most,eta,rot,g,chir=1):
        N,S=eight.cube(); w=eight.W8(N,*((1,-1,-1) if others=='plain' else (-1,-1,-1)),eta,most); s.rot=rot; s.D=w.D; par=sum((w.st>>m)&1 for m in range(4))&1; ev=sp.diags((par==0).astype(float)); s.port=[]; H0=sp.diags(3.*w.num).tocsr().astype(complex)
        for l,(i,j,n) in enumerate(S):
            K=g[l]*w.seam(i,j,n,.75).tocsr()
            if i==0: s.port.append((K@ev).tocsr())
            else: H0=H0+K
        s.H0=H0.tocsr(); s.kap=[np.eye(1)]*4 if others=='plain' else [Q4[0]]+[chir*Q4[k].conj() if k==3 else Q4[k].conj() for k in (1,2,3)]; s.M=len(s.kap[0]); s.R=s.M*rot.d
def bdg(g,eta,t=.75,x=3.):
    N,S=eight.cube(); H=np.zeros((32,32),complex)
    for c in range(8): H[4*c:4*c+4,4*c:4*c+4]=np.diag([x,x,-x,-x])
    for l,(a,b,n) in enumerate(S):
        V=np.zeros((4,4),complex); M=np.tensordot(n,sig,1)@isy; V[:2,2:]=M; V[2:,:2]=-M.conj().T; V[:2,:2]=-t*np.eye(2); V[2:,2:]=eta*t*np.eye(2); V=V*g[l]; H[4*a:4*a+4,4*b:4*b+4]+=V; H[4*b:4*b+4,4*a:4*a+4]+=V.conj().T
    e=np.linalg.eigvalsh(H); return e[:16].sum()+2*8*x
if __name__=="__main__":
    others,most,eta,J2=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); T,k=map(float,sys.argv[5:7]); t0=time.time(); thirds=[turn(n,2*np.pi/3) for n in tetra]; none=[turn((0,0,1),0)]*4; chir=1
    if others=='plain': g=SIGNS['plain']
    else:
        N,S=eight.cube(); tab=sorted((bdg(g,eta),g) for g in eight.patterns(S,8)); g=tab[0][1]; print('all right, every number of ends %.5f, next %.5f'%(tab[0][0],[e for e,_ in tab if e>tab[0][0]+1e-6][0]),flush=True)
        W=Six(others,4,eta,Rotor(0),g); ex=low(sp.csr_matrix(W.H0+sum(p+p.getH() for p in W.port)),1,tol=1e-7)[0]; print('at most 4 ends, all right %.5f'%ex,flush=True)
        for chir in (1,-1):
            h=Six(others,4,eta,Rotor(1),g,chir); a=h.low(thirds,0,0)[0][0]; r=h.low(none,0,0)[0][0]; print('at most 4 ends, chir',chir,'thirds %.5f rest %.5f'%(a,r),flush=True)
            if abs(a-ex)<1e-4: break
    n=Six(others,most,eta,Rotor(J2),g,chir); print(others,'at most',most,'ends, eta',eta,'states',n.D*n.R,'%d s'%(time.time()-t0),flush=True)
    for J in map(float,sys.argv[7].split(',')):
        rng=np.random.default_rng(int(sys.argv[9])); start=[turn(rng.normal(size=3),np.radians(float(sys.argv[8]))) for _ in range(4)]
        a,_=n.low(none,J,T,tol=1e-5); b,V=n.low(thirds,J,T,tol=1e-5); print('  J %.3f at rest %.5f, right corner %.5f %d s'%(J,a[0],b[0]+2*k,time.time()-t0),flush=True)
        E,q,v,z,gm=follow(n,start,J,T,k,say=5); print('  J %.3f ends at %.5f, turns %s, largest overlap %.3f, gears %s, %d rounds | %d s'%(J,E,np.round([np.degrees(2*np.arccos(np.clip(p[0],-1,1))) for p in q]).astype(int),abs(overlaps(q)).max(),np.round(n.gears(v),3),z,time.time()-t0),flush=True)
