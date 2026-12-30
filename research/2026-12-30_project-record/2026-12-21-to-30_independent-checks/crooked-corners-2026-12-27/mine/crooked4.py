"""Costly end, crooked corner: part of a corner at 1/x^3 with four different pulls g, steps t, directions n, and which way lies how far above the flip rule (minus between corners, closed pairs, minus for unlike; positrons alike).
Hand formula: G = sum over pairs of seams of g_a^2 g_b^2, v = sum of g_a t_a n_a, h = sum of g_a^2 t_a^2."""
from costly import *
rng=np.random.default_rng(4)
def corner(w3,eta,g,t,n):
    f=lambda idx: e4((w:=Way(len(idx)+1,*w3,eta)),sum(g[a]*w.seam(0,k+1,n[a],t[a]/g[a]) for k,a in enumerate(idx)))[2]
    one=[f([a]) for a in range(4)]; return sum(one)/2+sum(f([a,b])-one[a]-one[b] for a,b in itertools.combinations(range(4),2))
for k in range(3):
    g=rng.uniform(.4,1.6,4); t=.75*g*rng.uniform(.5,2,4); n=tet+(.6 if k else 0)*rng.normal(size=(4,3)); n/=np.linalg.norm(n,axis=1)[:,None]
    G=sum(g[a]**2*g[b]**2 for a,b in itertools.combinations(range(4),2)); v=(g*t)@n; v2=v@v; h=(g**2*t**2).sum(); base=corner((-1,-1,-1),1,g,t,n)
    hand={((-1,-1,1),1):2*G-v2,((1,-1,-1),1):3*G-v2,((1,-1,1),1):G,((-1,-1,-1),-1):h-2*v2,((-1,-1,1),-1):2*G-v2+h,((1,-1,-1),-1):3*G-v2+h,((1,-1,1),-1):G+h-2*v2}
    print("corner",k,"G %.3f v^2 %.3f h %.3f"%(G,v2,h)); 
    for (w,e),z in hand.items(): print("   %s positron %s: sum %.5f hand %.5f"%("".join("+-"[q<0] for q in w),"alike" if e>0 else "other",corner(w,e,g,t,n)-base,z),flush=True)
