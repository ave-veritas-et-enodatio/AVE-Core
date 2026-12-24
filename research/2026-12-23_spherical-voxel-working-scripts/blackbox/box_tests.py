"""The voxel as a black box: tests of what its four ports must do. Lengths in contact lengths.
A box is three curves of frequency: y for the common, the half and the three-halves mode. Port vectors run over (port, spin).
Usage: box_tests.py symmetry | pairs | count | inside | magnet | hold | load | after"""
import sys, json, itertools, numpy as np
from store_net import E4, SG, G, hops, matrix, second
SD = np.einsum('ia,abc->ibc', E4, SG); I2 = np.eye(2)
CM = np.kron(np.ones((4, 1)) / 2, I2).astype(complex); HF = np.concatenate([m / 2 for m in SD]); P6, P7 = CM @ CM.conj().T, HF @ HF.conj().T; P8 = np.eye(8) - P6 - P7; PR = (P6, P7, P8)
turn = lambda k: np.repeat(np.exp(1j * E4 @ np.asarray(k)), 2)
refl = lambda y: np.array([-1 if np.isinf(v) else (1 + 1j * v) / (1 - 1j * v) for v in y])
def loop(y, k):
    """What a wave is multiplied by after going out of one voxel, into its neighbors and back. A solution of the net is an eigenvalue 1."""
    S = sum(r * P for r, P in zip(refl(y), PR)); u = turn(k); return (u.conj()[:, None] * S * u) @ S
def level(box, k, E0):
    """The level nearest E0, by driving the loop's smallest phase to nought."""
    ph = lambda E: (lambda a: a[np.argmin(abs(a))])(np.angle(np.linalg.eigvals(loop(box(E), k)))); a, b = E0, E0 * (1 + 1e-4) + 1e-9; fa, fb = ph(a), ph(b)
    for _ in range(60):
        if fb == fa or abs(b - a) < 1e-15: break
        a, fa, b = b, fb, b - fb * (b - a) / (fb - fa); fb = ph(b)
    return b
def lumped(m, al, be, b): return lambda E: np.array([al * (E - m), -1 / (be * (E + m)) if E != -m else np.inf, b])
def recipe(m): M = 4 + m; return lambda E: np.array([-(E - M + 4) / (E - M - 4), -(E + M + 4) / (E + M - 4), -1.])
def lines(m, t, b): return lambda E: np.array([np.tan((E - m) * t), -1 / np.tan((E + m) * t), np.tan(E * t + np.arctan(b))])
def rot(ax, an): ax = np.array(ax, float) / np.linalg.norm(ax); K = np.cross(np.eye(3), ax); R = np.eye(3) * np.cos(an) + (1 - np.cos(an)) * np.outer(ax, ax) - np.sin(an) * K; return R, np.cos(an / 2) * I2 - 1j * np.sin(an / 2) * np.tensordot(ax, SG, 1)
def symmetry():
    def group(mirror):
        out = []
        for ax, an, inv in [(E4[0], 2 * np.pi / 3, 1), ([0, 0, 1], np.pi, 1)] + ([([1, 1, 0], np.pi, -1)] if mirror else []):
            R, s = rot(ax, an); R = R * inv; perm = np.array([[float(np.allclose(R @ E4[j], E4[i])) for j in range(4)] for i in range(4)]); assert np.allclose(perm.sum(0), 1); out.append((perm, np.kron(perm, s)))
        return out
    def free(gens, n, flip):
        B = []
        for i in range(n):
            for j in range(i, n):
                m = np.zeros((n, n), complex); m[i, j] = m[j, i] = 1; B.append(m)
                if i != j: m = np.zeros((n, n), complex); m[i, j], m[j, i] = 1j, -1j; B.append(m)
        rows = np.array([np.concatenate([(g @ m @ g.conj().T - m).ravel() for g in gens] + [(flip @ m.conj() @ flip.conj().T - m).ravel()]) for m in B]); return int(len(B) - np.linalg.matrix_rank(np.hstack([rows.real, rows.imag]), tol=1e-9))
    T8 = np.kron(np.eye(4), 1j * SG[1]); r = {}
    for nm, mir in (("mirror", 1), ("handed", 0)): g = group(mir); r[nm] = {"two-part": free([x[1] for x in g], 8, T8), "one number": free([x[0] for x in g], 4, np.eye(4))}
    r["sizes two-part"] = [int(round(np.trace(P).real)) for P in PR]; r["sizes one number"] = [1, 3]; return r
