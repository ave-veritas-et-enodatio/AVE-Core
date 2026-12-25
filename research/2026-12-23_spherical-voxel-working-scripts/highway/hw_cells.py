"""Q1201 and Q1202: one exchange rate on the four kinds of parts of a net: voxels, contacts, windows, gaps.

The electron-like wave has a strength on every part. H = t (d + d^T): every part hands on to the parts at its border and to the parts whose border it is, with the sign of the border.
Light with one capacitor per contact and one coil per window has omega^2 = the levels of d1^T d1 / LC on the contacts. Everything is worked wave number by wave number on one cell.
Six ports: cubic net, 1 voxel, 3 contacts, 3 windows, 1 gap to a cell, spacing 1. Four ports: diamond net, 2, 4, 4, 2 to a cell, contact of length 1.
"""
import itertools, json, os
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
rng = np.random.default_rng(20261225)
S3 = np.sqrt(3.)


# ---------- the borders ----------
def cubic(k):
    """d0, d1, d2 for wave vectors k (n,3); every part sits at its own middle, so a border step is e^{+ik/2} - e^{-ik/2} = 2i sin(k/2)"""
    s = 2j * np.sin(k / 2); n = len(k); z = np.zeros(n, complex)
    d0 = np.stack([s[:, 0], s[:, 1], s[:, 2]], 1)[:, :, None]
    d1 = np.stack([np.stack([z, -s[:, 2], s[:, 1]], 1), np.stack([s[:, 2], z, -s[:, 0]], 1), np.stack([-s[:, 1], s[:, 0], z], 1)], 1)     # windows normal to x, y, z from contacts x, y, z
    d2 = s[:, None, :]
    return d0, d1, d2


N4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / S3          # contacts from A to B


def _windows():
    """the four six-rings of a cell, one for each contact direction l that they do not use; steps +i -j +k -i +j -k; turned so that their normal points along +n_l"""
    out = []
    for l in range(4):
        i, j, k = [q for q in range(4) if q != l]
        steps = [(i, 1), (j, -1), (k, 1), (i, -1), (j, 1), (k, -1)]
        pos = np.zeros(3); pts, contacts = [], []
        for q, s in steps:
            a = pos if s > 0 else pos - N4[q]                                   # the A end of this contact
            contacts.append((q, s, a + N4[q] / 2)); pts.append(pos); pos = pos + s * N4[q]
        assert np.allclose(pos, 0)
        pts = np.array(pts); mid = pts.mean(0)
        normal = sum(np.cross(pts[a] - mid, pts[(a + 1) % 6] - mid) for a in range(6))
        assert abs(abs(normal @ N4[l]) / np.linalg.norm(normal) - 1) < 1e-12
        sg = np.sign(normal @ N4[l])
        out.append((mid, [(q, s * sg, c) for q, s, c in contacts]))
    return out


WIN = _windows()


def four(k):
    n = len(k); ph = lambda v: np.exp(1j * k @ v)
    d0 = np.zeros((n, 4, 2), complex); d1 = np.zeros((n, 4, 4), complex); d2 = np.zeros((n, 2, 4), complex)
    for j in range(4):                                                          # contact j: value at B less value at A, the middle as its place
        d0[:, j, 0] = -ph(-N4[j] / 2); d0[:, j, 1] = ph(N4[j] / 2)
    for l, (mid, cs) in enumerate(WIN):
        for q, s, c in cs:
            d1[:, l, q] += s * ph(c - mid)
        d2[:, 0, l] = ph(-N4[l] / 2); d2[:, 1, l] = -ph(N4[l] / 2)              # window l leads from one gap to the other along n_l: out of the first, into the second
    return d0, d1, d2


def H(d, rates=(1., 1., 1.)):
    d0, d1, d2 = d; n = len(d0); a, b, c, e = d0.shape[2], d0.shape[1], d1.shape[1], d2.shape[1]; N = a + b + c + e
    M = np.zeros((n, N, N), complex)
    for (r0, r1, c0, c1), dd, t in (((a, a + b, 0, a), d0, rates[0]), ((a + b, a + b + c, a, a + b), d1, rates[1]), ((a + b + c, N, a + b, a + b + c), d2, rates[2])):
        M[:, r0:r1, c0:c1] = t * dd
    M = M + np.conj(np.swapaxes(M, 1, 2))
    sign = np.concatenate([np.ones(a), -np.ones(b), np.ones(c), -np.ones(e)])
    return M, sign


