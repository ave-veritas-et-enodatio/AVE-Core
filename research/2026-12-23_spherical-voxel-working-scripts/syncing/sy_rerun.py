"""Section 9DI's sum run again (mirror/mi_clock.py, `parting`): how far light's noise parts the top speeds
of electron and light if the step in time is a share of the step in space, and how equal the two have to
be. First order in light's strength."""
import sys
from math import pi
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mirror"))
from mi_clock import parting  # noqa: E402

g = 4 * pi / 137.035999
got = {x: parting(x) for x in (0.5, 0.99, 1.0, 1.01)}
for x, k in got.items():
    print(f"step in time {x} of the one in space: parting {k:+.3e} times light's strength, {g * k:+.2e}")
slope = (got[1.01] - got[0.99]) / 0.02 * g
print(f"slope {slope:.5f} for each unit of difference; a match to 2.5e-20 asks for steps equal to {2.5e-20 / slope:.1e}")
