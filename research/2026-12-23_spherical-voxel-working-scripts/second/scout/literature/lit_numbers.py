import numpy as np
from math import *
alpha = 1/137.035999177   # CODATA 2022
me = 0.51099895069        # MeV
mmu = 105.6583755
Rmu = 206.7682827
mtau22 = 1776.86; mtau24 = 1776.93
Rt22 = mtau22/me; Rt24 = mtau24/me
print("Rtau PDG2022", Rt22, "PDG2024", Rt24)
print("--- Nambu / Barut")
n = 3/(2*alpha)
print("3/(2a)", n, (n/Rmu-1)*100)
print("1+3/(2a)", 1+n, ((1+n)/Rmu-1)*100)
bt = 1+n*17
print("Barut tau 1+17*3/(2a)", bt, (bt/Rt22-1)*100, (bt/Rt24-1)*100, bt*me, "MeV")
b4 = 1+n*98
print("Barut 4th 1+98*3/(2a)", b4, b4*me/1000, "GeV;   LEP bound ratio", 100.8e3/me)
b5 = 1+n*(98+256)
print("Barut 5th", b5, b5*me/1000, "GeV")
print("m_e/alpha MeV", me/alpha, " (3/2) m_e/alpha", 1.5*me/alpha)
print("orbit in Bohr magneton field 2 n^2/alpha:", 2/alpha, (2/alpha/Rmu-1)*100)
print("--- Koide")
def Q(a,b,c): return (a+b+c)/(sqrt(a)+sqrt(b)+sqrt(c))**2
print("Q(PDG22)", Q(me,mmu,mtau22), "Q(PDG24)", Q(me,mmu,mtau24), "2/3", 2/3)
# tau predicted from Koide given e, mu
se, sm = sqrt(me), sqrt(mmu)
# (me+mmu+x^2) = 2/3 (se+sm+x)^2 -> x^2 - 4(se+sm)x + 3(me+mmu) - 2(se+sm)^2 = 0
s = se+sm
A=1; B=-4*s; C=3*(me+mmu)-2*s*s
x = (-B+sqrt(B*B-4*A*C))/2
print("Koide tau from e,mu:", x*x, "MeV; ratio", x*x/me)
# muon from Koide given e and tau (the charter's 206.754)
for mt in (mtau22, mtau24):
    st = sqrt(mt); s = se+st
    B=-4*s; C=3*(me+mt)-2*s*s
    x1 = (-B-sqrt(B*B-4*C))/2
    print("Koide mu from e,tau", mt, x1*x1/me)
def circ(theta, r=sqrt(2)):
    v = np.array([1+r*cos(theta+2*pi*k/3) for k in range(3)])
    m = np.sort(v**2)
    return m, v
for th in (2/9, pi/12, 0.0):
    m, v = circ(th)
    print("theta", th, "sqrt-masses", v, "mu/e", m[1]/m[0] if m[0]>0 else inf, "tau/e", m[2]/m[0] if m[0]>0 else inf, "mu/tau", m[1]/m[2])
# fitted theta from e, mu (Q=2/3 assumed): solve mu/e ratio
lo, hi = 0.20, 0.25
f = lambda th: circ(th)[0][1]/circ(th)[0][0]-Rmu
for _ in range(200):
    mid=(lo+hi)/2
    if f(lo)*f(mid)<=0: hi=mid
    else: lo=mid
print("theta fitted to mu/e with Q=2/3:", lo, " 2/9 =", 2/9, "diff", lo-2/9)
m,_=circ(lo); print("   tau/e then", m[2]/m[0])
# theta from actual three masses (direction in plane)
for mt in (mtau22, mtau24):
    v = np.array([sqrt(me), sqrt(mmu), sqrt(mt)])
    a = v.mean()
    d = v - a
    # d_k = 2|b| cos(theta+2pi k/3); tau is k=0
    # order: k=0 tau, k=1 e, k=2 mu
    d0, d1, d2 = d[2], d[0], d[1]
    # 2|b| cos th = d0 ; 2|b| sin th = (d2-d1)/sqrt3
    th = atan2((d2-d1)/sqrt(3), d0)
    r = sqrt(d0**2+((d2-d1)/sqrt(3))**2)/a
    print("measured theta", th, "amplitude ratio 2|b|/a", r, "sqrt2", sqrt(2), "mtau", mt)
