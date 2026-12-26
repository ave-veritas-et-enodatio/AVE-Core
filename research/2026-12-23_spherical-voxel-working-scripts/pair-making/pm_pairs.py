"""Q2098 and Q2098b: how two double ends side by side are made, in Kelvin's foam, with a push or a draw between like ends.

Usage: pm_pairs.py [cells of the box, 4]. Writes out/pairs.json."""
import sys

import numpy as np

import pm_common as pm
from pm_common import te


def share_of(F):
    a0, a = pm.parts(F)
    whole = a0 ** 2 + (abs(a) ** 2).sum()
    return {"plain": a0, "half-turned": [[float(x.real), float(x.imag)] for x in a], "plain part": a0 ** 2 / whole, "in the two lowest states of each": whole}


def round_a_seam(foam, f, by_area, strengths):
    """Partner's ends at the two ends of seam f, line ends on the five voxels round them, with pushes of these strengths on one voxel."""
    c = te.seam_ends(foam)[f]
    voxels = sorted(set(foam.voxels[c].ravel()))
    faces = sorted(set(foam.seams[c].ravel()))
    walls = sorted(set(foam.walls[c].ravel()))
    t = foam.crossing(by_area)[walls]
    d1, d2 = foam.d1[faces][:, walls].toarray(), foam.d2[c][:, faces].toarray()
    piece = pm.Piece(5, [[voxels.index(v) for v in foam.ends[w]] for w in walls], d1, d2)
    G = np.linalg.inv(foam.corner_net().toarray() + 1 / foam.nc)
    phase = []
    for own in (0, 1):
        turns = pm.TURN * (foam.d2.T @ G[c[own]])[faces] / foam.coil[faces]
        phase.append(piece.phases(turns, own))
    V, facts = [], []
    for own in (0, 1):
        at = [voxels.index(v) for v in foam.voxels[c[own]]]
        v, e, hand, _ = pm.lone(piece, phase[own], t, at, foam.around[c[own]])
        chi, left = piece.names(phase[1 - own], at)
        V.append(np.exp(1j * chi)[:, None] * v)
        facts.append((e, hand, left))
    h = piece.moves(phase[0] + phase[1], t)
    H = np.kron(h, np.eye(5)) + np.kron(np.eye(5), h)
    one = np.diag(np.eye(5).ravel())
    n = foam.middle[c[1]] - foam.middle[c[0]]
    n -= foam.side * np.round(n / foam.side)
    ring = [v for v in voxels if v in foam.voxels[c[0]] and v in foam.voxels[c[1]]]
    odd = min(ring, key=lambda v: foam.area[te.wall(foam, c[0], *[x for x in ring if x != v])[0]])         # it lies across from the small wall
    u = foam.around[c[0], list(foam.voxels[c[0]]).index(odd)]
    out = []
    for s in strengths:
        e, psi = np.linalg.eigh(H + s * one)
        state = psi[:, 0].reshape(5, 5)
        r = share_of(V[0].conj().T @ state @ V[1].conj())
        r.update({"push": s, "way": n, "odd voxel lies": u, "levels": e[:3], "alone": facts[0][0], "same hand": facts[0][1] == facts[1][1], "phases left over": max(facts[0][2], facts[1][2]),
                  "ring itself": float((piece.rings @ (phase[0] + phase[1]))[faces.index(f)]), "when light's plus and minus trade places": float(np.vdot(state, state.T).real)})
        out.append(r)
    return out


def push(foam):
    """How two partner's ends push each other, 1 when both are on one corner and nought far away."""
    G = {}
    for m in (3, 4, 5):
        g = foam if m ** 3 * 2 == foam.n else te.Foam(*te.kelvin(m))
        G[m] = (np.linalg.inv(g.corner_net().toarray() + 1 / g.nc), g.side)
    slope = (G[5][0][0, 0] - G[3][0][0, 0]) / (1 / G[5][1] - 1 / G[3][1])
    far = {m: x[0][0, 0] - slope / x[1] for m, x in G.items()}                          # one end alone in an endless foam
    assert abs(far[4] / far[5] - 1) < 2e-3
    here = np.linalg.inv(foam.corner_net().toarray() + 1 / foam.nc)
    return (here - here[0, 0] + far[5]) / far[5]


