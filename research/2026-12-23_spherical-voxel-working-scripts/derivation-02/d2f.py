"""Derivation 2, step (f): where the 7 and the 4 come from. Numerical check of the paper algebra.
A field theory with a 'velocity-type' field V and a 'strain-type' field S of one potential, Lagrangian L(V, S).
Probe plane wave on a uniform static background; wave vector across the background. n^2 = -(d2L/dV_e^2)/(d2L/dS_b^2)."""
import numpy as np
def second(L, V0, S0, which, u, h=1e-4):
    u = np.array(u, float)
    if which == 'V': f = lambda t: L(V0 + t*u, S0)
    else: f = lambda t: L(V0, S0 + t*u)
    return (f(h) - 2*f(0) + f(-h))/h**2
def shifts(L, kind, F0=1e-2):
    """index shifts (n - 1)/F0^2 for the two polarizations; background along z, wave vector along x"""
    z = np.array([0, 0, 1.0]); y = np.array([0, 1.0, 0]); O = np.zeros(3)
    V0, S0 = (F0*z, O) if kind == 'velocity' else (O, F0*z)
    out = {}
    # polarization 1: probe V along y, probe S along z (= x cross y);  polarization 2: probe V along z, probe S along -y
    for lab, ev, es in (('probe strain along the background', y, z), ('probe velocity along the background', z, y)):
        n2 = -second(L, V0, S0, 'V', ev)/second(L, V0, S0, 'S', es); out[lab] = (np.sqrt(n2) - 1)/F0**2
    return out
a = 1.0
models = [
 ("target form  (1/2)(V^2 - S^2) + a (V^2 - S^2)^2 + 7a (V.S)^2", lambda V, S: 0.5*(V@V - S@S) + a*(V@V - S@S)**2 + 7*a*(V@S)**2),
 ("strain^4 only  (1/2)(V^2 - S^2) + a S^4   (springs soften, inertia constant)", lambda V, S: 0.5*(V@V - S@S) + a*(S@S)**2),
 ("square-root form (both combinations under one root): quartic part (1/8)[(V^2-S^2)^2 + 4 (V.S)^2] * 8a", lambda V, S: 0.5*(V@V - S@S) + a*((V@V - S@S)**2 + 4*(V@S)**2)),
]
for name, L in models:
    print(name)
    for kind in ('strain', 'velocity'):
        r = shifts(L, kind)
        vals = list(r.values())
        tail = f"   ratio larger/smaller = {max(vals)/min(vals):.4f}" if min(abs(v) for v in vals) > 1e-2 else "   no shift (values below 1e-2 are finite-difference noise)"
        print(f"   background of the {kind} type: " + "; ".join(f"{k}: (n-1)/(a F0^2) = {v/a:.4f}" for k, v in r.items()) + tail)
