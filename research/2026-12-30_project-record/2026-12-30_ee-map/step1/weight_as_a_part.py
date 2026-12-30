"""Which circuit part is weight?  Nine candidate parts on a line, tried against the electron.
Grant's questions of 2026-12-30, 15:41Z: which component or reactance; a polyphase mismatch;
a complex phase space with more than one vector; with a nonlinear component.

A line is two arms per meter: series arm Z' (ohm/m) and shunt arm Y' (siemens/m).
Units here: L' = C' = 1, so light's pace = 1 and the line's own impedance = 1.
EE's sign: everything turns as exp(+j w t).  Paper only.  Nothing is fitted to the vacuum.
BORROWED from known physics: the electron's equation (Dirac 1928), h per beat, the measured numbers.
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True, linewidth=140)
ok = []
def check(name, cond):
    ok.append((name, bool(cond))); print(("ok    " if cond else "FAILS ") + name)

# ---------- measured numbers (CODATA 2022; hydrogen from the sources named on the page)
mec2_MeV, hbarc = 0.51099895069, 197.3269804           # MeV, MeV fm
h_eVs, alpha, c = 4.135667696e-15, 1/137.035999177, 299792458.0
f0 = mec2_MeV*1e6/h_eVs; w0 = 2*np.pi*f0; lam = hbarc/mec2_MeV       # Hz, rad/s, fm
Z0 = 376.730313412
print(f"rest beat {f0:.5e} Hz, reduced wavelength {lam:.3f} fm")

print("\n1. OFFSETS IN THE TWO ARMS:  Z' = j(w+a), Y' = j(w+b)")
rng = np.random.default_rng(1)
worst = 0
for _ in range(1000):
    a, b, w = rng.uniform(-1, 1, 3)
    u, m = (a+b)/2, (a-b)/2
    k2 = -(1j*(w+a))*(1j*(w+b))
    worst = max(worst, abs(k2 - ((w+u)**2 - m**2)))
check("half the sum acts as a voltage (it only shifts the beat), half the difference as weight: k^2 = (w+u)^2 - m^2", worst < 1e-12)
print(f"   electron on a 377 ohm line: constant reactance {Z0/lam:.3f} ohm per fm = one line impedance every {lam:.1f} fm in the series arm,")
print(f"   and minus {1e3/Z0:.3f} mS every {lam:.1f} fm in the shunt arm.  Only the ratio to the line's own impedance counts.")

print("\n2. THE SAME WITH RESISTORS (Heaviside): Z' = jw+R, Y' = jw+G")
R, G = 0.7, 0.1; w = 1.3
g2 = (1j*w+R)*(1j*w+G)
check("k^2 = w^2 + ((R-G)/2)^2 after taking out the common loss: weight squared with the wrong sign",
      abs(-g2 - (((w - 1j*(R+G)/2)**2) + ((R-G)/2)**2)) < 1e-12)
print("   Equal offsets (R/L = G/C) is Heaviside's line without distortion.  Light is that line.  Weight is the lossless mismatch.")

w = 1.7; m = 1.0
Zc = lambda Zs, Ys: np.sqrt(Zs/Ys); kk_ = lambda Zs, Ys: np.sqrt(-(Zs*Ys))
coil_ = (1j*w, 1j*w + m*m/(1j*w)); cap_ = (1j*w + m*m/(1j*w), 1j*w); tie_ = (1j*(w+m), 1j*(w-m))
check("coil to ground, capacitor in line and opposite offsets all give beat^2 = push^2 + weight^2",
      all(abs(kk_(*x)**2 - (w*w-m*m)) < 1e-12 for x in (coil_, cap_, tie_)))
print(f"   the line's own impedance at beat 1.7: coil {Zc(*coil_).real:.3f}, capacitor {Zc(*cap_).real:.3f}, opposite offsets {Zc(*tie_).real:.3f}; same law, three different loads")

def slab(E, d, m=1.0):                              # wave of a matched, weightless line meets d of the electron's line
    G = np.array([[1j*E, -1j*m], [1j*m, -1j*E]])     # d/dx (forward, backward)
    lam_, V_ = np.linalg.eig(G + 1e-9*np.eye(2)*0); T = V_@np.diag(np.exp(lam_*d))@np.linalg.inv(V_) if abs(E-m) > 1e-9 else np.eye(2)+G*d
    return abs(T[1, 0]/T[1, 1])**2                   # nothing comes back from behind the slab
print(f"   386 fm of the electron's line send back {slab(1.0, 1.0):.3f} of a wave at the rest beat, {slab(0.0, 1.0):.3f} in the middle of the stop band")
check("one reduced wavelength of it turns half of a wave round", abs(slab(1.0, 1.0)-.5) < 1e-9 and abs(slab(0.0, 1.0)-np.tanh(1)**2) < 1e-6)

print("\n3. HYDROGEN'S SECOND SHELL (spread in GHz): ordinary coil to ground against the tie")
def tie_level(n, j):    # Dirac-Sommerfeld
    g = np.sqrt((j+.5)**2 - alpha**2); return 1/np.sqrt(1 + (alpha/(n-(j+.5)+g))**2)
def coil_level(n, l):   # Klein-Gordon-Coulomb
    s = np.sqrt((l+.5)**2 - alpha**2); return 1/np.sqrt(1 + (alpha/(n-l-.5+s))**2)
red = 1/(1+1/1836.152673426)
GHz = mec2_MeV*1e6/h_eVs/1e9
tie = (tie_level(2, 1.5)-tie_level(2, .5))*GHz*red
coil = (coil_level(2, 1)-coil_level(2, 0))*GHz*red
print(f"   tie {tie:.3f} (with light's small load on the magnet 10.969 measured), coil {coil:.2f}, ratio {coil/tie:.4f} (8/3 = {8/3:.4f})")
check("plain coil misses hydrogen by a factor 8/3", abs(coil/tie - 8/3) < 1e-3)

print("\n4. COUNTER-CASE: a coil PLUS a part that turns the spin in step with the field (the tie's equation squared)")
# radial: l(l+1) - alpha^2 +- i alpha sigma.r  ->  lam(lam+1) with lam = g or g-1, g = sqrt((j+1/2)^2-alpha^2)
def squared_level(n, j):
    K = j+.5
    M = np.array([[K*(K-1)-alpha**2, 1j*alpha], [1j*alpha, K*(K+1)-alpha**2]])   # l = K-1 and l = K mixed by the field
    ev = np.sort(np.linalg.eigvals(M).real)
    s = (-1+np.sqrt(1+4*ev[0]))/2          # lower root: s(s+1) = ev
    nr = n-K                               # radial count
    neff = nr + s + 1
    return 1/np.sqrt(1+(alpha/neff)**2)
sq = (squared_level(2, 1.5)-squared_level(2, .5))*GHz*red
print(f"   coil plus spin part {sq:.3f} GHz")
check("the plain coil fails; a coil plus a spin-turning part passes (same equation, squared)", abs(sq-tie) < 1e-4)

print("\n5. STEP IN VOLTAGE beyond twice the weight: reflected share")
def step_tie(E, V, m=1.0):
    Z = lambda e: np.sqrt(complex(e+m)/complex(e-m))
    Z1, Z2 = Z(E), Z(E-V)
    if abs(E-V) > m: Z2 = abs(Z2)
    return abs((Z2-Z1)/(Z2+Z1))**2
def step_coil(E, V, m=1.0):
    k1 = np.sqrt(E*E-m*m); e2 = E-V
    k2 = np.sqrt(complex(e2*e2-m*m)); k2 = -k2 if e2 < -m else k2
    return abs((k1-k2)/(k1+k2))**2
for V in (0.1, 1.0, 2.5, 4.0):
    print(f"   beat 1.2, step {V}: tie {step_tie(1.2, V):.4f}, coil {step_coil(1.2, V):.4f}")
check("tie never sends back more than it gets", all(step_tie(1.2, V) <= 1+1e-12 for V in np.linspace(.01, 9, 700)))
check("coil gives back more than it gets beyond twice the weight (the supply pays)", step_coil(1.2, 4.0) > 1)

print("\n6. BUILT FROM REAL PARTS: ring of coils and capacitors in two phases, a gyrator between the phases in every arm")
def ring(N, m, series=+1, shunt=-1):
    """state (Va, Vb, Ia, Ib) at N cells, L = C = 1.  series, shunt = sense of each arm's gyrator."""
    I = np.eye(N); S = np.roll(I, 1, axis=0)       # (S x)_n = x_(n-1)
    Dv = S - I                                      # dV_n/dt has (I_(n-1) - I_n)
    Di = I - S.T                                    # dI_n/dt has (V_n - V_(n+1))
    O = np.zeros((N, N)); M = np.zeros((4*N, 4*N))
    blk = lambda r, q, X: M.__setitem__((slice(r*N, r*N+N), slice(q*N, q*N+N)), X)
    blk(0, 2, Dv); blk(1, 3, Dv); blk(2, 0, Di); blk(3, 1, Di)
    # shunt arm C(d/dt + j b)V, series arm L(d/dt + j a)I with a = series*m, b = shunt*m
    b, a = shunt*m, series*m
    blk(0, 1, b*I); blk(1, 0, -b*I); blk(2, 3, a*I); blk(3, 2, -a*I)
    return M