def pairs():
    names = ("common", "half", "three-halves"); rng = np.random.default_rng(1); dirs = [[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3]]; out = {}
    B = [CM, HF, np.linalg.eigh(P8)[1][:, 4:]]
    for (a, sa), (b, sb) in itertools.combinations(itertools.product(range(3), (1, -1)), 2):
        if a == b: continue
        ta, tb = rng.uniform(.3, 1, 2); Q = np.hstack([B[a], B[b]]); n = [B[a].shape[1], B[b].shape[1]]; s = np.diag([sa] * n[0] + [sb] * n[1]).astype(complex); inv = np.diag([1 / np.sqrt(4 * ta)] * n[0] + [1 / np.sqrt(4 * tb)] * n[1]); sp = []
        for d in dirs:
            d = np.array(d) / np.linalg.norm(d); th = Q.conj().T @ np.diag(np.repeat(E4 @ d, 2)) @ Q; sp.append(np.round(np.linalg.eigvalsh(inv @ (s @ th @ s - th) @ inv) * np.sqrt(ta * tb), 6).tolist())
        even = bool(np.allclose(sp[0], sp[1]) and np.allclose(sp[0], sp[2]) and np.allclose(sp[0], sp[3])); mag = sorted(set(np.round(np.abs(sp[0]), 5))); word = lambda x: "open" if x > 0 else "short"
        out["%s %s, %s %s" % (names[a], word(sa), names[b], word(sb))] = {"parts": sum(n), "speeds": sp, "alike": even, "electron": bool(sum(n) == 4 and even and len(mag) == 1 and mag[0] > 0)}
    return out
def drawn(rng):
    """A random box without loss: each curve a constant, a rising line and one to four resonances; common made open and half shorted at 0."""
    c = []
    for r in range(3): n = rng.integers(1, 5); c.append([rng.normal() * 2, rng.uniform(0, 1), rng.uniform(.2, 2, n) ** 2, rng.uniform(.3, 4, n) * rng.choice([-1, 1], n)])
    f = lambda q, E: q[0] + q[1] * E + (q[2] / (q[3] - E)).sum(); c[0][0] -= f(c[0], 0); return [0., np.inf, f(c[2], 0)]
def count():
    rng = np.random.default_rng(2); worst, tot, bs = 9., [], []
    for _ in range(200):
        y = drawn(rng); bs.append(y[2]); sv = np.linalg.svd(np.eye(8) - loop(y, [0, 0, 0]), compute_uv=0); tot.append(int((sv < 1e-9).sum())); assert sv[sv >= 1e-9].min() > 1e-3
        ks = rng.uniform(-.5, .5, (1000, 3)) @ G; near = np.array(list(itertools.product((-1, 0, 1), repeat=3))) @ G; dist = np.array([np.linalg.norm(near - k, axis=1).min() for k in ks]); L = np.array([loop(y, k) for k in ks]); m = np.linalg.svd(np.eye(8) - L, compute_uv=0)[:, -1]; worst = min(worst, (m / dist).min())
    return {"solutions in step": sorted(set(tot)), "least elsewhere over distance": float(worst), "b from": min(bs), "b to": max(bs), "b least size": float(np.abs(bs).min())}
def inside():
    rng = np.random.default_rng(3); h = hops(1.0); out = {}; bad = 0
    for m in (.1, .5, -.3):
        for k in rng.uniform(-.5, .5, (40, 3)) @ G:
            for e in np.linalg.eigvalsh(matrix(h, 4 + m, k)[0])[::2]: bad = max(bad, abs(level(recipe(m), k, e * (1 + 1e-5)) - e))
    out["levels from the port curves, worst error"] = float(bad); U = np.array([1, 2, 3]) / np.sqrt(14); out["speed"] = {}
    for nm, mk in (("recipe", recipe), ("plain lines", lambda m: lines(m, 1 / 8, -1.))):
        row = []
        for m in (.02, .005, .00125): row.append([m] + [float(np.sqrt(level(mk(m), np.array(d) / np.linalg.norm(d) * m, 1.6 * m) ** 2 - m * m) / m) for d in ([1, 0, 0], [1, 1, 1], [1, 2, 3])])
        out["speed"][nm] = row
    out["three insides"] = []
    for m in (.04, .02, .01, .005, .0025):
        k = U * m / (4 / 3); e = [level(f, k, np.sqrt(2) * m) for f in (lumped(m, 1 / 8, 1 / 8, -1.), recipe(m), lines(m, 1 / 8, -1.))]; out["three insides"].append([m] + [float(x / m) for x in e] + [float((max(e) - min(e)) / m)])
    r = [a[-1] / b[-1] for a, b in zip(out["three insides"], out["three insides"][1:])]; out["falls by"] = r; return out
