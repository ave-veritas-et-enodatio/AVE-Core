"""The trade of two electrons at a voxel that other lines pass as well. Way 1: first out by a, second in from b, out by c. Way 2: first by c, second by a.
Plain ties keep the whole spin, so what the second way gives over the first is one number for spins opposite and one for spins alike: excluding things have + and -, sharing ones - and +."""
import itertools, sys
import numpy as np
from mk import Piece, EPS, SIG
PORTS = np.array([(x, y, z) for x in (1, -1) for y in (1, -1) for z in (1, -1)] + [(2, 0, 0), (-2, 0, 0), (0, 2, 0), (0, -2, 0), (0, 0, 2), (0, 0, -2)], float)
PORTS /= np.linalg.norm(PORTS, axis=1)[:, None]

class Voxel(Piece):
    """One voxel with 14 ports, each with its own wall."""
    def __init__(self, make):
        self.make, self.turned = make, make == "C"
        self.dir = {(0, w): PORTS[w] for w in range(14)}
        self.V, self.G = {}, {}
        self.K = [self.tie(PORTS[w]) for w in range(14)]

def way(vx, first, b, second, crowd):
    """Maps spins (s1 state of the voxel, s2 beyond b) to (what is beyond `first`, beyond `second`, state of the voxel)."""
    start, one, two, end = (tuple(sorted(crowd + e)) for e in ((b,), (first, b), (first,), (first, second)))
    V0, V1, V2, V3 = (vx.space(0, z) for z in (start, one, two, end))
    L = {w: chr(97 + k) for k, w in enumerate(sorted(set(crowd) | {first, second, b}))}
    s = lambda z: "".join(L[w] for w in z)
    m1 = np.einsum(s(one) + "Y," + s(start) + "X," + L[first] + "P->YPX", V1.conj(), V0, vx.K[first], optimize=True)      # first electron leaves
    m2 = np.einsum(s(two) + "Z," + s(one) + "Y," + L[b] + "Q->ZYQ", V2.conj(), V1, vx.K[b].conj(), optimize=True)          # second comes in
    m3 = np.einsum(s(end) + "W," + s(two) + "Z," + L[second] + "R->WRZ", V3.conj(), V2, vx.K[second], optimize=True)
    return np.einsum("WRZ,ZYQ,YPX->WPRXQ", m3, m2, m1, optimize=True)

def trade(vx, a, b, c, crowd):
    A = way(vx, a, b, c, crowd)                        # W, beyond a, beyond c, X, Q
    B = way(vx, c, b, a, crowd).transpose(0, 2, 1, 3, 4)
    return A, B

if __name__ == "__main__":
    rng = np.random.default_rng(4)
    lines = [int(z) for z in sys.argv[1].split(",")]; draws = int(sys.argv[2])
    up, dn = np.array([0, 1, -1, 0]) / np.sqrt(2), np.array([1, 0, 0, 0.])
    for make in "BA":
        vx = Voxel(make)
        for m in lines:
            res = []
            for _ in range(draws):
                q = rng.permutation(14)[:3 + 2 * m]
                a, b, c = (int(z) for z in q[:3]); crowd = tuple(int(z) for z in q[3:])
                A, B = trade(vx, a, b, c, crowd)
                # spins of the voxel's doublet are not in a fixed basis: use the whole spin of what comes out, P and R, instead
                o = []
                for s in (up, dn):
                    x = np.einsum("WPRXQ,PR->WXQ", A, s.reshape(2, 2)).ravel(); y = np.einsum("WPRXQ,PR->WXQ", B, s.reshape(2, 2)).ravel()
                    o += [np.real(np.vdot(x, y) / np.vdot(x, x)), np.linalg.norm(y) / np.linalg.norm(x), abs(np.vdot(x, y)) / np.linalg.norm(x) / np.linalg.norm(y), np.linalg.norm(x)]
                res.append(o)
            r = np.array(res)
            good = (r[:, 0] > 0) & (r[:, 4] < 0)
            print("make %s, %d more lines: excluding in %d of %d; spins opposite: second over first %.3f to %.3f (median %.3f), alike %.3f to %.3f (median %.3f); overlap at least %.3f and %.3f" % (
                make, m, good.sum(), len(r), r[:, 0].min(), r[:, 0].max(), np.median(r[:, 0]), r[:, 4].min(), r[:, 4].max(), np.median(r[:, 4]), r[:, 2].min(), r[:, 6].min()), flush=True)