N, m = 60, 0.15
M = ring(N, m)
check("every number in the circuit is real and the store is constant (matrix is exactly antisymmetric)", np.allclose(M, -M.T))
ev = np.sort(np.linalg.eigvals(M).imag)
kk = 2*np.pi*np.arange(N)/N
law = np.sort(np.concatenate([s*np.sqrt(m*m + (2*np.sin(kk/2))**2) for s in (1, -1, 1, -1)]))
check("its tones obey beat^2 = push^2 + weight^2 (cell-size corrections only)", np.allclose(ev, law, atol=1e-9))
Z1 = lambda s: s*np.ones(N)
def rate(vec):                                       # returns turning rate of a uniform two-phase pattern
    d = M @ vec; return d
Va = np.concatenate([np.ones(N), np.zeros(N), np.zeros(N), np.zeros(N)])
Ia = np.concatenate([np.zeros(N), np.zeros(N), np.ones(N), np.zeros(N)])
dV, dI = M @ Va, M @ Ia
turnV, turnI = dV[N]/1.0, dI[3*N]/1.0                # d(Vb)/dt when only Va is on; d(Ib)/dt when only Ia is on
print(f"   at rest: all voltage turns at {turnV:+.3f}, all current turns at {turnI:+.3f} (weight {m})")
check("rest beat of one kind is all voltage, of the other all current, turning opposite ways", np.isclose(turnV, m) and np.isclose(turnI, -m))
M2 = ring(N, m, series=-1, shunt=-1); ev2 = np.sort(np.abs(np.linalg.eigvals(M2).imag))
print(f"   same offset in both arms: slowest tones {ev2[:3]} -> no stop band around {m}, it is a voltage")
check("same offset in both arms leaves a line with no weight", np.any(np.isclose(ev2, m, atol=1e-9)) and np.isclose(
      np.sort(np.abs(np.linalg.eigvals(ring(N, m, -1, -1)).imag))[0], np.min(np.abs(np.concatenate([2*np.sin(kk/2)+m, 2*np.sin(kk/2)-m]))), atol=1e-9))

