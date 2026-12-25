"""Which states of a voxel are whole? Worked with whole matrices on all states of one voxel, and tried on two voxels joined by all four ports.

Usage: hu_whole.py <folder for the output>
It finds the ways of hu_run.py's `ways` again without going through turns in four dimensions (Q487), and then asks two things more (added after the test note): what if the film is run
backwards and electrons and positrons are exchanged at the same time, and what if the voxel has the pointer of the test note in place of the bare half unit. All ways to run the film
backwards are tried, with signs at the ports and with the loose half turned over or not.
A state is whole if two half turns about axes at right angles count the same in the two orders, and if a film run backwards twice counts plus."""
import itertools, math, sys
import numpy as np
import scipy.sparse as sp
from scipy.linalg import expm, null_space
from hu_run import CORNERS, SWAP, click, save, times

PORT = CORNERS / math.sqrt(3)
HALVES = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
FILLS = np.arange(16)
COUNT = np.array([bin(w).count("1") for w in FILLS])


def leave(p):
    """A charge leaves place p of the four (plain up, plain down, turned up, turned down); two charges on a voxel count minus if they change places."""
    out = np.zeros((16, 16))
    for w in FILLS[FILLS >> p & 1 == 1]:
        out[w ^ 1 << p, w] = (-1) ** COUNT[w & (1 << p) - 1]
    return out


GO = [leave(p) for p in range(4)]
COME = [x.T for x in GO]


def on_charges(m):
    """What a matrix on the four places does to any number of charges."""
    return sum(m[p, q] * COME[p] @ GO[q] for p, q in itertools.product(range(4), repeat=2))


def turned(n, angle):
    """Half a unit turned about n."""
    return expm(-0.5j * angle * sum(x * s for x, s in zip(n, HALVES)))


def goes(n, angle):
    """Where the four ports go if the voxel is turned."""
    K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    R = np.eye(3) + math.sin(angle) * K + (1 - math.cos(angle)) * K @ K
    return [int(np.argmax(PORT @ (R @ c))) for c in PORT]


def solutions(rows, D):
    """All pairs (E, O) of matrices for even and for odd counts that solve the equations, as a list."""
    return [(x[:D * D].reshape(D, D), x[D * D:].reshape(D, D)) for x in null_space(np.vstack(rows)).T]


def even_odd(A, B, D):
    """The equations  O A = B E  for the pair (E, O)."""
    return np.hstack([-np.kron(B, np.eye(D)), np.kron(np.eye(D), A.T)])


def loss_free(pair):
    return [x * math.sqrt(len(x) / np.vdot(x, x).real) for x in pair]


def sign(A):
    """The number by which A multiplies everything; None if it does more than that."""
    z = np.trace(A) / len(A)
    return complex(z) if np.allclose(A, z * np.eye(len(A)), atol=1e-9) else None


def two_orders(x, y):
    """Plus or minus one: how doing x and y in the two orders compares."""
    return int(round(sign(x @ y @ x.conj().T @ y.conj().T).real))


AXES = {"third": (PORT[0], 2 * math.pi / 3), "half": (np.eye(3)[2], math.pi)}
SIGNS = [s for s in itertools.product((1, -1), repeat=4) if s[0] == 1 and np.prod(s) == 1]


def ways(W):
    """Every way to let the turns act on the seat: for a third of a turn and a half turn the pair of matrices, each with signs at the ports that cancel at the contacts."""
    D = len(W[0])
    loose = solutions([even_odd(W[k], W[k], D) for k in range(4)], D)                               # what can be done to the seat without any crossing noticing it
    found = []
    for s, t in itertools.product(SIGNS, repeat=2):
        act = {}
        for name, signs in (("third", s), ("half", t)):
            g = goes(*AXES[name])
            rows = [even_odd(W[k], signs[k] * W[g[k]], D) for k in range(4)]
            for E, O in loose:                                                                      # the part of the turn that leaves the loose half alone
                rows += [np.hstack([np.kron(E, np.eye(D)) - np.kron(np.eye(D), E.T), 0 * np.kron(E, E)]), np.hstack([0 * np.kron(O, O), np.kron(O, np.eye(D)) - np.kron(np.eye(D), O.T)])]
            pairs = solutions(rows, D)
            assert len(pairs) == 1
            act[name] = loss_free(pairs[0])
        a, b = act["third"], act["half"]
        closes = [[sign(np.linalg.matrix_power(x, k)) for x in z] for z, k in ((a, 3), (b, 2), ([a[0] @ b[0], a[1] @ b[1]], 3))]
        if all(x is not None for z in closes for x in z):                                          # the twelve turns close up, count by count, to a number
            other = [x @ y @ x.conj().T for x, y in zip(a, b)]                                      # the half turn about the next axis
            found.append({"signs": (s, t), "third": a, "half": b, "two orders": [two_orders(x, y) for x, y in zip(b, other)]})
    return found, loose


