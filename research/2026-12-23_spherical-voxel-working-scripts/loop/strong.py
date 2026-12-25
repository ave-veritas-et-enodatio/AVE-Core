"""Q1641, second half: does the share f of an offset fall as a power or as an exponential?  Finer grid, up to 36 depths.  usage: strong.py <sponge> <grid> <depths,...>"""
import sys, time
from walls import Sponge, lean
S = Sponge(sys.argv[1], int(sys.argv[2])); print(f"sponge {S.name}, grid {S.N}^3, step {S.h:.4f} s", flush=True)
for m in [float(q) for q in sys.argv[3].split(',')]:
    t = time.time(); rest = S.balanced(m); d = 0.03 * m; a, _, _ = S.weight(offset=d); k = lean(m, S.w); b, _, _ = S.weight(move=k * d)
    print(f"  {m:4g} depths across ({m * S.h:.2f} depths a step): f = {a / d:.5f}, f x depths^2 = {a / d * m * m:.2f}; walls moved by the lean ({k * m * m:.3f} offset/M0^2) instead: {b / d:.5f}, ratio {b / a:.3f}; weight per shift of the walls {b / (k * d):.3f} beats per s   [{time.time() - t:.0f} s]", flush=True)
