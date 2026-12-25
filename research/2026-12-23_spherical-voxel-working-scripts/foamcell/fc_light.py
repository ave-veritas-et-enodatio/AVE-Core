"""Light on voxels with nothing inside: even fields and long waves on fourteen foams (Q1917, Q1918), Kelvin's foam
settled (Q1918), where light ends (Q1920), the energy (Q1928); and the Volume 9 step's count checked a second way."""
import sys
import time
from multiprocessing import Pool
from fc_lib import DIRS, Sheets, across, along, cubes, disordered, kelvin, rhombic, save, speeds, weaire_phelan
import numpy as np
import scipy.linalg as sla
from scipy.optimize import brentq, minimize

FOAMS = [(cubes, ()), (kelvin, ()), (rhombic, ()), (weaire_phelan, ()), (disordered, (11, 11)), (disordered, (12, 11, 3))] \
    + [(disordered, (s,)) for s in range(1, 6)] + [(disordered, (s, 40, 3)) for s in range(6, 11)]


# ------------------------------------------------------------------- a voxel as a node, a coil round every seam

def as_nodes(f, k, vectors=False):
    """Capacitor on each wall: area over the distance of the middles. Coil round each seam: the area that the middles
    round it span, over the seam's length. Squares of the beats over light's speed, with eps0 = mu0 = 1."""
    where = {(w.a, w.b): n for n, w in enumerate(f.walls)}
    ph = lambda T: np.exp(1j * np.dot(k, np.array(T, float) @ f.cell))
    less = lambda c, T: (c[0], tuple(x - y for x, y in zip(c[1], T)))

    def wall(a, b):
        """The wall between two voxels: its number, and the sign and phase of the copy that is meant."""
        for (p, q), s in (((a, b), 1), ((b, a), -1)):
            key = (less(p, p[1]), less(q, p[1]))
            if key in where:
                return where[key], s * ph(p[1])
        raise KeyError((a, b))
    seams = {}
    for w in f.walls:
        m = len(w.poly)
        for n, cells in enumerate(w.seams):
            T0 = min(cells)[1]
            name = tuple(sorted(less(c, T0) for c in cells)), \
                tuple(sorted(tuple(sorted(less(c, T0) for c in e)) for e in (w.corners[n], w.corners[(n + 1) % m])))
            seams.setdefault(name, (w.poly[(n + 1) % m] - w.poly[n], w.poly[n] - np.array(T0) @ f.cell))
    R, inv = np.zeros((len(seams), len(f.walls)), complex), np.zeros(len(seams))
    for n, (name, (edge, x0)) in enumerate(seams.items()):
        L = np.linalg.norm(edge)
        t, cells = edge / L, list(name[0])
        P = np.array([f.pts[c[0]] + np.array(c[1]) @ f.cell for c in cells]) - x0
        e1 = np.linalg.svd(t[None])[2][1]
        P = np.c_[P @ e1, P @ np.cross(t, e1)]
        o = np.argsort(np.arctan2(P[:, 1], P[:, 0]))
        P, cells = P[o], [cells[i] for i in o]
        nx = np.roll(P, -1, 0)
        inv[n] = L / (abs((P[:, 0] * nx[:, 1] - P[:, 1] * nx[:, 0]).sum()) / 2)
        for i in range(len(cells)):
            num, z = wall(cells[i], cells[(i + 1) % len(cells)])
            R[n, num] += z
    cap = np.array([w.area / w.h for w in f.walls])
    if vectors:
        return sla.eigh((R.conj().T * inv) @ R, np.diag(cap))
    return sla.eigh((R.conj().T * inv) @ R, np.diag(cap), eigvals_only=True), len(seams)


