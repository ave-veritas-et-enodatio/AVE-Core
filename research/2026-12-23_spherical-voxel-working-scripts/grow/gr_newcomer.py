"""Q1414: what one newcomer shakes loose, on a row of voxels and on the four-port (diamond) net, for one plain wave.

Each voxel stores p^2/2, each contact (difference)^2/2. Light's speed is then 1 voxel a beat on the row and sqrt(2/3) on the net.

AT ONCE. The old net is in its lowest state and the newcomer has a state of its own, the one that costs least. The energy over the lowest state of the
finished net is a matter of two sets of levels: no time in it. Row: ends held, the newcomer in the middle contact. Net: closed box, the newcomer in the
middle of a ring of six, where it opens two opposite contacts and takes their four ends. The even shift of all voxels is left out.

SWELLING. The newcomer comes in as s(t), the running sum of a bell curve of width T. To first order in s it makes waves in pairs, and the energy is a sum
over all pairs of waves of the endless row or net: E = 1/2 sum (1/W) exp(-W^2 T^2) |<pair|V|0>|^2, W the sum of the two beats. V has the opened contacts,
the new ones with the newcomer following its neighbors, and the newcomer's own store. Nothing is stepped in time.

gr_newcomer.py   writes out/newcomer.txt and out/newcomer.npz"""
import math, os

import numpy as np

from gr_const import *                                   # noqa: F401,F403

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
P = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)       # the four ports, spacing 1
CNET = math.sqrt(2 / 3)


# ---------------------------------------------------------------- at once
def lowest(K, drop):
    """levels and the spread <x x> of the lowest state; the first `drop` levels (even shift) are left out"""
    w2, U = np.linalg.eigh(K)
    w = np.sqrt(np.maximum(w2[drop:], 0)); U = U[:, drop:]
    return w, (U / (2 * w)) @ U.T


def shock(K, opened, ends, drop):
    """K: old net. opened: pairs of voxels whose contact is opened. ends: the voxels the newcomer takes hold of."""
    n = len(K)
    w, S = lowest(K, drop)
    Kn = np.zeros((n + 1, n + 1)); Kn[:n, :n] = K
    for a, b in opened:
        Kn[a, a] -= 1; Kn[b, b] -= 1; Kn[a, b] += 1; Kn[b, a] += 1
    for a in ends:
        Kn[a, a] += 1; Kn[n, n] += 1; Kn[a, n] -= 1; Kn[n, a] -= 1
    w2 = np.linalg.eigvalsh(Kn)[drop:]
    before = w.sum() / 2
    gone = sum((S[a, a] + S[b, b] - 2 * S[a, b]) / 2 for a, b in opened)
    held = sum(S[a, a] for a in ends) / 2
    own = math.sqrt(len(ends)) / 2                       # the newcomer's least energy between ends that stand still
    return before - gone + held + own - np.sqrt(np.maximum(w2, 0)).sum() / 2


def row(n):
    return 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)


def net(L):
    """four-port net of 2 L^3 voxels; voxel 0 of cell c touches voxel 1 of the cells c, c-x, c-y, c-z (ports 0, 1, 2, 3)"""
    idx = lambda c, s: 2 * ((c[0] % L) * L * L + (c[1] % L) * L + c[2] % L) + s
    K = 4 * np.eye(2 * L ** 3)
    step = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for c in np.ndindex(L, L, L):
        for t in step:
            a, b = idx(c, 0), idx(tuple(np.subtract(c, t)), 1)
            K[a, b] -= 1; K[b, a] -= 1
    # ring of six: a0 -p0- b1 -p1- a2 -p2- b3 -p0- a4 -p1- b5 -p2- a0; its contacts (a0,b1) and (b3,a4) lie across from each other
    cell_b = lambda c, p: tuple(np.subtract(c, step[p]))
    cell_a = lambda c, p: tuple(np.add(c, step[p]))
    a0 = (0, 0, 0); b1 = cell_b(a0, 0); a2 = cell_a(b1, 1); b3 = cell_b(a2, 2); a4 = cell_a(b3, 0); b5 = cell_b(a4, 1)
    assert cell_a(b5, 2) == a0
    A, B, D, C_ = idx(a0, 0), idx(b1, 1), idx(b3, 1), idx(a4, 0)
    return K, [(A, B), (C_, D)], [A, B, C_, D]


