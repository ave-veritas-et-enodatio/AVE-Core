"""Small closed-form numbers for the 'circuits' lens. numpy only. Nothing here is a fit."""
import numpy as np

alpha = 7.2973525693e-3          # CODATA 2018
R_mu  = 206.7682830              # muon / electron (CODATA 2018)
R_tau = 3477.23                  # tau / electron (PDG 1776.86 MeV / 0.51099895 MeV)
print("1/alpha            =", 1/alpha)
print("R_mu*alpha         =", R_mu*alpha)
print("3/(2 alpha)        =", 1.5/alpha, " miss % =", 100*(1.5/alpha/R_mu-1))
print("1+3/(2 alpha)      =", 1+1.5/alpha, " miss % =", 100*((1+1.5/alpha)/R_mu-1))
# Barut ladder  m_N = 1 + (3/2alpha) sum n^4
for N in (1, 2, 3):
    m = 1 + 1.5/alpha*sum(n**4 for n in range(1, N+1))
    print(f"Barut N={N}: {m:.1f} m_e = {m*0.51099895e-3:.3f} GeV")
print("Barut tau miss %   =", 100*((1+1.5/alpha*17)/R_tau-1))
print("ln R_tau / ln R_mu =", np.log(R_tau)/np.log(R_mu))
print("whole number 207 miss % =", 100*(207/R_mu-1), "  charter tolerance alpha/pi % =", 100*alpha/np.pi)

# ---- dressing: ratio of links at a common (grain) level versus ratio of rest rates
k = 3*alpha/(2*np.pi)
print("\n(3 alpha / 2 pi)                 =", k)
print("shift of mu/e ratio, leading log =", k*np.log(R_mu), " -> link ratio at a common level ~", R_mu/(1-k*np.log(R_mu)))
print("shift of tau/e ratio, leading log=", k*np.log(R_tau), " -> link ratio at a common level ~", R_tau/(1-k*np.log(R_tau)))
lam_e = 3.8615926796e-13
for d, name in ((5e-28, "grain bound"), (1.616255e-35, "Planck length")):
    L = np.log(lam_e/d)
    print(f"{name}: ln(lambda_e/d) = {L:.3f}; one-loop dressing of the electron's link (3a/2pi)ln = {k*L:.4f}; L*alpha = {L*alpha:.4f}")
    print(f"     exponent p needed for R_mu = (lambda_e/d)^p : {np.log(R_mu)/L:.5f};  for tau {np.log(R_tau)/L:.5f}")
    # sensitivity: 0.23% in ratio <-> fractional change in d
    print(f"     0.23% on the ratio <-> grain known to a factor exp(0.0023/p) = {np.exp(0.0023/(np.log(R_mu)/L)):.4f}")

# ---- Koide / three-phase circulant: sqrt(m_k) = a (1 + sqrt2 cos(theta + 2 pi k/3))
s = np.sqrt(np.array([1.0, R_mu, R_tau]))
Q = (s**2).sum()/s.sum()**2
print("\nKoide Q =", Q, " (2/3 =", 2/3, ")")
# general circulant: sqrt m_k = a + 2b cos(theta + 2 pi k/3). Solve a, b, theta from the three measured amplitudes
a = s.mean()
# 2b e^{i theta} = (2/3) sum s_k e^{-i 2 pi k /3} for the right labelling
best = None
import itertools
for perm in itertools.permutations(range(3)):
    sp = s[list(perm)]
    z = (2/3)*np.sum(sp*np.exp(-2j*np.pi*np.arange(3)/3))
    th = np.angle(z)
    if 0 <= th < np.pi/3:
        best = (perm, abs(z)/2/a, th)
        print("perm", perm, " b/a =", abs(z)/2/a, " (1/sqrt2 =", 1/np.sqrt(2), ")  theta =", th, "rad =", np.degrees(th), "deg ; 3 theta/pi =", 3*th/np.pi)
def ratios(theta, r=1/np.sqrt(2)):
    e = 1 + 2*r*np.cos(theta + 2*np.pi*np.arange(3)/3)
    m = np.sort(e**2)
    return m[1]/m[0], m[2]/m[0]
