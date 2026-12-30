"""Without exclusion, just above the price at which the vacuum breaks up: what are the lowest levels, and are they a light electron with a positron?"""
import numpy as np
import kelvin_vacuum as V
q = (np.array([1, -1, -1, -1, -1, -1, -1, 1.]), np.ones(3), np.ones(3))
k = np.array([.5, .5, .5]) * np.pi
def lev(E, k):
    st, pa = V.blocks(*q, k[None], False)
    stm, _ = V.blocks(*q, -k[None], False)
    h, hm = E * np.eye(4) - st[0], (E * np.eye(4) - stm[0]).T
    M = np.block([[h, -pa[0]], [-pa[0].conj().T, hm]])
    eta = np.diag([1.] * 4 + [-1.] * 4)
    e = np.linalg.eigvals(eta @ M)
    return np.sort_complex(e)
top = 6 + 4 * np.sqrt(2)
for d in (.001, .1):
    print("price %.3f above the break-up: levels at that wave" % d, np.round(lev(top + d, k).real, 4), "| opposite wave", np.round(lev(top + d, -k).real, 4))
    for s in (.02, .05, .1, .2):
        print("   %.2f away" % s, np.round(np.sort(np.abs(lev(top + d, k + s * np.array([1, 0, 0])).real))[:3], 4), np.round(np.sort(np.abs(lev(top + d, k + s * np.array([1, 1, 1]) / 3 ** .5).real))[:3], 4))
