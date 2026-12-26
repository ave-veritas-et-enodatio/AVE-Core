"""One Josephson contact on a net: the level of the electron that it traps, its charge, and how many states it has. Line Q2244.

A chain of places with ordinary hops, a coat of pairs of one strength on both sides, the right one a turn phi ahead, and one weak link in the middle.
No use is made of the printed formula: the levels come from the net's own table (electron, spin up; hole, spin down), solved near nought. The part that
goes through, T, is set by the weak link alone, from plain matching of waves on a net without a coat.
undone: the coat's turn led back from a half to nought with the coat closed all the way (line Q2251, first half).
Writes out/contact.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
from scipy.optimize import brentq                                                                             # noqa: E402
from scipy.sparse.linalg import eigsh                                                                         # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
KF, COAT = np.arccos(0.3), 0.005                                              # wave number of the electrons, strength of the coat in hops
SPEED = 2 * np.sin(KF)


def through(link):
    """What a link of strength `link` between two chains of unit hop lets through"""
    return 4 * link**2 * np.sin(KF)**2 / (1 + link**4 - 2 * link**2 * np.cos(2 * KF))


def table(side, link, phi, coat=COAT, mu=-2 * np.cos(KF), spins=1):
    n = 2 * side
    hops = -np.ones(n - 1)
    hops[side - 1] *= link
    h = sp.diags([hops, -mu * np.ones(n), hops], [-1, 0, 1], format="csr")
    d = sp.diags(coat * np.exp(1j * phi * (np.arange(n) >= side)), format="csr")
    if spins == 1:
        return sp.bmat([[h, d], [d.conj(), -h]], format="csc")
    y = sp.csr_matrix(np.array([[0, 1], [-1, 0]]))                            # the same with both spins written out
    H, D = sp.kron(sp.eye(2), h), sp.kron(y, d)
    return sp.bmat([[H, D], [D.conj().T, -H.conj()]], format="csc")


def near(H, count):
    e, V = eigsh(H, k=count, sigma=1e-7, which="LM")
    o = np.argsort(e)
    return e[o], V[:, o]


def main():
    side = int(10 * SPEED / COAT)
    rows = []
    for T in (0.5, 0.9, 0.994, 1.0):
        link = 1.0 if T == 1 else brentq(lambda x: through(x) - T, 1e-3, 1)
        for turn in (0.35, 0.5, 0.75, 0.9, 1.0):
            e, V = near(table(side, link, np.pi * turn), 2)
            u, v = V[:2 * side, 1], V[2 * side:, 1]
            want = np.sqrt(1 - T * np.sin(np.pi * turn / 2)**2)
            rows.append(dict(T=T, half_turns=turn, level=float(abs(e).mean() / COAT), printed=float(want), off=float(abs(e).mean() / COAT - want),
                             charge=float((abs(u)**2).sum() - (abs(v)**2).sum())))
            print("T %.3f  turn %.2f of a half   level %.5f   printed %.5f   charge %+.4f" % (T, turn, rows[-1]["level"], want, rows[-1]["charge"]), flush=True)
    # both spins written out: levels under the coat, halved because the table lists each state twice
    small = int(6 * SPEED / 0.02)
    e, _ = near(table(small, brentq(lambda x: through(x) - 0.9, 1e-3, 1), np.pi, coat=0.02, spins=2), 12)
    inside = e[abs(e) < 0.9 * 0.02]
    undone = []
    for turn in np.linspace(1, 0.1, 10):
        e1, _ = near(table(side, 1.0, np.pi * turn), 2)
        undone.append([float(turn), float(abs(e1).mean() / COAT)])
    res = dict(places=2 * side, depth=SPEED / COAT, rows=rows, worst=max(abs(r["off"]) for r in rows),
               worst_charge_at_half_turn=max(abs(r["charge"]) for r in rows if r["half_turns"] == 1.0 and r["T"] < 1),
               levels_under_the_coat_both_spins=[float(x / 0.02) for x in inside], states=len(inside) // 2, undone=undone,
               undone_coat="the coat's own strength is the same at every turn, so it stays closed all the way")
    json.dump(res, open(os.path.join(HERE, "out", "contact.json"), "w"), indent=1)
    print("worst %.5f of the coat, charge at half a turn %.1e, states %d" % (res["worst"], res["worst_charge_at_half_turn"], res["states"]))
    print("undone", [(round(a, 2), round(b, 4)) for a, b in undone])


if __name__ == "__main__":
    main()
