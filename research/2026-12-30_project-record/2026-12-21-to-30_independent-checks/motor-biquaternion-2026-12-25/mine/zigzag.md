# A line whose impedance climbs and falls by turns has no cut-off (own short proof, one direction, 25 Dec 2026)
Lossless line, wave speed c everywhere, impedance Z(x). Inductance a meter Z/c, capacitance a meter 1/(Zc).
1. At 0 Hz a steady current makes no voltage drop and a steady voltage no current, whatever Z(x) does. So a steady V and a steady I both pass. If Z stays between two bounds they stay finite in the waves' own measure (V/sqrt Z, I sqrt Z), so 0 Hz belongs to the pass band: no cut-off.
2. Slow waves see the mean coil and the mean capacitor: speed = c / sqrt(<Z><1/Z>), which is c or less (Cauchy-Schwarz) and c only if Z is even.
3. Impedance that climbs as exp(2ax) over a stretch L and falls back over the next: <Z><1/Z> = (sinh M / M)^2 with M = aL. Speed = c M/sinh M. That is the factor of Q2212, so "plus and minus ties by turns" on a line IS this line.
4. A lean a0 on top (climbs a little more than it falls): the cut-off comes back at a0 times that same speed. So a small imbalance is the weight, times M/sinh M.
5. If Z climbs without bound (step 1 fails), cut-off a c: the tapered line that reads the power factor.
Checked by zigzag.py: M = 0.5 to 4 to 8 digits, three random zigzags to 8 digits.
Holds in one direction only. In three directions speed and weight part (motor check, M15).