out.append("Q1414 put in at once, with a state of its own")
sizes, cost = [64, 128, 256, 512, 1024, 2048], []
for n in sizes:
    K = row(n)
    cost.append(shock(K, [(n // 2 - 1, n // 2)], [n // 2 - 1, n // 2], 0))
    say(out, f"row of {n}", cost[-1], "hbar c/d")
say(out, "row: growth for each factor of e in length", np.polyfit(np.log(sizes[2:]), cost[2:], 1)[0], "hbar c/d", f"1/2 pi = {1 / (2 * math.pi):.4f}")
netcost = []
for L in (3, 4, 6, 8, 10):
    K, op, en = net(L)
    netcost.append(shock(K, op, en, 1) / CNET)
    say(out, f"four-port net of {2 * L ** 3}", netcost[-1], "hbar c/d")
fit = np.polyfit([1 / L for L in (6, 8, 10)], netcost[2:], 1)
say(out, "four-port net, endless (straight line in 1/L)", fit[1], "hbar c/d", f"{fit[1] * beat(D4) / QE:.3g} eV at 3.5e-29 m")


# ---------------------------------------------------------------- swelling
def spectra_row():
    k = np.concatenate([np.geomspace(1e-5, math.pi, 200001)])
    mid = np.sqrt(k[1:] * k[:-1]); dk = np.diff(k)
    w = 2 * np.sin(mid / 2)
    # waves to the right and to the left as even and odd ones about the middle of the contact
    odd, even = 2 * np.sin(mid / 2), np.cos(mid / 2)     # size of (difference) for odd, of (mean) for even waves, each normed to sqrt(1/pi)
    return w, dk / math.pi * odd ** 2, dk / math.pi * even ** 2


def energy_row(T):
    """odd waves feel the opened contact (stiffness -1), even ones the newcomer's store; pairs are odd-odd or even-even"""
    w, so, se = ROW
    # bins in log(beat)
    e = np.geomspace(1e-5, 2.0001, 700)
    b = np.digitize(w, e) - 1
    So, Se, Wm = (np.bincount(b, x, len(e)) for x in (so, se, w * (so + se)))
    m = np.where(So + Se > 0, Wm / np.maximum(So + Se, 1e-300), np.sqrt(e * np.append(e[1:], e[-1])))
    W = m[:, None] + m[None]
    G = np.exp(-(W * T) ** 2) / W
    pair = So[:, None] * So[None] / (4 * m[:, None] * m[None]) + Se[:, None] * Se[None] * m[:, None] * m[None] / 4
    return 0.5 * (G * pair).sum()


def spectra_net(n=40, levels=11):
    """beat of every wave and the five numbers of it that count: three differences among the four ends that the newcomer minds, and the mean"""
    prim = np.array([P[0] - P[1], P[0] - P[2], P[0] - P[3]])
    recip = 2 * math.pi * np.linalg.inv(prim).T
    pos = np.array([0 * P[0], P[0], P[2] - P[1], P[0] - P[1] + P[2]])                 # A, B, C, D in space; A and C on the first kind of place
    kind = np.array([0, 1, 0, 1])
    # what the newcomer changes to first order: V = 1/2 x^T Q x with the two contacts opened and four new ones about the mean
    Q = np.zeros((4, 4))
    for a, b in ((0, 1), (2, 3)):
        Q[a, a] -= 1; Q[b, b] -= 1; Q[a, b] += 1; Q[b, a] += 1
    Q += np.eye(4) - np.ones((4, 4)) / 4
    c, L = np.linalg.eigh(Q)
    pick = abs(c) > 1e-9
    c, L = c[pick], L[:, pick].T
    allw, alls = [], []
    for lev in range(levels):
        q = 0.5 / 2 ** lev
        x = (np.arange(n) + 0.5) / n * 2 * q - q
        F = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
        if lev < levels - 1:
            F = F[abs(F).max(1) > q / 2]
        k = F @ recip
        wt = (2 * q / n) ** 3
        g = np.exp(1j * k @ P.T).sum(1)                  # a at r feels b at r + ports
        ph = g / abs(g)
        for sign in (1, -1):
            w = np.sqrt(np.maximum(4 - sign * abs(g), 0))
            u = np.stack([np.ones(len(k)), sign * ph.conj()], 1) / math.sqrt(2)     # places a, b
            val = u[:, kind] * np.exp(1j * k @ pos.T)
            # for sublattice b the Bloch wave is u_b exp(i k r_b) with u_b = sign * conj(phase of sum over ports)
            amp = np.concatenate([val @ L.T, val.mean(1, keepdims=True)], 1)
            allw.append(w); alls.append((amp, np.full(len(w), wt)))
    return c, allw, alls


def energy_net(Ts):
    c, allw, alls = NET
    e = np.geomspace(1e-4, 2.8285, 500)
    m = len(c) + 1
    S = np.zeros((len(e), m, m), complex); Wm = np.zeros(len(e)); Wt = np.zeros(len(e))
    for w, (amp, wt) in zip(allw, alls):
        b = np.clip(np.digitize(w, e) - 1, 0, len(e) - 1)
        for i in range(m):
            for l in range(m):
                z = amp[:, i] * amp[:, l].conj() * wt
                S[:, i, l] += np.bincount(b, z.real, len(e)) + 1j * np.bincount(b, z.imag, len(e))
        Wm += np.bincount(b, w * wt, len(e)); Wt += np.bincount(b, wt, len(e))
    mid = np.where(Wt > 0, Wm / np.maximum(Wt, 1e-300), np.sqrt(e * np.append(e[1:], e[-1])))
    W = mid[:, None] + mid[None]
    res = []
    d = np.append(c, 1.0)                                # strengths; the last one is the newcomer's store
    pair, root = np.zeros(W.shape), np.sqrt(np.outer(mid, mid))
    for i in range(m):
        for l in range(m):
            hi, hl = (1 / (2 * root) if q < m - 1 else root / 2 for q in (i, l))       # differences go as x x, the store as p p
            pair += d[i] * d[l] * hi * hl * (S[:, i, l][:, None] * S[:, i, l][None]).real
    for T in Ts:
        res.append(0.5 * (np.exp(-(W * T) ** 2) / W * pair).sum())
    return np.array(res)


ROW, NET = spectra_row(), spectra_net()
Ts = np.array([0.5, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 100.0])                       # in d/c
out.append("")
out.append("Q1414 swelling up over a time T (width of the bell curve), in d/c")
Er = np.array([energy_row(T) for T in Ts])
En = energy_net(Ts / CNET) / CNET                        # beats to d/c, energies to hbar c/d
for T, a, b in zip(Ts, Er, En):
    say(out, f"T = {T:g}: row", a, "hbar c/d", f"times T^3 {a * T ** 3:.4g};  net {b:.4g}, times T^7 {b * T ** 7:.4g}")
# a stretch dL(t) put into a line gives (hbar/24 pi c^2) times the integral of (d2 dL/dt2)^2, both ways together; for a bell curve 1/(96 pi^1.5 T^3)
say(out, "row: closed form for long T, times T^3", 1 / (96 * math.pi ** 1.5))
far = Ts >= 5
say(out, "row: power of T from 5 on", np.polyfit(np.log(Ts[far]), np.log(Er[far]), 1)[0])
say(out, "net: power of T from 5 on", np.polyfit(np.log(Ts[far]), np.log(En[far]), 1)[0])
front = (En * Ts ** 7)[-3:].mean()
for name, d in (("3.5e-29 m", D4), ("the Planck length", PLANCK)):
    may = 6.8e-9 * LEVEL * room(d) / beat(d)             # share of hbar c/d that light may take from each new voxel
    T = (front / may) ** (1 / 7)
    say(out, f"what light may take from one new voxel, d={name}", may, "hbar c/d", f"at once is {fit[1] / may:.2g} times that")
    say(out, f"least time to come in, net, d={name}", T * d / C, "s", f"{T:.3g} d/c; each wave then has {HBAR * C / (T * d) / QE:.2g} eV")
    say(out, f"least time to come in, row's law, d={name}", (Er[-1] * Ts[-1] ** 3 / may) ** (1 / 3) * d / C, "s")
keep(out, os.path.join(HERE, "out", "newcomer.txt"))
np.savez(os.path.join(HERE, "out", "newcomer.npz"), T=Ts, row=Er, net=En)