def one_foam(job):
    fn, arg = job
    f = fn(*arg)
    kd = 2 * np.pi / 1000 / f.d
    out = dict(name=f.name, voxels=f.N, **f.check())
    s0 = 2 if f.N < 12 else 1
    sh = Sheets(f, s0)
    for kind in ('share', 'equal'):
        th = f.share(kind)
        e, m = across(f, th), along(sh, th)
        steady, wave = [], []
        for u in DIRS.values():
            u = np.array(u, float) / np.linalg.norm(u)
            steady += list(1 / speeds(e, m, u))
            w = sh.waves(kd * u, th, 4, near=kd * kd / 2)
            wave += list(kd * kd / np.sort(w[np.argsort(abs(w - kd * kd / 2))[:2]]))
        out[kind] = dict(eps=e, mu=m, steady=steady, wave=wave)
    # finer triangles, one direction: do the two ways for walls all equally thick come together?
    u, th, fine = np.array(DIRS['oblique']), f.share('equal'), []
    for s in ((1, 2, 3) if f.N < 12 else (1, 2)):
        sh = Sheets(f, s)
        w = sh.waves(kd * u, th, 4, near=kd * kd / 2)
        w = np.sort(w[np.argsort(abs(w - kd * kd / 2))[:2]])
        fine.append(dict(s=s, wave=kd * kd / w, steady=1 / speeds(across(f, th), along(sh, th), u)))
    out['finer'] = fine
    k = kd * u
    n, seams = as_nodes(f, k)
    out['nodes'] = dict(seams=seams / f.N, corners=seams / f.N - len(f.walls) / f.N + 1,
                        at_rest=int((np.abs(n) < 0.1 * k @ k).sum()), light=np.sort(n[np.argsort(abs(n - k @ k))[:2]]) / (k @ k),
                        third=float((np.sort(n[n > 5 * k @ k])[:1] / (k @ k)).sum()))
    return out


def count(job):
    """Solved whole on the coarser triangles, sixty voxels to a wave: how many motions at rest, light's two, and the next."""
    fn, arg = job
    f = fn(*arg)
    sh = Sheets(f, 1)
    k = 2 * np.pi / 60 / f.d * np.array(DIRS['oblique'])
    A, M, _ = sh.matrices(k, f.share('share'))
    w = sla.eigh(A.toarray(), M.toarray(), eigvals_only=True) / (k @ k) * 2
    return dict(name=f.name, voxels=f.N, waves=len(w), at_rest=int((abs(w) < 1e-4).sum()), light=w[f.N:f.N + 2], third=float(w[f.N + 2]))


# ------------------------------------------------------------------------------------ Kelvin's foam, settled

def settled(s):
    """Kelvin's foam with its wall area made least in the same box: walls curve a little, seams go to 120 degrees."""
    f = kelvin()
    X, tri, names, first = [], [], {}, []
    for wi, w in enumerate(f.walls):
        m, c = len(w.poly), w.poly.mean(0)
        for k in range(m):
            ids = {}
            for p in range(s + 1):
                for q in range(s + 1 - p):
                    x = c + (p * (w.poly[k] - c) + q * (w.poly[(k + 1) % m] - c)) / s
                    u = np.linalg.solve(f.cell.T, x)
                    sh = np.floor(u + 1e-7)
                    key = tuple(np.round((u - sh) * 1e6).astype(int))
                    n = names.setdefault(key, len(names))
                    if n == len(X):
                        X.append(x - sh @ f.cell)
                    ids[p, q] = (n, x - X[n])
            for p in range(s):
                for q in range(s - p):
                    tri.append([ids[p, q], ids[p + 1, q], ids[p, q + 1]])
                    first.append(wi)
                    if p + q < s - 1:
                        tri.append([ids[p + 1, q + 1], ids[p, q + 1], ids[p + 1, q]])
                        first.append(wi)
    X, first = np.array(X), np.array(first)
    I = np.array([[a[0] for a in t] for t in tri])
    S = np.array([[a[1] for a in t] for t in tri])

    def parts(x):
        P = x.reshape(-1, 3)[I] + S
        cr = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
        a = np.linalg.norm(cr, axis=1)
        return a / 2, cr / a[:, None], P

    def area(x):
        a, n, P = parts(x)
        g = np.zeros((len(X), 3))
        for i in range(3):
            np.add.at(g, I[:, i], 0.5 * np.cross(n, P[:, (i + 2) % 3] - P[:, (i + 1) % 3]))
        return a.sum(), g.ravel()
    r = minimize(area, X.ravel(), jac=True, method='L-BFGS-B',
                 options=dict(maxiter=4000, maxfun=8000, ftol=1e-16, gtol=1e-8, maxcor=30))
    a, n, P = parts(r.x)
    # even magnetic field along the settled walls, all equally thick: straight-line functions on these triangles
    N = len(X)
    K, G = np.zeros((N, N)), np.zeros((N, 3))
    g = np.stack([np.cross(n, P[:, (i + 2) % 3] - P[:, (i + 1) % 3]) / (2 * a[:, None]) for i in range(3)], 1)
    for i in range(3):
        np.add.at(G, I[:, i], a[:, None] * g[:, i])
        for j in range(3):
            np.add.at(K, (I[:, i], I[:, j]), a * (g[:, i] * g[:, j]).sum(1))
    x = np.linalg.lstsq(K, -G, rcond=None)[0]
    mu = (a.sum() * np.eye(3) - np.einsum('t,ti,tj->ij', a, n, n) + G.T @ x) / f.V
    skin = np.bincount(first, a)
    eps = sum(A * np.outer(w.r, w.r) for A, w in zip(skin, f.walls)) / f.V
    one = np.ones(len(f.walls))
    flat = np.trace(along(Sheets(f, 3), one)) / 3 / (2 / 3 * sum(w.area for w in f.walls) / f.V)
    # angles between the walls at the seams' middles, from the triangles next to them
    return dict(cuts=s, triangles=len(a), skin=2 * a.sum() / f.d ** 2, flat_skin=2 * sum(w.area for w in f.walls) / f.d ** 2,
                share_of_two_thirds=np.trace(mu) / 3 / (2 / 3 * a.sum() / f.V), flat_share_of_two_thirds=flat,
                square=np.trace(eps) * np.trace(mu) / 9, leftover_pull=float(abs(G).max()), steps=int(r.nit))