def different(found):
    """How many of them are not the same up to a change of names that puts signs at the ports."""
    kinds = []
    plain = {name: goes(*AXES[name]) for name in AXES}
    for f in found:
        same = False
        for r in SIGNS:                                                                             # s at port k becomes r at the port it goes to, times s, times r at k
            moved = [tuple(r[plain[n][k]] * s[k] * r[k] for k in range(4)) for n, s in zip(("third", "half"), f["signs"])]
            moved = tuple(tuple(x * m[0] for x in m) for m in moved)
            same = same or any(moved == k["signs"] for k in kinds)
        if not same:
            kinds.append(f)
    return kinds


def backwards(exchange):
    """The film run backwards on the charges of a voxel, as a matrix that follows complex conjugation; with `exchange` a charge becomes a missing charge in the other pattern."""
    M = np.kron(HALVES[1], np.eye(2)) if exchange else np.kron(np.eye(2), 1j * HALVES[1])
    rows = []
    for p in range(4):
        to = sum(M[p, q] * (COME if exchange else GO)[q] for q in range(4))
        for A, B in ((GO[p], to), (COME[p], to.conj().T)):
            rows.append(np.kron(np.eye(16), A.T) - np.kron(B, np.eye(16)))
    V = null_space(np.vstack(rows))
    assert V.shape[1] == 1
    return loss_free([V[:, 0].reshape(16, 16)])[0]


def right(r):
    """The pointer's four ways to stand as Hamilton's numbers (1, corner)/2, multiplied from the right by the mirror image of r."""
    numbers = np.column_stack([np.ones(4), CORNERS]) / 2
    return np.array([[times(b, r * [1, -1, -1, -1]) @ c for b in numbers] for c in numbers])


def loose_half(W, r):
    """The half that no crossing touches, turned by the unit number r: at even and at odd counts."""
    O = right(r)
    E = W[0].conj().T @ O @ W[0]
    assert all(np.allclose(O @ w, w @ E) for w in W)
    return E, O


def films_and_turns(W, kinds, spread, film):
    """Every way to run the film backwards on one voxel: with signs at the ports that cancel at the contacts, and with the loose half turned over once more or not. For each the numbers that
    it gives if done twice, by number of charges, and whether it goes together with a way to turn that leaves all states whole (the two can be done in either order)."""
    D = len(W[0])
    even = np.repeat(COUNT % 2 == 0, D)
    whole = lambda V, pair: np.kron(V, np.eye(D)) @ (np.kron(np.eye(16), pair[0]) * even + np.kron(np.eye(16), pair[1]) * ~even)
    by_number = lambda A: [sign(A[np.ix_(np.repeat(COUNT, D) == n, np.repeat(COUNT, D) == n)]) for n in range(5)]
    turned_over = [loose_half(W, r) for r in np.eye(4)[1:]] if D == 4 else []
    act = []                                                                                        # the ways to turn, on all states of a voxel
    for kind, half in itertools.product(kinds, (False, True)[:1 if D == 2 else 2]):
        U = {}
        for name, (n, angle) in AXES.items():
            loose = loose_half(W, np.concatenate([[math.cos(angle / 2)], math.sin(angle / 2) * np.array(n)])) if half else (np.eye(D),) * 2
            U[name] = whole(spread[name], [x @ y for x, y in zip(kind[name], loose)])
        other = U["third"] @ U["half"] @ U["third"].conj().T
        orders = by_number(U["half"] @ other @ U["half"].conj().T @ other.conj().T)
        act.append((U, [int(round(x.real)) for x in orders]))
    good = [U for U, orders in act if orders == [1] * 5]
    out = {"ways to turn that leave all states whole": len(good)}
    for label, V in film.items():
        every, together = [], []
        for s in SIGNS:
            rows = [even_odd(W[k].conj(), s[k] * W[k], D) for k in range(4)]
            for E, O in turned_over:                                                                # the part of the film that leaves the loose half alone
                rows += [np.hstack([np.kron(E, np.eye(D)) - np.kron(np.eye(D), E.T), 0 * np.kron(E, E)]), np.hstack([0 * np.kron(O, O), np.kron(O, np.eye(D)) - np.kron(np.eye(D), O.T)])]
            pairs = solutions(rows, D)
            assert len(pairs) == 1
            for over in [(np.eye(D),) * 2] + turned_over:
                F = whole(V, [x @ y for x, y in zip(loss_free(pairs[0]), over)])
                twice = [int(round(x.real)) for x in by_number(F @ F.conj())]
                every += [twice] if twice not in every else []
                for U in good:
                    order = [by_number(F @ U[name].conj() @ F.conj().T @ U[name].conj().T) for name in AXES]
                    if all(None not in x and np.allclose(x, x[0]) for x in order) and twice not in together:
                        together.append(twice)
        out[label] = {"done twice, all that can be had": sorted(every), "those that go together with the turns": sorted(together)}
    return out


