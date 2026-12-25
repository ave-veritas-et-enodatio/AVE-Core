"""How many lines the trial's own charged waves bring onto a contact. Not among the fixed lines; added after, because one step on this branch asks for one
line to a port (section 9GI) and another for some fifty to a contact (section 9FD).

A line is one unit of the flow that Kirchhoff's law ties to charge: what leaves a voxel through its contacts is the charge on it. A charge that crosses a
contact puts a line on it or takes one off. The filled levels keep the charge on every voxel swinging. The least flow that can go with a given charge is
the one that runs down a voltage. So for free waves the square of the lines on a contact, taken over all contacts, is on the mean at least
  <n^2> = (cells / contacts) mean over q of Tr S(q) / L(q),     S(q) the swing of the charge on the places of a cell, L(q) the net's difference matrix.
S comes from the filled levels alone: between two places it is - |G|^2, with G the filled levels' matrix from the one to the other.

middle   one wave of the trial's row in the middle of an endless row (../ohms/oh_load.py), for three coverings of the wave numbers, and a second way:
         S(q) straight from the levels, one pair of wave numbers at a time.
row      the trial's whole row, six a side, on all sixteen contacts of a cell, voxel to voxel, gap to gap and voxel to gap, taken alike; and how much of
         the electron's left half sits in the first place of its row.
light    what light's own noise puts on a contact of the four-port net for a given strength, and the least number of lanes for it, 1/alpha = 4 pi S / 6^(1/2)
         with 2 S lanes, as in section 9FD; without the trial's waves and with them. With them the lines are the contact's own part of light's store times the
         field. If the waves follow the field in full, the field is the whole line's; if they do not follow at all, it is the own part's.
Writes out/lines_<task>.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_ceiling import lines, used                           # noqa: E402
from oh_load import B, E4, WAYS, endless, parts              # noqa: E402

E0 = E4[0]
VOXELS = np.array([0 * E0, E0])                              # the two voxels of a cell, and its two gaps
GAPS = np.array([-E0, -2 * E0])


def grid(M, shift=0.):
    g = (np.arange(M) + shift) / M
    return np.stack(np.meshgrid(g, g, g, indexing="ij"), -1) @ B


def repeated(T, k, places):
    """The sum of T_b exp(ikb) in phases that repeat from zone to zone. `places` says where each row of the matrix sits."""
    D = np.exp(1j * k @ places.T)
    return D[..., :, None] * np.tensordot(np.exp(1j * k @ WAYS.T), T, 1) * D[..., None, :].conj()


def swing(T, M, rows, places):
    """S(q) between the places of a cell, on the grid of differences; `rows` are the matrix rows of each place."""
    e, V = np.linalg.eigh(repeated(T, grid(M, .5), places[np.concatenate([[i] * len(r) for i, r in enumerate(rows)])][np.argsort(np.concatenate(rows))]))
    F = V[..., :e.shape[-1] // 2]
    G = np.fft.ifftn(F @ F.conj().swapaxes(-1, -2), axes=(0, 1, 2))
    S = np.array([[-np.sum(abs(G[:, :, :, a][..., b]) ** 2, axis=(-1, -2)) for b in rows] for a in rows]).transpose(2, 3, 4, 0, 1)
    S[0, 0, 0] += np.diag([np.trace(G[0, 0, 0][np.ix_(a, a)]).real for a in rows])
    return np.fft.fftn(S, axes=(0, 1, 2)), S[0, 0, 0].diagonal().copy()


def net(gaps=False):
    """The net's difference matrix as nine matrices, in the way of oh_load.py: for each place its contacts, less one for each neighbor."""
    n = 4 if gaps else 2
    L = np.zeros((9, n, n))
    L[0] = 4 * np.eye(2) if not gaps else 8 * np.eye(4)
    for i in range(4):
        L[1 + i][0, 1] = L[5 + i][1, 0] = -1                 # voxel to voxel
        if gaps:
            L[5 + i][2, 3] = L[1 + i][3, 2] = -1             # gap to gap
            L[1 + i][2, 0] = L[5 + i][0, 2] = -1             # the gap at -e from the first voxel
            L[5 + i][3, 1] = L[1 + i][1, 3] = -1             # the gap at +e from the second
    return L


def on_contacts(S, L, places, contacts):
    """Lines squared: over all contacts, and over those from voxel to voxel alone. At q = 0 all charge together does not swing."""
    M = S.shape[0]
    D = repeated(L, grid(M), places)
    keep = np.ones((M, M, M), bool)
    keep[0, 0, 0] = False
    I = np.linalg.inv(D[keep])
    P = I @ S[keep] @ I                                      # the voltages' swing
    pair = np.zeros_like(L)
    for i in range(4):
        pair[1 + i][0, 1] = pair[5 + i][1, 0] = -1
    pair[0][:2, :2] = 4 * np.eye(2)
    W = repeated(pair, grid(M), places)[keep]
    tr = lambda a, b: float(np.einsum("nij,nji->", a, b).real) / M ** 3
    return tr(D[keep], P) / contacts, tr(W, P) / 4


