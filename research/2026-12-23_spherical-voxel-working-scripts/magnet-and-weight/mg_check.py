"""The reckoning of magnet and inertia on the plain textbook electron, a table of four, where both are known to be exactly one.

Usage: mg_check.py. Writes check.json"""
import numpy as np
import scipy.sparse as sp

import mg_common as mg


def textbook(weight, speed):
    way = [sp.csc_matrix(np.kron(np.diag([1, -1]), s) * speed) for s in mg.PAULI]
    H = sp.csc_matrix(np.kron(np.array([[0, 1], [1, 0]]), np.eye(2)) * weight).astype(complex)
    none = sp.csc_matrix((4, 4))
    P = np.linalg.eigh(H.toarray())[1][:, 2:]
    M, G, odd = mg.numbers(*mg.second(H, way, [[none] * 3] * 3, weight, P))
    axes = np.r_[np.eye(3), np.ones((1, 3)) / 3 ** .5]
    return {"weight": weight, "speed": speed, "half of g along three axes and a diagonal": [mg.half_g(M, G, x) for x in axes],
            "inertia times speed squared over weight": np.sort(np.linalg.eigvalsh(np.linalg.inv(M)) * speed ** 2 / weight), "unlike for the two spins": odd}


if __name__ == "__main__":
    out = [textbook(*x) for x in ((.3, .7), (1e-3, .23), (3., .4))]
    mg.save("check.json", out)
    for r in out:
        print(r)