def g_of(y):
    """g/2 of the pair whose mode has y = 0: the odd over the even part of the second-order matrix in two momenta, order kept."""
    Y = sum(v * P for v, P in zip(y, PR)); L = 2 * Y; D = [np.diag(1j * np.repeat(E4[:, i], 2)) for i in range(3)]; one = [D[i].conj().T @ Y + Y @ D[i] for i in range(3)]; two = lambda i, j: (D[i] @ D[j]).conj().T @ Y / 2 + Y @ D[i] @ D[j] / 2 + D[i].conj().T @ Y @ D[j]
    e, W = np.linalg.eigh(L); z = np.abs(e) < 1e-11 * abs(e).max(); assert z.sum() == 2; P, Q = W[:, z], W[:, ~z]; K = lambda i, j: P.conj().T @ two(i, j) @ P - (P.conj().T @ one[i] @ Q / e[~z]) @ (Q.conj().T @ one[j] @ P)
    even = np.trace(K(0, 0)).real / 2; odd = (K(0, 1) - K(1, 0)) / 2j
    w = np.linalg.eigvalsh(odd); assert abs(w.sum()) < 1e-9 * abs(w).max(); return float(abs(w).max() / abs(even))
def magnet():
    """Electron: common open at m, so half reads -1/(2 m be). Positron: voltage and current change places, so that the shorted half reads as an open."""
    R = .01; K = second(hops(1.0), 4 + R, np.zeros(3), [4, 5])[1]; out = {"rows": [], "recipe, by its own matrix": float(np.abs(np.linalg.eigvalsh((K[0, 1] - K[1, 0]) / 2j)).max() / (np.trace(K[0, 0]).real / 2)), "recipe, by its ports": g_of([0., recipe(R)(R)[1], -1.])}
    for m in (.02, .002):
        for al, be in ((1 / 8, 1 / 8), (.3, .05)):
            for bh in (.2, .5, 1., 2., 5., -.2, -1., -3.):
                Y0 = np.sqrt(al / be); v = 1 / (6 * np.sqrt(al * be)); e = g_of([0., -1 / (2 * m * be), bh * Y0]) - 1; p = g_of([-1 / (2 * m * al), 0., 1 / (bh * Y0)]) - 1; out["rows"].append([m, al, be, bh, e * v / m, p * v / m, e * p / (m / v) ** 2])
    hc, d = 1.973269804e-7, 5e-28; out["mark at 5e-28 m"] = d / 3.8615926744e-13; return out
def hold():
    """Exchanges V' = a V + e s I, I' = a' I + e' s V with s the spin along the port. Fit e'/e for every box, by mode."""
    gens = [rot(E4[0], 2 * np.pi / 3), rot([0, 0, 1], np.pi)]; basis = [np.kron(np.diag(np.eye(4)[i]), m) for i in range(4) for m in [I2, *SG]]; rows = []
    for b in basis: rows.append(np.concatenate([(lambda g: g @ b @ g.conj().T - b)(np.kron(np.array([[float(np.allclose(R @ E4[j], E4[i])) for j in range(4)] for i in range(4)]), s)).ravel() for R, s in gens]))
    rows = np.array(rows); free = len(basis) - np.linalg.matrix_rank(np.hstack([rows.real, rows.imag]), tol=1e-9); s8 = np.zeros((8, 8), complex)
    for i in range(4): s8[2 * i:2 * i + 2, 2 * i:2 * i + 2] = SD[i]
    out = {"port matrices alike in every direction": int(free), "s swaps common and half": bool(np.allclose(s8 @ P6 @ s8, P7)), "s keeps three-halves": bool(np.allclose(s8 @ P8 @ s8, P8)), "s on three-halves": np.round(np.linalg.eigvalsh(P8 @ s8 @ P8), 9).tolist()}
    # the box obeys the exchange when Y s Y = (e'/e) s : common x half = e'/e and three-halves squared = e'/e. No loss and energy kept: e'/e < 0.
    rng = np.random.default_rng(4); y = rng.normal(size=(200000, 3)) * 3; r = -np.exp(rng.normal(size=200000)); out["least misfit, energy flow kept"] = float(np.min(np.maximum(abs(y[:, 0] * y[:, 1] - r), abs(y[:, 2] ** 2 - r)) / abs(r)))
    m = .01; f = recipe(m); y0 = f(0.); out["recipe at the middle of its gap, energy flow turned round"] = [float(y0[0] * y0[1]), float(y0[2] ** 2)]; out["and away from it"] = [[E, float(f(E)[0] * f(E)[1])] for E in (.001, .005, .02)]; return out
