"""Known physics as a function: settings in, measured numbers out.

Two layers.
  carry()        carries the strengths from one part (size a) up to the top quark's scale. How fast they
                 change on the way is a count of what there is, so geometry fixes that.
  numbers()      turns the strengths at the top's scale into the 26 numbers as we measure them.
Everything is in GeV inside. Only numpy.
"""
import numpy as np
from math import pi, sqrt, log, exp

# ---------------------------------------------------------------- units (CODATA 2022, PDG 2026)
C, H, E, G = 299792458.0, 6.62607015e-34, 1.602176634e-19, 6.67430e-11
HB = H / (2 * pi)
GEV = 1e9 * E                                  # J
MZ = 91.1879                                   # GeV
MTOP = 172.60                                  # GeV, the scale where our settings are quoted
def planck_energy_J(c=C, h=H, G_=G): return sqrt(h / (2 * pi) * c**5 / G_)
def planck_length(c=C, h=H, G_=G): return sqrt(h / (2 * pi) * G_ / c**3)
def planck_density(c=C, h=H, G_=G): return c**7 / (h / (2 * pi) * G_**2)

# ---------------------------------------------------------------- counts: the slopes come out of what there is
def slopes():
    """One-loop slopes from the list of what there is: (copies, color count, weak count, hypercharge)."""
    left_handed = [  # three copies each; hypercharge Y with charge = T3 + Y
        (3, 3, 2, 1/6), (3, 3, 1, -2/3), (3, 3, 1, 1/3), (3, 1, 2, -1/2), (3, 1, 1, 1.0), (3, 1, 1, 0.0)]
    higgs = [(1, 1, 2, 1/2)]
    f1 = sum(n * c * w * y**2 for n, c, w, y in left_handed) * 3 / 5
    f2 = sum(n * c * 0.5 for n, c, w, y in left_handed if w == 2)
    f3 = sum(n * w * 0.5 for n, c, w, y in left_handed if c == 3)
    s1 = sum(n * c * w * y**2 for n, c, w, y in higgs) * 3 / 5
    s2 = sum(n * c * 0.5 for n, c, w, y in higgs if w == 2)
    b1 = 2/3 * f1 + 1/3 * s1
    b2 = -11/3 * 2 + 2/3 * f2 + 1/3 * s2
    b3 = -11/3 * 3 + 2/3 * f3
    return b1, b2, b3
B1, B2, B3 = slopes()

# ---------------------------------------------------------------- mixing patterns
def mixing(a12, a23, a13, d):
    s12, c12, s23, c23, s13, c13 = np.sin(a12), np.cos(a12), np.sin(a23), np.cos(a23), np.sin(a13), np.cos(a13)
    e = np.exp(1j * d)
    return np.array([[c12*c13, s12*c13, s13/e],
                     [-s12*c23 - c12*s23*s13*e, c12*c23 - s12*s23*s13*e, s23*c13],
                     [s12*s23 - c12*c23*s13*e, -c12*s23 - s12*c23*s13*e, c23*c13]])
def angles(V):
    """The three angles and the twist, read off without caring how the copies are labeled by phases."""
    A = np.abs(V)
    s13 = A[0, 2]; c13 = sqrt(max(0.0, 1 - s13**2))
    a12, a23 = np.arctan2(A[0, 1], A[0, 0]), np.arctan2(A[1, 2], A[2, 2])
    s12, c12, s23, c23 = np.sin(a12), np.cos(a12), np.sin(a23), np.cos(a23)
    J = np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1]))
    sd = J / (s12*c12*s23*c23*s13*c13**2)
    # |V21|^2 = s12^2 c23^2 + c12^2 s23^2 s13^2 + 2 s12 c12 s23 c23 s13 cos d
    cd = (A[1, 0]**2 - s12**2*c23**2 - c12**2*s23**2*s13**2) / (2*s12*c12*s23*c23*s13)
    return a12, a23, np.arcsin(s13), np.arctan2(sd, cd) % (2*pi)
def split(Y):
    """Left pattern and strengths of a table of grips, smallest first."""
    w, U = np.linalg.eigh(Y @ Y.conj().T)
    return U, np.sqrt(np.abs(w))