def by_hand(T, M):
    """The same S(q) for one wave in an endless row, straight from the levels, for one q of the grid."""
    q, two = np.array([1, 0, 2]) / M @ B, [np.arange(4), np.arange(4, 8)]
    S = np.zeros((2, 2), complex)
    for k in grid(M, .5).reshape(-1, 3):
        F, C = [np.linalg.eigh(np.tensordot(np.exp(1j * WAYS @ x), T, 1))[1] for x in (k, k + q)]
        m = [C[a, 4:].conj().T @ F[a, :4] for a in two]
        S += np.array([[np.vdot(m[a], m[b]) for b in range(2)] for a in range(2)]) / M ** 3
    return S * np.exp(1j * (VOXELS[:, None] - VOXELS[None]) @ q)


def noise(M=24):
    """Light's own lines on a contact, squared, over the root of stiffness to store: half the mean of the net's ring waves."""
    ways = [(i, j, k) for i in range(4) for j in range(4) for k in range(4) if len({i, j, k}) == 3]
    q = grid(M, .5).reshape(-1, 3)
    # a ring of six runs +i -j +k -i +j -k; its row holds one entry for each of its contacts, by contact kind and by the place where the contact begins
    rings = [w for w in ways if w[0] == min(w)]
    rings = [w for w in rings if w[1] < w[2]]                # each ring once, one way round
    assert len(rings) == 4
    C = np.zeros((len(q), 4, 4), complex)
    for r, (i, j, k) in enumerate(rings):
        x = np.zeros(3)
        for a, s in ((i, 1), (j, -1), (k, 1), (i, -1), (j, 1), (k, -1)):
            begin = x if s > 0 else x - E4[a]
            C[:, r, a] += s * np.exp(1j * q @ begin)
            x = x + s * E4[a]
        assert np.max(abs(x)) < 1e-12
    w = np.linalg.svd(C, compute_uv=False)
    assert abs(np.mean(np.sum(w ** 2, -1)) - 24) < 1e-9 and np.max(w[:, 2:]) < 1e-6      # six rings to a contact, two waves
    return float(np.mean(np.sum(w, -1)) / 4 / 2)


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    if task == "middle":
        T, out, rows = endless(2 * math.pi * (np.arange(12) + .5) / 12), {}, [np.arange(4), np.arange(4, 8)]
        for M in (8, 12, 16):
            s = [swing(T[:, i], M, rows, VOXELS) for i in range(12)]
            S = np.mean([x[0] for x in s], 0)
            out[f"{M} a side"] = {"lines on a contact, squared": on_contacts(S, net(), VOXELS, 4)[0], "charge on a voxel, squared": np.mean([x[1] for x in s], 0).tolist(), "all charge at q = 0": float(abs(S[0, 0, 0].sum()))}
        out["second way, largest difference"] = float(np.max(abs(by_hand(T[:, 0], 8) - swing(T[:, 0], 8, rows, VOXELS)[0][1, 0, 2])))
    elif task == "row":
        N, out = 6, {}
        T = parts(N)
        rows = [np.concatenate([8 * N * a + 8 * n + 4 * i + np.arange(4) for n in range(N)]) for a in range(2) for i in range(2)]
        for M in (4, 6, 8):
            S, own = swing(T, M, rows, np.vstack([VOXELS, GAPS]))
            every, ports = on_contacts(S, net(True), np.vstack([VOXELS, GAPS]), 16)
            out[f"{M} a side"] = {"lines on a contact, squared, all sixteen": every, "from voxel to voxel": ports, "charge on a voxel, squared": own[:2].tolist(), "all charge at q = 0": float(abs(S[0, 0, 0].sum()))}
        e, V = np.linalg.eigh(np.tensordot(np.ones(9), T, 1))
        light = V[:, np.argsort(abs(e))[:4]]                 # the electron at rest: two spins, up and down
        left = np.sum(abs(light[:8 * N]) ** 2, 1).reshape(N, 8).sum(1)
        out["the electron's half on the voxel's side, by place"] = (left / left.sum()).tolist()
    elif task == "light":
        d, share = 3.5e-29, used(6, lines(3.5e-29)[3] / 8)
        whole = lines(d)[3]
        own = whole * math.sqrt((1 - share["electric"]) * (1 - share["magnetic"]))
        lanes = lambda x: 2 * 6 ** .5 * x / (4 * math.pi)
        a = noise()
        out = {"light's noise over the root of stiffness to store": a, "finer": noise(32)}
        out |= {k: {"one over the strength": x, "lines squared by light's noise": a * x / (4 * math.pi), "lanes at least": lanes(x)} for k, x in (("no row", whole), ("own part beside six a side", own))}
        out["own part beside six a side"]["the same if the waves follow the field in full"] = a * whole / (4 * math.pi) * (1 - share["electric"]) ** 2
        out["taken up by six a side"] = share
    out["seconds"] = round(time.time() - start, 1)
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", f"lines_{task}.json"), "w"), indent=1)
