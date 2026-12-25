"""Line Q900: can a wave on one thin sheet tell how the stuff is wound?

The sheet is the matched boundary with four ports, the sheet of least area. On it the wave has D = s.(n x p), with n the direction from voxel to
gap. A winding of the stuff adds W = s.p, taken along the sheet. W is put in by itself, as a first-order term of its own. Waves are written as
sums of plain waves in space times a spin, and of the same turned by s.n. On a sheet with no mean bend both D and W change sign on passing s.n.

matched   levels at rest and in motion with D + q W, for q = 0, 0.3, 1 and 3, and how far left and right are apart.
bent      added after: the same on a sheet a fifth of R below, by another road: triangles, with the slopes taken on each and the mean bend put in.
Levels in v/R, with R half the way from one voxel to the next. Writes sheet.json into out/."""
import itertools, json, math, os, sys, time

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "three")]
from th_lean import HALF, PAULI, below, film                 # noqa: E402

R = HALF["four"]
WAYS = {"at rest": np.zeros(3), "in motion, 0.3/R": .3 / R * np.array([1, 2, 3]) / 14 ** .5, "in motion, 1/R": 1 / R * np.array([1, 1, 0]) / 2 ** .5}


def matched(times=1, reach=12):
    s = film("four", 0, 14, times)
    g = np.array(list(itertools.product(range(-5, 6), repeat=3))) @ s.B
    G = g[(g ** 2).sum(1) < reach + 1e-9]
    N, m = s.f.D, np.sqrt(s.f.mass)
    sn = np.einsum("pi,iab->pab", N, PAULI)
    flat = lambda a: a.transpose(0, 2, 1, 3).reshape(2 * len(N), 2 * len(G))
    past = lambda a: np.einsum("pab,pbj->paj", sn, a.reshape(len(N), 2, -1)).reshape(2 * len(N), -1)

    def levels(k, q, want=12):
        """The lowest levels of D + q W at the wave number k, from the size of (D + q W) u over the size of u."""
        K = G + k
        e = np.exp(1j * s.x @ K.T) * m[:, None]
        across = np.einsum("pgi,iab->pgab", np.cross(N[:, None], K[None]), PAULI)
        along = np.einsum("pgi,iab->pgab", K[None] - np.einsum("pi,gi->pg", N, K)[:, :, None] * N[:, None], PAULI)
        B, F = flat(e[:, :, None, None] * np.eye(2)), flat(e[:, :, None, None] * (across + q * along))
        full, moved = np.hstack([B, past(B)]), np.hstack([F, -past(F)])
        w, U = np.linalg.eigh(full.conj().T @ full)
        U = U[:, w > 1e-8 * w.max()] / np.sqrt(w[w > 1e-8 * w.max()])
        return np.sqrt(np.clip(np.linalg.eigvalsh(U.conj().T @ (moved.conj().T @ moved) @ U)[:want], 0, None)) * R
    out = {"points": len(N), "plain waves": len(G)}
    for name, k in WAYS.items():
        plain = levels(k, 0.)
        out[name] = {"plain levels": plain.tolist(), "left and right apart, over the light electron's speed": apart(plain, k)}
        for q in (.3, 1., 3.):
            e = levels(k, q)
            big = plain > 1e-3
            out[name]["winding %g times the tie" % q] = {"levels over the plain ones, over the root of 1 + q squared, less 1: largest": float(abs(e[big] / plain[big] / math.sqrt(1 + q * q) - 1).max()), "levels that are nought: largest": float(e[~big].max(initial=0)), "left and right apart, over the light electron's speed": apart(e, k) and apart(e, k) / math.sqrt(1 + q * q)}
    return out


def apart(e, k):
    """How much faster one hand runs than the other. In motion the lowest level holds left and right, each with one wave above nought and one
    below. Alike halves give the same size of level for all four."""
    return float((e[:4].max() - e[:4].min()) / (2 / 3 * np.linalg.norm(k) * R)) if np.linalg.norm(k) else None


def bent(times=2, depth=.2, want=8):
    """At rest, on triangles: |(D + q W) u|^2 summed over the sheet, for waves that change evenly over every triangle. D u = -i s.(n x grad u) + h u
    and W u = -i s.grad u + i h s.n u, with h the mean bend. Nothing is taken over from the first way."""
    f = below(film("four", 0, 14, times), depth * R)
    T, n, A, nt = f.T, f.n, f.A, f.nt
    h = (f.H / f.mass)[T].mean(1)
    S = lambda v: np.einsum("...i,iab->...ab", v, PAULI)
    root = np.repeat(1 / np.sqrt(f.mass), 2)

    def levels(q):
        part = [-1j * S(np.cross(nt, f.g[a])) + (h / 3)[:, None, None] * np.eye(2) + q * (-1j * S(f.g[a]) + 1j * (h / 3)[:, None, None] * S(nt)) for a in range(3)]
        rows, cols, vals = [], [], []
        for a, b in itertools.product(range(3), repeat=2):
            block = np.einsum("t,tca,tcb->tab", A, part[a].conj(), part[b])
            for x, y in itertools.product(range(2), repeat=2):
                rows.append(2 * T[:, a] + x)
                cols.append(2 * T[:, b] + y)
                vals.append(block[:, x, y])
        i, j = np.concatenate(rows), np.concatenate(cols)
        H = sp.csc_matrix((np.concatenate(vals) * root[i] * root[j], (i, j)), (2 * n, 2 * n))
        e = eigsh(H, want, sigma=-.02, which="LM", return_eigenvectors=False, v0=np.ones(2 * n) + 0j, tol=1e-10)
        return np.sqrt(np.clip(np.sort(e), 0, None)) * R
    plain = levels(0.)
    out = {"points": n, "depth": depth, "at rest, plain levels": plain.tolist(), "the same by the scheme of section 9DK": (np.sqrt(np.clip(f.levels(np.zeros(3), 4), 0, None)) * R).tolist()}
    for q in (.3, 1., 3.):
        out["winding %g times the tie: levels over the plain ones, over the root" % q] = (levels(q) / plain / math.sqrt(1 + q * q)).tolist()
    return out


if __name__ == "__main__":
    t = time.time()
    r = {"matched": matched(), "bent": bent()}
    r["seconds"] = round(time.time() - t, 1)
    json.dump(r, open(os.path.join(HERE, "out", "sheet.json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
