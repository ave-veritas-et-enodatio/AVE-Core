"""Added after, with nl_place.py: the lowest level that any choice of signs and phases can reach.

Usage: nl_free.py <folder for the output>
  One voxel with its four neighbors as in nl_run.py. The size of every crossing and of every pair is kept. All signs and phases are free, and may mind everything: the port, the lines, the place left, the place taken. Then the
  plain choice, in which each of them pulls the level down, is the lowest there is: for any state x the level with other phases is at least the plain one in the state |x| (known as the diamagnetic inequality). That holds on
  any net and with ring currents as well. The plain choice undoes the minus of two charges, and with it the charges' own half unit: its lowest state is always a single one, while an odd number of half units has two alike.
Energies in plain hops."""
import os, sys
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [HERE] + [os.path.join(S, x) for x in ("fieldlines", "halfunit", "onekind", "notch")]
from fl_run import Star  # noqa: E402
from hu_run import SWAP  # noqa: E402
from nl_run import Pairs, best_contacts  # noqa: E402
from ok_voxel import save, star_excluding  # noqa: E402


def plain(star, pair=None, k=1):
    H = sp.diags(star.rest) + (0 if pair is None else -abs(pair))
    for up in star.up:
        H = H - abs(up[0]) - abs(up[0]).T
    assert abs(H - H.T).max() < 1e-14
    return sorted(eigsh(H, k=k, which="SA", tol=1e-10, return_eigenvectors=False).tolist())


def ruled(star, k):
    phase = star.rule() + 0j
    parts = star.matrices(phase)
    H = LinearOperator((star.size,) * 2, matvec=lambda x: star.apply(parts, x.ravel()), dtype=complex)
    return sorted(eigsh(H, k=k, which="SA", tol=1e-10, return_eigenvectors=False).tolist())


if __name__ == "__main__":
    out = {}
    with_pairs = Pairs(1.5)
    for name, base, level in (("ten charges, no pairs", star_excluding(s=SWAP, n=10), plain(Star("full", 10))[0]), ("pairs of 1.5 hops", best_contacts(1.5, 4)[1], plain(with_pairs, with_pairs.pair)[0])):
        out[name] = {"charges that exclude": float(base), "all signs plain": level, "above charges that exclude": level - float(base)}
    nine = Star("full", 9)
    a, b = ruled(nine, 3), plain(nine, k=3)
    assert abs(a[0] - star_excluding(s=SWAP, n=9)) < 1e-8
    out["nine charges, the three lowest levels"] = {"charges that exclude": a, "all signs plain": b}
    save(sys.argv[1], "free", out)