def load():
    """How much of the filled sea sits in the common store and how much in the half store, a voxel. Slow variables: the two stores; fast ones: contact voltages and the currents of the common mode."""
    N = 12; u = (np.arange(N) + .5) / N; ks = np.array(list(itertools.product(u, repeat=3))) @ G; m = .01; out = {"rows": []}; ph = np.exp(.5j * ks @ E4.T).repeat(2, axis=1)
    for bh in [s * x for s in (1, -1) for x in (.1, .2, .5, 1., 2., 5., 10.)]:
        n = len(ks); D = np.zeros((n, 12, 12), complex); C = np.zeros((n, 8, 12), complex)
        for q, sg in enumerate((-1, 1)):
            U = ph if sg == 1 else ph.conj(); D[:, :8, :8] += bh * U.conj()[:, :, None] * P8 * U[:, None, :]; row = CM.conj().T * U[:, None, :]; D[:, 8 + 2 * q:10 + 2 * q, :8] = row; D[:, :8, 8 + 2 * q:10 + 2 * q] = row.conj().transpose(0, 2, 1)
            C[:, 2 * q:2 * q + 2, 8 + 2 * q:10 + 2 * q] = -np.eye(2); C[:, 4 + 2 * q:6 + 2 * q, :8] = HF.conj().T * U[:, None, :]
        H = np.diag([m] * 4 + [-m] * 4) + C @ np.linalg.solve(D, C.conj().transpose(0, 2, 1)); assert abs(H - H.conj().transpose(0, 2, 1)).max() < 1e-8 * abs(H).max(); e, W = np.linalg.eigh((H + H.conj().transpose(0, 2, 1)) / 2)
        c = (abs(W[:, :4, :4]) ** 2).sum((1, 2)).mean() / 2; h = (abs(W[:, 4:, :4]) ** 2).sum((1, 2)).mean() / 2; out["rows"].append([bh, float(c), float(h), float(e[:, 4].min() - e[:, 3].max())])
    for M in (3.9, 4.1): e, W = np.linalg.eigh(matrix(hops(1.0), M, ks)); w = (abs(W[:, :, :4]) ** 2).sum(2).mean(0); out["recipe %.1f" % M] = [float(w[[0, 1, 4, 5]].sum() / 2), float(w[[2, 3, 6, 7]].sum() / 2)]
    hc, d, a, lam, h = 1.973269804e-7, 5e-28, 7.2973525643e-3, 3.8615926744e-13, 4.135667696e-15; out["positronium, eV"] = hc / d * 1.5396 * d ** 3 * a ** 3 / (8 * np.pi * lam ** 3); out["share of 3.2 MHz"] = out["positronium, eV"] / (h * 3.2e6); return out
def after():
    """Added after the lines were fixed: the three insides again, each with its speed taken from its own inertia; and what a box not alike for charge and anticharge does to a fast electron."""
    out = {"calibrated": [], "fast": []}; U = np.array([1, 2, 3]) / np.sqrt(14)
    for m in (.04, .02, .01, .005):
        e = []
        for f in (lumped(m, 1 / 8, 1 / 8, -1.), recipe(m), lines(m, 1 / 8, -1.)):
            q = .05 * m; E = level(f, q * U, m * (1 + 1e-3)); v = np.sqrt(E * E - m * m) / q; e.append(level(f, m / v * U, np.sqrt(2) * m) / m)
        out["calibrated"].append([m] + [float(x) for x in e] + [float(max(e) - min(e))])
    out["falls by"] = [a[-1] / b[-1] for a, b in zip(out["calibrated"], out["calibrated"][1:])]
    for bh in (-1., 1., 2., .5, -3.):
        for k in (.02, .01): v = 4 / 3; f = lumped(1e-7, 1 / 8, 1 / 8, bh); up = level(f, k * U, v * k); dn = level(f, k * U, -v * k); out["fast"].append([bh, k, float((up / (v * k) - 1) / k), float((-dn / (v * k) - 1) / k), (1 / bh - bh) / 6])
    return out
if __name__ == "__main__":
    r = globals()[sys.argv[1]](); json.dump(r, open(sys.argv[1] + ".json", "w"), indent=1); print(sys.argv[1], json.dumps(r)[:3500])
