"""Can the rival (+-+) have an electron that costs nothing? Box of four corners, x = 3, steps up to 2; all ring signs +, and the vacuum's own best ring signs."""
from samecost import *
H=[h for h in hnfs(2)][0]; N,s=cluster(H); Q=charge(N); U=list(patterns(N,s)); x=3.
for eta in (1,-1):
    for t in (.75,1.,1.25,1.5,2.):
        for w in ((-1,-1,-1),(1,-1,1)):
            plus=np.ones(len(s)); e0=low(N,s,plus,w,x,t,eta,0,Q); c=[low(N,s,plus,w,x,t,eta,q,Q)-e0 for q in (1,2)]
            print("eta %+d t %.2f %s all plus: vacuum %.4f one electron %.4f two %.4f"%(eta,t,"".join("+-"[z<0] for z in w),e0/N,*c),flush=True)
