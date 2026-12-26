"""Q2064: which two states turn when space is turned? Kelvin's foam, folded to one voxel with its 24 corners.

Every turn of the foam moves the 24 places of a wire among themselves. Written with the phases of the pointers it commutes with all steps.
Its trace over the lowest states says what they are. Ties picked by chance, made alike for all 24 turns, even or odd, are then put on."""
import itertools

import numpy as np

import jo_common as jo

te = jo.te
rng = np.random.default_rng(2064)

foam = te.Foam(*te.kelvin(3))
places = jo.Places(foam)
_, name = jo.one_voxel(foam, places)
first = np.array([np.nonzero(name == a)[0][0] for a in range(24)])
x, z = places.x[first], places.z[first]


def steps(tie):
    """Plus ends alone, both wires, at rest."""
    small = jo.fold(places.table(0., tie=(tie, tie), cut=0.), name, 24, foam.n)
    return small.at()[:48, :48]


def half_turn_matrix(R):
    """The turn of a half unit that goes with a turn of space, one of the two signs."""
    ang = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
    if ang < 1e-9:
        return np.eye(2, dtype=complex)
    w, v = np.linalg.eigh((R + R.T) / 2)
    ax = v[:, np.argmax(w)]
    if np.linalg.norm(R - R.T) > 1e-9 and ax @ np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) < 0:
        ax = -ax
    return np.cos(ang / 2) * np.eye(2) - 1j * np.sin(ang / 2) * np.einsum("a,aij->ij", ax, jo.PAULI)


turns = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        R = np.zeros((3, 3))
        R[range(3), perm] = sg
        if np.linalg.det(R) > 0:
            turns.append(R)
assert len(turns) == 24


def carried(R):
    """What a turn of space does to the 24 places of wire 1; wire 2 has the conjugate."""
    U = half_turn_matrix(R)
    y = x @ R.T
    to = np.array([np.argmin(np.linalg.norm(x - q, axis=1)) for q in y])
    assert np.abs(x[to] - y).max() < 1e-5
    chi = jo.over(z @ U.T, z[to])                       # z(Rx) = chi U z(x)
    D = np.zeros((24, 24), complex)
    D[to, range(24)] = chi.conj()
    return D, 2 * np.cos(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)) / 2)


both = [(np.block([[D, np.zeros((24, 24))], [np.zeros((24, 24)), D.conj()]]), t) for D, t in map(carried, turns)]
out = {}

h0 = steps(0.)
e, v = np.linalg.eigh(h0)
low = v[:, :4]
out["levels without a tie, lowest eight"] = e[:8]
miss = max(np.abs(D @ h0 - h0 @ D).max() for D, _ in both)
W1 = np.diag(np.r_[np.ones(24), np.zeros(24)])
trace = []
for D, want in both:
    t1 = np.trace(low.conj().T @ W1 @ D @ low)
    t2 = np.trace(low.conj().T @ (np.eye(48) - W1) @ D @ low)
    trace.append([abs(t1 - want), abs(t2 - want), abs(D[:24, 24:]).max() + abs(D[24:, :24]).max()])
out["a turn commutes with all steps to"] = miss
out["traces over the two leans of each wire against 2 cos(half the angle), worst miss"] = np.max(trace)
quarter = [t for (D, t) in both if abs(t - np.sqrt(2)) < 1e-9]
out["quarter turns"] = [len(quarter), quarter[0]]
D90 = next(D for D, t in both if abs(t - np.sqrt(2)) < 1e-9)
full = low.conj().T @ np.linalg.matrix_power(D90, 4) @ low
out["four quarter turns on the leans"] = [full.real.trace() / 4, np.abs(full + np.eye(4)).max()]

# a mirror through the middle of the voxel: pointer to its opposite, wire 1 to wire 2
to = np.array([np.argmin(np.linalg.norm(x + q, axis=1)) for q in x])
g = jo.over(jo.other(z), z[to])                         # z(-x) = g w(x), w the state opposite to z
P = np.zeros((48, 48), complex)
P[24 + to, range(24)] = g
P[to, 24 + np.arange(24)] = -g.conj()
out["a mirror that swaps the wires commutes with all steps to"] = [np.abs(P @ steps(t) - steps(t) @ P).max() for t in (0., 1.)]
N = np.zeros((48, 48), complex)                         # the same without a swap of the wires
N[to, range(24)] = g
N[24 + to, 24 + np.arange(24)] = g.conj()
out["a mirror that does not, misses by"] = np.abs(N @ h0 - h0 @ N).max()

# ties that are alike for all 24 turns, picked by chance
res = {}
for kind, sign in (("even", 1), ("odd", -1)):
    rows = []
    for trial in range(20):
        A = rng.normal(size=(24, 24)) + 1j * rng.normal(size=(24, 24))
        A = A + sign * A.T
        K = sum(D[24:, 24:] @ A @ D[:24, :24].conj().T for D, _ in both) / 24
        assert np.abs(K - sign * K.T).max() < 1e-12
        K /= np.abs(np.linalg.eigvalsh(np.block([[np.zeros((24, 24)), K.conj().T], [K, np.zeros((24, 24))]]))).max()
        for strength in (0.1, 1., 10.):
            H = h0.copy()
            H[24:, :24] += strength * K
            H[:24, 24:] += strength * K.conj().T
            e = np.linalg.eigvalsh(H)
            rows.append([strength, e[1] - e[0], e[3] - e[0], e[4] - e[0]])
    rows = np.array(rows)
    res[kind] = {str(s): {"second above the first, at most": rows[rows[:, 0] == s, 1].max(), "fourth above the first, least and most": [rows[rows[:, 0] == s, 2].min(), rows[rows[:, 0] == s, 2].max()],
                               "times that the lowest four stay together": int((rows[rows[:, 0] == s, 2] < 1e-9).sum())}
                 for s in (0.1, 1., 10.)}
out["ties picked by chance, 20 of each"] = res
e = np.linalg.eigvalsh(steps(1.))
out["levels with the tie of the steps at one hop, lowest eight"] = e[:8]
# how much of the leans' own formula is in the lowest states
lean = np.zeros((48, 4), complex)
lean[:24, :2] = z.conj() / np.sqrt(12)
lean[24:, 2:] = jo.other(z).conj() / np.sqrt(12)
out["share of the formula's leans in the lowest four"] = np.linalg.norm(lean.conj().T @ low) ** 2 / 4
out["levels of the formula's leans: walking, tie"] = [-(lean.conj().T @ h0 @ lean)[0, 0].real, np.abs(lean.conj().T @ (steps(1.) - h0) @ lean).max()]
jo.save("turns.json", out)
for k, val in out.items():
    print(k, "|", val)
