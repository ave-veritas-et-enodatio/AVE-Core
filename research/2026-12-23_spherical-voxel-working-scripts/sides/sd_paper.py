"""The arithmetic behind lines Q517 and Q518 and the figures reported beside them. SI units unless a name says otherwise. Writes paper.json here.
Usage: sd_paper.py          (needs the light_*, exact_*, parting_*, sea, middle_*, gather_28 files and ../pressure/paper.json)"""
import glob, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); HBAR, C, ME, EV, MPC, ALPHA = 1.054571817e-34, 299792458.0, 9.1093837015e-31, 1.602176634e-19, 3.0857e22, 1 / 137.035999
MEASURED = {"burst GRB 140206A: lowest and highest energy, eV; redshift; polarized by more than, at 90 per cent and at 68 per cent (arXiv 1408.4121)": (200e3, 400e3, 2.739, .28, .48),
            "expansion today, km/s/Mpc, and share of matter, as such papers take them": (70., .3),
            "electron's electric dipole under, e cm, at 90 per cent (arXiv 2212.11841)": 4.1e-30}
NEAR = {"four": math.sqrt(3), "three": math.sqrt(2)}                                             # distance between neighboring voxels over radius


def load(name): return json.load(open(os.path.join(HERE, name + ".json")))


def way(z, power):
    """The integral of c (1 + z)^power / H."""
    h, m = MEASURED["expansion today, km/s/Mpc, and share of matter, as such papers take them"]; x, w = np.polynomial.legendre.leggauss(60); y = (x + 1) / 2 * z; return float((w * z / 2 * (1 + y) ** power / np.sqrt(m * (1 + y) ** 3 + 1 - m)).sum() * C / (h * 1e3 / MPC))


def main():
    low, high, z, p90, p68 = MEASURED["burst GRB 140206A: lowest and highest energy, eV; redshift; polarized by more than, at 90 per cent and at 68 per cent (arXiv 1408.4121)"]; k1, k2 = low * EV / HBAR / C, high * EV / HBAR / C; H = ME * C / HBAR / 1.5; before = json.load(open(os.path.join(HERE, "..", "pressure", "paper.json")))["by spacing"]; out = {"bend": H, "wave numbers of the burst's light today, per m": [k1, k2]}

    # the hand of the three-port net: offset times (kR)^3 times G. Offset = bend times R over its slope with share, from the films themselves
    G, slope, table = {}, [], {}
    for f in sorted(glob.glob(os.path.join(HERE, "light_*_20_*_0.15_0.3.json"))):
        q = json.load(open(f)); o = .5 - q["share"]
        for k, v in q["waves"].items():
            d = "".join(str(int(x)) for x in q["direction"]); key = "%s %.2f %s %s" % (q["net"], round(q["share"], 2), d, k); table[key] = {"hand": v["hand"], "over offset and wave number times R": v["hand"] / o / float(k), "over offset and its cube": v["hand"] / o / float(k) ** 3}
        if q["net"] == "three": slope.append(q["bend"] / o)
    for d in ("100", "110", "111"): G[d] = table["three 0.45 %s 0.3" % d]["over offset and its cube"]
    out["hand on the finer covering"] = table; out["three ports: hand over offset and the cube of wave number times R, small offset"] = G; out["bend times R for each unit of offset, three ports"] = float(np.mean(slope))
    L3 = way(z, 3); most = max(abs(v) for v in G.values())                                       # plane turned: half the hand times wave number times way; one quarter turn across the band
    R = (math.pi * out["bend times R for each unit of offset, three ports"] / (most * H * (k2 ** 4 - k1 ** 4) * L3)) ** .25; out["burst, hand"] = {"way weighted with (1+z)^3, m": L3, "radius under": R, "neighbors under": R * NEAR["three"], "turn across the band at 5e-28 m, rad": .5 * most * H * (5e-28 / NEAR["three"]) ** 4 / out["bend times R for each unit of offset, three ports"] * (k2 ** 4 - k1 ** 4) * L3}

    # the parting of the balanced nets: c (kR)^2
    e = load("exact_6_5.5_8_face_0.3_0.6")["rows"]; c = {"four, exact film, 0.3": e[0]["over the square of wave number times R"], "four, exact film, 0.6": e[1]["over the square of wave number times R"], "four, theory, slow waves": load("parting_covering_four_28")["c"], "three, theory, slow waves": load("parting_covering_three_20")["c"]}
    spread = load("parting_ways"); L2 = way(z, 2); row = {"way weighted with (1+z)^2, m": L2}
    for net in ("four", "three"):
        r = math.sqrt(2 * math.pi / (c[net + ", theory, slow waves"] * (k2 ** 3 - k1 ** 3) * L2)) * NEAR[net]; row[net] = {"neighbors under, burst along a face diagonal": r, "if it came along the middle one of all directions": r / math.sqrt(spread["half of all directions have more than"]), "nine directions in ten put them under": r / math.sqrt(spread["nine in ten have more than"])}
    # washed out in full, light keeps the part along the net's own two directions: |cos 2 psi| of what it set out with
    keep = {}
    for start in (1., .75):
        for name, p in (("90", p90), ("68", p68)): keep["set out %.2f, seen more than %.2f" % (start, p)] = 2 / math.pi * math.acos(min(1, p / start))
    out["strength of the parting"] = c; out["burst, parting"] = row; out["share of all ways of lying that still show the burst's polarization after washing out in full"] = keep; out["bursts needed before all of them lying well is less likely than one in ten"] = math.log(.1) / math.log(keep["set out 0.75, seen more than 0.28"])

    # the grain that the weight would ask for; the two seas; the store; the dipole
    grain = float(np.mean([abs(load(f)["offset times radius over grain"]) for f in ("middle_10", "middle_14", "middle_20", "gather_28")])); out["weightless share below one half, times radius over grain, mean of four"] = grain; sea = load("sea")["0.5"]["turned less plain"]; out["by spacing"] = {}
    for d in ("5.0e-28", "5.5e-31"):
        b = before[d]; R = b["radius"]; a = b["offset"] * R / grain; row = {"radius": R, "offset the weight asks for": b["offset"], "grain if nothing else made the offset, m": a, "grains in a voxel radius then": R / a, "the same over the Planck length": a / 1.616255e-35, "push needed over natural, natural stiffness": b["push over natural"]}
        for n in (1, 14): row["push of the two seas over the push needed, %d grains in a radius" % n] = sea * n ** 4 / b["push over natural"]    # surface speed taken as v, which the medium gives to half a per cent
        row["store on the two sides unlike by, for the whole weight"] = ME * C * R / HBAR / ALPHA; row["electric dipole from an outward moment, e cm"] = R * 100 * ME * C * R / HBAR; row["that dipole under the measured limit by"] = MEASURED["electron's electric dipole under, e cm, at 90 per cent (arXiv 2212.11841)"] / row["electric dipole from an outward moment, e cm"]; out["by spacing"][d] = row
    out["surface speed over v in the two-state medium, 14 grains"] = 1.5 * float(np.mean(load("gather_28")["top speed"])); json.dump(out, open(os.path.join(HERE, "paper.json"), "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "hand on the finer covering"}, indent=1))


main()
