"""A second program for figure 1, written without the page's code: its own way of building the net (voxels as points, walls found by
distance, seams found as triangles), its own sign rule (every wall counted from the lower-numbered voxel to the higher), and another
way of stepping in time (Runge-Kutta, fourth order). It prints the page's four actions as energies, in units of T."""
import numpy as np, itertools, json, sys

def net(rows, cols):
    P = np.array([(c + .5 * (r % 2), r * np.sqrt(3) / 2) for r in range(rows) for c in range(cols - r % 2)])
    W = [(i, j) for i, j in itertools.combinations(range(len(P)), 2) if abs(np.hypot(*(P[i] - P[j])) - 1) < 1e-6]
    at = {w: n for n, w in enumerate(W)}
    S = [(at[i, j], at[j, k], at[i, k]) for i, j, k in itertools.combinations(range(len(P)), 3) if (i, j) in at and (j, k) in at and (i, k) in at]
    D = np.zeros((len(S), len(W)))
    for n, (a, b, c) in enumerate(S): D[n, [a, b]] = 1; D[n, c] = -1
    return P, W, at, D

def run(rows, cols, action, until, dt=.005):
    P, W, at, D = net(rows, cols); n = len(W); top = P[:, 1].max(); mid = rows // 2
    step = np.array([P[j] - P[i] for i, j in W]); ymid = np.array([(P[i, 1] + P[j, 1]) / 2 for i, j in W]); xmid = np.array([(P[i, 0] + P[j, 0]) / 2 for i, j in W])
    level = abs(step[:, 1]) < 1e-9; rail = level & ((ymid < 1e-9) | (ymid > top - 1e-9)); alone = abs(D).sum(0) == 1; end = alone & ~level
    J = np.where(end, .5, 1.); load = np.where(end, 1., 0.); left = end & (xmid < (cols - 1) / 2)
    v = lambda c: int(np.argmin(np.hypot(P[:, 0] - c, P[:, 1] - mid * np.sqrt(3) / 2)))
    middle = at[tuple(sorted((v(cols // 2 - 1), v(cols // 2))))]
    push = np.zeros(n); set_ = np.zeros(n, bool); zero = lambda t: (0., 0., 0.)
    if action == 'wobble':
        size, T = 1.2, {6: 7.5, 8: 9, 10: 11, 12: 12}[cols]; amp = np.where(left, np.sign(step[:, 1]) * size, 0.); set_ = left; k_ = np.pi / T
        f = lambda t: (np.sin(k_ * t) ** 2, k_ * np.sin(2 * k_ * t), 2 * k_ * k_ * np.cos(2 * k_ * t)) if t < T else (0., 0., 0.); done = T
    elif action in ('fast', 'slow'):
        T = 3 if action == 'fast' else 30; amp = np.zeros(n); amp[middle] = 2 * np.pi; set_ = amp > 0; done = 1e9
        def f(t):
            u = min(t / T, 1.); return u ** 3 * (10 - 15 * u + 6 * u * u), (30 * u * u - 60 * u ** 3 + 30 * u ** 4) / T, (60 * u - 180 * u * u + 120 * u ** 3) / T / T
    else:
        a = {6: 1, 8: 2, 10: 2, 12: 3}[cols]; T = 24; amp = np.zeros(n); f = zero; done = 1e9
        for c in range(a, cols - a - 1): push[at[tuple(sorted((v(c), v(c + 1))))]] = 1 if v(c) < v(c + 1) else -1
    drive = lambda t: 2 * 2 / T * np.sin(np.pi * t / T) ** 2 if action == 'pair' and t < T else 0.
    pull = lambda a: -np.sin(D @ a) @ D
    def rate(t, a, w):
        q = pull(a) - load * w + push * drive(t); dw = q / J; h = t < done
        da = w.copy()
        if h: x = f(t); da = np.where(set_, amp * x[1], da); dw = np.where(set_, amp * x[2], dw)
        da[rail] = 0; dw[rail] = 0; return da, dw
    a = np.zeros(n); w = np.zeros(n); put = back = out = 0.; t = 0.; slips = 0; before = np.zeros(len(D)); trace = {}
    def powers(t, a, w):
        h = t < done and set_.any(); x = f(t) if h else zero(t)
        hand = float(((J * amp * x[2] - pull(a)) * amp * x[1])[set_].sum()) if h else 0.
        lost = float((load * w * w)[~set_ if h else slice(None)].sum())
        return hand + float((push * drive(t) * w).sum()), lost
    p0 = powers(0, a, w)
    for k in range(int(round(until / dt))):
        k1 = rate(t, a, w); k2 = rate(t + dt / 2, a + dt / 2 * k1[0], w + dt / 2 * k1[1]); k3 = rate(t + dt / 2, a + dt / 2 * k2[0], w + dt / 2 * k2[1]); k4 = rate(t + dt, a + dt * k3[0], w + dt * k3[1])
        am = a + dt / 2 * k2[0]; wm = w + dt / 2 * k2[1]; pm = powers(t + dt / 2, am, wm)
        a = a + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); w = w + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]); t += dt
        if t < done and set_.any(): x = f(t); a[set_] = (amp * x[0])[set_]; w[set_] = (amp * x[1])[set_]
        p1 = powers(t, a, w); work = dt / 6 * (p0[0] + 4 * pm[0] + p1[0]); put += max(work, 0); back += max(-work, 0); out += dt / 6 * (p0[1] + 4 * pm[1] + p1[1]); p0 = p1
        now = np.round(D @ a / 2 / np.pi); slips += int(abs(now - before).sum()); before = now
    turning = float((J * w * w / 2)[~rail].sum()); strain = float((1 - np.cos(D @ a)).sum())
    q = lambda c: float(sum((J[m] * w[m] if i == v(c) else -J[m] * w[m]) for m, (i, j) in enumerate(W) if v(c) in (i, j)))
    r = dict(put=put, back=back, out=out, turning=turning, strain=strain, gap=put - back - out - turning - strain, slips=slips, peak=0)
    if action == 'pair': r['plus'], r['minus'] = q(a_ := {6: 1, 8: 2, 10: 2, 12: 3}[cols]), q(cols - 1 - a_)
    return r

if __name__ == '__main__':
    jobs = json.loads(sys.argv[1]) if len(sys.argv) > 1 else [[12, 'wobble', 12], [12, 'wobble', 30], [12, 'fast', 3], [12, 'fast', 23], [12, 'slow', 30], [12, 'pair', 40], [6, 'wobble', 7.5], [6, 'fast', 3], [6, 'pair', 40]]
    print(json.dumps([dict(cols=c, action=a, until=u, **{k: round(v, 5) for k, v in run(5, c, a, u).items()}) for c, a, u in jobs]))
