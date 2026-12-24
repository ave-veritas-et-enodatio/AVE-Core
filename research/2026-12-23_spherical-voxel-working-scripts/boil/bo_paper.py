"""The arithmetic behind lines Q523 to Q526 and the figures reported beside them. SI units unless a name says otherwise. Writes paper.json here.
Usage: bo_paper.py          (needs ../sides/paper.json, ../sides/gather_28.json, ../pressure/paper.json, setting_*_0.json, sea.json)"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); HBAR, C, ME, MPC, YEAR, ALPHA, PLANCK = 1.054571817e-34, 299792458.0, 9.1093837015e-31, 3.0857e22, 3.15576e7, 1 / 137.035999, 1.616255e-35
MEASURED = {"electron's weight when the oldest light set out, over today's, and its error (arXiv 1912.03986)": (1.0078, .0067), "redshift of the oldest light": 1090.,
            "weight of the electron against the proton at redshift 0.89, changed by less than, two errors (arXiv 1412.7757)": 1.1e-7, "redshift of the methanol lines": .88582,
            "yearly change of the proton's weight over the electron's, clocks, and its error (arXiv 2010.06620)": (-8e-18, 36e-18),
            "expansion today, km/s/Mpc, share of matter, share of radiation": (67.4, .315, 9.2e-5), "strength of the charge at the Z's level, one over (Particle Data Group)": 127.95}
LAMBDA = HBAR / (ME * C); NEAR = math.sqrt(3); BEND = 1.75; SURFACE = 1.5                         # four ports: neighbors over radius; bend times R for each unit of share; surface speed over light's


def main():
    side, before = (json.load(open(os.path.join(HERE, "..", *f))) for f in (("sides", "paper.json"), ("pressure", "paper.json"))); sea = json.load(open(os.path.join(HERE, "sea.json"))); out = {"by spacing": {}}
    rate, matter, radiation = MEASURED["expansion today, km/s/Mpc, share of matter, share of radiation"]; H0 = rate * 1e3 / MPC; faster = lambda z: math.sqrt(matter * (1 + z) ** 3 + radiation * (1 + z) ** 4 + 1 - matter - radiation); z, zm = MEASURED["redshift of the oldest light"], MEASURED["redshift of the methanol lines"]
    m, e = MEASURED["electron's weight when the oldest light set out, over today's, and its error (arXiv 1912.03986)"]; room = max(abs(m - 1 + 2 * e), abs(m - 1 - 2 * e)); d0, e0 = MEASURED["yearly change of the proton's weight over the electron's, clocks, and its error (arXiv 2010.06620)"]; clock = abs(d0) + 2 * e0; grain = side["weightless share below one half, times radius over grain, mean of four"]
    fast = faster(z); slowing = H0 * YEAR * 1.5 * matter                                          # the rate of expansion falls by this part of itself each year, today
    out["measured"] = {"room for the electron's weight at the oldest light, two errors": room, "clocks, two errors, a year": clock, "space grown since the oldest light": (1 + z) ** 3, "space grown since the methanol lines": (1 + zm) ** 3, "expansion then over today's": fast, "expansion slows by, a year": slowing}
    for d in (5e-28, 5.5e-31, 8e-32, PLANCK):
        R = d / NEAR; offset = R / LAMBDA / (BEND * SURFACE); power = math.log(offset) / math.log(R * H0 / C); row = {"voxel radius": R, "share off by": offset}
        row["pot: amount for each unit of space the same to, oldest light"] = offset * room; row["pot: the same, methanol"] = offset * MEASURED["weight of the electron against the proton at redshift 0.89, changed by less than, two errors (arXiv 1412.7757)"]
        row["pile: power of the rate of expansion"] = power; row["pile: electron then over today"] = fast ** power; row["pile: changes a year"] = power * slowing; row["pile: that over what clocks allow"] = power * slowing / clock
        row["whole turns: exponent asked for, from c/R and from the surface speed over R"] = [math.log(LAMBDA / R), math.log(SURFACE * LAMBDA / R)]; row["mark in the sea's energy, over the natural hbar c / R^4"] = (R / LAMBDA) ** 4 * math.log(LAMBDA / R) / (8 * math.pi ** 2)
        row["half grain: electron over the measured one with a grain of the Planck length"] = BEND * SURFACE * grain * PLANCK / R * LAMBDA / R; row["half grain: grain that would give the measured weight"] = R * R / (BEND * SURFACE * grain * LAMBDA); out["by spacing"]["%.3g" % d] = row
    a = {"measured": ALPHA, "at the Z's level": 1 / MEASURED["strength of the charge at the Z's level, one over (Particle Data Group)"]}; most = out["by spacing"]["%.3g" % PLANCK]["whole turns: exponent asked for, from c/R and from the surface speed over R"][1]
    out["whole turns: least published, pi over 2 alpha; Maxwell's equations everywhere, pi over alpha"] = {k: [math.pi / 2 / v, math.pi / v] for k, v in a.items()}; out["whole turns: least published at the Z's level over the most asked for"] = math.pi / 2 / a["at the Z's level"] / most
    out["whole turns: on record, smallest loop on an even grid and one contact of the three-port net"] = [math.pi / 4 / ALPHA, 193.54]; out["the same over the most asked for"] = [x / most for x in out["whole turns: on record, smallest loop on an even grid and one contact of the three-port net"]]
    out["charge at which an electron would take on weight by itself, pi/3, over the measured"] = math.pi / 3 / ALPHA; out["slope of the sea's energy at the setting, v/a for each grain and unit of the dial"] = sea["voxel or gap, strength one half"]["slope at -0.13"]
    out["one family: electron, down quark, up quark turned the other way"] = 1 + 3 / 9 - 3 * 4 / 9; out["share off at the coarsest spacing, as the last steps had it"] = before["by spacing"]["5.0e-28"]["offset"]; json.dump(out, open(os.path.join(HERE, "paper.json"), "w"), indent=1); print(json.dumps(out, indent=1))


main()
