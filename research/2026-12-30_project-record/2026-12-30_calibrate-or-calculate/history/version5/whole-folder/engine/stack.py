"""A stack of stages behind one place of neat rows, worked out directly.
H(p) = sum of a_i sin p_i + beta (1 - M + r sum(1 - cos p_i)), and a hop to the next stage that passes one half each way.
Energies are in units of h-bar c over the spacing. M sets what a wave keeps at each stage, 1 - M. r is what making a pair costs, over a step.
Asked here: does r move the light wave's weight, and from where on do the copies at the corners go heavy? By hand: no, and above M/2 (hep-lat/9209002 says the same: one light copy for M/r between 0 and 2)."""
import numpy as np
_x, _y, _z = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex)
A = [np.kron(_x, s) for s in (_x, _y, _z)]; BETA = np.kron(_z, np.eye(2)); HALF = np.kron(_x, np.eye(2))
CORNERS = ([np.pi, 0, 0], [np.pi, np.pi, 0], [np.pi]*3)
def stack(p, M, r, stages):
    n = 4*stages; h = np.zeros((n, n), complex); on = sum(a*np.sin(q) for a, q in zip(A, p)) + (1 - M + r*sum(1 - np.cos(q) for q in p))*BETA; hop = -BETA @ (np.eye(4) - HALF)/2
    for s in range(stages):
        h[4*s:4*s+4, 4*s:4*s+4] = on
        if s + 1 < stages: h[4*s:4*s+4, 4*s+4:4*s+8] = hop; h[4*s+4:4*s+8, 4*s:4*s+4] = hop.conj().T
    return h
def lowest(p, M, r, stages): return float(np.abs(np.linalg.eigvalsh(stack(p, M, r, stages))).min())
_memo = {}
def check(shares, r, stages=12, turn=1.3):
    """turn r down and up by a third for every weight: how far the light wave's weight moves, and how heavy the lightest corner copy stays"""
    key = (tuple(round(w, 9) for w in shares), r, stages, turn)
    if key not in _memo:
        slip, corner, off = 0.0, np.inf, 0.0
        for w in shares:
            base = lowest([0, 0, 0], 1 - w, r, stages); off = max(off, abs(base/((1 - w*w)*w**stages) - 1))
            for q in (r/turn, r*turn): slip = max(slip, abs(lowest([0, 0, 0], 1 - w, q, stages)/base - 1))
            corner = min([corner] + [lowest(c, 1 - w, q, stages) for q in (r/turn, r, r*turn) for c in CORNERS])
        _memo[key] = dict(slip=slip, corner=float(corner), off_by_hand=off, stages=stages, need=max((1 - w)/2 for w in shares), need_flipped=max((1 + w)/2 for w in shares))
    return _memo[key]