def ways(n):
    v = rng.normal(size=(n, 3)); return v / np.linalg.norm(v, axis=1)[:, None]


def long_waves(net, rates, n=200, q=1e-4):
    """the eight long waves: their speeds along n ways, and by how much half a unit of spin along the way misses going with them"""
    u = ways(n); M, sign = H(net(q * u), rates); w = np.linalg.eigvalsh(M)
    order = np.sort(np.abs(w), 1)[:, :8] / q
    return u, order


def spin_tests(rates):
    """The eight long waves of six ports, H = sum k_i A_i, with rates voxel-contact, contact-window, window-gap. a_i = A_i at equal rates.
    label: does half a unit along the way, S_z = -i a_x a_y / 2, go with a wave that runs along z:  |[S_z, A_z]| / |A_z|
    turn : does it turn with the wave in all directions: |[S_z, A_x] - i A_y| / |A_y|. Only this makes orbit plus half a unit a kept amount.
    free : how many matrices go with A_x, A_y and A_z all three. A half unit of spin other than S needs three of them that turn into each other, so at least four with the plain 1."""
    X = [np.eye(3)[i][None] * 1e-5 for i in range(3)]; one = (1., 1., 1.)
    a = [H(cubic(x), one)[0][0] / 1e-5 for x in X]; A = [H(cubic(x), rates)[0][0] / 1e-5 for x in X]
    S = -0.5j * a[0] @ a[1]; c = lambda p, q: p @ q - q @ p; n = np.linalg.norm
    I = np.eye(8); sv = np.linalg.svd(np.concatenate([np.kron(x, I) - np.kron(I, x.T) for x in A]), compute_uv=False)
    return {"label": float(n(c(S, A[2])) / n(A[2])), "turn": float(n(c(S, A[0]) - 1j * A[1]) / n(A[1])), "free": int((sv < 1e-7).sum()), "levels of S": [float(x) for x in np.unique(np.round(np.linalg.eigvalsh(S), 6))]}