# ---------------------------------------------------------------- color's strength at low energies, and what it does to quark weights
Z3 = 1.2020569031595942
def _beta(nf):
    """Four loops, for x = strength / pi, as d x / d ln(mu)."""
    b0 = (11 - 2/3*nf) / 4; b1 = (102 - 38/3*nf) / 16; b2 = (2857/2 - 5033/18*nf + 325/54*nf**2) / 64
    b3 = (149753/6 + 3564*Z3 - (1078361/162 + 6508/27*Z3)*nf + (50065/162 + 6472/81*Z3)*nf**2 + 1093/729*nf**3) / 256
    return b0, b1, b2, b3
def alpha_s(mu, asz, mc=1.2729, mb=4.186):
    """Four loops, with the count of quarks stepping at charm and bottom."""
    def run(a, m1, m2, nf, n=60):
        b = _beta(nf); f = lambda x: -2*(b[0]*x**2 + b[1]*x**3 + b[2]*x**4 + b[3]*x**5)
        dt = log(m2 / m1) / n; x = a/pi
        for _ in range(n):
            k1 = f(x); k2 = f(x + dt*k1/2); k3 = f(x + dt*k2/2); k4 = f(x + dt*k3)
            x += dt * (k1 + 2*k2 + 2*k3 + k4) / 6
        return x*pi
    step = lambda a: a * (1 + 11/72*(a/pi)**2)
    if mu >= mb: return run(asz, MZ, mu, 5)
    a = step(run(asz, MZ, mb, 5))
    if mu >= mc: return run(a, mb, mu, 4)
    return run(step(run(a, mb, mc, 4)), mc, mu, 3)
def cfun(a, nf):
    x = a / pi
    return {5: (23*x/6)**(12/23) * (1 + 1.175*x + 1.501*x*x), 4: (25*x/6)**(12/25) * (1 + 1.014*x + 1.389*x*x),
            3: (9*x/2)**(4/9) * (1 + 0.895*x + 1.371*x*x)}[nf]
def quark_factor(q, asz):
    """measured weight over the weight at the top's scale"""
    mc, mb = 1.2729, 4.186
    at, ab, ac = alpha_s(MTOP, asz), alpha_s(mb, asz), alpha_s(mc, asz)
    if q == 'top': x = at/pi; return 1 + 4/3*x + 10.9*x**2 + 80*x**3                     # the top as it's read off
    fb = cfun(ab, 5) / cfun(at, 5)
    if q == 'bottom': return fb
    fc = fb * cfun(ac, 4) / cfun(ab, 4)
    if q == 'charm': return fc
    return fb * cfun(alpha_s(2.0, asz), 4) / cfun(ab, 4)
def lepton_factor(m, a=1/137.036): return 1 / (1 - a/pi * (1 + 1.5 * log(MTOP / m)))
def color_scale(asz, mc, mb):
    """Color's own size with three light quarks, in GeV (four loops, the usual definition)."""
    a = alpha_s(mc * 0.9999999, asz, mc, mb) / pi; b0, b1, b2, b3 = _beta(3)
    xs = np.linspace(0, a, 401)[1:] - a/800
    rest = np.sum(1/(xs**2*(b0 + b1*xs + b2*xs**2 + b3*xs**3)) - 1/(b0*xs**2) + b1/(b0**2*xs)) * a/400
    L = 1/(b0*a) + b1/b0**2 * log(b0*a) - rest
    return mc * exp(-L/2)