# ------------------------------------------------------------------------------------------- light's two ends

def end_of_light(job):
    """Going out along u: where the slower and the faster of light's two waves stop rising. In c/d, with c the long wave's."""
    fn, u, kmax, s, nodes = job
    f = fn()
    sh, th = Sheets(f, s), f.share('share')
    u = np.array(u, float) / np.linalg.norm(u)

    def two(k):
        if nodes:
            w = as_nodes(f, k * u)[0]
            return np.sqrt(np.abs(np.sort(w)[f.N:f.N + 2])) * f.d / (2 * np.pi)
        w = sh.waves(k * u, th, f.N + 2)
        return np.sqrt(2 * np.abs(w[f.N:f.N + 2])) * f.d / (2 * np.pi)
    ks = np.linspace(0, kmax, 41)[1:]
    W = np.array([two(k) for k in ks])
    out = []
    for b in range(2):
        m = next((i for i in range(1, len(ks) - 1) if W[i, b] >= W[i - 1, b] and W[i, b] > W[i + 1, b] - 1e-12), len(ks) - 1)
        lo, hi = ks[max(m - 1, 0)], ks[min(m + 1, len(ks) - 1)]
        for _ in range(3):
            fine = np.linspace(lo, hi, 9)
            v = np.array([two(k)[b] for k in fine])
            i = int(v.argmax())
            lo, hi = fine[max(i - 1, 0)], fine[min(i + 1, 8)]
        out.append((float(v.max()), float(fine[i] * f.d)))
    return dict(foam=f.name, along=list(u), nodes=nodes, slower=out[0], faster=out[1], k=ks * f.d, f=W)


# ------------------------------------------------------------------------------------------------- the energy

def energy(job):
    """Store across and along the walls, the mean flow of power, and the pulse's speed, for light's two waves along u,
    where the slower one has the given share of the beat at which it ends."""
    fn, u, kend, share, s = job
    f = fn()
    sh, th = Sheets(f, s), f.share('share')
    u = np.array(u, float) / np.linalg.norm(u)
    beat = lambda q: np.sqrt(sh.waves(q * kend * u, th, f.N + 1)[f.N])
    goal = share * beat(1.0)
    k = brentq(lambda q: beat(q) - goal, share / 4, 1.0, xtol=1e-9) * kend * u
    w, v, B = sh.waves(k, th, f.N + 2, vectors=True)
    W, out = 1 / th[sh.wall_of], []
    apart = abs(w[f.N + 1] - w[f.N]) / w[f.N]
    for b in range(f.N, f.N + 2):
        om, V = np.sqrt(w[b]), B @ v[:, b]
        e = 0.25 * np.real(V.conj() @ (W * (sh.M @ V)))
        m = 0.25 * np.real(V.conj() @ (W * (sh.K @ V))) / om ** 2
        flow = 0.5 * np.array([np.imag(V.conj() @ (W * (sh.T[a] @ V))) for a in range(3)]) / om
        h = 1e-3 / f.d
        up = lambda q: np.sqrt(sh.waves(q, th, f.N + 2)[b])
        g = np.array([(8 * (up(k + h * x) - up(k - h * x)) - (up(k + 2 * h * x) - up(k - 2 * h * x))) / (12 * h)
                      for x in np.eye(3)])
        out.append(dict(beat=np.sqrt(2) * om * f.d / 2 / np.pi, across=e / (e + m), along=m / (e + m),
                        flow_over_store=flow / (e + m), pulse=g, two_waves_apart=apart,
                        miss=float(np.linalg.norm(flow / (e + m) - g) / np.linalg.norm(g))))
    return dict(foam=f.name, cuts=s, along=u, share=share, k=k * f.d, waves=out)


