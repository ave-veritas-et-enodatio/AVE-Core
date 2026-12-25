"""All twelve lines, Q656 to Q667, from the saved outputs, with the arithmetic of Q664 and Q665. Writes lines.json.

Run after up_light.py, up_rest.py, up_fell.py and up_ordered.py. A second.
"""
import glob
import json

import numpy as np

import up_common as up

PI = np.pi
HC = 1.973269804e-7                 # eV m, Planck's constant over 2 pi times light's speed
SKY = 9.529e-109                    # m^3, what g times a voxel's space has to stay below (section 9EE)
PLANCK = 1.616255e-35


def read(pattern):
    rows = []
    for p in sorted(glob.glob(str(up.HERE / pattern))):
        rows += json.load(open(p))
    return rows


def beam(a):
    """Largest spread of the bend from voxel to voxel, times the voxel radius, that a beam of 94.5 GeV stored for 34 hours allows
    at spacing a (section 9AX, vary/va_limits.py)."""
    k, way = 94.5e9 / HC, 34 * 3600 * 2.998e8
    return np.sqrt(2 * PI / (a ** 3 * k ** 2 * way)) / 1.5 * a / 2


def shear(a):
    """Largest shear held from voxel to voxel, as a share of the pull (root of the sum of the squares of its entries): g = shear^2 / 3"""
    return np.sqrt(3 * SKY / a ** 3)


def band(x):
    x = np.asarray(x, float)
    return dict(low=float(x.min()), mean=float(x.mean()), high=float(x.max()))


out = {}
light = json.load(open(up.HERE / "light.json"))
L = light["summary"]
kinds = ["small", "middle", "large"]
out["Q656"] = {k: {q: L[k][q] for q in ("sheets", "voxels", "area_over_formula", "handles_over_formula", "bend_rms", "bend_rms_err", "bend_over_formula", "bend_for_the_band")} for k in kinds}
out["Q657"] = dict({k: {q: L[k][q] for q in ("spread", "g", "g_err", "g_low", "g_high", "g_steady")} for k in kinds}, power=L["power"], cube=L["cube"])

rest = {}
for kind in ("small", "middle"):
    rows = up.rest_rows(kind)
    whole = [r for r in rows if "rest" in r]
    good = [r for r in whole if r["through_itself"][0] <= 20 and r["same_handles"] and r["bend"] < .02]
    rest[kind] = good
    out["Q658 " + kind] = dict(tried=len(rows), in_one_piece=len(whole), passes_through_itself=[r["seed"] for r in whole if r["through_itself"][0] > 20],
                              left_out=[r["seed"] for r in whole if r not in good], first_go=sum(r.get("first_go", r)["bend"] < .01 and r["through_itself"][0] <= 20 for r in whole),
                              under_001=sum(r["bend"] < .01 and r["through_itself"][0] <= 20 for r in whole), kept=len(good), bends={r["seed"]: round(r["bend"], 4) for r in whole},
                              at_the_start=float(np.sqrt(np.mean([r["story"][0] ** 2 for r in good]))) if good else None,
                              lines=[r["through_itself"][0] for r in whole])
    if not good:
        continue
    N = np.array([r["voxels"] for r in good])
    # The speed along a side is the length of the table's column. The line compared it with the entry on the diagonal alone.
    table = [np.array(r["rest"]["pull"]) / r["rest"]["area"] for r in good]
    letter = np.array([np.array(r["top"]) / np.diag(T) for r, T in zip(good, table)])
    top = np.array([np.array(r["top"]) / np.linalg.norm(T, axis=0) for r, T in zip(good, table)])
    out["Q659 " + kind] = dict(worst_entry=max(r["rest"]["entry"] for r in good), store_over_pull_at_rest=band([r["rest"]["store_over_pull"] for r in good]),
                              top_over_diagonal=dict(low=float(letter.min()), high=float(letter.max()), sheets_off_by_over_002=int((abs(letter - 1) > .02).any(1).sum())),
                              top_over_column=dict(low=float(top.min()), high=float(top.max())),
                              store_over_pull_fallen=band([r["fell"]["store_over_pull"] for r in good]))
    a, b = np.array([r["fell"]["g"] for r in good]), np.array([r["rest"]["g"] for r in good])
    out["Q660 " + kind] = dict(fallen=float(a.mean()), rest=float(b.mean()), rest_err=float(b.std() / np.sqrt(len(b))), ratio=float(b.mean() / a.mean()), lowest=float(b.min()), highest=float(b.max()),
                              each=band(b / a), cube_over_planck=float((SKY / b.mean()) ** (1 / 3) / PLANCK))
    out["Q661 " + kind] = dict(rest=band([r["rest"]["along"] for r in good]), fallen=band([r["fell"]["along"] for r in good]))
    lev = np.array([np.array(r["levels"]) / r["first"] for r in good])                      # each stands for one above nought and one below
    raw = np.array([r["levels"] for r in good])
    out["Q662 " + kind] = dict(lowest_two=float(raw[:, :2].max()), third=band(lev[:, 2]), over_085=int((lev[:, 2] > .85).sum()), twelve=dict(low=float(lev[:, 2:14].min()), high=float(lev[:, 2:14].max())),
                              all_within_15=int(((lev[:, 2:14] > .85) & (lev[:, 2:14] < 1.15)).all(1).sum()), next_after=band(lev[:, 14]), sheets=len(good),
                              mean_of_twelve=band(lev[:, 2:14].mean(1)))
    # added after: how thick the fog is for the running electron, against light's. Voxels times the mean square stray of the twelve
    # longest waves' rates from their own mean; the stack of layers left out
    even = [r for r in good if r["rest"]["g"] < 1]
    stray = lambda v: float(np.var(v) / np.mean(v) ** 2)
    e = np.array([r["voxels"] * stray(np.array(r["levels"][2:14])) for r in even])
    l = np.array([r["voxels"] * stray(np.sqrt(r["rest"]["rates"])) for r in even])
    out["fog in flight, added after, " + kind] = dict(electron=float(e.mean()), electron_err=float(e.std() / np.sqrt(len(e))), light=float(l.mean()), light_err=float(l.std() / np.sqrt(len(l))),
                                                     ratio=float(e.mean() / l.mean()), g=float(np.mean([r["rest"]["g"] for r in even])), g_fallen=float(np.mean([r["fell"]["g"] for r in even])))