# with b/a = 1/sqrt2 exactly, theta fixed by R_mu -> predicted tau
lo, hi = 0.20, 0.24
for _ in range(80):
    mid = 0.5*(lo+hi)
    if ratios(mid)[0] > R_mu: hi = mid   # check monotonic direction below
    else: lo = mid
th0 = 0.5*(lo+hi)
print("theta from R_mu with b/a=1/sqrt2:", th0, " ratios:", ratios(th0))
h = 1e-6
dln = (np.log(ratios(th0+h)[0])-np.log(ratios(th0-h)[0]))/(2*h)
print("d ln R_mu / d theta =", dln, " -> 0.23% needs theta to", 0.0023/abs(dln), "rad")
print("theta = 2/9:", ratios(2/9))
for th in (0.0, np.pi/3):
    e = 1 + np.sqrt(2)*np.cos(th + 2*np.pi*np.arange(3)/3)
    print("reciprocal phase", th, " amplitudes", np.round(e, 6))

# ---- sine-Gordon: kink / lightest small-signal quantum = 1/(2 sin(pi xi/2))
lo, hi = 1e-6, 1.0
for _ in range(100):
    mid = 0.5*(lo+hi)
    if 1/(2*np.sin(np.pi*mid/2)) > R_mu: lo = mid
    else: hi = mid
xi = lo
print("\nsine-Gordon xi for kink/quantum = R_mu:", xi, " number of breathers below 2 kinks ~", int(1/xi), " beta^2/8pi =", xi/(1+xi), " in units of alpha:", xi/(1+xi)/alpha)

# ---- kept flux through a loop of inductance L = ell * mu0 * lambda_e
print("\none flux quantum h/e in L = mu0*lambda_e : (pi/2alpha) m_e =", np.pi/(2*alpha))
print("half quantum h/2e                       : (pi/8alpha) m_e =", np.pi/(8*alpha))
ell = np.pi/(8*alpha)/(R_mu-1)
print("dimensionless inductance needed for 205.77 with h/2e:", ell, "; moment of that current in Bohr magnetons (R = lambda_e):", np.pi/(2*ell*alpha))

# ---- gyrator levels
RK = 25812.80745; Z0 = 376.730313668
print("\n2 R_K / Z0 =", 2*RK/Z0, "; z R_K/Z0 for z=3,4,6:", [z*RK/Z0 for z in (3, 4, 6)])
print("correction needed on 3/(2alpha) in units of alpha/pi:", (R_mu/(1.5/alpha)-1)/(alpha/np.pi))

# ---- muon as a resonance: Q = m c^2 tau / hbar
hbar = 6.582119569e-22  # MeV s
print("\nmuon Q = omega*tau =", 105.6583755*2.1969811e-6/hbar)
print("tau lifetime from fifth-power law x branching 0.1782:", 2.1969811e-6*(105.6583755/1776.86)**5*0.1782, "s (measured 2.903e-13)")

# ---- Miransky tower: ratio = exp(2 pi / sqrt(alpha/alpha_c - 1)), alpha_c = pi/3
x = (2*np.pi/np.log(R_mu))**2 + 1
print("\nMiransky: alpha/alpha_c needed =", x, " alpha needed =", x*np.pi/3, " (alpha is", alpha, ")")

# ---- the sea's energy against the link: E(m)-E(0) per two-part pair, sharp cutoff, closed form check
def dE(m, Lam=1.0, n=400001):
    kk = np.linspace(0, Lam, n)
    f = kk**2*(np.sqrt(kk**2+m**2)-kk)
    return -(1/np.pi**2)*np.sum((f[1:]+f[:-1])/2)*(kk[1]-kk[0])
m = 1e-2
quad = -m**2/(4*np.pi**2)
print("\nsea energy: numeric", dE(m), " quadratic part", quad, " remainder/m^4 =", (dE(m)-quad)/m**4, " vs (1/8pi^2)(ln(2/m)+1/4) =", (np.log(2/m)+0.25)/(8*np.pi**2))
# at fixed m1^2+m2^2 = 2 m^2 : equal split versus all on one copy
eq = 2*dE(m); one = dE(np.sqrt(2)*m)
print("equal split energy", eq, "  all on one copy", one, "  equal lower by", one-eq)
