"""All of Q2736 to Q2746 in joules, meters and electron weights, from the stored sums. Writes out/limits.json."""
import json
import os
import sys

import numpy as np

np.set_printoptions(legacy="1.25")                                                          # plain numbers in the printout

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
sys.path.insert(0, os.path.join(HERE, "..", "strain"))
import st_limits as sl                                                                                        # noqa: E402

CUBE, E2 = sl.CUBE, sl.sb.E2
BEAT = sl.beat(CUBE)
REST = sl.ME * sl.EV                                                                       # the electron's weight as an energy, in joules
SMALL = REST / BEAT                                                                        # and in beats
ONE = 3 * sl.ALPHA / (2 * np.pi)                                                           # what one factor of 2.718 in distance adds, as a share of the weight


def load(*name):
    return json.load(open(os.path.join(*name)))


def main():
    even, own, st, lev, cell = (load(OUT, f + ".json") for f in ("even", "own", "stages", "level", "cell"))
    six = load(HERE, "..", "strain", "out", "limits.json")
    out = dict(beat=BEAT, rest_J=REST, rest_beats=SMALL, one_factor=ONE)
    print(f"at {CUBE} m a beat is {BEAT:.2f} J, the electron's weight {REST:.4e} J or {SMALL:.4e} beats")

    held = {"cubes": E2 * even["held"], "bubbles": [b["field_beats"] for b in six["bubbles"].values()], "differs": [b["differs"] for b in six["bubbles"].values()]}
    out["held"] = dict(J=[held["cubes"] * BEAT, max(held["bubbles"]) * BEAT], weights=[held["cubes"] / SMALL, max(held["bubbles"]) / SMALL], differs=held["differs"], at_1_over_114=[held["cubes"] * BEAT * 137.036 / 114, max(held["bubbles"]) * BEAT * 137.036 / 114])
    print("held count:", out["held"])
    foam = [g for g in own if g["kind"] == "bubbles"]
    f_c, f_b = E2 * even["flicker"][1]["field"], np.mean([g["plain hop"]["field"] for g in foam])
    out["flicker"] = dict(cubes_J=f_c * BEAT, bubbles_J=float(f_b * BEAT), square=float(np.mean([g["plain hop"]["square"][0] for g in foam])), own_part_J=held["cubes"] * BEAT)
    print("flicker:", out["flicker"])
    x = even["no exclusion"]["weight"]
    out["no exclusion"] = dict(beats=x, J=x * BEAT, weights=x / SMALL)
    print("no exclusion:", out["no exclusion"])
    tie = E2 * sum(even["row"]["1"])
    big = cell["table"]["9"]["weight"]
    out["tie"] = dict(cubes_J=tie * BEAT, bubbles64_J=st["table"][0]["weight"]["mean"] * BEAT, endless_patterns_J=big * BEAT, weights=[tie / SMALL, big / SMALL])
    print("rule 2's tie:", out["tie"])

    tot = {int(k): E2 * sum(v) for k, v in even["row"].items()}
    first = min(k for k, v in tot.items() if v < SMALL)
    hundredth = min(k for k, v in tot.items() if v < SMALL / 100)
    out["row"] = dict(first_under=first, there=tot[first] / SMALL, before=tot[first - 1] / SMALL, under_a_hundredth=hundredth, wanted_dB=20 * np.log10(tie / SMALL))
    print("row on cubes:", out["row"])
    tr = {int(k): E2 * sum(v) for k, v in even["trial"].items()}
    slope = 20 * np.log10(tr[20] / tr[28]) / 8
    out["trial"] = dict(at_28=tr[28], J=tr[28] * BEAT, weights=tr[28] / SMALL, dB_a_place=slope, places_wanted=28 + 20 * np.log10(tr[28] / SMALL) / slope)
    print("the trial's two-way row:", out["trial"])
    t = {(r["n"], r["N"]): r for r in st["table"]}
    a, b = t[64, 10], t[64, 12]
    dm, du = 10 * np.log10(a["weight"]["mean"] / b["weight"]["mean"]), 10 * np.log10(a["weight"]["a_voxel"] / b["weight"]["a_voxel"])
    harmless = six["fog"]["alike_needed"][0]
    out["bubbles"] = dict(last=[b["weight"]["mean"], b["weight"]["a_voxel"]], dB=[dm, du], harmless=harmless, stages=[12 + 20 * np.log10(b["weight"]["mean"] / SMALL) / d for d in (dm, 6.0)], stages_uneven=12 + 20 * np.log10(b["weight"]["a_voxel"] / harmless) / du)
    print("bubbles, carried on beyond 12 stages:", out["bubbles"])

    e = np.log(sl.LAM / CUBE)
    left = [r for r in even["left"] if r["N"] == 16]
    c = left[-1]["const"]
    s0, m0 = left[-1]["steady"], left[-1]["moving"]
    more = e - np.log(1 / left[-1]["m"])
    steady, moving = s0 + more * ONE * 2 / 3, m0 + more * ONE / 3
    share = ONE * (e + c)
    out["left"] = dict(factors=e, const=c, share=share, sum_of_parts=steady + moving, J=share * REST, steady_share=steady / (steady + moving), own_voxel=left[-1]["own"], own_J=left[-1]["own"] * REST, plain=ONE * e, by_stages={r["N"]: r["const"] for r in even["left"] if r["m"] == 0.001})
    inv = lambda l: np.where(l < 12.09, 137.036 - 9.086 * l / 12.09, 127.95 - 0.5835 * (l - 12.09))          # light's strength as measured up to the Z, carried on from there
    l = np.linspace(0, e, 20001)
    al = 1 / inv(l)
    out["left"]["with light's strength growing"] = float(3 / 2 / np.pi * (((al[1:] + al[:-1]) / 2 * np.diff(l)).sum() + c * al[-1]))
    print("what is left:", out["left"])

    # the push on the level, and how far fast electrons get
    S = dict(boxes=[lev[k]["level"]["a_voxel"] for k in ("64", "125", "216")], endless=cell["table"]["9"]["a_voxel"], longest_waves=[r["level"]["longest_waves"] for k, r in six["fog"]["weight_and_level"].items() if k.endswith("r=1")])
    lo, hi = min(S["endless"], *S["boxes"]), max(*S["boxes"], *S["longest_waves"])
    way = lambda s, k, cube: 2 * np.pi / (s ** 2 * k ** 2 * cube)
    klep = 98e9 / sl.HBARC
    out["level"] = dict(S, range=[lo, hi], way_crab=[way(s, sl.K0, CUBE) for s in (hi, lo)], way_planck=[way(s, sl.K0, sl.PLANCK) for s in (hi, lo)], way_lep=[way(s, klep, CUBE) for s in (hi, lo)], size=[2 * np.pi / (s ** 2 * sl.K0 ** 2 * sl.TURN) for s in (hi, lo)], J=[lo * BEAT, hi * BEAT], turn=sl.TURN)
    print("push on the level:", out["level"])
    json.dump(out, open(os.path.join(OUT, "limits.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