# sensitivity
m1,_=circ(2/9); 
print("2/9 prediction mu/e", m1[1]/m1[0], "dev %", (m1[1]/m1[0]/Rmu-1)*100, " tau/e", m1[2]/m1[0], "dev% vs22", (m1[2]/m1[0]/Rt22-1)*100, "vs24", (m1[2]/m1[0]/Rt24-1)*100)
print("d ln(mu/e)/d theta near 2/9:", (log(circ(2/9+1e-6)[0][1]/circ(2/9+1e-6)[0][0])-log(m1[1]/m1[0]))/1e-6)
print("pi/12 - 2/9", pi/12-2/9, " tan^2(15deg)", tan(pi/12)**2, "measured mu/tau", mmu/mtau22)
print("--- QED log between the two rest rates")
L = log(Rmu); Lt = log(Rt22)
c1 = 3*alpha/(2*pi)
print("3a/2pi", c1, " x ln(mu/e)", c1*L, " x ln(tau/e)", c1*Lt, " x ln(tau/mu)", c1*(Lt-L))
print("implied grain-level link ratio mu/e (first order):", Rmu*(1+c1*L), Rmu/(1-c1*L), " tau/e:", Rt22*(1+c1*Lt), Rt22/(1-c1*Lt))
# cutoff form at the grain bound
hbarc = 197.3269804e-15  # MeV m
d = 5e-28
Lam = hbarc/d  # MeV
for name, m in (("e", me), ("mu", mmu), ("tau", mtau22)):
    print(name, "delta m/m at grain bound (3a/4pi)(ln(L^2/m^2)+1/2):", 3*alpha/(4*pi)*(log(Lam**2/m**2)+0.5))
fe = 1+3*alpha/(4*pi)*(log(Lam**2/me**2)+0.5); fm = 1+3*alpha/(4*pi)*(log(Lam**2/mmu**2)+0.5); ft = 1+3*alpha/(4*pi)*(log(Lam**2/mtau22**2)+0.5)
print("grain energy MeV", Lam, "ratio to m_e", Lam/me, "ln", log(Lam/me))
print("bare/phys ratio mu/e with cutoff form:", fe/fm, "-> bare link ratio", Rmu*fe/fm, " tau:", Rt22*fe/ft)
# Koide Q on grain-level links
for lab,(a,b,c) in (("first order", (me/(1), mmu*(1+c1*L)/1, mtau22*(1+c1*Lt))), ("cutoff", (me/fe, mmu/fm, mtau22/ft))):
    print("Q on grain-level links,", lab, Q(a,b,c), "minus 2/3:", Q(a,b,c)-2/3)
print("Q(pole)-2/3:", Q(me,mmu,mtau22)-2/3, Q(me,mmu,mtau24)-2/3)
print("--- radiative kind")
r = 1/Rmu
print("m_e/m_mu", r, " /alpha", r/alpha, " /(alpha/pi)", r/(alpha/pi), " /(alpha/4pi)", r/(alpha/(4*pi)))
print("8pi/alpha", 8*pi/alpha, " Delta c needed = 8pi/(alpha R)", 8*pi/alpha/Rmu, "  for grain-level ratio 210.7:", 8*pi/alpha/(Rmu*(1+c1*L)))
print("m_mu/m_tau", mmu/mtau22, "/alpha", mmu/mtau22/alpha, "/(a/4pi)", mmu/mtau22/(alpha/(4*pi)))
print("m_e/m_tau", me/mtau22, "/alpha^2", me/mtau22/alpha**2)
print("--- exponent")
print("ln tau/ln mu", Lt/L, log(Rt24)/L)
print("sqrt ratios", sqrt(Rmu), sqrt(Rt22))
print("--- mu->e gamma")
hbar = 6.582119569e-22 # MeV s
rate = alpha*mmu/hbar
print("alpha m_mu c^2/hbar", rate, " total rate", 1/2.1969811e-6, " allowed", 1.5e-13/2.1969811e-6, " ratio", 1.5e-13/2.1969811e-6/rate)
