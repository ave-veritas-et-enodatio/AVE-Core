"""Which states of a voxel are whole once its field lines are counted in? Worked with whole matrices on one voxel with its charges and lines, and tried on two voxels joined by all four ports (Q1807).

Usage: fl_whole.py <folder for the output>
A voxel has four places for charges, two patterns times two half units, and n lines on each of its four ports. As many lines leave it as it has charges more than two.
States are whole if doing nothing in the end counts plus: a third of a turn three times, a half turn twice, a mirror twice, two of them one after the other, a film run backwards twice, and a film and
a turn in the two orders.
How a turn acts on the lines: it takes them to other ports and puts the odd ones in order again, which can give a minus. Then two ways are tried for what sits at the voxel's end of a line that is odd:
  number   a number only. It is the one of a thing with half a unit that is turned about the port it sits on: minus one for a third of a turn, and plus or minus i in a mirror through the port
  half     half a unit of turning, which can point up or down
At the other end of the line sits the opposite number, or the other half unit, so that a contact as a whole has nothing."""
import itertools, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [os.path.join(S, x) for x in ("halfunit", "onekind", "notch")]
from hu_whole import COME, COUNT, FILLS, GO, HALVES, PORT, backwards, on_charges, turned  # noqa: E402
from hu_run import SWAP, save  # noqa: E402

thin = lambda x: sp.csr_matrix(np.where(abs(x) < 1e-12, 0, x))

# ---------------------------------------------------------------- turns and mirrors: a matrix in space, one on half a unit, and whether it is a mirror

Z, FIRST, SIDE = np.eye(3)[2], PORT[0], np.array([1, -1, 0]) / math.sqrt(2)                         # SIDE: the mirror that changes x and y; the first and the last port lie in it
rotation = lambda n, a: expm(a * np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]))
MOVES = {"third": (rotation(FIRST, 2 * math.pi / 3), turned(FIRST, 2 * math.pi / 3), False), "half": (rotation(Z, math.pi), turned(Z, math.pi), False),
         "mirror": (-rotation(SIDE, math.pi), turned(SIDE, math.pi), True)}
after = lambda g, h: (g[0] @ h[0], g[1] @ h[1], g[2] != h[2])                                       # first h, then g
goes = lambda g: [int(np.argmax(PORT @ (g[0] @ c))) for c in PORT]


def bring():
    """A fixed turn from the first port to each of the four."""
    out, todo = [None] * 4, [(np.eye(3), np.eye(2, dtype=complex), False)]
    while None in out:
        g = todo.pop(0)
        if out[goes(g)[0]] is None:
            out[goes(g)[0]] = g
        todo += [after(MOVES["third"], g), after(MOVES["half"], g)]
    return out


BRING = bring()


def numbers(g):
    """For each port k the number for the end of the line that goes from there to port g(k)."""
    up, out = np.linalg.eigh(sum(x * s for x, s in zip(FIRST, HALVES)))[1][:, 1], []
    for k, to in enumerate(goes(g)):
        h = after((BRING[to][0].T, BRING[to][1].conj().T, False), after(g, BRING[k]))               # leaves the first port where it is
        assert goes(h)[0] == 0
        z = 1j * np.vdot(up, MOVES["mirror"][1].conj().T @ h[1] @ up) ** 3 if h[2] else np.vdot(up, h[1] @ up) ** 3
        assert min(abs(z - x) for x in (1, -1, 1j, -1j)) < 1e-9
        out.append(complex(round(z.real), round(z.imag)))
    return out


# ---------------------------------------------------------------- what they do to charges and to lines counted odd or even

def on_fillings(g):
    """On the sixteen fillings of the four places. In a mirror the turned pattern counts minus. What a turn does to one charge it does to every one."""
    M = np.kron(np.diag([1, -1]) if g[2] else np.eye(2), g[1])
    w, v = np.linalg.eig(M)
    return thin(expm(on_charges(v @ np.diag(np.log(w)) @ np.linalg.inv(v))))


def in_order(odd, to):
    """The sign for putting the odd lines in the order of the ports again after they have gone to other ports."""
    at = [to[k] for k in range(4) if odd[k]]
    return (-1) ** sum(a > b for i, a in enumerate(at) for b in at[i + 1:])