print("\n7. ONE PHASE ONLY (no second vector): is a constant reactance possible?")
# real one-port made of ordinary parts: X(-w) = -X(w).  A constant X would need X = -X.
print("   ordinary parts have X(-w) = -X(w), so one that never changes would have to be zero: no, except")
print("   (a) inside a narrow band round a fast carrier; (b) as a steady taper of the line, in one direction.")
# (b) taper: Z0(x) = exp(2 m x): one-phase, ordinary coils and capacitors
mm, kx, dx = 0.3, 0.8, 1e-3
# V = exp(+m x) f, I = exp(-m x) g:  f' + m f = -jw g ; g' - m g = -jw f -> w^2 = k^2 + m^2
A = np.array([[0, kx - 1j*mm], [kx + 1j*mm, 0]])
check("(b) a line whose impedance climbs by exp(2mx) has the same law with one phase", np.allclose(np.linalg.eigvalsh(A), [-np.hypot(kx, mm), np.hypot(kx, mm)]))
print(f"       for the electron it would climb by a factor e every {lam/2:.0f} fm, so by 10^{2e6/lam/np.log(10):.0f} in a nanometer, and only one way.")
# (a) alternate cells
def alternate(delta, n=4001):
    L1, L2 = 1+delta, 1-delta; k = np.linspace(-5*delta, 5*delta, n)+np.pi     # five times the stop band
    s = 1/L1+1/L2; r = np.sqrt(1/L1**2+1/L2**2+2*np.cos(k)/(L1*L2))
    lo, hi = np.sqrt(s-r), np.sqrt(s+r); return k-np.pi, lo, hi
