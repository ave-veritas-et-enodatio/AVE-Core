"""What the offset of tm_sums.py would ask of the boundary, and what speaks against it: arithmetic by head, added after the lines
were fixed. It takes the average bend left over, C over the stillness S, and the electron's lost speed, D over S, from sums.json.

Usage: tm_paper.py <sums.json> <out>"""
import json, math, sys

HBAR, C, G = 1.054571817e-34, 299792458., 6.67430e-11                       # J s, m/s, m^3/(kg s^2)
ME, PLANCK = 9.1093837139e-31, math.sqrt(HBAR * G / C ** 3)                 # kg; Planck's length, m
SPACING, SPEED = 5e-28, math.sqrt(.4440)                                    # m between neighbors; the electron's top speed over the one along the boundary
SURFACE = 7.683                                                            # surface for each voxel, in R^2
FASTER = 4e-19                                                             # light may be this much faster than the electron at the most, by head, section 9AS
sums = json.load(open(sys.argv[1]))
left = sums["average bend left over, all phases, grid 28: sharp count, count without an edge"]
modes = sums["ripples alike in every repeat, grid 20, held: voxels"]


def weight(spacing):
    """The electron's weight over the speed along the boundary over the voxel radius."""
    return ME * C / HBAR * spacing / math.sqrt(3) * SPEED


out = {"Planck's length, m": PLANCK, "voxel radius at 5e-28 m": SPACING / math.sqrt(3), "electron's weight, in v/R": weight(SPACING), "as a share": weight(SPACING) / 1.75, "rows": {}}
for N in ("10", "20", "30", "40"):
    c = -left[N][1]; drag = modes["electron's speed lost, over itself"][N] - modes["light's speed lost, over itself"][N]
    row = {"average bend left over, times S": c, "electron's lost speed against light, times S": drag}
    for a in (5e-28, 3.5e-29):
        R, w = a / math.sqrt(3), weight(a); S = c / w
        mass = SURFACE * S * HBAR / (C * R); hole = R * C ** 2 / 2 / G
        row["at %.1e m" % a] = {
            "stillness": S, "swing of a neck, in R": sums["swing of a neck, over R, times the root of the stillness: 20_4_100_voxels"][N] / S ** .5,
            "least weight of the boundary for each voxel, kg": mass, "over a black hole of the voxel's radius": mass / hole, "its energy density, over that of dark energy": mass * C ** 2 / 8 / R ** 3 / 5.3e-10,
            "electron slowed against light": drag / S, "over what is allowed": drag / S / FASTER, "stillness over (R over Planck's length)^2": S / (R / PLANCK) ** 2}
    row["spacing at which the slowing is allowed, m"] = SPACING * FASTER / (drag / c * weight(SPACING))
    row["spacing at which the stillness is (R over Planck's length)^2, m"] = SPACING * row["at 5.0e-28 m"]["stillness over (R over Planck's length)^2"] ** (1 / 3)
    out["rows"][N] = row

# how still an everyday film is: the skin of a cell, from memory: stiffness 1e-19 J, 5e-6 kg to the square meter
film = math.sqrt(1e-19 * 5e-6) / HBAR
out["cells of a sponge of cell skin with such a stillness, radius in m"] = {N: math.sqrt(out["rows"][N]["at 5.0e-28 m"]["stillness"] / film) for N in out["rows"]}
out["stillness of cells of 1e-8 m of that skin"] = film * 1e-16
# the one-sided push of section 9DB was 5e14 to 2e19 times too strong at natural stiffness
out["one-sided push of section 9DB, times too strong, at such a stillness"] = {N: [5e14 / out["rows"][N]["at 5.0e-28 m"]["stillness"], 2e19 / out["rows"][N]["at 5.0e-28 m"]["stillness"]] for N in out["rows"]}
# how still it has to be for the level state to be a valley at all: 47.45 S against what N ripples take
for name in ("0.05", "0.1"):
    held = sums["count without an edge, grid 20, held: voxels"]; out["stillness below which the level is lost, off by " + name] = {
        str(int(n)): max(0., -v / 47.45) for n, v in zip(held["counts"], held["over x^2"][name])}
out["slowest ripple with the voxels held, over the root of stiffness over mass, times R^2"] = sums["slowest ripple at any phase, grid 20, held: voxels"]
# a push that took hold at the electron's own energy would give an electron of about this size
out["the electron's own length, m"] = HBAR / ME / C
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
