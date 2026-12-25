"""Q1640 to Q1643: a uniform offset on all voxels, walls moved instead, the offset trimmed away by room, and an average held at nought.
usage: offset.py <sponge>"""
import sys, time
import numpy as np
from walls import Sponge, lean

S = Sponge(sys.argv[1]); t0 = time.time()
print(f"sponge {S.name}, grid {S.N}^3, step {S.h:.4f} s, walls {S.w:.3f} s wide", flush=True)
for m in (0.5, 1.0, 2.0, 3.0, 6.0, 12.0):
    rest = S.balanced(m); line = f"  {m:4g} depths across: four at rest within {rest:.0e}; "
    a, _, alike = S.weight(offset=0.01 * m); b, _, alike2 = S.weight(offset=0.05 * m); c, _, _ = S.weight(offset=-0.05 * m)
    f, f5 = a / (0.01 * m), b / (0.05 * m)
    line += f"offset gives f = {f:.4f} (1 % of M0), {f5:.4f} (5 %), not straight by {100 * abs(f5 / f - 1):.2f} %, minus the offset gives {c / b:+.4f} times, four alike to {max(alike, alike2):.0e}; f x depths^2 = {f * m * m:.2f}"
    print(line, flush=True)
    k = lean(m, S.w); d = 0.05 * m
    moved, mean, _ = S.weight(move=k * d)
    print(f"        the wave on a wall leans {k * m * m:.3f} offset/M0^2 to the weaker side; all walls moved by that much instead: weight {moved / d:.4f} of the offset, ratio {moved / b:.3f}", flush=True)
    # trim: which move brings the 5 % offset back to nought
    per = moved / (k * d); x0, y0 = 0.0, b; x1 = -b / per
    for _ in range(6):
        y1, mean, _ = S.weight(offset=d, move=x1)
        if abs(y1) < 1e-7: break
        x0, y0, x1 = x1, y1, x1 - y1 * (x1 - x0) / (y1 - y0)
    s = S.sign(x1)
    print(f"        5 % offset trimmed away by moving the walls {x1:+.5f} s: weight {y1:+.1e} beats, plus has {(1 + s.mean()) / 2:.4f} of the room, average of the bias {mean:+.4f} = {mean / m:+.4f} M0", flush=True)
    e, _, _ = S.weight(move=0.02); g, mean, _ = S.weight(move=0.02, zero_mean=True)
    print(f"        rooms unequal by {S.sign(0.02).mean():.4f}: weight {e:.5f}; the same with the average brought to nought by an offset: {g:+.5f}, {100 * g / e:+.2f} % left   [{time.time() - t0:.0f} s]", flush=True)
