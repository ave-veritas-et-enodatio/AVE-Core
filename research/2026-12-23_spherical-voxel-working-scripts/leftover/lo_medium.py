"""The voxels of section 9CJ with their pointers, and what a pointer's place does to the half that the click turns and to the half that is left over.

Used by the other scripts of this folder. A voxel has four ports, some places for charges (one, or the four of section 9CH), and a pointer that stands at one of the four ports.
When a charge crosses port a the pointer clicks: a third of a turn about a, and minus if it stands at a; run backwards when the voxel's count of charges becomes even.
Two rules are added to those of section 9CJ:
  grip g   two pointers that stand at the same contact, one from each side, cost the energy g
  drift h  a pointer goes from any port to any other by itself with the strength h, so its still way lies 4 h below its three turning ways
Energies are in units of the plain hop."""
import functools, itertools, os, sys
import numpy as np
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.environ.get("AVE_SCRIPTS", os.path.join(HERE, "..")), d) for d in ("halfunit", "onekind", "notch")]
from hu_run import CORNERS, click  # noqa: E402
from nt_voxel import block  # noqa: E402
from ok_voxel import STORE, crossing  # noqa: E402

CLICK = [click(a) for a in range(4)]                                                                # from an even to an odd count, whole numbers; backwards is the transpose
SIDE = [np.diag(CORNERS[:, x]) for x in range(3)]                                                   # +1 or -1: at which side of the plane across axis x the pointer stands


def halves():
    """The operators that belong to the two halves, at an even and at an odd count, in whole numbers.
    turned[p] is the crossing by port p + 1 and back by port 0 (this is all that the clicks can do to a pointer without changing the count).
    left[x] does not change under any click: it is what the clicks leave alone. Each is a turn that gives minus when it is done twice."""
    turned = [(CLICK[0].T @ CLICK[p + 1], CLICK[0] @ CLICK[p + 1].T) for p in range(3)]
    # what is left alone at an even count: the matrices that commute with all three of turned[p][0]
    left = []
    for x in range(3):
        # the sides seen at an even count are products of the two halves; SIDE[x] = - left[x - 1] turned[x - 1]
        p = (x + 1) % 3
        even = SIDE[p] @ turned[x][0]                                                               # from SIDE[x + 1] = - left[x] turned[x], and turned[x] twice is minus one
        odd = CLICK[0] @ even @ CLICK[0].T
        left.append((even, odd))
    return left, turned


LEFT, TURNED = halves()


def voxel_checks():
    """Everything said about the two halves, in whole numbers."""
    one = np.eye(4, dtype=int)
    for x in range(3):
        for m in (0, 1):
            assert (LEFT[x][m] @ LEFT[x][m] == -one).all() and (TURNED[x][m] @ TURNED[x][m] == -one).all()
            for p in range(3):
                assert (LEFT[x][m] @ TURNED[p][m] == TURNED[p][m] @ LEFT[x][m]).all()
        for a in range(4):
            assert (LEFT[x][1] @ CLICK[a] == CLICK[a] @ LEFT[x][0]).all()                           # no click changes it
        assert (SIDE[x] == -LEFT[x - 1][0] @ TURNED[x - 1][0]).all()                                # where the pointer stands, at an even count
        assert (SIDE[x] == LEFT[(x + 1) % 3][1] @ TURNED[(x + 1) % 3][1]).all()                     # and at an odd one
    hand = [(LEFT[0][m] @ LEFT[1][m] == s * LEFT[2][m]).all() for m in (0, 1) for s in (1, -1)]
    return {"hand of the left-over half": 1 if hand[0] else -1, "the same at odd counts": hand[0] == hand[2]}


if __name__ == "__main__":
    print(voxel_checks())
