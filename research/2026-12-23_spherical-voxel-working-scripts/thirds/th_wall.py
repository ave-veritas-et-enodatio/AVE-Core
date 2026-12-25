"""How far the twist steps at the boundary, and what the lightest wave on the boundary weighs. The medium is the one of ../boil/bo_medium.py: each gap is its voxel with time run backward, strength one half, with a dial.
The twist is worked from the state itself: every wave gives an arrow with five parts, and the step is the share of the four-sphere that the arrows sweep while the voxel's state is turned into the gap's.
Levels of fixed media; nothing is stepped in time. Levels in v/a (a is one grain) unless said otherwise. Writes wall.json here."""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "boil"))
from bo_medium import Turned

STRONG = .5
x, w = np.polynomial.legendre.leggauss(56); x, w = (x + 1) / 2, w / 2; P, WP = math.pi * x ** 3, 3 * math.pi * x ** 2 * w                      # waves gathered near nought, where the arrows turn fastest


def step(M, m=STRONG):
    """The step of the twist in whole turns. Arrow: sin of each of the three waves, dial plus the sum of one minus cos, and plus or minus the strength."""
    s, c = np.sin(P), np.cos(P); S = np.meshgrid(s, s, s, indexing="ij"); C = np.meshgrid(c, c, c, indexing="ij"); W = np.einsum("i,j,k->ijk", WP, WP, WP); d = M + 3 - sum(C); e2 = sum(a * a for a in S) + d * d
    J = d * C[0] * C[1] * C[2] - sum(S[a] ** 2 * C[(a + 1) % 3] * C[(a + 2) % 3] for a in range(3))
    return float(3 / (8 * math.pi ** 2) * 8 * (W * J * 2 * m * (3 * e2 + 2 * m * m) / (3 * e2 * e2 * (e2 + m * m) ** 1.5)).sum())


def own(M, m=STRONG):
    """The medium's own least level."""
    p = np.linspace(0, math.pi, 121); s, c = np.sin(p) ** 2, 1 - np.cos(p); best = 9.
    for a in range(121): best = min(best, float((s[a] + s[:, None] + s[None] + (M + c[a] + c[:, None] + c[None]) ** 2).min()))
    return math.sqrt(best + m * m)


def dial(turn, lo, hi, m=STRONG):
    """The dial between lo and hi at which the step is a given part of a turn, up to whole turns."""
    f = lambda M: (step(M, m) - turn + .5) % 1 - .5
    if f(lo) * f(hi) > 0: return None
    for _ in range(40):
        mid = (lo + hi) / 2; lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
    return (lo + hi) / 2


def flat(M, q, along=0., planes=96, m=STRONG):
    """The least level in a ring with two flat walls, square to a cube face, a face diagonal or a body diagonal (q of 1, 2, 3); for a cube face also with a wave along the wall. The least over eight places of the wall between two planes."""
    n = planes; T = np.roll(np.eye(n), 1, 1); j = np.arange(n); B = math.sqrt(q) * (T - T.T) / 2j; best = []
    for x0 in np.arange(8) / 8:
        near, far = (np.clip((j - x0 - c) / math.sqrt(q) * 2, -1, 1) for c in (n / 4, 3 * n / 4)); C = np.diag(m * np.where(j < n / 2, near, -far)); A = (M + 1 - math.cos(along)) * np.eye(n) + q * (np.eye(n) - (T + T.T) / 2)
        if along: D = np.kron(A, np.eye(2)) + 1j * np.kron(B, np.array([[0, 1], [1, 0]])) + 1j * math.sin(along) * np.kron(np.eye(n), np.array([[1, 0], [0, -1]])); C = np.kron(C, np.eye(2))
        else: D = A + 1j * B
        best.append(float(abs(np.linalg.eigvalsh(np.block([[C, D.conj().T], [D, -C]]))).min()))
    return min(best), max(best)