# ---------------------------------------------------------------- from the Z's scale to the numbers as measured
QUARKS = ['up', 'down', 'strange', 'charm', 'bottom', 'top']
LEPTONS = ['me', 'mu', 'tau']
NEUTRINOS = ['nu1', 'nu2', 'nu3']
WEIGHTS = LEPTONS + QUARKS + NEUTRINOS
MIX = ['q12', 'q23', 'q13', 'qd', 'n12', 'n23', 'n13', 'nd']
IDS26 = ['alpha', 'dark', 'me', 'bias', 'weak', 'higgs', 'color', 'mu', 'tau'] + QUARKS + NEUTRINOS + MIX
LIGHT_HADRONS = 0.3372                          # an input: fitted to one more reading, how much light quarks add to 1/137 on the way to the Z (0.337 +- 0.011). It stands for where they stop counting, over color's own size
def flicker(m, asz):
    """How much 1/137 falls short at the Z: the charged ones that flicker in between."""
    lam = color_scale(asz, m['charm'], m['bottom'])
    s = sum(log(MZ / m[k]) for k in LEPTONS)
    s += 4/3 * log(MZ / m['charm']) + 1/3 * log(MZ / m['bottom']) + 2 * log(MZ / (LIGHT_HADRONS * lam))
    return 2 / (3*pi) * s
TROUGH = 0.9757                                  # first correction between the trough's steepness and the ripple's weight (1307.3536: 0.12604 for 125.15 GeV)
B1Z, B2Z = B1 - 17/30, B2 - 1/2                  # slopes between the Z and the top, without the top
def strengths_at_z(g1, g2):
    t = log(MTOP / MZ) / (2*pi)
    return 1 / (4*pi/g1**2 + B1Z*t), 1 / (4*pi/g2**2 + B2Z*t)
def color_at_z(g3):
    """color's strength at the Z from its strength at the top's scale"""
    want = g3**2 / (4*pi); lo, hi = want*0.9, want*1.4
    for _ in range(60):
        mid = (lo + hi) / 2
        if alpha_s(MTOP, mid) < want: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def numbers(z):
    """z: settings at the top's scale: g1 g2 g3 lam v, y_<weight> for all twelve, the eight angles, dark (J/m3)."""
    n = {}
    g1, g2, g3, v = z['g1'], z['g2'], z['g3'], z['v']
    asz = color_at_z(g3)
    for k in LEPTONS: n[k] = z['y_'+k] * v / sqrt(2)
    for k in LEPTONS: n[k] *= lepton_factor(n[k])
    for k in QUARKS: n[k] = z['y_'+k] * v / sqrt(2) * quark_factor(k, asz)
    for k in NEUTRINOS: n[k] = z['y_'+k] * v / sqrt(2)
    n['color'] = asz
    a1, a2 = strengths_at_z(g1, g2)
    ainv = 1/a2 + 1/(0.6*a1)
    n['weak'] = 1 / (a2 * ainv)
    n['alpha'] = 1 / (ainv + flicker(n, asz))
    n['bias'] = v / sqrt(2)
    l = z['lam'] / TROUGH; n['higgs'] = sqrt(2*l) * v if l > 0 else -sqrt(-2*l) * v
    for k in MIX: n[k] = z[k]
    n['dark'] = z['dark']
    return n
def settings_from(n):
    """The other way round: which settings at the top's scale give these measured numbers."""
    z = {}
    v = n['bias'] * sqrt(2); z['v'] = v
    z['g3'] = sqrt(4*pi*alpha_s(MTOP, n['color']))
    ainv = 1/n['alpha'] - flicker(n, n['color']); t = log(MTOP / MZ) / (2*pi)
    z['g2'] = sqrt(4*pi / (ainv*n['weak'] - B2Z*t)); z['g1'] = sqrt(4*pi / (0.6*ainv*(1 - n['weak']) - B1Z*t))
    z['lam'] = TROUGH * (n['higgs']/v)**2 / 2
    for k in LEPTONS:                           # solve m0 * factor(m0) = measured
        lo, hi = 0.5*n[k], n[k]
        for _ in range(80):
            mid = (lo + hi) / 2
            if mid * lepton_factor(mid) < n[k]: lo = mid
            else: hi = mid
        z['y_'+k] = (lo + hi) / 2 * sqrt(2) / v
    for k in QUARKS: z['y_'+k] = n[k] / quark_factor(k, n['color']) * sqrt(2) / v
    for k in NEUTRINOS: z['y_'+k] = n[k] * sqrt(2) / v
    for k in MIX: z[k] = n[k]
    z['dark'] = n['dark']
    return z

