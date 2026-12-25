#!/usr/bin/env python3
"""Check the moving picture's own arithmetic against mp_moving.py.

Works the electron's field at random contacts and places by the direct sums, then hands them to
mp_moving_check.js, which runs the numbers part of moving_picture.html (needs node).
Prints the findings and saves them in out/moving_check.txt.
"""
import json
import os
import subprocess

import numpy as np

import mp_moving as m

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    rng = np.random.default_rng(11)
    ax, dk, F = m.electron_waves()
    signs = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    net, smooth = [], []
    for _ in range(30):
        j = int(rng.integers(0, 4))
        x, Y, Z = float(rng.uniform(-15, 15)), int(rng.integers(-10, 10)) + .5, float(rng.choice(m.SHEETS)) * signs[j, 2]
        at = np.array([x, Y * m.U, Z * m.U]) * signs[j]                    # port j is port 1 seen from a turned net
        q = np.einsum("abc,a,b,c->", F, *(np.exp(1j * ax * c) for c in at)).real * (dk / 2 / np.pi) ** 3
        net.append([j, x, Y, Z, -q])
        p = rng.uniform(-9, 9, 3) * [1, .6, .15]
        smooth.append([*p, *(-m.KAPPA * m.smooth_D(p)[0])])
    said = subprocess.run(["node", os.path.join(HERE, "mp_moving_check.js")], input=json.dumps({"net": net, "smooth": smooth}),
                          text=True, capture_output=True, check=True).stdout
    print(said, end="")
    with open(os.path.join(HERE, "out", "moving_check.txt"), "w", encoding="utf-8") as f:
        f.write(said)


if __name__ == "__main__":
    main()