def weightless(m):
    """The dial at which the flat wall's wave weighs nothing, for a wall square to a cube face, the mean over eight places of the wall between two planes."""
    n = 96; T = np.roll(np.eye(n), 1, 1); j = np.arange(n); B = (T - T.T) / 2j; found = []
    for x0 in np.arange(8) / 8:
        near, far = (np.clip((j - x0 - c) * 2, -1, 1) for c in (n / 4, 3 * n / 4)); C = np.diag(m * np.where(j < n / 2, near, -far))
        def size(M): D = (M + 1) * np.eye(n) - (T + T.T) / 2 + 1j * B; return float(np.sort(abs(np.linalg.eigvalsh(np.block([[C, D.conj().T], [D, -C]]))))[:2].mean())
        grid = np.linspace(-1.2 * m, .1 * m, 27); i = int(np.argmin([size(M) for M in grid])); a, b = grid[max(i - 1, 0)], grid[min(i + 1, 26)]
        for _ in range(24):
            p, q = a + (b - a) * .382, a + (b - a) * .618
            if size(p) < size(q): b = q
            else: a = p
        found.append((a + b) / 2)
    return float(np.mean(found)), size((a + b) / 2)


def sideways(M, m, n=24, grid=20):
    """The wall's sideways conduction in units of e squared over h, from all waves of a ring with two flat walls: the part that sits within a quarter of the ring of one wall. A second way to the step of the twist, up to whole units and the sense in which it is counted."""
    X, Y, Z = (np.array(a, complex) for a in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])); T = np.roll(np.eye(n), 1, 1); j = np.arange(n); one = np.eye(2); all1 = np.eye(n); C = np.kron(np.diag(np.where(j < n // 2, m, -m)), one); here = np.tile(np.repeat((j >= n // 4) & (j < 3 * n // 4), 2), 2); total = 0.
    put = lambda D, C: np.block([[C, D.conj().T], [D, -C]]); k = ((np.arange(grid) + .5) / grid - .5) * 2 * math.pi
    for a in k:
        for b in k:
            e, u = np.linalg.eigh(put(np.kron((M + 3 - math.cos(a) - math.cos(b)) * all1 - (T + T.T) / 2, one) + 1j * np.kron(all1, math.sin(a) * X + math.sin(b) * Y) + 1j * np.kron((T - T.T) / 2j, Z), C)); full, free = u[:, e < 0], u[:, e > 0]
            va, vb = (put(np.kron(all1, math.sin(q) * one + 1j * math.cos(q) * s), 0 * C) for q, s in ((a, X), (b, Y))); total += 2 * np.imag((full.conj().T @ (here[:, None] * va) @ free) * (free.conj().T @ vb @ full).T / (e[e < 0][:, None] - e[e > 0][None]) ** 2).sum()
    return total * 2 * math.pi / grid ** 2


if __name__ == "__main__":
    out = {"strength": STRONG}; net = Turned(14); R = net.R
    out["check against the wall's sideways conduction"] = [{"dial": M, "strength": m, "step of the twist, whole turns": step(M, m), "sideways conduction": sideways(M, m)} for M, m in ((.5, .5), (-.5, .5), (-1., .5), (.3, .2), (-1.5, .5))]
    rows = []
    for M in [-1.6, -1.4, -1.2, -1., -.8, -.6, -.5, -.4, -.3, -.2, -.1, -.05, .05, .1, .2, .3, .45, .6]:
        b = own(M); f = [flat(M, q)[0] / b for q in (1, 2, 3)]; rows.append({"dial": M, "step of the twist up to whole turns": step(M) % 1, "flat walls, lightest wave over the medium's own": f, "net of 7 grains, the same": float(net.least(M)[0]) / R / b})
    out["strength one half"] = rows; M = dial(1 / 3, -1., -.3); b = own(M); out["at a step of a third"] = {"dial": M, "the medium's own least level": b, "flat walls, lightest wave over the medium's own": [flat(M, q)[0] / b for q in (1, 2, 3)], "the same a little way along the wall": flat(M, 1, .1)[0] / b, "net of 7 grains, the same": float(net.least(M)[0]) / R / b}
    parts = [r["step of the twist up to whole turns"] for r in rows]; out["the step at strength one half stays between"] = [min(min(p, 1 - p) for p in parts), max(min(p, 1 - p) for p in parts)]
    free = []
    for m in (.05, .1, .15, .2, .25, .3, .4, .5, .7, 1.): M, left = weightless(m); free.append({"strength": m, "dial at which the flat wall's wave weighs nothing": M, "level left there": left, "step of the twist there, up to whole turns": step(M, m) % 1})
    out["weightless on a flat wall"] = free; json.dump(out, open(os.path.join(HERE, "wall.json"), "w"), indent=1)
    for k in out: print(k, json.dumps(out[k])[:3000] if not isinstance(out[k], list) else "\n  " + "\n  ".join(json.dumps(x) for x in out[k]))
