"""Q1669: does the strength that the neighbors' preference needs go as one over the wall's width?  What the filled waves gain when the walls move, at one depth, for walls of several widths.
Beats and s; tension energy and areas from ../loop/out/area.txt.  usage: wall_width.py <order> <grid> <widths in steps, by commas> [depths]"""
import os, re, sys, time
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(here, '..', 'loop'), os.path.join(here, '..', 'sponge')]
from walls import Sponge                                                      # noqa: E402
from sea import H                                                             # noqa: E402
name, N = sys.argv[1], int(sys.argv[2]); m = float(sys.argv[4]) if len(sys.argv) > 4 else 1.; t = time.time()
F = {n: (float(a), -float(c)) for n, a, c in re.findall(r'sponge (\w+): area of unlike walls ([\d.]+) s\^2.*?energy goes as (-[\d.]+) x\^2', open(f'{here}/../loop/out/area.txt').read(), re.S)}; a, c = F[name]
for st in [float(q) for q in sys.argv[3].split(',')]:
    S = Sponge(name, N, wall=st); B = 2 * np.pi * np.linalg.inv(S.A).T; pts = [np.array(k) @ B for k in ((.25, .25, .25), (.25, .25, -.25))][:1 if name == 'K1' else 2]
    s0 = S.sign(); ms = (s0**2).mean(); sm = S.sign(.03); sm = sm / np.sqrt((sm**2).mean()) * np.sqrt(ms); x = sm.mean()
    f = lambda M: np.mean([-np.abs(np.linalg.eigvalsh(H(S.A, M, k)[0])).sum() / 2 / S.voxels for k in pts]); loss = -(f(m * sm) - f(m * s0)) / x**2
    print(f"order {name}, grid {N}^3, {m:g} depths, wall {S.w:.2f} s ({st:g} steps): filled waves gain {loss:.3f} x^2; needed {loss/a/c:.2f} beats per s^2, times the width {loss/a/c*S.w/m**2:.3f}   [{time.time()-t:.0f} s]", flush=True)
