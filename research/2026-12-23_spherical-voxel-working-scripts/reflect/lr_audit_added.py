"""Second ways to the added results on the prestrain and on the builds."""
from lr_build_added import *


def softest_by_energy(rule, h=.02):
    """The softest pattern of a build, found from the pushes (lr_build_added.py): what does it cost by energies alone?"""
    f, T, lo, v = softest(rule, pattern=True); s = h * math.sqrt(len(v)); e0 = f.hum(np.zeros(f.nw), np.zeros(f.ns), T)
    return [lo, sum(f.hum(*shift(f, rule, x * v, x * v), T) - e0 for x in (s, -s)) / s ** 2]


if __name__ == "__main__":
    cross, got = json.load(open(os.path.join(OUT, "cross.json"))), json.load(open(os.path.join(OUT, "build_added.json")))["even push"]; res = {}
    for k, M in ((0., 16), (.1, 16), (1., 16), (1., 24)):
        Ag, As, X = cross["foam, %d voxel layers" % M]["stiffness of the delay, of the ohms, mixed term, per voxel"]; w, s = got["k = %+.1f, %d layers, eased on both" % (k, M)]["rise at the top against far away, walls and seams"]
        res["walls less seams over the mean rise, k = %+.1f, %d layers: from the small nets' stiffnesses, from the search downhill" % (k, M)] = [2 * X / (As + k * Ag), 2 * (w - s) / (w + s)]
    for rule in ("gap", "voxel"): res["%s build, softest pattern: second derivative from the pushes, from energies alone" % rule] = softest_by_energy(rule)
    save("audit_added", res)
