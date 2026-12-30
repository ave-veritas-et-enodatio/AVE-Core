"""Own code, after the seal. The star (one corner, four plain neighbours), K kinds of particle that all turn one and the same body. At one corner any two ends count a minus, at two corners a plus.
usage: kinds_star.py K ends gears2 T k Jlist seeds degrees"""
import os,time; ETA=int(os.environ.get('ETA','1')); from rotor import *; from run_star import follow, overlaps
class Many(Net):
    def __init__(s,K,most,rot,t=.75,x=3.):
        M=4*K; N=5; s.rot=rot; q=[]                      # mode at corner i: M*i + 4*kind + (e up, e down, p up, p down)
        st={0}; new={0}; hop=[]                            # reach all states from the empty one by the moves themselves
        def bit(i,k,m): return M*i+4*k+m
        def act(v,ops):                                    # ops right to left: (bit, +1 create / -1 kill); sign: earlier modes at the same corner
            sg=1
            for b,d in reversed(ops):
                if ((v>>b)&1)==(d>0): return None,0
                c=b//M; low=(v>>(M*c))&((1<<(b-M*c))-1)
                if bin(low).count('1')&1: sg=-sg
                v^=1<<b
            return v,sg
        def moves(i,j,n):
            MM=np.tensordot(n,sig,1)@isy; L=[]
            for k in range(K):
                for m in range(4): L.append(([(bit(j,k,m),1),(bit(i,k,m),-1)],-t*(1 if m<2 else ETA)))
                for a in (0,1):
                    for b in (0,1):
                        if abs(MM[a,b])>1e-14: L+=[([(bit(i,k,a),1),(bit(j,k,2+b),1)],MM[a,b]),([(bit(j,k,a),1),(bit(i,k,2+b),1)],-MM[a,b])]
            return L+[([(b,-d) for b,d in reversed(o)],np.conj(z)) for o,z in L]
        mv=[moves(0,p+1,tetra[p]) for p in range(4)]
        while new:
            nxt=set()
            for v in new:
                for L in mv:
                    for o,_ in L:
                        w,sg=act(v,o)
                        if sg and bin(w).count('1')<=most and w not in st: nxt.add(w)
            st|=nxt; new=nxt
        st=sorted(st); ix={v:i for i,v in enumerate(st)}; s.D=len(st); s.port=[]; mask=(1<<M)-1
        for L in mv:
            r,c,z=[],[],[]
            for v in st:
                if bin(v&mask).count('1')&1: continue
                for o,a in L:
                    w,sg=act(v,o)
                    if sg and w in ix: r.append(ix[w]); c.append(ix[v]); z.append(a*sg)
            s.port.append(sp.csr_matrix((z,(r,c)),shape=(s.D,s.D),dtype=complex))
        s.H0=sp.diags([x*bin(v).count('1') for v in st]).tocsr().astype(complex); s.kap=[np.eye(1)]*4; s.M=1; s.R=rot.d
if __name__=="__main__":
    K,most,J2=map(int,sys.argv[1:4]); T,k=map(float,sys.argv[4:6]); t0=time.time(); thirds=[turn(n,2*np.pi/3) for n in tetra]; none=[turn((0,0,1),0)]*4
    h=Many(K,most,Rotor(1)); a=h.low(none,0,0)[0][0]; b=h.low(thirds,0,0)[0][0]; print(K,'kinds, at most',most,'ends, states',h.D,'plain %.5f right %.5f gain %.5f'%(a,b,a-b),'%d s'%(time.time()-t0),flush=True)
    n=Many(K,most,Rotor(J2))
    for J in map(float,sys.argv[6].split(',')):
        for seed in map(int,sys.argv[7].split(',')):
            rng=np.random.default_rng(seed); start=[turn(rng.normal(size=3),np.radians(float(sys.argv[8]))) for _ in range(4)]
            E,q,v,z,gm=follow(n,start,J,T,k); r=n.low(thirds,J,T)[0][0]+2*k
            print('T',T,'k',k,'J %.3f seed %d: %.5f (right corner %.5f, higher by %.4f), turns %s, largest overlap %.3f, gears 0, 1/2, 1, ...: %s | %d s'%(J,seed,E,r,E-r,np.round([np.degrees(2*np.arccos(np.clip(p[0],-1,1))) for p in q]).astype(int),abs(overlaps(q)).max(),np.round(n.gears(v),3),time.time()-t0),flush=True)
