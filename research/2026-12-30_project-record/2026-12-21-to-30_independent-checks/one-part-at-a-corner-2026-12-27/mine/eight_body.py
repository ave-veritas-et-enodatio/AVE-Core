"""Own code, after the seal. The body on its ties at corner 0 of the eight corners (flat net of four ports, eight.py), the other seven plain, ring signs best for all plain or best for one right corner.
usage: eight_body.py eta gears2 T k Jlist degrees seed"""
import time; from rotor import *; from run_star import follow, overlaps; import eight
class Among(Net):
    def __init__(s,eta,rot,g):
        e=eight.Eight(4,eta); s.rot=rot; s.D=e.D; ev=sp.diags((e.par[0]==0).astype(float)); s.port=[]; H0=sp.diags(e.P).tocsr().astype(complex)
        for l,(i,j,n) in enumerate(e.S):
            if i==0: assert abs(n-tetra[len(s.port)]).max()<1e-12; s.port.append((g[l]*e.K[l]@ev).tocsr())
            else: H0=H0+g[l]*e.K[l]
        s.H0=H0.tocsr(); s.kap=[np.eye(1)]*4; s.M=1; s.R=rot.d
if __name__=="__main__":
    eta,J2=int(sys.argv[1]),int(sys.argv[2]); T,k=map(float,sys.argv[3:5]); t0=time.time(); thirds=[turn(n,2*np.pi/3) for n in tetra]; none=[turn((0,0,1),0)]*4; e=eight.Eight(4,eta); P=list(eight.patterns(e.S,8)); best={}
    for name,R in (('plain',[]),('one right',[0])):
        e.ready(R); tab=sorted((e.level(g,1e-3),g) for g in P); best[name]=(e.level(tab[0][1]),tab[0][1]); print('eta',eta,name,'%.5f'%best[name][0],best[name][1],'%d s'%(time.time()-t0),flush=True)
    for name in best:
        g=best[name][1]; h=Among(eta,Rotor(1),g); print('signs best for',name,': corner 0 at rest %.5f, right %.5f'%(h.low(none,0,0)[0][0],h.low(thirds,0,0)[0][0]),flush=True); n=Among(eta,Rotor(J2),g)
        for J in map(float,sys.argv[5].split(',')):
            rng=np.random.default_rng(int(sys.argv[7])); start=[turn(rng.normal(size=3),np.radians(float(sys.argv[6]))) for _ in range(4)]
            E0=n.low(none,J,T)[0][0]; E,q,v,z,gm=follow(n,start,J,T,k)
            print('  J %.3f: from %.5f to %.5f, turns %s, largest overlap %.3f, gears %s, %d rounds | %d s'%(J,E0,E,np.round([np.degrees(2*np.arccos(np.clip(p[0],-1,1))) for p in q]).astype(int),abs(overlaps(q)).max(),np.round(n.gears(v),3),z,time.time()-t0),flush=True)
