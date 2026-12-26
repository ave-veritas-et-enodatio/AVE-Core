"""Which units does a pair leave on the two voxels of a dark wall? By explicit states.

Usage: fw_shares.py
A pair of ends is made half-turned about the wall's line, and the wall is left with its footprint. Each voxel then holds an end and one half of the
footprint, together no unit or a whole one. Sections 9PL to 9PO have the footprint half-turned about the same line (fp_small.py, fp_corner.py):
the two voxels then have no unit one time in four and both a whole one three times in four, and that is what fp_dark.py and fw_common.py count.
By hand: turning all that sits on one voxel by half a turn about that line makes both pairs into halves that cancel, and changes no unit.
A footprint whose two halves cancel, as a second lane had read it (2026-12-26, 14:38Z), would leave a unit on one side only half of the time.
"""
import numpy as np

SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
CANCEL = np.array([[0, 1], [-1, 0]])


def shares(way, foot):
    """No unit on either voxel, one on the first only, one on the second only, one on both."""
    ends = np.tensordot(way, SIGMA, 1) @ CANCEL
    state = np.einsum("ab,cd->acbd", ends, foot).reshape(4, 4) / 2                          # (end, half) here, (end, half) there
    total = [np.kron(s, np.eye(2)) + np.kron(np.eye(2), s) for s in SIGMA / 2]
    size, v = np.linalg.eigh(sum(t @ t for t in total))
    whole = v[:, size > 1] @ v[:, size > 1].conj().T
    none = np.eye(4) - whole
    return [float(np.linalg.norm(a @ state @ b.T) ** 2) for a, b in ((none, none), (whole, none), (none, whole), (whole, whole))]


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for name, turned in (("half-turned, sections 9PL to 9PO", True), ("halves that cancel", False)):
        rows = []
        for _ in range(20):
            way = rng.normal(size=3)
            way /= np.linalg.norm(way)
            rows.append(shares(way, np.tensordot(way, SIGMA, 1) @ CANCEL if turned else CANCEL))
        assert np.ptp(rows, 0).max() < 1e-12                                                # the same for every way across
        print("%-33s no unit on either %.4f, on one side only %.4f and %.4f, on both %.4f" % (name, *rows[0]))
