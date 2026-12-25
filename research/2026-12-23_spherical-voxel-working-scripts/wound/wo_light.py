"""Reported, not a line: would light notice how the stuff is wound? A stuff that light can tell from its mirror image turns the direction in which
light swings. Worked for one side of the boundary alone, whose stuff is wound one way, and for both sides together.

The answer of the filled levels to a wave of light with wave number q along x and rate i r (a rate in imaginary time, so nothing resonates):
P_ij = sum over k, filled n and empty m of <n|V_i|m><m|V_j|n>-terms, with V_i the current through the ports, taken at the middle of each hop.
The part that turns the swing is odd in q and has i and j across x and unlike. It is given as a length: that part over q, over what the
levels add to the plain, even answer. A light wave of wave number q would then turn by about q squared times this length, times how much the
levels add to the medium's own answer, for each unit of way.

Writes light.json into out/. Lengths in port lengths (a port runs from one voxel's middle to the next), rates in hops."""
import itertools, json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
from wo_strand import C, E4, SG, I2, X, Z, hands, side, stores, strand  # noqa: E402

B = 2 * math.pi * np.linalg.inv(np.array([E4[0] - E4[i] for i in (1, 2, 3)])).T


def current(k, q, n, ports, i):
    """The current along i through the ports of one side, between the waves k - q/2 and k + q/2."""
    A = sum(1j * e[i] * np.sinc(q @ e / 2 / math.pi) * np.exp(1j * k @ e) * -(np.kron(Z, I2) - 1j * np.kron(X, np.tensordot(e, SG, 1))) for e in ports)
    net = np.block([[np.zeros((4, 4)), A], [A.conj().T, np.zeros((4, 4))]])
    return np.kron(np.eye(n) + C * (np.eye(n, k=1) + np.eye(n, k=-1)), net)


def answer(job):
    """The sum over filled and empty levels at one wave number k, for all pairs of directions across x."""
    k, q, rates, L, t, both = job
    M = stores(L)[2:]                                        # one sheet of voxel is enough here
    w = hands(M, "all")
    n = len(M)
    make = (lambda k: strand(k, M, w, 1., t)) if both else (lambda k: side(k, M, w, E4, t))
    (e1, V1), (e2, V2) = np.linalg.eigh(make(k - q / 2)), np.linalg.eigh(make(k + q / 2))
    Vs = []
    for i in (1, 2):
        J = current(k, q, n, E4, i)
        if both:
            J2 = current(k, q, n, -E4, i)
            J = np.block([[J, np.zeros_like(J)], [np.zeros_like(J), J2]])
        Vs.append(V1.conj().T @ J @ V2)
    half = len(e1) // 2
    f1, f2 = np.arange(len(e1)) < half, np.arange(len(e2)) < half
    occ = f1[:, None].astype(float) - f2[None]
    out = np.zeros((len(rates), 2, 2), complex)
    for a, r in enumerate(rates):
        g = occ / (1j * r + e1[:, None] - e2[None])
        for i, j in itertools.product(range(2), repeat=2):
            out[a, i, j] = (g * Vs[i].conj() * Vs[j]).sum()
    return out


def length(L, t, both, m, q=.2, rates=(1e-6, .25, .5)):
    ks = [(np.array(v) + .5) / m @ B for v in itertools.product(range(m), repeat=3)]
    with Pool(4) as p:
        P = sum(p.map(answer, [(k, np.array([q, 0, 0]), rates, L, t, both) for k in ks], chunksize=8)) / len(ks)
    out = {}
    for a, r in enumerate(rates[1:], 1):
        even = ((P[a, 0, 0] + P[a, 1, 1]) / 2 - (P[0, 0, 0] + P[0, 1, 1]) / 2).real
        odd = (P[a, 0, 1] - P[a, 1, 0]) / 2
        still = (P[0, 0, 1] - P[0, 1, 0]) / 2
        out["rate %g" % r] = {"plain answer": float(even), "turning part": [float(odd.real), float(odd.imag)], "the same at rate nought": [float(still.real), float(still.imag)], "length": float(abs(odd - still) / q / abs(even))}
    return out


if __name__ == "__main__":
    t0 = time.time()
    task = sys.argv[1]
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    r = {}
    if task == "one":
        for t in (0., .05, .1):
            r["one side alone, plain steps of %g, mesh %d" % (t, m)] = length(2, t, False, m)
    else:
        for t in (0., .1):
            r["both sides, plain steps of %g inside, mesh %d" % (t, m)] = length(2, t, True, m)
    r["seconds"] = round(time.time() - t0, 1)
    json.dump(r, open(os.path.join(HERE, "out", "light_%s_%d.json" % (task, m)), "w"), indent=1)
    print(json.dumps(r, indent=1))
