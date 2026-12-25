"""A fixed offset in the grip from one sort of voxel to the other: does the lock go, and what is left of the leftovers' weight? Lines Q951, Q952.

The recipe, the nets and the row are those of ../node/nd_step.py. New is only the state in step: the pair on the two sorts of voxels differs by an
angle PHI. The state out of step, any direction at each voxel, does not know the offset. For a level h of the net the pair D gives
sqrt(h^2 + D^2 +- 2 h D sin(PHI / 2)).

nets            Q951, Q952 on the cubic and the four-port net.
row WHERE       Q951 at the inner end of a row of 8; WHERE is own or whole. Also the leftovers' weight there against the offset.
                A row of 8 leaks at its other end, so the weights printed here are 10 to 20 per cent too heavy; hd_pull.py takes them from a row of 31.
three           Q952, last sentence: 0, 120 and 240 degrees on three sorts of voxels of the cubic net.
Writes out/offset_<task>.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "node")]
import nd_step as nd                                         # noqa: E402
from nd_step import BEAT, WEIGHT, WAYS, Alone, Row, cubic, four_port, inside, levels, parts, stretch, zone, STEP, STEEP, TIED      # noqa: E402

ANGLES = (0, 45, 90, 120, 180)
FAMILIES = (("one family", 10, 8), ("three families", 10, 24))


class AloneOffset(Alone):
    def __init__(self, e, phi):
        super().__init__(e)
        self.phi, self.s = phi, math.sin(phi / 2)
        self.square *= math.cos(phi)
        self.start *= math.cos(phi / 2) ** 2
        self.h = np.sqrt(self.e2)

    def alike(self, D):
        return float(sum(self.p @ ((D + t * self.s * self.h) / np.sqrt(self.e2 + D * D + 2 * t * self.h * D * self.s)) for t in (1, -1)) / 2)

    def weight(self, D):
        """The levels of a net run from nought to the largest without a gap, so the least is sought between them."""
        h = np.linspace(0, self.h.max(), 200001)
        return float(np.sqrt(h * h + D * D - 2 * h * D * self.s).min())


class RowOffset(Row):
    """The columns of a group are voxel 1 up, down, voxel 2 up, down."""

    def __init__(self, H, P, nodes, phi):
        super().__init__(H, P, nodes)
        self.turn = np.tile(np.exp(1j * phi / 2 * np.array([1, 1, -1, -1])), self.groups)
        two = np.cos(np.subtract.outer(np.angle(self.turn), np.angle(self.turn)))
        pull = -np.einsum("x,xkab,xkba->xab", WEIGHT, self.out, self.back, optimize=True).real / len(H) / math.pi / 2 * two
        self.start = float(pull.sum()) / nodes
        HP = np.einsum("ia,kij,jb->kab", P.conj(), H, P, optimize=True)
        self.square = float(((abs(HP) ** 2).mean(0) * two).sum()) / 4 / nodes

    def alike(self, D):
        """Pairing in the direction of the grip, for D e^(i phi / 2) on one voxel and D e^(-i phi / 2) on the other."""
        t = self.turn
        A = t.conj()[None, None, :, None] * self.out * t[None, None, None, :]      # as if every pair were alike, with the waves going out turned back
        F = np.linalg.solve(np.linalg.inv(self.back) / D - D * A, A)
        return float(abs(np.einsum("x,xkaa->", WEIGHT, F)) / F.shape[1]) * 2 / math.pi / 4


def show(name, r):
    print(name, {k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()}, flush=True)
    return r


def nets():
    out = {}
    for name, e in (("cubic", cubic()), ("four-port", four_port())):
        out[name] = {}
        for deg in ANGLES:
            net = AloneOffset(e, math.radians(deg))
            r = {"answer to a weak grip": net.start, "pull at second order over that without offset": net.square / Alone(e).square}
            r["weight over D"] = {str(D): net.weight(D) / D for D in (.1, .3, .5, 1.)}
            for what, n, k in FAMILIES if deg <= 90 else ():      # past 90 degrees the pointers of one sort turn over, and it is 180 degrees less the offset
                r[what] = show(f"{name}, {deg} degrees, {what}", stretch(net, k, levels(n, k)))
            show(f"{name}, {deg} degrees", {k: v for k, v in r.items() if k not in ("one family", "three families")})
            out[name][deg] = r
    return out


def row(where, N=8, m=8):
    kw = {a: b for a, b in inside(STEP, STEEP, TIED, "plain").items() if a != "j"}
    T, k = parts(N, gap=False, **kw), zone(m)
    x = np.array([[1, 1], [1, -1]]) / 2 ** .5
    e, U = np.linalg.eigh(T.sum(0))
    last = U[:, np.argsort(abs(e))[:4]][8 * (N - 1):]
    hand = int(np.linalg.norm(np.kron(np.eye(2), np.kron(x[:, 1:].T, np.eye(2))) @ last) > np.linalg.norm(np.kron(np.eye(2), np.kron(x[:, :1].T, np.eye(2))) @ last))
    col = lambda s: np.kron(np.eye(N)[:, N - 1:], np.kron(np.eye(2), np.kron(x[:, s:s + 1], np.eye(2))))
    P = np.concatenate([col(s) for s in ((hand,) if where == "own" else (hand, 1 - hand))], axis=1)
    near = np.array([[0, 0, 0], *[r * np.array(u) / np.linalg.norm(u) for r in np.linspace(.05, 1.6, 24) for u in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (-1, 1, 1), (2, -1, .5))]])
    lev = lambda q: np.einsum("kb,bij->kij", np.exp(1j * q @ WAYS.T), T)
    Hn, H, out = lev(near), lev(k), {}
    for deg in (0, 90, 120, 180):
        net = RowOffset(H, P, P.shape[1] // 4, math.radians(deg))
        r = {"answer to a weak grip": net.start, "pull at second order": net.square, "weight against D": {}}
        for D in (.1, .2, .4, .6, .8, 1., 1.5, 2., 3., 5.):
            M = D * P @ np.diag(net.turn) @ P.conj().T
            e, V = np.linalg.eigh(np.block([[Hn, np.broadcast_to(M, Hn.shape)], [np.broadcast_to(M.conj().T, Hn.shape), -Hn]]))
            # the electron's own light half sits at the row's other end and stays at nought: count only levels that live in the inner half
            inner = (abs(V.reshape(len(Hn), 2, N, 8, -1)[:, :, N // 2:]) ** 2).sum((1, 2, 3))
            r["weight against D"][D] = float(np.where(inner > .5, abs(e), 9.).min())
        if deg <= 90:
            for what, n, kk in FAMILIES:
                r[what] = show(f"row, {where}, {deg} degrees, {what}", stretch(net, kk, levels(n, kk)))
        show(f"row, {where}, {deg} degrees", {k: v for k, v in r.items() if k not in ("one family", "three families")})
        out[deg] = r
    return out


def three(m=48):
    x = 2 * math.pi * np.arange(m) / m
    k = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
    q, out = 2 * math.pi / 3 * np.ones(3), {}
    S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    up, down = np.einsum("ka,aij->kij", np.sin(k + q / 2), S), np.einsum("ka,aij->kij", np.sin(k - q / 2), S)
    for D in (.1, .5, 1., 1.4, 1.5, 1.6, 2., 3.):
        M = np.broadcast_to(D * np.eye(2), up.shape)
        out[D] = float(abs(np.linalg.eigvalsh(np.block([[up, M], [M, -down]]))).min())
    # the diagonal line in full, where the lowest one lies
    y = np.linspace(-math.pi, math.pi, 20001)
    a, b = np.sin(y + math.pi / 3), np.sin(y - math.pi / 3)
    line = {D: float(min(abs(s * math.sqrt(3) * (a - b) / 2 + t * np.sqrt((math.sqrt(3) * (a + b) / 2) ** 2 + D * D)).min() for s in (1, -1) for t in (1, -1))) for D in out}
    print(out, line)
    return {"lowest level over the zone": out, "along the diagonal, finely": line}


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    out = {"nets": nets, "three": three, "row": lambda: row(*sys.argv[2:3])}[task]()
    out = {"found": out, "seconds": round(time.time() - start, 1)}
    json.dump(out, open(os.path.join(HERE, "out", "offset_" + "_".join(sys.argv[1:]) + ".json"), "w"), indent=1)
    print(out["seconds"], "s")