def two_voxels(W):
    """Two voxels joined by all four ports, any number of charges."""
    D = len(W[0])
    come = [[sum(np.kron(COME[p] @ np.diag((COUNT == m).astype(float)), W[k] if m % 2 == 0 else W[k].conj().T) for m in range(4)) for p in range(4)] for k in range(4)]
    H = sp.csr_matrix(((16 * D) ** 2,) * 2, dtype=complex)
    for k in range(4):
        T = np.kron(np.diag([-1, 1]), np.eye(2)) + 1j * SWAP * np.kron(HALVES[0], sum(x * s for x, s in zip(PORT[k], HALVES)))
        for p, q in np.argwhere(abs(T) > 1e-12):
            H = H + T[p, q] * sp.kron(sp.csr_matrix(come[k][p]), sp.csr_matrix(come[k][q].conj().T))
    rest = sp.kron(sp.csr_matrix(4 * on_charges(np.kron(HALVES[2], np.eye(2)))), sp.identity(D))
    return (H + H.conj().T + sp.kron(rest, sp.identity(16 * D)) + sp.kron(sp.identity(16 * D), rest)).tocsr()


def misses(H, A, B, film=False, change=False):
    """By how much the rules of two joined voxels change if A is done to one and B to the other; with `change` they change places as well."""
    thin = lambda x: sp.csr_matrix(np.where(abs(x) < 1e-12, 0, x))
    U, n = sp.kron(thin(A), thin(B)).tocsr(), len(A)
    if change:
        U = U[np.arange(n * n).reshape(n, n).T.ravel()]
    return float(abs(U @ (H.conj() if film else H) @ U.conj().T - H).max())


def run(folder):
    out = {}
    odd = np.diag((-1.0) ** COUNT)
    spread = {name: expm(-0.5j * AXES[name][1] * on_charges(np.kron(np.eye(2), sum(x * s for x, s in zip(AXES[name][0], HALVES))))) for name in AXES}
    charge = [int(two_orders(turned(np.eye(3)[2], math.pi), turned(np.eye(3)[0], math.pi))) ** n for n in range(5)]        # two half turns on n charges with half a unit each
    film = {name: backwards(e) for name, e in (("the film run backwards", False), ("the film run backwards and charges exchanged", True))}
    for name, W in (("half a unit", [turned(PORT[k], 2 * math.pi / 3) for k in range(4)]), ("the pointer", [click(k).astype(complex) for k in range(4)])):
        D = len(W[0])
        found, loose = ways(W)
        kinds, H = different(found), two_voxels(W)
        entry = {"states of one voxel": 16 * D, "ways to turn": len(found), "different ones": len(kinds), "ways": []}
        for kind in kinds:
            for more in ((1,) if D == 2 else (1, -1)):                                              # the loose half may be turned as a whole or as a half unit
                signs = [kind["two orders"][n % 2] * charge[n] * more for n in range(5)]
                entry["ways"].append({"seat at even and odd counts": ["whole" if x == 1 else "half" for x in kind["two orders"]], "loose half": None if D == 2 else "whole" if more == 1 else "half",
                                      "whole by turns, by number of charges": [x == 1 for x in signs]})
        flip = 1j * HALVES[1] if D == 2 else np.eye(4)                                             # the crossings are turns of half a unit, or real numbers
        for label, V in film.items():
            twice = np.kron(V, flip) @ np.kron(V, flip).conj()
            entry[label + " twice, by number of charges"] = [int(round(twice[np.ix_(at, at)].trace().real / len(at))) for at in (np.flatnonzero(np.repeat(COUNT, D) == n) for n in range(5))]
            assert np.allclose(abs(twice), np.eye(16 * D))
        entry["all ways to run the film backwards"] = films_and_turns(W, kinds, spread, film)
        even = np.repeat(COUNT % 2 == 0, D)
        far = {}
        for kind in kinds:
            for turn in AXES:
                U = np.kron(spread[turn], np.eye(D)) @ (np.kron(np.eye(16), kind[turn][0]) * even + np.kron(np.eye(16), kind[turn][1]) * ~even)
                far["turns"] = max(far.get("turns", 0), misses(H, U, U))
        for label, V in film.items():
            exchange = "exchanged" in label
            far[label] = misses(H, np.kron(V, flip), np.kron(V @ odd if exchange else V, flip), film=True)          # with charges exchanged those of the second voxel count minus, a mere change of names
        mirror = np.kron(np.diag((-1.0) ** ((FILLS >> 2 & 1) + (FILLS >> 3 & 1))), np.eye(D))
        far["the mirror"] = misses(H, mirror, mirror, change=True)
        entry["how much the rules of two joined voxels change under it"] = far
        out[name] = entry
    save(folder, "whole", out)


if __name__ == "__main__":
    run(sys.argv[1])