fell = read("fell_4_*.json")                                                             # waves up to 4 / R; the others are for checking
if fell:
    x = {r["seed"]: np.mean(r["levels"]) / abs(r["mean_bend"]) for r in fell}              # the two of the pair are alike but for the laying out
    more = {r["seed"]: np.mean(r["levels"]) / abs(r["mean_bend"]) for r in read("fell_5_*.json")}
    b, e = np.array([abs(r["mean_bend"]) for r in fell]), np.array([np.mean(r["levels"]) for r in fell])
    out["Q663"] = dict(ratio={str(s): round(v, 3) for s, v in sorted(x.items())}, within_30=sum(abs(v - 1) < .3 for v in x.values()), sheets=len(x), ratios=band(list(x.values())), pair_split=band([r["levels"][1] / r["levels"][0] - 1 for r in fell]),
                       off_by=float(np.sqrt(((e - b) ** 2).mean())), bend_itself=float(np.sqrt((b ** 2).mean())), with_waves_up_to_5={str(s): (round(x.get(s, 0), 3), round(v, 3)) for s, v in more.items()})
less = {k: [1 - np.trace(r["store"]) / np.trace(r["pull"]) for r in light["sheets"] if r["kind"] == k] for k in kinds}
out["Q659 as they fell, all 96"] = {k: dict(band(v), outside_4_to_15=int(sum(not .04 <= a <= .15 for a in v)), sheets=len(v)) for k, v in less.items()}
nb = {k: (L[k]["voxels_times_bend2"], L[k]["voxels_times_bend2_err"]) for k in kinds}
out["Q663 bend"] = dict(voxels_times_bend2=nb, factor=max(v[0] for v in nb.values()) / min(v[0] for v in nb.values()))

s = np.sqrt(np.average([v[0] for v in nb.values()], weights=[1 / v[1] ** 2 for v in nb.values()]))
at = 5e-28 * (beam(5e-28) / s) ** 2                                                      # allowed spread goes as spacing to the power -1/2
out["Q664"] = dict(spread_of_the_bend=float(s), allowed_at_5e28=float(beam(5e-28)), spacing=float(at), check=float(beam(at) / s))
out["Q665"] = dict(allowed={"5e-28": float(shear(5e-28)), "3.5e-29": float(shear(3.5e-29))},
                   frozen={k: float(np.sqrt(3 * L[k]["g_steady"] / L[k]["voxels"])) for k in kinds},
                   frozen_per_voxel={k: float(np.sqrt(3 * L[k]["g_steady"])) for k in kinds})
o = json.load(open(up.HERE / "ordered.json"))
out["Q666"] = [dict(direction=r["direction"], by=r["by"], bend=r["bend"], over_stretch=r["along_less_across"] / (r["by"] - 1)) for r in o["stretch"]]
out["Q667"] = [dict(kind=r["kind"], direction=r["direction"], second=r["second"]) for r in o["area"]]
out["end of the stretch, added after"] = o["end"]
up.save("lines.json", out)

if __name__ == "__main__":
    for k, v in out.items():
        print(k, json.dumps(v, default=float)[:1500])
