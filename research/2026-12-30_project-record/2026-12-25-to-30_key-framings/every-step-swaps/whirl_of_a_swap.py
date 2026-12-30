"""Which lossless parts can turn spin up into spin down when an end changes wires?
Four kinds of ends: line 1, partner 1, line 2, partner 2, as whole-number vectors (x1, y1, x2, y2).
  whirl between two ends v, w :  x1 y1' - y1 x1' + x2 y2' - y2 x2'   (what a lossless part has to keep)
  spin up   = line 1 with partner 1        = (1, 1, 0, 0)
  spin down = line 2 with minus partner 2  = (0, 0, 1,-1)
  film run backwards T: line 1 <-> line 2, partner 1 <-> minus partner 2
A part is a whole-number matrix S. Its columns say what each kind of end turns into on the other side.
"""
import itertools, numpy as np
J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
up=np.array([1,1,0,0]); dn=np.array([0,0,1,-1])
T=np.zeros((4,4),int); T[2,0]=1; T[3,1]=-1; T[0,2]=1; T[1,3]=-1
assert (T@up==dn).all() and (T@dn==up).all() and (T.T@J@T==-J).all()
lossless=lambda S:(S.T@J@S==J).all()

print("1. Straight and crossed swaps, all 16 signs (line to line, partner to partner)")
ok=[];turn=[]
for a,b,c,d in itertools.product((1,-1),repeat=4):
    S=np.zeros((4,4),int); S[2,0]=a; S[3,1]=b; S[0,2]=c; S[1,3]=d
    if lossless(S): ok.append((a,b,c,d))
    if (S@up==dn).all() or (S@up==-dn).all(): turn.append((a,b,c,d,lossless(S)))
print("   lossless:",ok); print("   up to down (or to minus down), and lossless?",turn)

print("2. Every whole-number part with entries up to 3 that is lossless, commutes with T, and sends up to down and back")
R=range(-3,4); found=[]
for s1 in itertools.product(R,repeat=4):
    s1=np.array(s1); s2=dn-s1                       # up -> down
    if s1@J@s2!=1: continue
    S=np.column_stack([s1,s2,T@s1,-(T@s2)])          # commutes with T
    assert (S@T==T@S).all()
    if lossless(S) and (S@dn==up).all() and abs(S).max()<=3: found.append(S)
print("   found:",len(found))
pure=[S for S in found if not S[:2,:2].any() and not S[2:,2:].any()]
print("   of these, swaps in full (nothing stays in its wire):",len(pure))
for S in pure:
    p=S[2,0]
    print("   p=%2d: line 1 -> %+d line 2 %+d partner 2 ; partner 1 -> %+d line 2 %+d partner 2 ; twice over = identity: %s"%(p,S[2,0],S[3,0],S[2,1],S[3,1],(S@S==np.eye(4,dtype=int)).all()))

print("3. What light in the wires makes of such a wall, seen from wire 1 at normal incidence")
print("   push K: line energy K/2 x^2, partner energy 1/(2K) y^2, both in units where K=1 is h/e^2 for a wire")
def through(S,K):
    # fields on each side as (E-like, H-like) for two directions across: the wall maps flux of line and partner by S.
    # A wave in wire i running forward has (x,y) with x along e1, y along e2 : x=1/sqrt(K), y=sqrt(K) ; backward y -> -y
    # Unknown: one reflected wave in wire 1 and one transmitted in wire 2, each with both polarizations.
    # flux densities: line D=(Dx,Dy), partner B=(Bx,By) tangential parts are the duals: E=K D, H=B/K; tangential E,H jump as S acts on (D,B) ends
    rz=np.sqrt(K)
    # tangential vectors: the wall keeps, for each wire, normal D and B counted with S.  Tangential dual pair (H,E) maps with S as well.
    M=S[2:,:2].astype(float)                        # (line2,partner2) from (line1,partner1)
    # tangential: h=(H) goes with line flux, e=(E) with partner flux: (h,e)_2 = M (h,e)_1 up to a sign convention
    # forward wave: e = Z n x h ... take pol 1: ex=Z, hy=1 ; pol 2: ey=Z, hx=-1 ; backward: h changes sign
    Z=K
    def tang(kind,back):
        s=-1 if back else 1
        if kind==0: e=np.array([Z,0.]);h=np.array([0.,1.])*s
        else: e=np.array([0.,Z]);h=np.array([-1.,0.])*s
        return h,e
    def vec(h,e): return np.concatenate([h,e])
    # map acts on (h,e) as line->h , partner->e with M, for both tangential components
    big=np.block([[M[0,0]*np.eye(2),M[0,1]*np.eye(2)],[M[1,0]*np.eye(2),M[1,1]*np.eye(2)]])
    inc=big@vec(*tang(0,False)); r=[big@vec(*tang(k,True)) for k in (0,1)]; t=[vec(*tang(k,False)) for k in (0,1)]
    A=np.column_stack([t[0],t[1],-r[0],-r[1]]); sol=np.linalg.solve(A,inc)
    return sol[0]**2+sol[1]**2, sol[2]**2+sol[3]**2, np.degrees(np.arctan2(sol[1],sol[0]))
for S in pure:
    print("   p=%2d:"%S[2,0]," ".join("K=%.2f: %.3f through, %.3f back"%((K,)+through(S,K)[:2]) for K in (0.07,0.28,1.0,3.0)))
