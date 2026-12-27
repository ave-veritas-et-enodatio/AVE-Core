"""Test 7 of the plan (Q2720 to Q2735): the corners of foams as places, their seams as links. What the ho_ scripts share.

foam(kind, voxels, seed)   kind "fell": middles thrown at random, no two nearer than 0.8 of the mean spacing (sections 9UB, 9QA);
                           "evened": middles moved three times to the middle of their voxels (section 9CW); "kelvin": good order.
                           Gives for each seam its two corners a and b, its direction n out of a, its length, the area w of the triangle between
                           the middles of its three voxels; for each corner its room, the block between its four middles.
rule(net, name)            strengths, tie and stores: "triangle" (rule 2 of section 9UB), "alike" (section 9CW), "length" (one over the length)
table(net, R, k)           B, so that  E x store = [[0, B+], [B, 0]]  on the two halves turned against each other by a quarter; the levels are the
                           singular values of B, two alike each. B = tie (here less there) + half the strength times n.spin

Lengths are in the side s of a cube with a voxel's mean room, levels in beats, hbar c/s. A corner's own cube on the mean over the whole foam is net["cube"] times s."""
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
sys.path[:0] = [os.path.join(HERE, "..", x) for x in ("clear", "flowing_net", "twoends")]
import cl_net as cl                                                                                           # noqa: E402
import fn_common as fn                                                                                        # noqa: E402
import te_common as te                                                                                        # noqa: E402

SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
S0 = np.eye(2)
TX, TY, TZ = SIG
STEP = 0.75                                                              # steps in pairs, all seams alike (section 9CW)
CORNERS = dict(evened=6.50, fell=6.53, kelvin=6.0)                       # corners for each voxel, read off foams of 2,000 voxels


def foam(kind, voxels, seed=0, dense=1.0):
    """dense: so many voxels in the room of one, everything else as it is: the least distance of "fell" and the length in the tie stay what they are"""
    if kind == "kelvin":
        pts, side = te.kelvin(max(2, round((voxels / 2) ** (1 / 3))))
    elif kind == "evened":
        pts, side = te.evened(voxels, 5000 + seed)
    else:
        pts, side = fn.throw(voxels, 91000 + 1000 * voxels + seed, 0.8 * dense ** (1 / 3))
    small = dense ** (-1 / 3)
    net = cl.make(len(pts), seed, "ports", net=fn.blocks(pts * small, side * small))
    net.update(kind=kind, voxels=len(pts), V=net["side"] ** 3, cube=CORNERS[kind] ** (-1 / 3), n=net["dir"], length=net["gap"], w=net["area"], M=len(net["a"]))
    assert abs(net["V"] * dense / net["voxels"] - 1) < 1e-9 and net["M"] == 2 * net["N"] and net["length"].min() > -1e-9
    return net


def ports(net):
    """of each corner its four seams: index, other corner, sign (+1 if n points away from here)"""
    N, M = net["N"], net["M"]
    who = np.concatenate([net["a"], net["b"]])
    o = np.argsort(who, kind="stable")
    seam = np.concatenate([np.arange(M)] * 2)[o].reshape(N, 4)
    other = np.concatenate([net["b"], net["a"]])[o].reshape(N, 4)
    sign = np.concatenate([np.ones(M), -np.ones(M)])[o].reshape(N, 4)
    assert (who[o].reshape(N, 4) == np.arange(N)[:, None]).all()
    return seam, other, sign


def rule(net, name, r=1.0):
    """w: strength of each seam, t: its tie, store: of each corner; long waves run at light's speed on the mean over the box"""
    N, V, l = net["N"], net["V"], net["length"]
    if name == "triangle":
        return dict(w=net["w"], t=0.5 * r * net["cube"] * net["w"] / l, store=net["room"])
    w = np.full(net["M"], 3 * V / l.sum()) if name == "alike" else 3 * V / net["M"] / np.maximum(l, 1e-6)
    return dict(w=w, t=0.5 * STEP * w, store=np.full(N, V / N))


