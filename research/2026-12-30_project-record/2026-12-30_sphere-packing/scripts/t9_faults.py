"""Does the sweep's own test T9 (light's pace and two waves, and the push of a held charge) see the faults that the held-voltage test sees? On the copy."""
import sys, numpy as np
sys.path.insert(0, 'bench'); import nets_copy as B, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): from bench_try import broken, held, area, KELVIN_AREA
kel = B.kelvin(); base = held(kel, (4, 8, 16))[0]
print(f"{'':40s} waves  pace       spread by direction   push strength, power      held voltage   walls")
for w in ('nothing', 'one capacitor doubled', 'a wall missing', 'capacitor as area, not area over gap', 'a link wired to the wrong part', 'all walls 1 percent larger'):
    n = broken(kel, w)
    try: l = B.light(n)
    except Exception as e: l = dict(waves='-', pace=float('nan'), spread=float('nan'), idle=float('nan'))
    p = B.push(n, reach=24, far=8); print(f"{w:40s} {l['waves']}  {l['pace']:.6f}   {l['spread']:.2e}   idle {l['idle']:.1e}   {p['strength']:.4f}, {p['power']:.4f}   {held(n, (4, 8, 16))[0]/base-1:+.2e}   {area(n)/KELVIN_AREA-1:+.1e}")