def across_a_wall(foam, w, strengths, U):
    """Line ends in the two voxels of wall w, partner's ends on the corners of both, with pushes of these strengths on one corner."""
    v = foam.ends[w]
    corners = sorted(set(np.nonzero(np.isin(foam.voxels, v).any(1))[0]))
    of = [[i for i, c in enumerate(corners) if x in foam.voxels[c]] for x in v]
    ends = te.seam_ends(foam)
    seams = [f for f in range(foam.ns) if ends[f][0] in corners and ends[f][1] in corners
             and any(x in foam.voxels[ends[f][0]] and x in foam.voxels[ends[f][1]] for x in v)]
    walls = sorted(set(np.nonzero(np.isin(foam.ends, v).any(1))[0]))
    rings = foam.d1.T.tocsr()[walls][:, seams].toarray()
    d0 = foam.d0.T.tocsr()
    piece = pm.Piece(len(corners), [[corners.index(x) for x in ends[f]] for f in seams], rings, d0[v][:, walls].toarray())
    net = (d0 @ te.sp.diags(foam.store) @ foam.d0).toarray()
    G = np.linalg.inv(net + 1 / foam.n)
    phase = []
    for own in (0, 1):
        phase.append(piece.phases(pm.TURN * (foam.store * (foam.d0 @ G[v[own]]))[walls], own))
    one = np.ones(len(seams))
    V, facts = [], []
    for own in (0, 1):
        seen = np.array([foam.around[corners[i], list(foam.voxels[corners[i]]).index(v[own])] for i in of[own]])
        x, e, hand, _ = pm.lone(piece, phase[own], one, of[own], seen)
        chi, left = piece.names(phase[1 - own], of[own])
        V.append(np.exp(1j * chi)[:, None] * x)
        facts.append((e, hand, left))
    h = piece.moves(phase[0] + phase[1], one)
    N = piece.count
    pairs = [(i, j) for i in range(N) for j in range(i, N)]
    P = np.zeros((N * N, len(pairs)))
    for k, (i, j) in enumerate(pairs):
        P[i * N + j, k] = P[j * N + i, k] = 1 if i == j else 2 ** -.5
    H = P.T @ (np.kron(h, np.eye(N)) + np.kron(np.eye(N), h)) @ P
    u = np.array([U[corners[i], corners[j]] for i, j in pairs])
    out = []
    for s in strengths:
        e, psi = np.linalg.eigh(H + s * np.diag(u))
        F = 2 ** .5 * V[0].conj().T @ (P @ psi[:, 0]).reshape(N, N) @ V[1].conj()
        r = share_of(F)
        r.update({"push": s, "way": foam.way[w], "levels": e[:3], "alone": facts[0][0], "same hand": facts[0][1] == facts[1][1],
                  "phases left over": max(facts[0][2], facts[1][2]), "when light's plus and minus trade places": 1., "ring itself": float((piece.rings @ (phase[0] + phase[1]))[walls.index(w)]), "corners": N})
        out.append(r)
    return out


NEVER = 1e6                                             # line ends that may not share a voxel
PUSHES, DRAWS = (0, 1, 5, 20), (-1, -5, -20, -1000)


if __name__ == "__main__":
    foam = te.Foam(*te.kelvin(int(sys.argv[1]) if len(sys.argv) > 1 else 4))
    data = {}
    for by_area in (False, True):
        for r in round_a_seam(foam, 0, by_area, (0, NEVER) + DRAWS):
            data["seam, walls %s, %s" % ("by area" if by_area else "alike", {0: "may share a voxel", NEVER: "may not"}.get(r["push"], "draw %d" % -r["push"]))] = r
    U = push(foam)
    for name, w in (("large", int(np.argmax(foam.area))), ("small", int(np.argmin(foam.area)))):
        for r in across_a_wall(foam, w, PUSHES + DRAWS, U):
            data["%s wall, %s %d" % (name, "push" if r["push"] >= 0 else "draw", abs(r["push"]))] = r
    pm.save("pairs.json", data)
    for name, r in data.items():
        n = np.array(r["way"]) / np.linalg.norm(r["way"])
        a = np.array([complex(*x) for x in r["half-turned"]])
        print("%-38s plain part %.4f | plain %.4f, half-turned along %+.4f%+.4fi, across %.4f | trade %+.2f | in the lowest states %.3f | gap %.5f | hand %s, left over %.3f, ring %.4f"
              % (name, r["plain part"], r["plain"], (a @ n).real, (a @ n).imag, np.linalg.norm(a - (a @ n) * n), r["when light's plus and minus trade places"],
                 r["in the two lowest states of each"], r["levels"][1] - r["levels"][0], r["same hand"], r["phases left over"], r["ring itself"]))