# ---------------------------------------------------------------- from one part to the top's scale
def _tables(z):
    Vq, Vn = mixing(*[z[k] for k in MIX[:4]]), mixing(*[z[k] for k in MIX[4:]])
    d = lambda ks: np.diag([z['y_'+k] for k in ks]).astype(complex)
    Yu = d(['up', 'charm', 'top']); Yd = Vq @ d(['down', 'strange', 'bottom'])
    Ye = d(LEPTONS); Yn = Vn @ d(NEUTRINOS)
    return Yu, Yd, Ye, Yn
def _untable(T):
    Yu, Yd, Ye, Yn = T
    z = {}
    Uu, su = split(Yu); Ud, sd = split(Yd); Ue, se = split(Ye)
    Un, sn = split(Yn / np.max(np.abs(Yn))); sn = sn * np.max(np.abs(Yn))
    for k, s in zip(['up', 'charm', 'top'], su): z['y_'+k] = s
    for k, s in zip(['down', 'strange', 'bottom'], sd): z['y_'+k] = s
    for k, s in zip(LEPTONS, se): z['y_'+k] = s
    for k, s in zip(NEUTRINOS, sn): z['y_'+k] = s
    z.update(zip(MIX[:4], angles(Uu.conj().T @ Ud))); z.update(zip(MIX[4:], angles(Ue.conj().T @ Un)))
    return z
LOOPS = 2
def _slope(y):
    g1, g2, g3, lam, T = y
    Yu, Yd, Ye, Yn = T
    S = [M @ M.conj().T for M in T]
    tr = np.real(3*np.trace(S[0]) + 3*np.trace(S[1]) + np.trace(S[2]) + np.trace(S[3]))
    tr4 = np.real(3*np.trace(S[0]@S[0]) + 3*np.trace(S[1]@S[1]) + np.trace(S[2]@S[2]) + np.trace(S[3]@S[3]))
    k = 1 / (16*pi**2); gp2 = 0.6*g1**2; I = np.eye(3)
    dT = (k * ((1.5*(S[0]-S[1]) + (tr - 17/20*g1**2 - 9/4*g2**2 - 8*g3**2)*I) @ Yu),
          k * ((1.5*(S[1]-S[0]) + (tr - 1/4*g1**2 - 9/4*g2**2 - 8*g3**2)*I) @ Yd),
          k * ((1.5*(S[2]-S[3]) + (tr - 9/4*g1**2 - 9/4*g2**2)*I) @ Ye),
          k * ((1.5*(S[3]-S[2]) + (tr - 9/20*g1**2 - 9/4*g2**2)*I) @ Yn))
    dl = k * (24*lam**2 + 4*lam*tr - 2*tr4 - lam*(9*g2**2 + 3*gp2) + 3/8*(2*g2**4 + (g2**2 + gp2)**2))
    d1, d2, d3 = k*B1*g1**3, k*B2*g2**3, k*B3*g3**3
    if LOOPS > 1:                               # second loop, with the top as the only strong grip (Luo and Xiao 2003, Buttazzo and others 2013)
        kk = k*k; t2 = np.real(np.trace(S[0])); a, b, c = g1**2, g2**2, g3**2
        d1 += kk*g1**3*(199/50*a + 27/10*b + 44/5*c - 17/10*t2)
        d2 += kk*g2**3*(9/10*a + 35/6*b + 12*c - 3/2*t2)
        d3 += kk*g3**3*(11/10*a + 9/2*b - 26*c - 2*t2)
        w, U = np.linalg.eigh(S[0]); P = np.outer(U[:, -1], U[:, -1].conj())
        top2 = -12*t2**2 + t2*(36*c + 225/16*b + 393/80*a - 12*lam) + 6*lam**2 - 108*c**2 + 9*c*b + 19/15*c*a - 23/4*b**2 - 9/20*a*b + 1187/600*a**2
        dT = (dT[0] + kk*top2*(P @ Yu), dT[1], dT[2], dT[3])
        dl += kk*(-312*lam**3 - 144*lam**2*t2 - 3*lam*t2**2 + 30*t2**3 + 80*lam*t2*c - 32*t2**2*c + lam*t2*(45/2*b + 17/2*a) - 8/5*t2**2*a
                  + lam**2*(108*b + 108/5*a) + lam*(1887/200*a**2 - 73/8*b**2 + 117/20*a*b) + t2*(63/10*a*b - 9/4*b**2 - 171/50*a**2)
                  + 305/16*b**3 - 289/80*b**2*a - 1677/400*b*a**2 - 3411/2000*a**3)
    return (d1, d2, d3, dl, dT)
