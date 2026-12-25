"""Energy in, stored and out, for the step on several lanes at a port. By the standing rule of 2026-12-25; nothing here was fixed beforehand.

chain      leading one line through the exact chain of ol_chain.py, by where the energy goes: into the crossings that the waves lose, or into their store.
           The lines have no price of their own there, so nothing can go into them. A store is an energy term and no supply.
line       what one whole line through one contact costs, if light's line is as stiff as measured: strength / (2 store), in hops and in GeV.
levels     how far under nought the filled levels of all waves lie, for one voxel and its gap, for the row of ol_rows.py with steps of one hop.
electron   the coat's level taken down over the row.
Writes out/ledger.json."""
import json, math, os, sys

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import endless, scaled                          # noqa: E402
from oh_ceiling import COAT, HOP, WEIGHT, lines              # noqa: E402
from ol_chain import fillings                                # noqa: E402
from ol_draws import UNIT                                    # noqa: E402

SPACING = 3.5e-29


def chain(L, F, M):
    N, T = fillings(L, F // 2)
    store, left, parts = N @ [M * (-1) ** (i + 1) for i in range(L)], np.cumsum(N, 1)[:, :-1], {}
    for D in (0, 1):
        ok = np.ones((len(N),) * 2, bool)
        for c in range(L - 1):
            ok &= abs(D + left[:, None, c] + left[None, :, c] - (c + 1) * F // 2) <= 1
        at, psi = np.nonzero(ok.ravel())[0], np.zeros((len(N),) * 2)
        diag = (store[:, None] - store[None]).ravel()[at]

        def cross(v):
            psi.ravel()[at] = v.ravel()
            return (T @ psi + (T @ psi.T).T).ravel()[at]
        e, v = eigsh(LinearOperator((len(at),) * 2, lambda v: cross(v) + diag * v.ravel(), dtype=float), 1, which="SA", tol=1e-11, v0=np.ones(len(at)), ncv=24)
        v = v[:, 0]
        parts[D] = np.array([e[0], v @ cross(v), v @ (diag * v)]) / (L - 1)
    whole, crossings, stores = parts[1] - parts[0]
    assert abs(whole - crossings - stores) < 1e-9
    return {"put in, hops for each contact": whole, "crossings the waves lose": crossings, "their store": stores, "the lines themselves": 0., "crossings without the flow": -parts[0][1]}


row = json.load(open(os.path.join(HERE, "out", "rows_1_wound.json")))["found"]
kw = {k: x for k, x in scaled(1., row["R"], "wound", row["tied"]).items() if k != "j"}
N = np.mean(list(row["waves a side"].values()))
level = HOP / SPACING                                        # GeV, by the way from voxel to voxel
hop = level / (4 / 3 * row["tied"])                          # the row's waves cover 4/3 tied hops in the time that light needs for one step
light = lines(SPACING)[3]
r, z = 4 / 3 * row["tied"] / 2.309349757076708, 1 / UNIT     # light as fast as the row's waves
one = r / z / light / 2
g = (np.arange(8) + .5) / 8
from ol_lanes import B, R                                    # noqa: E402
T, low = endless(2 * math.pi * (np.arange(12) + .5) / 12, **kw), []
for q in np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ B:
    ph = np.concatenate([[1], np.exp(1j * R @ q), np.exp(-1j * R @ q)])
    e = np.linalg.eigvalsh(np.tensordot(ph, T, 1))
    low.append(np.minimum(e, 0).sum(1).mean())
out = {"chain, four voxels": {f"{F} kinds, store {M:g}": chain(4, F, M) for F in (8, 20) for M in (.3, .1)},
       "one line through one contact": {"hops": one, "GeV": one * hop, "one over light's strength": light, "a hop, GeV": hop},
       "filled levels under nought, for a voxel and its gap": {"one kind, one wave, hops": -float(np.mean(low)), "24 kinds, both sides, hops": -float(np.mean(low)) * 24 * N, "GeV": -float(np.mean(low)) * 24 * N * hop, "waves a side": N},
       "electron": {"coat, GeV": COAT, "nepers over the row": row["nepers"], "GeV": COAT * math.exp(-row["nepers"]), "measured, GeV": WEIGHT}}
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1)
