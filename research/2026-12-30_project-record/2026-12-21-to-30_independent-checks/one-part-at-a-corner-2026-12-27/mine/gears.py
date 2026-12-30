"""gain of each gear by itself against the turn of the ports (all four by the same angle about their seams), T = k = J = 0"""
import sys; from closed2 import *
class One:         # one gear, left index only
    def __init__(s,j): s.js=[j]; s.d=int(2*j+1); s.jj=np.full(s.d,j); s.S={j:Jm(j)}
    def H(s,J,T): return np.zeros((s.d,s.d),complex)
    def U(s,q):
        q=np.asarray(q)/np.linalg.norm(q); v=np.linalg.norm(q[1:]); an=2*np.arctan2(v,q[0]); n=q[1:]/v if v>1e-14 else np.array([0,0,1.])
        w,V=np.linalg.eigh(np.tensordot(n,np.array(s.S[s.js[0]]),1)); return (V*np.exp(-1j*an*w))@V.conj().T
def net(what,most,rot):
    if what=='star': return star(rot,most)
    kind,others=what.split('_')
    if others.startswith('right'): n,_=ready(kind,most,1,others); g,chir=n.g,None; return n
if __name__=="__main__":
    most=int(sys.argv[2]); what=sys.argv[1]; tab={}
    base=net(what,most,Rotor(1))
    for j in (0,.5,1,1.5,2):
        rot=One(j); base.rot=rot; base.R=base.M*rot.d; r=[]
        for a in range(0,181,15): r.append(base.low([turn(n,np.radians(a)) for n in tetra],0,0)[0][0])
        tab[j]=np.array(r); print(what,most,'gear',j,np.round(tab[j]-tab[0][0],4),flush=True)
    g=tab; print('gear 1 against 1/2: J where they cost the same, by angle',np.round((g[.5]-g[1])/(5/3),3)); print('gear 3/2 against 1/2:',np.round((g[.5]-g[1.5])/4,3)); print('gear 2 against 1/2:',np.round((g[.5]-g[2])/7,3)); print('curvature c of gear 1/2 (all four alike, per port) at 15 deg: %.4f'%((g[.5][0]-g[.5][1])/4/np.radians(15)**2))
