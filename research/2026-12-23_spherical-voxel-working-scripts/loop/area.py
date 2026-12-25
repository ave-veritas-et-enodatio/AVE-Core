"""Q1646: how does the area of the walls between unlike voxels change when every wall is moved along its normal?
Points thrown at random; the area at a move is the share of points in a thin slab round the moved wall over the slab's width.  usage: area.py"""
import numpy as np
from walls import sponge, into_plus

rng = np.random.default_rng(11); w = 0.04; moves = np.array([0, .04, .08, .12, .16, .20])
for name, chi in (('D', -10), ('K1', -4), ('K2', -4), ('G', -4)):
    A, P, Q = sponge(name); cell = abs(np.linalg.det(A)); nv = len(P) + len(Q); count = np.zeros((len(moves), 2)); n = 0
    for _ in range(12):
        z = np.sort(into_plus(A, P, Q, (rng.random((500000, 3)) - .5) @ A)); n += len(z)
        count += [[np.searchsorted(z, -t + w / 2) - np.searchsorted(z, -t - w / 2) for t in (d, -d)] for d in moves]
    area = count / n * cell / nv / w; err = np.sqrt(count.sum(1)) / 2 / n * cell / nv / w
    mean = area.mean(1); a0 = mean[0]
    c = np.polyfit(moves ** 2, mean, 1, w=1 / err); s0 = a0 / (cell / nv)
    print(f"sponge {name}: area of unlike walls {a0:.3f} s^2 a voxel; walls moved by {', '.join(f'{m:.2f}' for m in moves[1:])} s: " + ", ".join(f"{100 * (r / a0 - 1):+.2f} %" for r in mean[1:]) +
          f" (give or take {100 * err[1] / a0:.2f}); the two senses differ by at most {100 * np.abs(area[:, 0] - area[:, 1]).max() / a0:.1f} %", flush=True)
    print(f"          bend {c[0]:+.2f} a voxel; for smooth walls 2 pi x Euler number / voxels = {2 * np.pi * chi / nv:+.2f}. An imbalance x of room is a move of x / {2 * s0:.2f} s, so the tension's energy goes as {c[0] / (2 * s0) ** 2 / a0:+.2f} x^2 of the walls' own energy", flush=True)
