"""An end with half a unit of spin on neat foam (Kelvin's: 14 neighbours). Two choices, each yes or no:
 M: does the end itself cross a wall plainly (1) or with half a turn about the wall's own line (i s.n)?
 P: is a pair (end + opposite end, one on each side of a wall) made plainly (two halves cancel) or with that half turn (s.n)?
A contact without a hand allows no mix of the two (section 9CB, by head).
Levels of one charge:  H(k) = [[E - h(k), D(k)], [D(k)^+, -(E - h(k))]],  E = price of an end, step t = 1, pair p.
Four formulas, checked against the full 4 x 4 table; then the waves where a level can be nought.
"""
import numpy as np, itertools
s0=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex)
S=np.array([sx,sy,sz])
N=[np.array(v)/2. for v in itertools.product((1,-1),repeat=3)]+[np.array(v,float) for v in
   ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
W=lambda r:[1.]*8+[r]*6
B=2*np.pi*np.array([[0,1,1],[1,0,1],[1,1,0]],float)
def H(K,E,M,P,p,r):
    K=np.atleast_2d(K); w=W(r)
    h=np.zeros((len(K),2,2),complex); D=np.zeros((len(K),2,2),complex)
    for n,ww in zip(N,w):
        f=np.exp(1j*K@n)[:,None,None]; sn=np.tensordot(n/np.linalg.norm(n),S,1)
        h+=ww*f*(s0 if M=='plain' else 1j*sn)
        D+=p*ww*f*(s0 if P=='plain' else sn)
    out=np.zeros((len(K),4,4),complex)
    out[:,:2,:2]=E*s0-h; out[:,2:,2:]=-(E*s0-h); out[:,:2,2:]=D; out[:,2:,:2]=np.conj(np.transpose(D,(0,2,1)))
    return out

def V(K,r):  # sum over all 14 of weight * sin(k.n) * unit vector of n
    return sum(ww*np.sin(K@n)[:,None]*n/np.linalg.norm(n) for n,ww in zip(N,W(r)))
def C(K,r):
    return sum(ww*np.cos(K@n) for n,ww in zip(N,W(r)))
def formula(K,E,M,P,p,r):
    v=np.linalg.norm(V(K,r),axis=1); c=C(K,r)
    a=[E-c,E-c] if M=='plain' else [E-v,E+v]      # what the price and the end's own moves leave, for the two spins
    b=c if P=='plain' else v                      # what the pairs add, at right angles
    return np.sort(np.array([x*np.sqrt(y*y+p*p*b*b) for y in a for x in (1,-1)]).T,axis=1)
if __name__=='__main__':
    from half_turn_bond_count import zeros
    rng=np.random.default_rng(1); K=rng.uniform(-9,9,(3000,3)); worst=0
    for M,P in itertools.product(('plain','half turn'),repeat=2):
        for E,p,r in ((3.,.7,1.),(-1.,2.,.5),(14.,.3,2.)):
            e=np.linalg.eigvalsh(H(K,E,M,P,p,r)); worst=max(worst,abs(e-formula(K,E,M,P,p,r)).max())
    print('formulas against the full 4 x 4 table, 3,000 waves, 12 cases: worst miss',f'{worst:.1e}')
    for r in (.25,.5,1.,2.):
        z=zeros(1.,r); k=np.array([q for _,q in z]); c=np.sort(C(k,r))[::-1]
        top=c[0]; g=np.linalg.norm(V(K,r),axis=1); near=np.abs(C(K,r))<.15
        print(f"squares {r}: waves where V is nought: {len(z)}; C there: {np.round(c,2)}")
        print(f"   crosses plainly, pairs plainly     : level nought only if price = C = 0, on a whole surface of waves")
        print(f"   crosses plainly, pairs half-turned : at price {top:.2f} ONE light electron, at rest; the next wants {top-c[1]:.2f} steps more")
        print(f"   half-turned, pairs plainly         : at any price from 0 to {g[near].max():.1f} whole lines of light waves, none at rest")
        print(f"   half-turned, pairs half-turned     : only if an end costs nothing, and then {len(z)} alike")
