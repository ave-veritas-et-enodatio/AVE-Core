# Recheck of section 9UD's bottom line from its two numbers and constants only.
import math
hbar=1.054571817e-34; c=2.99792458e8; G=6.6743e-11
lp=math.sqrt(hbar*G/c**3); yr=3.15576e7
allowed=3e-15                      # slower than light by at most this much (GW170817 and its gamma rays)
C=3.34; B={"whole lines":1.70,"plain springs":2.21}
def lag(num,s): return 8*math.pi*num*(lp/s)**2      # half of 16 pi x (l_P/s)^2 x number
for s in (3.5e-29,1e-31,lp):
    print(f"voxel {s:.3g} m: sliding share {2*lag(C,s):.3g}")
    for k,b in B.items():
        d=lag(C-b,s)
        print(f"   {k}: lag {d:.3g}, {d/allowed:.3g} times the allowed, after 130 million light years {d*130e6*yr/3600:.3g} hours late")
    print(f"   a setting has to be right to 1 part in {lag(C,s)/allowed:.3g}")
print("a pattern held for N beats adds N/2 to sliding (by hand). Without a match:")
for s in (3.5e-29,1e-31):
    for N in (1,10,100,1000): print(f"   {s:.3g} m, N={N}: lag {lag(N/2,s):.3g}, {lag(N/2,s)/allowed:.3g} times the allowed")
