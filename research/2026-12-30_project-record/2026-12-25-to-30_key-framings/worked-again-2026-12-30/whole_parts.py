"""Boards of whole parts, thrown at random (step 4 of the particle plan, worked again by a road of our own).

Every stage has a left and a right half (row i of M: left half of stage i, column j: right half of stage j).
Its own weight ties the two (M[i,i]). A plain tie joins the left half of one stage to the right half of the next, so that
a run of stages keeps a loose half at either end. The W's line covers the first n1 stages. Between stage n1 and n1+1 only the
bias can tie (its charge is handed over there): both of those ties go with v. All else doesn't know v.
Pull = d ln(weight) / d ln(v), one number for each particle. Light's double flash of the Higgs: W and top in the loop, plus 4/3 for each
heavy particle of charge one, times its pull (textbook, one loop, partners much heavier than the Higgs).
Bias v = 1. Consistency only: every law is borrowed, no number of the 26 comes out."""
import numpy as np
W, T = -8.332, 1.835
flash = lambda k: ((W + T + 4/3*k)/(W + T))**2

def board(v, D, t, y, n1):
    n = len(D); M = np.diag(D).astype(float)
    for i in range(n-1):
        if i == n1-1: M[i, i+1] = y[0]*v; M[i+1, i] = y[1]*v
        else: M[i, i+1] = t[i]
    return M

def pulls(M_of_v, e=1e-4):
    s = lambda v: np.sort(np.linalg.svd(M_of_v(v), compute_uv=False))
    return s(1.0), (np.log(s(1+e)) - np.log(s(1-e)))/(2*e)

if __name__ == '__main__':
    rng = np.random.default_rng(1230); rows = []
    for _ in range(6000):
        n1, n2 = rng.integers(3, 8, 2); n = n1 + n2
        S = rng.uniform(30, 300)                                      # stages much heavier than the bias
        t = S*np.exp(rng.normal(0, .4, n-1)); D = S*np.exp(rng.normal(0, .4, n))/rng.uniform(6, 40)
        D = np.maximum(D, 1e-3); y = rng.uniform(.3, 2, 2)*rng.choice([-1, 1], 2)
        m, p = pulls(lambda v: board(v, D, t, y, n1))
        rows.append((m[0], p[0], m[1], p[1], p[2:].sum(), m[2]))
    r = np.array(rows); heavy = r[:, 3] + r[:, 4]
    q = lambda x: '%.3g (5 in 100 under %.3g, 5 over %.3g)' % (np.median(x), *np.percentile(x, [5, 95]))
    print('the light one:      weight', q(r[:, 0]), ' pull', q(r[:, 1]))
    print('the next one:       weight', q(r[:, 2]), ' pull', q(r[:, 3]))
    print('the lightest stage: weight', q(r[:, 5]))
    print('pull of all but the light one, added up:', q(heavy), ' within 7 parts in 100 of one unit: %.1f of 100' % (100*np.mean(abs(heavy-1) < .07)))
    print('double flash with it: one lepton %.3f, three %.3f; for exactly one unit %.3f and %.3f' % (flash(np.median(heavy)), flash(3*np.median(heavy)), flash(1), flash(3)))
    # the control: the same board, but the W's line ends nowhere (no bias tie at all, all stages tied plainly): no pull anywhere
    D = np.full(8, 5.); M = lambda v: np.diag(D) + np.diag(np.full(7, 100.), 1)
    print('control, no bias in the row: pulls', np.round(pulls(M)[1], 6)[:3])
    # the control the other way: one left half is left over on the W's side BY HAND (n1 left halves, n1-1 right ones), one right half on the far side,
    # and a single link goes with the bias. Nothing heavy should feel it, and the light one should follow it one for one.
    out = []
    for _ in range(2000):
        n1, n2 = rng.integers(3, 8, 2); S = rng.uniform(30, 300); y = rng.uniform(.3, 2)
        d = lambda k: S*np.exp(rng.normal(0, .4, k)); f = rng.uniform(1.2, 3)
        A = np.zeros((n1, n1-1)); B = np.zeros((n2-1, n2))
        for i in range(n1-1): A[i, i] = d(1)[0]; A[i+1, i] = d(1)[0]/f      # W's side: stages joined so that the loose left half fades toward the link
        for i in range(n2-1): B[i, i] = d(1)[0]/f; B[i, i+1] = d(1)[0]
        M0 = np.zeros((n1+n2-1, n1+n2-1)); M0[:n1, :n1-1] = A; M0[n1:, n1-1:] = B
        L = np.zeros_like(M0); L[n1-1, n1-1] = y
        m, p = pulls(lambda v: M0 + v*L)
        out.append((m[0], p[0], p[1:].sum()))
    o = np.array(out)
    print('control, one half left over by hand: light one weighs', q(o[:, 0]), ' pull', q(o[:, 1]), ' all heavy pulls together', q(o[:, 2]))
    print('   double flash there, one lepton: %.3f' % flash(np.median(o[:, 2])))
