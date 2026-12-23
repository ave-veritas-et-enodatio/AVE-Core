"""static checks of the run script, with no time stepping: (1) the torque is minus the gradient of the energy; (2) the ring starting state is the vibration of the paper part"""
import sys; sys.path.insert(0, '/tmp/calc')
import numpy as np, d4r
B = d4r.Block(4); print('spheres', B.NS, 'contacts', B.NC, 'contact length', np.linalg.norm(B.nv, axis=1).min(), np.linalg.norm(B.nv, axis=1).max())
R = np.tile(np.eye(3), (B.NS, 1, 1)); rng = np.random.default_rng(1)
for i in range(B.NS): R[i] = d4r.rot(rng.normal(size=3), rng.uniform(0, 1.0))
for full in (True, False):
    tau, Vc = B.torques(R, full); worst = 0
    for i in (0, 7, 100, 333):
        for e in np.eye(3):
            h = 1e-6; Rp = R.copy(); Rm = R.copy(); Rp[i] = d4r.rot(e, h) @ R[i]; Rm[i] = d4r.rot(e, -h) @ R[i]
            num = -(B.torques(Rp, full)[1].sum() - B.torques(Rm, full)[1].sum())/(2*h); worst = max(worst, abs(num - tau[i] @ e))
    print('full spring' if full else 'slide-only', ': largest difference between the torque and minus the energy gradient, random orientations up to 1 rad:', f'{worst:.1e}')
r, axes, pat, ctr = B.ring_through(0)
print('ring through sphere 0:', [int(i) for i in r]); print('sign patterns:', pat[0.25], pat[0.5]); print('distance of ring spheres from the ring centre:', np.round(B.dist_from(ctr)[r], 4))
for which in (0.25, 0.5):
    for full in (False, True):
        for A in (1e-4, 1e-2, 0.1):
            R = np.tile(np.eye(3), (B.NS, 1, 1)); phi = np.zeros((B.NS, 3))
            for t, i in enumerate(r): R[i] = d4r.rot(axes[t], A*pat[which][t]); phi[i] = A*pat[which][t]*axes[t]
            tau, Vc = B.torques(R, full); res = tau + which*phi; out = np.ones(B.NS, bool); out[r] = False
            print(f'w^2 {which}, {"full spring" if full else "slide-only"}, turn {A:g}: |torque + w^2 turn| on ring spheres / (w^2 A) = {np.abs(res[r]).max()/(which*A):.2e}; torque on outside spheres / (w^2 A) = {np.abs(tau[out]).max()/(which*A):.2e}; energy {Vc.sum():.6e} against 5 w^2 A^2 = {5*which*A*A:.6e}')
