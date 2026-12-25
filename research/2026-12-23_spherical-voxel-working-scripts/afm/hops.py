"""Q1673, Q1674: an electron that hops between the two sets of voxels: the mismatch between neighbors is its weight; and how fine a coupling has to sit to make a tiny one."""
import numpy as np
rng = np.random.default_rng(3)
def check(name, dirs, count=40):
    """two sets of voxels, two spin states a voxel, any hop matrices along `dirs`, swing +-D on the two sets"""
    worst = 0
    for _ in range(count):
        T = [rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)) for _ in dirs]; k = rng.uniform(-3, 3, 3); D = 10**rng.uniform(-3, 1)
        t = sum(a*np.exp(1j*np.dot(k, d)) for a, d in zip(T, dirs)); H = np.block([[D*np.eye(2), t], [t.conj().T, -D*np.eye(2)]])
        e = np.sort(np.abs(np.linalg.eigvalsh(H))); s = np.sort(np.repeat(np.linalg.svd(t, compute_uv=False), 2)); worst = max(worst, np.abs(e - np.sqrt(s*s + D*D)).max()/e.max())
    print(f"  {name}: E^2 = hop^2 + swing^2 to {worst:.0e} ({count} draws of hop matrices, wave numbers and swings)")
cube = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; port = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]; body = [(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]
for n, d in (('cubic net, 6 neighbors', cube), ('four-port net', port), ('K1, 8 unlike neighbors', body)): check(n, np.array(d, float))
# the standard net electron on a cubic net: E^2 = t^2 (sin^2 + sin^2 + sin^2) + swing^2; a coupling g a contact makes the swing: 1/g = mean of 1/E
def I(D, n=220):
    # fold to one node and map: k = pi/2 x^3-like stretch near the node for small D
    x, w = np.polynomial.legendre.leggauss(n); x = (x+1)/2; w = w/2; k = np.pi/2*x**3; j = np.pi/2*3*x**2*w; s = np.sin(k)**2
    S = s[:, None, None] + s[None, :, None] + s[None, None, :]; J = j[:, None, None]*j[None, :, None]*j[None, None, :]
    return (J/np.sqrt(S + D*D)).sum()/(np.pi/2)**3
I0 = I(0.); print(f"\n  self-made swing on the cubic net: mean of 1/hop {I0:.6f}; threshold coupling {1/I0:.4f} hops")
Ds = np.array([.02, .04, .08]); y = np.array([(I0 - I(D))/I0 for D in Ds]); a, b = np.polyfit(np.log(1/Ds), y/Ds**2, 1)
print("  swing: distance from the threshold", "; ".join(f"{D}: {v:.2e} (form {D*D*(a*np.log(1/D)+b):.2e})" for D, v in zip(Ds, y)), f"; slope {a:.4f}, by hand 8/(4 pi^2)/I0 = {8/(4*np.pi**2)/I0:.4f}")
for name, D in (('3.5e-29 m', .511e-3/5.64e12), ('1e-31 m', .511e-3/1.973e15)): print(f"  weight of the electron at {name}: swing {D:.2e} of a beat; the coupling has to sit within {D*D*(8/(4*np.pi**2)/I0*np.log(1/D)+b):.1e} of the threshold")
