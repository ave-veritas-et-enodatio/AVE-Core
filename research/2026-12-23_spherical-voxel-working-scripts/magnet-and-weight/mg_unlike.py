"""What breaks if an input is changed: plus and minus ends that walk unlike, or two wires that are unlike.

Without the exchange that turns the table into its opposite the levels no longer come in pairs, so all is worked on the whole table.
The change is made in five steps, so that the four states are not lost from sight.
Usage: mg_unlike.py <kind> <voxels> <seed> <alike | ends | wires> [how much]. Writes unlike_<kind>_<voxels>_<seed>_<what>.json, with
'how much' given (else a tenth) also that at the end of the name"""
import sys

import numpy as np
import scipy.sparse as sp

import mg_common as mg

PART = .1
# which way the steps within a kind change: plus ends in wire 1, in wire 2, missing minus ends in wire 1, in wire 2
WAY = {"alike": (0, 0, 0, 0), "ends": (1, 1, -1, -1), "wires": (1, -1, 1, -1)}


def table(foam, what, part):
    by = np.ones((4, 4))
    by[range(4), range(4)] = 1 + np.array(WAY[what]) * part / 2
    return mg.End(foam, by=by)


def middle(h):
    return h - np.trace(h) / 4 * np.eye(4), float(np.trace(h).real / 4)


def nearest(end, price, near):
    """The price at which the four states nearest a height come closest to each other, that height, and the states."""
    for _ in range(12):
        P = np.linalg.qr(mg.level(end.H(price) - near * sp.eye(4 * end.n), 1e-7, 4)[1])[0]
        h, near = middle(mg.inside(P, end.H(price)))
        b, _ = middle(mg.inside(P, sp.diags(end.sign)))
        step = -np.trace(h @ b).real / np.trace(b @ b).real
        if abs(step) < 1e-7:
            break
        price += step
    return price, near, P, h


def look(kind, n, seed, what, much=PART):
    foam = mg.foam(kind, n, seed)
    end = table(foam, what, 0.)
    f = mg.balance(end)
    price, near, P = f.price, 0., f.P
    for part in np.linspace(0, much, 6)[1:] if what != "alike" else [0.]:
        new = table(foam, what, part)
        near += float(np.trace(mg.inside(P, new.H0 - end.H0)).real / 4)
        end = new
        price, near, P, h = nearest(end, price, near)
    v = [mg.inside(P, x) for x in end.V]
    X = -1j * v[0] @ v[1] @ v[2]
    s, u = np.linalg.eigh((X + X.conj().T) / 2)
    halves = [P @ u[:, 2:], P @ u[:, :2]]
    at = [(abs(q) ** 2).sum(1).reshape(4, end.n).sum(0) / 2 for q in halves]
    run = [np.array([[np.trace(mg.inside(q, x) @ s).real / 2 for s in mg.PAULI] for x in end.V]) for q in halves]
    out = {"what": what, "how much": much, "price where the four levels are nearest": price, "their middle": near, "their distances from it": np.sort(np.linalg.eigvalsh(h)),
           "charge of each half": [float(a.sum()) for a in at], "share of a half that sits elsewhere than the other's": float(abs(at[0] - at[1]).sum() / 2),
           "mean speed of each half": [float(np.linalg.norm(c) / 3 ** .5) for c in run]}
    cc = sum(c @ c.T for c in run) / 2
    rows = []
    for above in (0., .01, .1, 1.) if what == "wires" else (.01, .1, 1.):
        H = end.H(price + above)
        e, Q = mg.level(H - near * sp.eye(4 * end.n), 1e-7, 16)             # the middle lies in the gap: two levels next below, two next above
        m = np.r_[np.flatnonzero(e < 0)[-2:], np.flatnonzero(e > 0)[:2]]
        e, Q = e[m] + near, Q[:, m]
        E = float((e[2:].mean() - e[:2].mean()) / 2)
        row = {"above": above, "rest energy, half of a pair's cost": E, "the two spins at rest apart: end, opposite end": [float(e[3] - e[2]), float(e[1] - e[0])]}
        if max(row["the two spins at rest apart: end, opposite end"]) < 1e-7:
            for tag, i in (("end", [2, 3]), ("opposite end", [0, 1])):
                R = np.linalg.qr(Q[:, i])[0]
                M, G, _ = mg.numbers(*mg.second(H, end.V, end.W, float(e[i].mean()), R))
                M = M if tag == "end" else -M
                row[tag] = {"inertia times own speed squared over rest energy": np.sort(np.linalg.eigvals(np.linalg.inv(M) @ cc / E).real), "half of g along three axes": [mg.half_g(M, G, x) for x in np.eye(3)]}
        rows.append(row)
    out["above the balance"] = rows
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    out = look(a[0], int(a[1]), int(a[2]), a[3], float(a[4]) if len(a) > 4 else PART)
    mg.save("unlike_%s.json" % "_".join(a[:5]), out)
    for k, v in out.items():
        print(k, "|", v if k != "above the balance" else "")
    for r in out["above the balance"]:
        print("    ", r)
