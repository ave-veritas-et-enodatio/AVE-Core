"""The cap for long electron waves on foams without order. (Q2134)

Usage: ts_uneven.py
Five foams of 54 voxels, repeated without end, and Kelvin's foam as a check against ts_cap.py. All voxels have the same price, at which the
electron at rest is as light as it gets (Sea.light_price). A wave k is thrown off its way by the disorder, and that is in it in full. For each
r: the two lowest levels at four short |k| along 16 axes spread evenly, their squares averaged over the axes and the two, and a polynomial
m^2 + c^2 k^2 + D k^4 + F k^6 put through them. The cap is the r at which D is nought. Lengths in mean distances d of neighbors.
"""
import numpy as np
from scipy.optimize import brentq

from ts_common import Sea, foam, save

G = (1 + np.sqrt(5)) / 2
AXES = np.array([[0, 1, G], [0, 1, -G], [1, G, 0], [1, -G, 0], [G, 0, 1], [-G, 0, 1]]) / np.sqrt(1 + G ** 2)
AXES20 = np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1], [0, 1 / G, G], [0, 1 / G, -G], [1 / G, G, 0], [1 / G, -G, 0], [G, 0, 1 / G], [-G, 0, 1 / G]]) / np.sqrt(3)
# the 6 and the 10 axes of an icosahedron with weights 5/14 and 9/14 average every even polynomial up to the eighth power exactly
SIDES = [(a, 5 / 14 / 6) for a in AXES] + [(a, 9 / 14 / 10) for a in AXES20]
LENGTHS = np.array([.12, .2, .28, .36])


def bend(which, by_area, r):
    sea = Sea(foam(which, 3), by_area, r)
    E = sea.light_price()
    ones = np.ones(sea.nw)
    far = np.linalg.norm(sea.f.way, axis=1).mean()
    mean = []
    for k in LENGTHS:
        x = 0.
        for a, w in SIDES:
            s = np.linalg.svd(sea.table(E, ones, np.exp(-1j * k / far * sea.f.way @ a)), compute_uv=False)
            x += w * (s[-1] ** 2 + s[-2] ** 2) / 2
        mean.append(x)
    fit = np.linalg.solve(np.vander(LENGTHS ** 2, 4, increasing=True), mean)
    light = 2 * sea.t @ np.linalg.norm(sea.f.way, axis=1) / sea.n / 3 / far
    return dict(foam=which, by_area=by_area, r=r, price=E, strengths=sea.open_price, at_rest=float(np.sqrt(max(fit[0], 0.))), speed=float(np.sqrt(fit[1]) / light), D=float(fit[2]), walls=2 * sea.nw / sea.n)


if __name__ == "__main__":
    out = []
    for by_area in (False, True):
        for which in ("kelvin", 0, 1, 2, 3, 4):
            rows = {}

            def D(r):
                rows[r] = bend(which, by_area, r)
                return rows[r]["D"]

            cap = brentq(D, .6, 1.4, xtol=2e-4)
            x = min(rows.values(), key=lambda y: abs(y["r"] - cap))
            out.append(dict(foam=which, by_area=by_area, cap=cap, price_over_strengths=x["price"] / x["strengths"], at_rest=x["at_rest"], speed=x["speed"], walls=x["walls"]))
            print("walls %-5s foam %-7s %.2f walls a voxel: cap %.4f on the mean over directions; at rest the electron keeps %.4f of a pair; long waves run at %.4f of (1/3) sum t |x|" % (
                "area" if by_area else "alike", which, x["walls"], cap, x["at_rest"], x["speed"]), flush=True)
    save("uneven.json", out)
