"""A second, separate working of the magnet's excess band by band, in a smooth vacuum, and of the balance on a net in four directions. Writes out/check.json.

Other matrices and another formula: only the vertex between an electron before and after, no self-energy. The spin's part is read off with the outer wave along z, the way's part off an electron that drifts along x and is not struck. Excess = the first less the second.
Light's rate is summed point by point and not in closed form; slopes are small differences."""
import json, math, os
import numpy as np
from nz_core import shell, read, add

HERE = os.path.dirname(os.path.abspath(__file__)); AL = 1 / 137.035999; E2 = 4 * math.pi * AL; A0 = AL / 2 / math.pi
s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1.]).astype(complex)
G4 = np.kron(sx, s0); G = [np.kron(sy, s) for s in (sx, sy, sz)]; ONE = np.eye(4)                     # left and right halves on the diagonal
Y, WY = np.polynomial.legendre.leggauss(400)


def K(p4, p, m): return 1j * G4 * p4 + 1j * sum(G[j] * p[j] for j in range(3)) + m * ONE


def at_rest(p, m):
    """The two waves of an electron with momentum p, and their partners from the left, on its own energy."""
    E = math.sqrt(m * m + sum(x * x for x in p)); P = (E * G4 - 1j * sum(G[j] * p[j] for j in range(3)) + m * ONE); up = np.linalg.eigh(G4 + .3 * np.kron(s0, sz))[1]                       # P sends any wave to one that solves K = 0
    w = [v for v in up.T if (v.conj() @ G4 @ v).real > .5]; w = sorted(w, key=lambda v: -(v.conj() @ np.kron(s0, sz) @ v).real); R = np.stack([P @ v for v in w], 1); L = np.stack([v.conj() @ P for v in w], 0); n = np.sqrt((L @ G4 @ R).trace().real / 2); return E, R / n, L / n


def vertex(p2, p1, E, k3, m, scale):
    """Loop part of the vertex for light's wave vector k3 (Feynman's way), rate summed by points; the field along x."""
    x = np.tan(Y * math.pi / 2) * scale; wx = WY * math.pi / 2 * (1 + (x / scale) ** 2) * scale / 2 / math.pi; a = np.array([p2[j] + k3[j] for j in range(3)]); b = np.array([p1[j] + k3[j] for j in range(3)]); q4 = x + 1j * E
    def S(v): num = -1j * q4[:, None, None] * G4 - 1j * sum(G[j] * v[j] for j in range(3)) + m * ONE; return num / (q4 ** 2 + v @ v + m * m)[:, None, None]
    mid = S(a) @ (1j * G[0]) @ S(b); D = wx / (x ** 2 + k3 @ k3); out = np.zeros((4, 4), complex)
    for V in [1j * G4] + [1j * g for g in G]: out += np.einsum("n,nij->ij", D, V @ mid @ V)
    return out


def band(k, m=1., h=2e-3, na=6):
    g, wg = np.polynomial.legendre.leggauss(na); f = (np.arange(2 * na) + .5) * math.pi / na; spin = way = 0.; sc = math.sqrt(k * max(k, .1))
    E1, R1, L1 = at_rest((0, 0, -h), m); E2_, R2, L2 = at_rest((0, 0, h), m); E3, R3, L3 = at_rest((h, 0, 0), m); t1 = L2 @ (1j * G[0]) @ R1; t2 = L3 @ (1j * G[0]) @ R3
    for c, w in zip(g, wg):
        for ph in f:
            s = math.sqrt(1 - c * c); k3 = k * np.array([s * math.cos(ph), s * math.sin(ph), c]); W = w * math.pi / na * k ** 3 / (2 * math.pi) ** 3
            v = L2 @ vertex((0, 0, h), (0, 0, -h), E1, k3, m, sc) @ R1; spin += W * (v[0, 1] / t1[0, 1]).real; u = L3 @ vertex((h, 0, 0), (h, 0, 0), E3, k3, m, sc) @ R3; way += W * (u.trace() / t2.trace()).real
    return spin - way


def balance(N=36):
    """Four directions, a net whose links turn the halves (Wilson, r = 1): the shift of the balance per e^2/a, known as 0.325714."""
    q = (np.arange(N) + .5) * 2 * math.pi / N; tot = 0.; c1 = np.cos(q); s1 = np.sin(q); h2 = 4 * np.sin(q / 2) ** 2; A, B, C = np.meshgrid(range(N), range(N), range(N), indexing="ij"); jit = 0.
    for i in range(N):
        s2 = s1[i] ** 2 + s1[A] ** 2 + s1[B] ** 2 + s1[C] ** 2; M = 4 - c1[i] - c1[A] - c1[B] - c1[C]; k2 = h2[i] + h2[A] + h2[B] + h2[C]; den = s2 + M ** 2
        # sum over directions of K_j(k/2) (M - i g.s) K_j(k/2), K_j = i g_j cos + sin; the part without matrices: sum_j [M (sin^2 - cos^2) + 2 sin cos s_j], halves of k
        loop = sum(M * -c1[X] + s1[X] ** 2 for X in (i, A, B, C)); tot += (-loop / den / k2).sum(); jit += (1 / k2).sum()
    return tot / N ** 4 + 2 * jit / N ** 4


if __name__ == "__main__":
    out = {"bands": {}}
    for k in (.1, .3, 1., 1.5, 3., 10.):
        a = read(add(shell(k, 1., "F")), 1.); c = read(add(shell(k, 1., "C")), 1.); b = band(k); out["bands"][str(k)] = {"nz_core, one way of splitting light": a["excess"] * E2 / A0, "the other way": c["excess"] * E2 / A0, "separate working": b * E2 / A0, "both ways, inertia": [a["inertia"] * E2 / A0, c["inertia"] * E2 / A0], "both ways, moment": [a["moment"] * E2 / A0, c["moment"] * E2 / A0]}
        print(k, out["bands"][str(k)], flush=True)
    r = {N: balance(N) for N in (16, 24, 32, 40)}; out["balance in four directions"] = {str(N): x for N, x in r.items()}; out["the same, N to infinity"] = (r[40] * 40 ** 2 - r[32] * 32 ** 2) / (40 ** 2 - 32 ** 2); print(r, out["the same, N to infinity"], "known .325714")
    json.dump(out, open(os.path.join(HERE, "out", "check.json"), "w"), indent=1)