for d in (1e-2, 1e-3, 1e-4):
    k, lo, hi = alternate(d); wc = (lo[len(lo)//2]+hi[len(hi)//2])/2; gap = (hi-lo)[len(lo)//2]/2
    v = np.sqrt(max(((hi[-1]-wc)**2-gap**2), 0))/k[-1]; dev = np.max(np.abs((hi-wc)-np.sqrt(gap**2+(v*k)**2)))/gap
    print(f"   (a) neighbors unequal by {d:g}: weight/carrier {gap/wc:.2e}, law holds to {dev:.1e} of the weight")

print("\n8. SLOW ELECTRON: Kelvin's telegraph cable with a j on its resistor")
D = (hbarc*1e-15*c)*1e0/(2*mec2_MeV)                    # hbar/2m in m^2/s
print(f"   cable: R'C' = 1/D.  Electron: X'C' = 2m/hbar = {1/D:.4e} s/m^2, D = hbar/2m = {D:.4e} m^2/s")
E = 1+1e-6; k_full = np.sqrt(E*E-1); k_cable = np.sqrt(2*(E-1))
check("series constant reactance 2w0L' with a plain capacitor to ground gives the slow electron's law", abs(k_full/k_cable-1) < 1e-6)

print("\n9. ROW OF STAGES (Grant's isolation transformer): does it build this part, or fight it?")
def row(n, dB):
    r = 10**(-dB/20); W = np.eye(n+1)*r + np.diag(np.ones(n), 1)       # left_i to right_i : r ; stage's own halves: 1
    U, s, Vh = np.linalg.svd(W); return r, s, U, Vh
need = 20*np.log10(174104/mec2_MeV)
print(f"   tie of the electron: {mec2_MeV/174104:.3e} of the 174 GeV supply = -{need:.1f} dB")
for dB in (4, 5, 6, 10, 20):
    n = int(round(need/dB)); r, s, U, Vh = row(n-1, dB)
    light = s[-1]
    share = max(abs(U[:, -1])**2)
    print(f"   {n} links of {dB} dB: tie {20*np.log10(light):.1f} dB of a stage's own weight; {100*(1-share):.0f} % of the light half sits in the stages")
n, dB = 21, 5; r, s, U, Vh = row(n, dB); W = np.eye(n+1)*r+np.diag(np.ones(n), 1)
dev = 0
for k in (0, .5*s[-1], 5*s[-1], 1e3*s[-1]):
    H = np.block([[k*np.eye(n+1), W], [W.T, -k*np.eye(n+1)]]); e = np.sort(np.abs(np.linalg.eigvalsh(H)))[0]
    dev = max(dev, abs(e-np.hypot(k, s[-1]))/np.hypot(k, s[-1]))
check("from outside, the row is exactly one constant tie: beat^2 = push^2 + weight^2 at every push", dev < 1e-6)

print("\n10. THE BIAS (nonlinear part): weight goes as bias^n, so the measured pull of its ripple on each particle is n")
# sizes as collected on 2026-12-25 for the note coat-ripple-and-the-weights (size only, not the sign)
for name, kap, err in (("tau", .95, .12), ("bottom", .97, .12), ("muon", 1.14, .25)):
    print(f"   {name:7s} {kap:.2f} +- {err:.2f}: one stage on the supply is {abs(kap-1)/err:.1f} off, two stages {abs(kap-2)/err:.1f} off")

I0, d = 1.0, 1e-6; L0, b, a = 1.0, .02, .02
core = lambda i: 2*b*i*i                          # flux = L0 i - b i^3 (a core alike both ways): Lq - Ld = flux/i - d(flux)/di
mixer = lambda i: a*i                             # flux of the two axes with a term i0*(x^2 - y^2)
gain = lambda f: (np.log(f(I0*(1+d))) - np.log(f(I0)))/d
flux = lambda i: L0*i - b*i**3
Ld, Lq = (flux(I0+d)-flux(I0-d))/(2*d), flux(I0)/I0
check("a saturating core alike both ways gives 2 % more saliency for 1 % more bias, a mixer 1 %",
      np.isclose(Lq-Ld, core(I0), rtol=1e-6) and np.isclose(gain(core), 2, atol=1e-5) and np.isclose(gain(mixer), 1, atol=1e-5))
print("   W and Z: a coil's 1/L may go with the square of the bias, because the weight is the root of it. One again.")

print("\n11. THREE WEIGHTS AS ONE THREE-PHASE SET: amplitude = root of the weight, power = weight")
def common(ms):
    a = np.sqrt(np.array(ms, float)); V0 = a.mean(); V1 = (a*np.exp(2j*np.pi*np.arange(3)/3)).mean()
    P0, Pr = 3*V0**2, 3*2*abs(V1)**2; assert np.isclose(P0+Pr, sum(ms)); return P0/(P0+Pr)
s0 = common((.51099895, 105.6583755, 1776.93)); d = abs(common((.51099895, 105.6583755, 1776.93+.09))-s0)
print(f"   electron, muon, tau: {100*s0:.4f} % +- {100*d:.4f} in the common (zero-sequence) part, the rest in the two rotating parts")
print(f"   down, strange, bottom {100*common((4.70, 93.5, 4183)):.1f} %, up, charm, top {100*common((2.16, 1273, 172570)):.1f} % (weights as quoted, at different rates)")
check("electron, muon and tau: half common, half rotating, within the tau's error", abs(s0-.5) < 2*d)

print("\n12. HOW MANY VECTORS: one point of the electron as a quaternion with complex parts")
# quaternion as 4 numbers; left multiplication by i,j,k
qi = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]], float)
qj = np.array([[0, 0, -1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, -1, 0, 0]], float)
qk = qi@qj
p = np.array([.3, -.4, .5]); ph = p[0]*qi+p[1]*qj+p[2]*qk; Zr = np.zeros((4, 4))
# P = a + I b.  E P = I p P + w0 P*   (known equation, one biquaternion; checked by another thread 2026-12-25)
H = np.block([[np.eye(4), -ph], [ph, -np.eye(4)]])
e = np.sort(np.linalg.eigvals(H).real)
print("   eight real numbers, tones", e)
check("eight numbers, all at +-root(push^2+weight^2)", np.allclose(np.abs(e), np.sqrt(p@p+1)))
print("   light on the same axes: three electric and three magnetic parts, six of the eight; both scalar places are empty.")

bad = [n for n, t in ok if not t]
print(f"\n{len(ok)-len(bad)} of {len(ok)} checks pass"); assert not bad, bad
