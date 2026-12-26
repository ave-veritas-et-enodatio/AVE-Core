"""Q972: four ports and the own beat as a fifth wire of the same kind (the four-direction cousin of diamond).
Two kinds of voxel: one holds on to its next beat, the other to its last.  A plain wave: five times a voxel's value = the sum over its five wires."""
import itertools
import numpy as np
n3 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])/3**.5
b = np.vstack([[1, 0, 0, 0], np.c_[-np.ones(4)/4, 15**.5/4*n3]]); assert np.allclose(b @ b.T, 1.25*np.eye(5) - .25)

def energies(k, axis):
    """all E with 25 = f(p) f(-p), p = i E axis + k, k square to the axis; as roots of a polynomial in exp(E/4) or by the mirror form"""
    k = np.asarray(k, float); out = []
    x = b @ k; t = b @ axis
    if np.allclose(sorted(np.round(t*4, 9)), [-1, -1, -1, -1, 4]):       # beat along a wire: y = exp(5E/4)
        g = np.exp(1j*x[1:]).sum(); r = np.roots([g, 1 + abs(g)**2 - 25, np.conj(g)]); return np.log(r.astype(complex))*4/5
    m = np.where(np.abs(t) > 1e-9)[0]; h = [i for i in range(5) if i not in m]; tau = abs(t[m[0]])   # beat along a difference of two wires
    e = np.exp(1j*x[m[0]]); H = np.exp(1j*x[h]).sum(); r = np.roots([4, 4*(e*np.conj(H)).real, abs(H)**2 - 25]); return np.arccosh(r.astype(complex))/tau

def newton(k, axis, E):
    """second way: 25 = f(p) f(-p) solved without the closed form"""
    for _ in range(60):
        F = lambda E: np.exp(1j*(b @ (1j*E*axis + k))).sum()*np.exp(-1j*(b @ (1j*E*axis + k))).sum() - 25
        d = 1e-6*(1+abs(E)); E = E - F(E)*2*d/(F(E+d) - F(E-d))
    return E

if __name__ == '__main__':
    t = np.array([1., 0, 0, 0]); port = b[1].copy(); port[0] = 0; port /= np.linalg.norm(port); axis1 = np.array([0, 0, 0, 1.]); edge = np.array([0, 1, 1, 0])/2**.5; rng = np.random.default_rng(3); odd = np.r_[0, rng.normal(size=3)]; odd /= np.linalg.norm(odd)
    print("beat along the own wire. E for a plain wave; b = one wire = one beat. By hand: grows or fades by s^3 (sum of c^3) k^3/30, s^2 = 15/16")
    for name, d in (("along a port", port), ("the other way", -port), ("along an edge of the cube", axis1), ("along a face's diagonal", edge), ("some direction", odd)):
        c3 = ((n3 @ d[1:])**3).sum(); row = []
        for kb in (.01, .1, .2, .3):
            E = energies(kb*d, t); E = E[np.argmin(np.abs(E - kb))]; N = newton(kb*d, t, kb*(1+.01j)); row.append(f"kb={kb}: speed {E.real/kb:.6f}, grows {E.imag/kb**3:+.5f} (kb)^3 [second way {abs(E-N):.0e}]")
        print(f"   {name:26s} by hand {-(15/16)**1.5*c3/30:+.5f}: " + "; ".join(row))
    m = (b[1] - b[2]); m /= np.linalg.norm(m); print("\nbeat laid so that the net is its own mirror image in time (along the difference of two wires)")
    print("   steps in time of the five wires:", np.round(b @ m, 4), "-> wires that join a voxel to itself later:", int(sum(np.allclose(v, (v @ m)*m) for v in b)), "; the own next beat lies two wires away, after", round(float((b[1]-b[2]) @ m), 4), "wire lengths")
    B = np.linalg.svd(m[None])[2][1:]
    for kb in (.01, .1, .3, 1., 3.):
        worst = 0; sp = []
        for _ in range(200):
            q = rng.normal(size=3) @ B; q *= kb/np.linalg.norm(q); E = energies(q, m); worst = max(worst, np.abs(E.imag).min(), 0); E = E[np.argmin(np.abs(E.imag))]; sp.append(E.real/kb)
        print(f"   kb={kb}: speed from {min(sp):.6f} to {max(sp):.6f} over 200 directions, grows by at most {worst:.0e}")
    print("\nwhat that growth would mean, beat along the own wire, wave along a port: e-folds on the way")
    hc = 1.973269804e-7
    for a in (3.5e-29, 1e-31, 1.616e-35):
        yr = 9.4607e15; print(f"   {a:g} m: " + ", ".join(f"{name} {0.026893*(E*a/hc)**3*(L/a):.1e}" for name, E, L in (("X-ray 10 keV over 13 billion light years", 1e4, 1.3e10*yr), ("gamma ray 1 GeV over 10 billion", 1e9, 1e10*yr), ("1 TeV over 400 million", 1e12, 4e8*yr), ("electron beam 100 GeV round 27 km a million times", 1e11, 2.7e10))))