def table(net, R, k=None):
    a, b, N = net["a"], net["b"], net["N"]
    ph = np.ones(net["M"]) if k is None else np.exp(1j * net["length"] * (net["n"] @ np.asarray(k)))
    f = 1 / np.sqrt(R["store"][a] * R["store"][b])
    J = 0.5 * np.einsum("e,ei,ist->est", R["w"] * f * ph, net["n"], SIG) - np.einsum("e,st->est", R["t"] * f * ph, S0)      # what a gets from b
    K = -0.5 * np.einsum("e,ei,ist->est", R["w"] * f * np.conj(ph), net["n"], SIG) - np.einsum("e,st->est", R["t"] * f * np.conj(ph), S0)
    stay = np.zeros(N)
    np.add.at(stay, a, R["t"] / R["store"][a])
    np.add.at(stay, b, R["t"] / R["store"][b])
    rows, cols, vals = [], [], []
    for s in range(2):
        rows.append(2 * np.arange(N) + s), cols.append(2 * np.arange(N) + s), vals.append(stay + 0j)
        for t in range(2):
            rows += [2 * a + s, 2 * b + s]
            cols += [2 * b + t, 2 * a + t]
            vals += [J[:, s, t], K[:, s, t]]
    return sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(2 * N, 2 * N))


def even(R):
    e = np.sqrt(R["store"] / R["store"].sum())
    return np.kron(e[:, None], S0)


def factor(B):
    return spla.splu(sp.csc_matrix(B), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))


def pushed(net, R, price=0.0):
    """What short waves do to the even wave, in all orders: (e+ B^-1 e)^-1 = weight + i level. price: taken off the weight at every corner.
    Also the share of the true wave that is the even one, and the unbalanced pull (root of the mean square, in beats)."""
    B = table(net, R) - price * sp.identity(2 * net["N"])
    e = even(R)
    miss = B @ e
    y = factor(B).solve(e.astype(complex))
    z = np.linalg.inv(e.T @ y)
    full = y @ z                                                          # the even wave with what goes along with it
    assert abs(z - z[0, 0] * S0).max() < 1e-8                              # time run backward: up and down alike
    return z[0, 0], float(1 / (np.abs(full) ** 2).sum(0).mean()), float(np.sqrt((np.abs(miss) ** 2).sum() / 2))


def lowest(net, R, want=6, price=0.0, k=None):
    """the lowest levels, each once of the two that belong together"""
    B = (table(net, R, k) - price * sp.identity(2 * net["N"])).tocsc()
    lu = factor(B + 1e-9 * sp.identity(B.shape[0]))
    op = spla.LinearOperator(B.shape, matvec=lambda v: lu.solve(lu.solve(v.astype(complex), trans="H")), dtype=complex)
    w = spla.eigsh(op, k=2 * want, which="LA", tol=1e-8, v0=np.random.default_rng(1).normal(size=B.shape[0]) + 0j, ncv=max(6 * want, 40), return_eigenvectors=False)
    return np.sort(1 / np.sqrt(w))[::2]


if __name__ == "__main__":
    for kind in ("kelvin", "evened", "fell"):
        for vox in (54, 64):
            net = foam(kind, vox)
            seam, other, sign = ports(net)
            d = net["n"][seam] * sign[:, :, None]
            print(kind, net["voxels"], "voxels", net["N"], "corners, a corner's cube", round(net["cube"], 4), " triangles close to", abs(np.einsum("ij,ijc->ic", net["w"][seam], d)).max(),
                  " sum of strength times length over the room", (net["w"] * net["length"]).sum() / net["V"])
            for name in ("triangle", "alike"):
                R = rule(net, name)
                print("   ", name, "lowest", np.round(lowest(net, R), 6), "" if name == "triangle" else ("pushed", pushed(net, R)))
