"""Q1697, Q1698 and the picture's curves: windows that act too long or too short, one trim for all three particles, and the 24 neighbors with their 24 corners."""
import sys, time, itertools
import numpy as np
from beats import tie, waves, row, speed, rms, second, m, v, tie_between
t = time.time(); part = sys.argv[1]
def off(H, sh, x, n0): E, A, B = row(H, sh, 2, x, n0); return 1 - speed(A, B, 0)
if part == 'trim':
    H = waves(12); print(f"{len(H)} waves; a window with bumps of width b inside it, c across it, and a duration d (in beats) that is trimmed so that the electron's half runs at light's speed at its own swing")
    for b, c in [((.2, .2), (.2, .15), (.2, .1), (.15, .2), (.15, .1), (.25, .15))[int(i)] for i in sys.argv[2:]]:
        f = lambda d, x: off(H, (b, c, d), x, rms((b, c, d), 12)); xe = .0657; lo, hi = .02, .5
        for _ in range(26):
            mid = (lo + hi)/2
            if f(mid, xe) > 0: hi = mid
            else: lo = mid
        d = (lo + hi)/2; s = [f(d, x) for x in (xe, .389, .996)]; g = (f(d*1.01, xe) - f(d*.99, xe))/.02/xe**2
        print(f"   b = {b}, c = {c}: d = {d:.6f}; there electron off by {s[0]:+.0e}, muon {s[1]:+.1e}, tau {s[2]:+.1e}; one per cent more duration slows by {g/100:.1e} x^2   [{time.time()-t:.0f} s]", flush=True)
elif part == 'curve':
    H = waves(12); b = .2; C = .0112; xs = {'electron': .0657, 'muon': .389, 'tau': .996}; print("duration over width, speed minus light's for electron, muon, tau (swing in beats, root mean square over the beat), third harmonic / x^3")
    for r in (.25, .3, .375, .45, .5, .6, .7, .75, .8, .9, 1., 1.1, 1.2, 1.25, 1.35, 1.5, 1.65, 1.8, 2., 2.25, 2.5, 3., 4., 6.):
        sh = (b, b, b*r); n0 = rms(sh, 12); H4 = waves(8); E, A, B = row(H4, sh, 4, .1, n0); print(f"{r:.2f} " + " ".join(f"{-off(H, sh, x, n0):+.4e}" for x in xs.values()) + f" {tie_between(E, A, 1, 4)/1e-3:.5f}", flush=True)
    print(f"[{time.time()-t:.0f} s]")
elif part == 'geometry':
    P = [np.array(p) for p in itertools.product(range(-4, 5), repeat=4)]; P = [p/2 for p in P if len({int(q) % 2 for q in p}) == 1]; d = np.array([np.linalg.norm(p) for p in P]); near = [p for p, q in zip(P, d) if abs(q - 1) < 1e-9]
    print(f"voxels as events: corners at whole beats, middles at half beats. Nearest to one of them: {len(near)}, all at distance 1 (a cube edge, or a beat); next at {sorted(set(np.round(d, 6)))[2]}")
    for name, f in (("across a square window at the same moment", lambda p: p[3] == 0), ("across a six-sided window, half a beat before or after", lambda p: abs(p[3]) == .5), ("itself a beat before or after", lambda p: abs(p[3]) == 1)): print(f"   {name}: {sum(1 for p in near if f(p))}")
    # corners of the cell in space and time: points farthest from all events
    Q = [np.array(q) for q in itertools.product(np.arange(-1, 1.01, .25), repeat=4)]; near2 = np.array([p for p, q in zip(P, d) if q < 2.3]); r = np.array([np.linalg.norm(near2 - q, axis=1).min() for q in Q]); far = [q for q, s in zip(Q, r) if abs(s - r.max()) < 1e-9 and np.linalg.norm(q) < r.max() + 1e-9]; print(f"farthest points from all events, at distance {r.max():.4f}: {len(far)} round one voxel")
    om = np.exp(2j*np.pi/3); c = lambda u: np.cos(2*np.pi*u); w = lambda q: (c(q[1])*c(q[2]) + c(q[0])*c(q[3])) + om*(c(q[0])*c(q[2]) + c(q[1])*c(q[3])) + om**2*(c(q[0])*c(q[1]) + c(q[2])*c(q[3])); ph = [np.round(np.angle(w(q), deg=True)) % 360 for q in far]
    print("   the smoothest tie there: size " + ", ".join(str(s) for s in sorted({round(abs(w(q)), 6) for q in far})) + "; phases " + ", ".join(f"{int(a)} degrees at {ph.count(a)}" for a in sorted(set(ph))) + f"; on the voxels themselves {abs(w(np.zeros(4))):.0e}")
    sq = [q for q in far if abs(q[3]) == .5]; print(f"   of these, {len(sq)} lie half a beat before or after in the middle of the voxel's own square windows, {len(far)-len(sq)} at the voxel's own moment in the middle of the square windows between its neighbors")
    G = np.array([h for h in itertools.product(range(-3, 4), repeat=4) if sum(h) % 2 == 0 and any(h)]); s = (G**2).sum(1)
    print("waves of the pattern: 24 shortest of one length, the net's own symmetry: sum over them of (n.q)^4 / |q|^4 for n along an axis, a face diagonal, a random direction: " + ", ".join(f"{((G[s == 2] @ (n/np.linalg.norm(n)))**4).sum()/4:.6f}" for n in (np.array([1, 0, 0, 0.]), np.array([1, 1, 0, 0.]), np.array([.3, -.5, .7, .2]))))
    A4 = [p for p in itertools.permutations(range(4)) if np.linalg.det(np.eye(4)[list(p)]) > 0]; pairs = [frozenset(q) for q in itertools.combinations(range(4), 2)]; orb = {frozenset(p[i] for i in pairs[0]) for p in A4}; print(f"twelve even swaps of the four directions carry one plane into {len(orb)} of {len(pairs)} planes, so light's electric (three planes with time) and magnetic side (three without) get one load")
