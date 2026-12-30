# Bottom quark against tau, traced inward in the plain standard theory.
# One-loop Yukawa and gauge running (two-loop for the strong coupling only), top included.
# Inputs at M_Z in the MS-bar scheme: published values quoted from memory, checked against a paper afterwards.
import math
hbarc=1.973269804e-16  # GeV m
MZ=91.1876
g1=math.sqrt(5/3)*0.35746; g2=0.65178; g3=math.sqrt(4*math.pi*0.1179)
v=174.10
def run(mb,mtau,mt,ms,mmu,md,me,mu1,n=20000):
    y=[mt/v,mb/v,mtau/v,ms/v,mmu/v,md/v,me/v]
    g=[g1,g2,g3]; t=0; T=math.log(mu1/MZ); h=T/n
    k=1/(16*math.pi**2)
    def d(s):
        a,b,c=s[:3]; yt,yb,yl,ys,ym,yd,ye=s[3:]
        S=3*yt**2+3*yb**2+yl**2
        out=[k*41/10*a**3,-k*19/6*b**3,-k*7*c**3+k*k*c**3*(-26*c*c+4.5*b*b+1.1*a*a-2*yt*yt)]
        out.append(k*yt*(1.5*yt**2-1.5*yb**2+S-17/20*a*a-9/4*b*b-8*c*c))
        out.append(k*yb*(1.5*yb**2-1.5*yt**2+S-1/4*a*a-9/4*b*b-8*c*c))
        out.append(k*yl*(1.5*yl**2+S-9/4*a*a-9/4*b*b))
        out.append(k*ys*(S-1/4*a*a-9/4*b*b-8*c*c))
        out.append(k*ym*(S-9/4*a*a-9/4*b*b))
        out.append(k*yd*(S-1/4*a*a-9/4*b*b-8*c*c))
        out.append(k*ye*(S-9/4*a*a-9/4*b*b))
        return out
    s=g+y
    for i in range(n):
        k1=d(s); k2=d([p+h/2*q for p,q in zip(s,k1)]); k3=d([p+h/2*q for p,q in zip(s,k2)]); k4=d([p+h*q for p,q in zip(s,k3)])
        s=[p+h/6*(q1+2*q2+2*q3+q4) for p,q1,q2,q3,q4 in zip(s,k1,k2,k3,k4)]
    return s
# MS-bar at M_Z: mt 168.3, mb 2.86, mtau 1.746, ms 0.0535, mmu 0.1027, md 0.00267, me 0.000486 (GeV)
args=(2.86,1.746,168.3,0.0535,0.10272,0.00267,0.000486)
print("scale GeV   length m    b/tau  s/mu  d/e   g3")
for E in (1e3,1e4,1e5,1e6,1e7,1e8,1e9,1e10,1e12,hbarc/3.5e-29,1e14,hbarc/1e-31,2e16,hbarc/1.616e-35):
    s=run(*args,E,4000)
    print("%9.2e  %9.2e  %5.2f  %5.3f %5.2f  %.3f"%(E,hbarc/E,s[4]/s[5],s[6]/s[7],s[8]/s[9],s[2]))