class Ends:
    """The four lines of a voxel, each even or odd, and what sits at the voxel's end of an odd one."""

    def __init__(self, way):
        self.way = way
        self.states = list(itertools.product(range(2 if way == "number" else 3), repeat=4))         # 0: even; 1 and 2: odd, with the half unit up or down
        self.index = {s: i for i, s in enumerate(self.states)}
        self.odd = np.array([sum(x > 0 for x in s) for s in self.states])

    def turn(self, g, extra=1):
        """extra: one more number for every odd line."""
        to, z, out = goes(g), numbers(g) if self.way == "number" else [1] * 4, np.zeros((len(self.states),) * 2, complex)
        for s, i in self.index.items():
            odd = [k for k in range(4) if s[k]]
            size = in_order([x > 0 for x in s], to) * extra ** len(odd) * np.prod([z[k] for k in odd] or [1])
            for ends in itertools.product(*[((1, 1),) if self.way == "number" else ((1, g[1][0, s[k] - 1]), (2, g[1][1, s[k] - 1])) for k in odd]):
                new = [0] * 4
                for k, (x, a) in zip(odd, ends):
                    new[to[k]] = x
                out[self.index[tuple(new)], i] += size * np.prod([a for _, a in ends] or [1])
        return thin(out)

    def film(self):
        """A film run backwards: half a unit points the other way. Whether lines run the other way does not show in odd and even."""
        if self.way == "number":
            return sp.identity(len(self.states), format="csr")
        out = np.zeros((len(self.states),) * 2, complex)
        for s, i in self.index.items():
            out[self.index[tuple({0: 0, 1: 2, 2: 1}[x] for x in s)], i] = np.prod([{0: 1, 1: 1, 2: -1}[x] for x in s])
        return thin(out)


# ---------------------------------------------------------------- do the ways back count plus?

def by_number(A, keep, q):
    """The numbers by which A multiplies the states of a voxel with 0 to 4 charges; None if it does more than that."""
    A, out = A.tocsr()[keep][:, keep], []
    for m in range(5):
        at = np.flatnonzero(q[keep] == m)
        B = A[at][:, at].toarray()
        z = B.trace() / len(at)
        out.append(int(round(z.real)) if abs(B - round(z.real) * np.eye(len(at))).max() < 1e-9 else None)
    return out


def ways_back(turns, film, keep, q):
    """What each way back multiplies the states by, by number of charges."""
    c, h, m = turns["third"], turns["half"], turns["mirror"]
    other = c @ h @ c.conj().T
    every = {"a third of a turn three times": c @ c @ c, "a half turn twice": h @ h, "a third and a half, three times": c @ h @ c @ h @ c @ h, "a mirror twice": m @ m, "a mirror and a third, twice": m @ c @ m @ c, "a mirror and a half turn, twice": m @ h @ m @ h,
             "two half turns about axes at right angles, one order against the other": h @ other @ h.conj().T @ other.conj().T}
    for name, F in film.items():
        every[name + ", twice"] = F @ F.conj()
        for turn, U in turns.items():
            every["%s and %s, one order against the other" % (name, {"third": "a third of a turn", "half": "a half turn", "mirror": "a mirror"}[turn])] = F @ U.conj() @ F.conj().T @ U.conj().T
    return {k: by_number(x, keep, q) for k, x in every.items()}


