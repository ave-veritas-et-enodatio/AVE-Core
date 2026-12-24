"""Added after the lines were fixed. A net from the literature on which voxels and gaps take turns on a cubic grain and are alike in everything (Susskind 1977; Catterall, Pradhan, Samlodia, arXiv 2501.10862).
One state on each place, one-step hops with alternating signs. Counts the levels at nought in the middle, checks that a step from a voxel to the next gap changes nothing, and then makes voxel and gap unlike.
Usage: bo_partner.py          Writes partner.json here. Levels in units of the hop."""
import itertools, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); L = 4; X = np.array(list(itertools.product(range(L), repeat=3))); N = len(X); one = np.eye(3, dtype=int)
at = lambda v: ((v[:, 0] % L) * L + v[:, 1] % L) * L + v[:, 2] % L
hop_sign = [np.ones(N), (-1.) ** X[:, 0], (-1.) ** (X[:, 0] + X[:, 1])]; step_sign = [(-1.) ** (X[:, 1] + X[:, 2]), (-1.) ** X[:, 2], np.ones(N)]


def move(k, sign):
    """Every place one step along k, with a sign."""
    M = np.zeros((N, N)); M[at(X + one[k]), np.arange(N)] = sign[k]; return M


hop, step = [move(k, hop_sign) for k in range(3)], [move(k, step_sign) for k in range(3)]
H = sum((h - h.T) / 2j for h in hop); side = np.diag((-1.) ** X.sum(1)); size = lambda K: np.sort(abs(np.linalg.eigvalsh(K)))
e = size(H); out = {"a step from voxel to gap changes the medium by": float(max(abs(s @ H @ s.T - H).max() for s in step)), "levels at nought in the middle": int((e < 1e-9).sum()), "next level": float(e[e > 1e-9][0]),
                    "eight levels nearest nought with voxel and gap unlike by": {str(m): size(H + m * side)[:8].tolist() for m in (.1, .3)}, "how much a step then changes the medium": {str(m): float(abs(step[0] @ (H + m * side) @ step[0].T - H - m * side).max()) for m in (.1, .3)}}
json.dump(out, open(os.path.join(HERE, "partner.json"), "w"), indent=1); print(json.dumps(out, indent=1))
