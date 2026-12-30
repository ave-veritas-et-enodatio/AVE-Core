"""By hand: the simple parts of the answers given on 2026-12-30, 15:42Z and 15:44Z (weight in EE terms, the dropped scalar).
Known physics written as circuits: consistency only. Needs sympy."""
import sympy as sp, math
h=6.62607015e-34; hb=h/2/math.pi; e=1.602176634e-19; c=299792458.0; me=9.1093837139e-31
# 1. a line with a coil across every stretch: series L per metre, shunt C per metre, shunt coil S (henry x metre)
w,k,L,C,S=sp.symbols('w k L C S',positive=True)
Z=sp.I*w*L; Y=sp.I*w*C+1/(sp.I*w*S)
disp=sp.solve(sp.Eq(sp.expand(Z*Y),-k**2),w)
wc2=1/(S*C); cc2=1/(L*C)
ok=any(sp.simplify(d**2-(wc2+cc2*k**2))==0 for d in disp)
print('1  w^2 = wc^2 + c^2 k^2 with wc^2 = 1/(S C):',ok)
W=sp.sqrt(wc2+cc2*k**2)
print('   phase speed x group speed = 1/(L C):',sp.simplify(W/k*sp.diff(W,k)-cc2)==0)
f0=me*c*c/h
print('   an electron\'s cutoff: %.4e Hz'%f0,'| light\'s line, weight under 1e-18 eV: cutoff under %.1e Hz'%(1e-18*e/h))
# 2. two halves, each at light's pace, the tie turns one into the other
kap=sp.symbols('kappa',positive=True); q=sp.symbols('q',real=True)
H=sp.Matrix([[q,kap],[kap,-q]])
print('2  two tied halves, rates squared:',{sp.simplify(ev**2) for ev in H.eigenvals()})
print('   at rest the two ways of ringing lie %.3e Hz apart, half of that is the electron\'s own rate'%(2*f0))
lam=hb/(me*c)
print('   share turned back on each metre: 1/%.3e m; crossing 1e-31 m: %.1e'%(lam,1e-31/lam))
# 3. saliency out of a core: slope of the curve seen along the bias (d) and across it (q)
I0,x,L0,a,b=sp.symbols('I0 x L0 a b',positive=True)
even=lambda i:L0*i-b*i**3            # plain saturating core, the same both ways
odd =lambda i:L0*i-a*i**2            # one-sided part, like a biased junction or a mixer
for name,f in (('plain saturating core',even),('one-sided part, a mixer',odd)):
    Ld=sp.diff(f(x),x).subs(x,I0); Lq=sp.simplify(f(I0)/I0); d=sp.simplify(Lq-Ld)
    gain=sp.simplify(sp.diff(d,I0)*I0/d)
    print('3  %s: L_q - L_d = %s, so 1 %% more bias gives %s %% more tie'%(name,d,gain))
for n,g,s in (('tau',.95,.12),('bottom quark',.97,.12),('muon',1.14,.25)):
    print('   measured %s %.2f +- %.2f: from 1 %.1f, from 2 %.1f uncertainties'%(n,g,s,abs(1-g)/s,abs(2-g)/s))
