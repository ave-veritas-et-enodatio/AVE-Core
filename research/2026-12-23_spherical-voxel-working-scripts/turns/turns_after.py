"""Added after the fixed lines were worked: how far the twist at each contact carries a line round the tube in one trip round a ring of six,
and how a charge's circulation fares on an uneven ring. Static geometry and eigenvalues only.
Usage: turns_after.py <out json>"""
import sys, json, numpy as np
OUTFILE = sys.argv[1]; R = {}
b = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
steps = [b[1], -b[2], b[3], -b[1], b[2], -b[3]]; X = np.cumsum([np.zeros(3)] + steps, axis=0); assert np.linalg.norm(X[6]) < 1e-12         # the six centres of a ring on the four-port net
def turn(n, t, v): return v * np.cos(t) + np.cross(n, v) * np.sin(t) + n * (n @ v) * (1 - np.cos(t))
def carry(n, m, v):                                                                                                                        # straight across a voxel, from one contact's axis to the next
    a = np.cross(n, m); return turn(a / np.linalg.norm(a), np.arccos(n @ m), v)
def line(theta, trips, rad=0.12, seg=60):
    """a line beside the ring's centre line that turns by theta at each contact and goes straight across each voxel"""
    v = np.cross(steps[0], [0.3, 0.5, 0.81]); v /= np.linalg.norm(v); v0 = v.copy(); P = []
    for k in range(6 * trips):
        n = steps[k % 6]
        for s in np.linspace(0.12, 0.88, seg): P.append(X[k % 6] + s * n + rad * turn(n, theta * (s - .12) / .76, v))
        v = turn(n, theta, v); v = carry(n, steps[(k + 1) % 6], v)
    return np.array(P), float(np.degrees(np.arccos(np.clip(v @ v0, -1, 1))))
def link(A, B, view):
    """whole number of times two closed lines go round each other, by signed crossings in one view"""
    q = np.linalg.qr(np.array([view, [0.2, 0.9, 0.1], [0.5, -0.3, 0.8]]).T)[0]; A = A @ q; B = B @ q; tot = 0; sg = np.sign(np.linalg.det(q))
    for i in range(len(A)):
        a, da = A[i], A[(i + 1) % len(A)] - A[i]; db = np.roll(B, -1, 0) - B; w = B - a
        den = da[1] * db[:, 2] - da[2] * db[:, 1]
        with np.errstate(divide="ignore", invalid="ignore"): s = (w[:, 1] * db[:, 2] - w[:, 2] * db[:, 1]) / den; t = (w[:, 1] * da[2] - w[:, 2] * da[1]) / den
        hit = (s >= 0) & (s < 1) & (t >= 0) & (t < 1); h = (a[0] + s * da[0]) - (B[:, 0] + t * db[:, 0]); tot += (np.sign(den) * np.sign(h))[hit].sum()
    return float(tot * sg / 2)
core = lambda trips: np.array([X[k] + s * steps[k] for k in range(6) for s in np.linspace(0, 1, 7)[:-1]])
R["pitch"] = {}
for deg, trips in ((120, 1), (90, 1), (90, 2), (60, 1), (180, 1), (-120, 1), (0, 1)):
    P, off = line(np.radians(deg), trips); R["pitch"]["%d degrees, %d trips" % (deg, trips)] = dict(back_out_of_place_deg=off, turns_round_the_tube=[link(P, core(1), v) for v in ([0.31, 0.77, 0.55], [0.9, -0.2, 0.37])] if off < 1e-4 else None)
t = 6.6885e14 * 9.1093837139e-31 * 299792458.0 ** 2; h = 6.62607015e-34
R["uneven"] = dict(swap_time_s_at_0p1_hop=h / (0.0323836821365302 * t), electron_cycle_s=h / (9.1093837139e-31 * 299792458.0 ** 2), unevenness_for_one_swap_an_electron_cycle_in_hops=3 / 6.6885e14)
json.dump(R, open(OUTFILE, "w"), indent=1); print(json.dumps(R, indent=1))