def one_voxel():
    """All choices for the numbers that are free: one for every charge in the mirror and in the film with charges exchanged, and one for every odd line in the mirror."""
    alone, exchanged = "a film run backwards", "a film run backwards with charges exchanged"
    charge, films = {name: on_fillings(g) for name, g in MOVES.items()}, {alone: thin(backwards(False)), exchanged: thin(backwards(True))}
    phase = lambda z: sp.diags(np.array([complex(z) ** int(n - 2) for n in COUNT]))
    out = {}
    q0 = np.zeros(16, int) + COUNT
    out["the charges alone"] = ways_back(charge, films, np.ones(16, bool), q0)
    for way in ("number", "half"):
        ends = Ends(way)
        n = len(ends.states)
        q = np.repeat(COUNT, n)
        keep = (q + np.tile(ends.odd, 16)) % 2 == 0                                                 # as many lines leave as there are charges more than two, so odd with odd
        best = {}
        for a, b, c in itertools.product((1, 1j), repeat=3):
            turns = {name: sp.kron(charge[name] @ phase(a if name == "mirror" else 1), ends.turn(g, b if name == "mirror" else 1)) for name, g in MOVES.items()}
            film = {name: sp.kron(V @ phase(c if name == exchanged else 1), ends.film()) for name, V in films.items()}
            for label, some in (("turns and mirror", {}), ("and the film with charges exchanged", {exchanged: film[exchanged]}), ("and the film alone", {alone: film[alone]}), ("and both films", film)):
                back = ways_back(turns, some, keep, q)
                bad = sorted(k for k, v in back.items() if v != [1] * 5)
                if label not in best or len(bad) < len(best[label]["ways back that do not count plus"]):
                    best[label] = {"whole": not bad, "ways back that do not count plus": bad, "numbers": [str(x) for x in (a, b, c)], "each": {k: back[k] for k in bad}}
        out["with %s at the end of an odd line" % ("a number" if way == "number" else "half a unit")] = best
    return out


# ---------------------------------------------------------------- two voxels joined by all four ports, lines in whole numbers

def two_voxels(most=2, U=1.0):
    """By how much the rules of two joined voxels change under each move. The numbers at the two ends of a line cancel, and so do the signs of the rule at the two voxels on this small piece."""
    ways = np.array(list(itertools.product(range(-most, most + 1), repeat=4)))
    index = {tuple(n): i for i, n in enumerate(ways)}
    at = np.array([(a * 16 + b) * len(ways) + i for a in FILLS for b in FILLS for i in range(len(ways)) if ways[i].sum() == COUNT[a] - 2 == 2 - COUNT[b]])
    H = sp.csr_matrix((256 * len(ways),) * 2, dtype=complex)
    for k in range(4):
        T = np.kron(np.diag([-1, 1]), np.eye(2)) + 1j * SWAP * np.kron(HALVES[0], sum(x * s for x, s in zip(PORT[k], HALVES)))
        up = [(index[tuple(n + np.eye(4, dtype=int)[k])], i) for i, n in enumerate(ways) if n[k] < most]
        line = sp.csr_matrix((np.ones(len(up)), tuple(zip(*up))), shape=(len(ways),) * 2)
        for p, q in np.argwhere(abs(T) > 1e-12):
            H = H + T[p, q] * sp.kron(sp.kron(sp.csr_matrix(COME[p]), sp.csr_matrix(GO[q])), line)
    rest = 4 * on_charges(np.kron(HALVES[2], np.eye(2)))
    H = H + H.conj().T + sp.kron(sp.csr_matrix(np.kron(rest, np.eye(16)) + np.kron(np.eye(16), rest)), sp.identity(len(ways))) + sp.kron(sp.identity(256), sp.diags(U / 2 * (ways ** 2).sum(1)))
    H = H.tocsr()[at][:, at]

    def miss(X, film=False):
        X = X.tocsr()[at][:, at]
        assert abs(X @ X.conj().T - sp.identity(len(at))).max() < 1e-9
        return float(abs(X @ (H.conj() if film else H) @ X.conj().T - H).max())
    move = lambda f: sp.csr_matrix((np.ones(len(ways)), ([index[tuple(f(n))] for n in ways], np.arange(len(ways)))), shape=(len(ways),) * 2)
    out = {"states": len(at)}
    for name, g in MOVES.items():
        out[name] = miss(sp.kron(sp.kron(on_fillings(g), on_fillings(g)), move(lambda n: n[np.argsort(goes(g))])))
    V, X, odd = thin(backwards(False)), thin(backwards(True)), sp.diags((-1.0) ** COUNT)
    out["a film run backwards"] = miss(sp.kron(sp.kron(V, V), sp.identity(len(ways))), True)
    out["a film run backwards with charges exchanged"] = miss(sp.kron(sp.kron(X, X @ odd), move(lambda n: -n)), True)        # a charge counts minus at the second voxel after the exchange, a mere change of names
    return out


if __name__ == "__main__":
    save(sys.argv[1], "whole", {"one voxel": one_voxel(), "two voxels joined by all four ports, how much their rules change": two_voxels()})