def carry(z, m1, m2, steps=60):
    """Carry the strengths from scale m1 to m2 (GeV). v and dark ride along, they are set in the bulk."""
    y = (z['g1'], z['g2'], z['g3'], z['lam'], _tables(z)); h = log(m2/m1) / steps
    add = lambda y, d, s: (y[0]+s*d[0], y[1]+s*d[1], y[2]+s*d[2], y[3]+s*d[3], tuple(a+s*b for a, b in zip(y[4], d[4])))
    for _ in range(steps):
        k1 = _slope(y); k2 = _slope(add(y, k1, h/2)); k3 = _slope(add(y, k2, h/2)); k4 = _slope(add(y, k3, h))
        y = (*[y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(4)],
             tuple(y[4][j] + h/6*(k1[4][j]+2*k2[4][j]+2*k3[4][j]+k4[4][j]) for j in range(4)))
    out = dict(g1=y[0], g2=y[1], g3=y[2], lam=y[3], v=z['v'], dark=z['dark'])
    out.update(_untable(y[4]))
    return out

# ---------------------------------------------------------------- what already follows from the 26
PROTON = 2.77                                    # a proton over color's own size, by sums on nets of points that don't use the measured proton: 2.77 +- 0.07 (arXiv 2211.03744 with 2501.06633, joined by the audit)
LIGHT_SHARE = {'up': (0.0142, 2.16e-3), 'down': (0.0242, 4.70e-3), 'strange': (0.0577, 92.9e-3)}      # share of a proton's weight that goes with each light quark's (arXiv 2007.03319), at these weights
def follows(n, c=C, h=H, e=E, G_=G):
    """Numbers that known physics calculates. n in GeV (dark in J/m3)."""
    hb = h/(2*pi); a = n['alpha']; m = n['me']*1e9*e/c**2; out = {}
    Z0 = 2*a*h/e**2
    out['z0'] = Z0; out['eps0'] = 1/(Z0*c); out['mu0'] = Z0/c
    out['rydberg'] = a**2 * n['me']*1e9 / 2
    out['bohr'] = hb/(m*c*a)
    out['wave'] = hb/(m*c)
    out['pairfield'] = m**2*c**3/(e*hb)
    out['thomson'] = 8*pi/3 * (a*hb/(m*c))**2
    x = a/pi
    out['magnet'] = x/2 - 0.328478965579193*x**2 + 1.181241456587*x**3 - 1.912245764*x**4 + 5.89*x**5 + 4.45e-12
    aZ = 1/(1/a - flicker(n, n['color'])); v = n['bias']*sqrt(2)
    g2 = sqrt(4*pi*aZ/n['weak'])
    rho = 1 + 3*n['top']**2/(16*pi**2*v**2)
    out['w'] = g2*v/2
    out['z'] = out['w'] / sqrt(1 - n['weak']) / sqrt(rho)
    gf = 1/(sqrt(2)*v**2)
    r = (n['me']/n['mu'])**2
    phase = 1 - 8*r + 8*r**3 - r**4 - 12*r**2*log(r)
    width = gf**2 * n['mu']**5/(192*pi**3) * phase * (1 + a/(2*pi)*(25/4 - pi**2))
    out['muonlife'] = hb/(width*1e9*e)
    out['proton'] = PROTON * color_scale(n['color'], n['charm'], n['bottom']) * (1 + sum(f*(n[k]/w - 1) for k, (f, w) in LIGHT_SHARE.items()))
    out['pushpull'] = a*hb*c/(G_*m**2)
    out['growth'] = sqrt(8*pi*G_*n['dark']/(3*c**2))
    out['fluxquantum'] = h/(2*e); out['hall'] = h/e**2
    return out
if __name__ == '__main__':
    print('slopes', B1, 41/10, B2, -19/6, B3)
