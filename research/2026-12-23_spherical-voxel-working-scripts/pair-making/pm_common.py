"""Two double ends side by side in Kelvin's foam, and how plainly their lowest state is made.

A double end is a line's end in a voxel with an end of its partner line at one of the voxel's corners (section 9CN, twoends/te_common.py).
Two cases: the partner's ends stand still at the two ends of a seam and the line ends run on the five voxels round them, or the line ends
stand still in the two voxels of a wall and the partner's ends run on the corners of both.
Lengths are in mean distances of neighbors, crossings are 1 in the mean, phases in radians.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(os.environ.get("AVE_SCRIPTS", HERE.parent)) / "twoends"))
import te_common as te          # noqa: E402
import te_hop as hop            # noqa: E402

OUT = Path(os.environ.get("PM_OUT", HERE / "out"))
TURN = te.TURN
FLIP = np.array([[0, 1], [-1, 0]])                      # two half units that cancel plainly


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=1, default=te.plain) + "\n")


class Piece:
    """Places, ways between them, and rings of ways, with the turns that one end of the other kind sends through each ring.

    places: rows of a foam's voxels or corners; ways: pairs of places; rings: table ring x way of signs
    cells:  table cell x ring of signs, for the two cells in which the two ends of the other kind sit
    """

    def __init__(self, count, ways, rings, cells):
        self.count, self.ways, self.rings, self.cells = count, np.array(ways), np.array(rings, float), np.array(cells, float)

    def phases(self, turns, own):
        """Phases on the ways for one end in cell `own`, whose turns through the rings are given. One ring takes a whole turn back."""
        want = np.zeros(2)
        want[own] = TURN
        turns = turns + np.linalg.pinv(self.cells) @ (want - self.cells @ turns)        # the even background of the box taken out
        back = next(r for r in range(len(turns)) if self.cells[own, r] and not self.cells[1 - own, r])
        turns = turns.copy()
        turns[back] -= TURN * self.cells[own, back]
        phase = np.linalg.pinv(self.rings) @ turns
        assert np.abs(self.rings @ phase - turns).max() < 1e-9
        return phase

    def moves(self, phase, strength, among=None):
        """The table of moves, minus the strength of each way with its phase; among: only between these places."""
        H = np.zeros((self.count, self.count), complex)
        for (i, j), p, t in zip(self.ways, phase, strength):
            if among is None or (i in among and j in among):
                H[j, i] -= t * np.exp(1j * p)
                H[i, j] -= t * np.exp(-1j * p)
        return H

    def names(self, phase, among):
        """The names of these places that take away as much of the phases between them as names can."""
        rows = [k for k, (i, j) in enumerate(self.ways) if i in among and j in among]
        D = np.zeros((len(rows), self.count))
        for r, k in enumerate(rows):
            D[r, self.ways[k][1]] += 1
            D[r, self.ways[k][0]] -= 1
        chi = np.linalg.pinv(D) @ phase[rows]
        return chi, float(np.abs(phase[rows] - D @ chi).max())


def lone(piece, phase, strength, among, seen):
    """The lowest two states of one end on the places of its cell, in the basis in which their half unit points as space does."""
    among = list(among)
    e, v = np.linalg.eigh(piece.moves(phase, strength, among)[np.ix_(among, among)])
    R, hand, stretch = hop.directions(seen, v[:, :2])
    V = np.zeros((piece.count, 2), complex)
    V[among] = v[:, :2] @ hop.pair_of(R).conj().T
    return V, e[:3], hand, stretch


def parts(F):
    """The plain part and the half-turned one of a table of two half units: F = (a0 + a.sigma) flip. The phase makes a0 real, or the largest of a if a0 is nought."""
    X = F @ FLIP.T
    a0 = np.trace(X) / 2
    a = np.array([np.trace(X @ s) for s in hop.PAULI]) / 2
    turn = np.exp(-1j * np.angle(a0 if abs(a0) > 1e-6 * np.linalg.norm(X) else a[np.argmax(abs(a))]))
    return (a0 * turn).real, a * turn