if __name__ == "__main__":
    out = {}
    # ---------- borders of borders are nothing ----------
    k = rng.uniform(-np.pi, np.pi, (500, 3))
    for name, net in (("six", cubic), ("four", four)):
        d0, d1, d2 = net(k)
        out[name + " ports: border of a border"] = [float(np.abs(d1 @ d0).max()), float(np.abs(d2 @ d1).max())]
    # ---------- six ports: one law ----------
    k = rng.uniform(-np.pi, np.pi, (20000, 3)); law = np.sqrt((4 * np.sin(k / 2) ** 2).sum(1))
    M, sign = H(cubic(k)); w = np.linalg.eigvalsh(M)
    out["six ports: all eight against one law, largest miss"] = float(np.abs(np.abs(w) - law[:, None]).max())
    d1 = cubic(k)[1]; light = np.sqrt(np.clip(np.linalg.eigvalsh(np.conj(np.swapaxes(d1, 1, 2)) @ d1), 0, None))
    out["six ports: light's two against the same law, largest miss"] = float(np.abs(light[:, 1:] - law[:, None]).max())
    m = .37; wm = np.linalg.eigvalsh(M + m * np.diag(sign)[None]); out["six ports: with a weight m, plus on voxels and windows, minus on contacts and gaps: miss of sqrt(law^2 + m^2)"] = float(np.abs(np.abs(wm) - np.sqrt(law ** 2 + m * m)[:, None]).max())
    # ---------- four ports: one rate for all, and the matched one ----------
    u, sp = long_waves(four, (1., 1., 1.)); out["four ports, one rate for all: speeds"] = {"slow four": [float(sp[:, :4].min()), float(sp[:, :4].max())], "fast four": [float(sp[:, 4:].min()), float(sp[:, 4:].max())], "ratio": float(sp[:, 4:].mean() / sp[:, :4].mean())}
    r = 1 / (2 * np.sqrt(2)); u, sm = long_waves(four, (1., r, 1.)); out["four ports, contact to window at %.6f of voxel to contact: speeds" % r] = [float(sm.min()), float(sm.max())]
    M, sign = H(four(k[:3000]), (1., r, 1.)); w0 = np.linalg.eigvalsh(M); wm = np.linalg.eigvalsh(M + m * np.diag(sign)[None])
    out["four ports: with a weight m by the same sign: miss of sqrt(w^2 + m^2)"] = float(np.abs(np.sort(np.abs(wm), 1) - np.sort(np.sqrt(w0 ** 2 + m * m), 1)).max())
    # light's own parts on four ports (section 9JA): C = 4/sqrt3 eps0 d on a contact, L = 4/sqrt3 mu0 d in a window; voxel to contact by the store of a voxel's share of space, 8/(3 sqrt3) d^3
    C = L = 4 / S3; V = 8 / (3 * S3); t_cw = 1 / np.sqrt(L * C); t_vc = np.sqrt(C / V)
    out["four ports, from light's own parts"] = {"contact to window, c/d": float(t_cw), "voxel to contact from a contact's capacitor over a voxel's share of space, c/d": float(t_vc), "ratio": float(t_cw / t_vc)}
    # ---------- half a unit of spin along the way ----------
    r8 = 2 * np.sqrt(2)
    out["half a unit of spin"] = {"equal": spin_tests((1., 1., 1.)), "crosswise 2.828 times as fast": spin_tests((1., r8, 1.)), "crosswise 1.01 times as fast": spin_tests((1., 1.01, 1.)), "all three unlike": spin_tests((1., 1.01, 1.03))}
    # ---------- Q1202, six ports: the rule of triangles ----------
    n = 1_000_000; p, q = rng.uniform(-np.pi, np.pi, (n, 3)), rng.uniform(-np.pi, np.pi, (n, 3)); mm = rng.uniform(0, 2, n) * (rng.random(n) < .7)
    near = rng.random(n) < .3; q[near] = p[near] * rng.random((near.sum(), 1))                                                              # a third of the tries run nearly alongside
    f = lambda x: np.sqrt((4 * np.sin(x / 2) ** 2).sum(-1)); E = lambda x, m: np.sqrt(f(x) ** 2 + m * m)
    out["six ports: energy left over if an electron sheds light, least of all tries"] = float((f(q) + E(p - q, mm) - E(p, mm)).min())
    out["six ports: energy missing if light parts into a pair, least of all tries"] = float((E(q, mm) + E(p - q, mm) - f(p)).min())
    # ---------- Q1202, four ports: second order ----------
    rows = []
    c0 = np.sqrt(2 / 3)
    def slow(u, q):
        """how far the lengthwise wave and light's two crosswise ones fall below the common speed, in (kd)^2"""
        d0, d1, d2 = four(q * u); H2 = lambda x: np.linalg.eigvalsh(np.conj(np.swapaxes(x, 1, 2)) @ x)
        lo = np.sqrt(H2(d0)[:, 0]) / q; cr = r * np.sqrt(H2(d1)[:, 2:4]) / q                     # four contacts: two ways without a curl, two that are light
        return (1 - lo / c0) / q ** 2, (1 - cr / c0) / q ** 2
    for vec, name in ((np.array([1., 0, 0]), "cube axis"), (np.array([1., 1, 1]) / S3, "contact"), (np.array([1., 1, 0]) / np.sqrt(2), "face diagonal")):
        x = [slow(vec[None], q) for q in (.05, .1)]
        rows.append({"way": name, "lengthwise": [float(y[0][0]) for y in x], "light": [[float(z) for z in y[1][0]] for y in x]})
    lo, cr = slow(ways(4000), .05); diff = cr - lo[:, None]
    out["four ports: second order"] = {"rows": rows, "lengthwise faster than crosswise by, of (kd)^2, all ways": [float(diff.min()), float(diff.max())]}
    hbarc = 1.973269804e-7; p = 2.31e15; lim = 2.45e-20
    out["four ports: spacing for 2.31 PeV, m"] = [float(np.sqrt(lim / x) * hbarc / p) for x in (diff.max(), diff.min())]
    json.dump(out, open(os.path.join(OUT, "cells.json"), "w"), indent=1); print(json.dumps(out, indent=1))
