# Two drains in a plain liquid without friction, two charges, and a level that sags.
# Which way do like ones push? Worked by hand here, to test the sentences in framing 102 after the check
# "strain or flow" was settled (independent-audit/strain-or-flow-2026-12-30/readers/settle/). Paper only, nothing is run on an engine.
# Run: python3 -I two_drains.py   (some seconds)
import numpy as np

rho, Q, d = 1.0, 1.0, 1.0                   # density, swallowed volume per second, distance of the two drains
def drain(x, x0, q):                        # speed of the liquid round one drain (q > 0 swallows)
    r = x - x0
    return -q*r/(4*np.pi*np.linalg.norm(r, axis=-1, keepdims=True)**3)

def on_skin(a, q1, q2, n=60, m=120):
    """force on what sits inside a small open skin of radius a round drain 1, along the line to drain 2"""
    c, w = np.polynomial.legendre.leggauss(n)
    ph = 2*np.pi*(np.arange(m) + 0.5)/m
    C, P = np.meshgrid(c, ph, indexing='ij'); W = np.repeat(w[:, None], m, 1)*2*np.pi/m
    S = np.sqrt(1 - C**2)
    nrm = np.stack([C, S*np.cos(P), S*np.sin(P)], -1)        # x runs from drain 1 to drain 2
    u = drain(a*nrm, np.zeros(3), q1) + drain(a*nrm, np.array([d, 0, 0]), q2)
    p = -0.5*rho*(u**2).sum(-1)                              # Bernoulli, steady, no friction
    un = (u*nrm).sum(-1)
    press = -(p[..., None]*nrm*W[..., None]).sum((0, 1))*a*a
    swal = -(rho*un[..., None]*u*W[..., None]).sum((0, 1))*a*a
    return press[0], swal[0]

unit = rho*Q*Q/(4*np.pi*d*d)
print("force on drain 1, in units of rho Q^2 / (4 pi d^2). Plus means toward the other one")
for name, q1, q2 in (("two drains", Q, Q), ("two taps", -Q, -Q), ("a tap and a drain", -Q, Q)):
    p, s = on_skin(1e-3, q1, q2)
    print(f"  {name:18s} pressure alone {p/unit:+.4f}   push of what's swallowed {s/unit:+.4f}   both {(p+s)/unit:+.4f}")
p, s = on_skin(1e-3, Q, Q)
assert abs((p+s)/unit - 1) < 1e-3 and abs(p/unit + 1/3) < 1e-3
f = [sum(on_skin(1e-3, Q, Q)) ]
d = 2.0; g = sum(on_skin(1e-3, Q, Q)); d = 1.0
print(f"  twice as far: {f[0]/g:.3f} times weaker (4 = by the square)")

# The energy of two like sources, field against field: cross part of the integral of (field of 1)·(field of 2) = Q1 Q2/(4 pi d)
# A shift that every wall resists: the sources' amounts are kept, energy = 1/2 field^2. It falls as they part: push apart.
# A level that sags under a weight: the weights go down, and what they lose is twice what the sheet stores: total = -1/2 field^2: pull together.
E = lambda d: 1/(4*np.pi*d)
h = 1e-5
shift = -(E(1+h) - E(1-h))/(2*h)            # plus = push apart
sag = -(-(E(1+h)) + E(1-h))/(2*h)
print(f"two like sources, energy kept in a shift: {shift*4*np.pi:+.3f} (plus = apart);  under a sagging level: {sag*4*np.pi:+.3f}")
assert shift > 0 > sag

# How dense the stuff would have to be, if a magnet's field energy were a stream at Lodge's limit
u1T = 1/(2*4e-7*np.pi)
for v, who in ((1.77, "worked here, one way"), (1.65, "the check"), (1.11, "Lodge's own figure")):
    print(f"field of 1 T holds {u1T:.3g} J/m^3; at most {v} m/s ({who}) -> at least {2*u1T/v**2/1000:.0f} times water")
print("Energy: the drains' liquid is swallowed all the time, and nobody has said who feeds it. The two fields are paid once and given back.")