def run(job):
    kind, arg = job
    t = time.time()
    r = dict(foam=one_foam, count=count, settled=settled, end=end_of_light, energy=energy)[kind](arg)
    return kind, r, round(time.time() - t, 1)


if __name__ == '__main__':
    ac = 2 ** (1 / 3)                                             # Kelvin: edge of the cube that holds two voxels, in d
    jobs = [('foam', j) for j in FOAMS[::-1]] + [('settled', 5), ('settled', 10)]
    jobs += [('count', j) for j in FOAMS[:6] + [(disordered, (21, 20)), (disordered, (22, 20, 3))]]
    jobs += [('end', (cubes, (0, 0, 1), np.pi, 4, False)), ('end', (cubes, (0, 0, 1), np.pi, 1, True))]
    for u, km in (((1, 0, 0), 2 * np.pi / ac), ((1, 1, 0), 2 * np.sqrt(2) * np.pi / ac), ((1, 1, 1), 2 * np.sqrt(3) * np.pi / ac)):
        jobs += [('end', (kelvin, u, km, 3, False)), ('end', (kelvin, u, km, 1, True))]
    for x in (.1, .5, .9):
        for s in (2, 3):
            jobs += [('energy', (cubes, (0, 0, 1), np.pi, x, s)), ('energy', (kelvin, (1, 1, 0), np.sqrt(2) * np.pi / ac, x, s)),
                     ('energy', (kelvin, (.36, .48, .8), 3.0, x, s))]
    res = dict(foam=[], count=[], settled=[], end=[], energy=[])
    if len(sys.argv) > 1:
        jobs = [j for j in jobs if j[0] in sys.argv[1:]]
    with Pool(4) as p:
        for kind, r, t in p.imap_unordered(run, jobs):
            res[kind].append(r)
            if kind == 'foam':
                s, q, n = r['share'], r['equal'], r['nodes']
                print(f"{t:5.1f} s {r['name']:26s} walls {r['walls_per_voxel']:.2f} | share: {min(s['wave']):.7f}..{max(s['wave']):.7f}, "
                      f"steady {min(s['steady']):.9f}..{max(s['steady']):.9f}"
                      f" | equal: {min(q['wave']):.4f}..{max(q['wave']):.4f}, finer {[np.round(x['wave'], 5).tolist() for x in r['finer']]}"
                      f" steady {[np.round(x['steady'], 5).tolist() for x in r['finer']]}"
                      f" | nodes: at rest {n['at_rest']}, light {np.round(n['light'], 7)}, third {n['third']:.0f}", flush=True)
            elif kind in ('settled', 'count'):
                print(f'{t:5.1f} s {kind}', r, flush=True)
            elif kind == 'energy':
                print(f"{t:5.1f} s energy {r['foam']} {np.round(r['along'], 2)} cuts {r['cuts']} at {r['share']} of the end:",
                      [(round(x['beat'], 4), round(x['across'], 9), float(f"{x['miss']:.2e}"), np.round(np.linalg.norm(x['pulse']) * 2 ** .5, 4))
                       for x in r['waves']], flush=True)
            else:
                print(f"{t:5.1f} s end {r['foam']} {np.round(r['along'], 3)} nodes={r['nodes']} slower {r['slower']} faster {r['faster']}", flush=True)
    for kind in res:
        if res[kind]:
            save('light_' + kind, res[kind])