# 4. the dropped scalar s = dphi/dt/c^2 + div A
t,X,Yy,Zz=sp.symbols('t x y z',real=True); cl,mu,eps=sp.symbols('c mu eps',positive=True)
R=(X,Yy,Zz); phi=sp.Function('phi')(t,*R); A=[sp.Function('A%d'%i)(t,*R) for i in range(3)]
box=lambda f:sp.diff(f,t,2)/cl**2-sum(sp.diff(f,r,2) for r in R)
s=sp.diff(phi,t)/cl**2+sum(sp.diff(A[i],R[i]) for i in range(3))
rho=box(phi)/(mu*cl**2); J=[box(a_)/mu for a_ in A]          # potentials driven by charge and current
lhs=box(s); rhs=mu*(sp.diff(rho,t)+sum(sp.diff(J[i],R[i]) for i in range(3)))
print('4  what drives the scalar is charge that appears or vanishes, and nothing else:',sp.simplify((lhs-rhs).doit())==0)
# 5. count of numbers
print('5  three phases: 3 numbers (one common, two that turn). Four ports: 4 numbers = one common + three differences. A quaternion: 4 = 1 + 3')
import itertools
n=[sp.Matrix(v)/sp.sqrt(3) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
v=sp.symbols('v1:5')
com=sum(v)/4; vec=sum((n[i]*v[i] for i in range(4)),sp.zeros(3,1))*sp.Rational(3,4)
print('   four ports come back from the sum and the vector:',all(sp.simplify(com+(n[i].T*vec)[0]-v[i])==0 for i in range(4)))
# 6. the counter-case to "a plain saturating core is out": let the bias sit on the knee, curve flux = tanh(x)
import math as m
def dl(x): return m.tanh(x)/x-1/m.cosh(x)**2
def gain(x,d=1e-6): return (m.log(dl(x*(1+d)))-m.log(dl(x*(1-d))))/(m.log(1+d)-m.log(1-d))
def where(g,lo=.05,hi=5.):
    for _ in range(80):
        mid=(lo+hi)/2
        if gain(mid)>g: lo=mid
        else: hi=mid
    return (lo+hi)/2
print('6  a plain core on its knee (x = bias over the knee): gain at x = 0.1, 0.5, 1, 1.5, 2: '+', '.join('%.2f'%gain(x) for x in (.1,.5,1,1.5,2)))
print('   gain 1 at x = %.2f; 1 +- 0.12 only for x from %.2f to %.2f'%(where(1),where(1.12),where(.88)))
# 7. two ratios from the answers on the dark part (14:34Z, 14:35Z)
G=6.6743e-11; H=67.4e3/3.0856775814913673e22; R=c/H; lev=5.25e-10
print('7  light\'s pace times the growth rate over 2 pi: %.2e m/s2, measured 1.2e-10 +- 0.24e-10'%(c*H/2/m.pi))
print('   c^4/(G R^2) with R = c/H: %.1e J/m3, that is %.0f times the measured level; the density that makes space flat is 3/(8 pi) of it'%(c**4/G/R**2,c**4/G/R**2/lev))

print("\n6. After 8:01: two of the particle thread's figures, worked again here")
al=7.2973525643e-3; mc2=510998.95069; h=4.135667696e-15; mu=1/(1+1/1836.152673426)
tie=al**4*mc2/32/h*mu/1e9          # j=1/2 to j=3/2 in the second shell, first order
coil=al**4*mc2/12/h*mu/1e9         # l=0 to l=1 in the second shell for a wave with a plain cutoff and no spin
print(f"hydrogen's second shell: tie {tie:.2f} GHz, plain cutoff without spin {coil:.2f} GHz, ratio {coil/tie:.4f}; measured 10.97")
assert abs(coil/tie-8/3)<1e-12 and abs(tie-10.94)<0.02
reach=197.3269804e-18/125.2         # hbar c in MeV fm -> GeV m : 0.1973269804 GeV fm
reach=0.1973269804e-15/125.2
print(f"a sag in the bias heals within {reach:.3e} m (its own ripple weighs 125.2 GeV)")
c=299792458.; G=6.6743e-11; H=67.4e3/3.0856775814913673e22; import math
R=c/H; whole=3*H*H*c*c/(8*math.pi*G)
print(f"c^4/(G R^2) = {c**4/(G*R*R):.2e} J/m^3, dark energy {0.685*whole:.2e}, ratio {c**4/(G*R*R)/(0.685*whole):.1f}; the ratio is 8 pi/(3 x share) = {8*math.pi/3/0.685:.1f}, an identity of Einstein's law and no hint")
