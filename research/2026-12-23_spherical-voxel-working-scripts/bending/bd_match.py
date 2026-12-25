"""Q1447, Q1448, Q1450, Q1451: the two shares side by side, for each evenness and for each tick, and what is left for gravity's waves.
Puts together what bd_bend.py, bd_slide.py and bd_ticks.py have saved. Writes out/match.json."""
import json
import os

import bd_lib as bd
import numpy as np

C, G, HBAR = 299792458.0, 6.6743e-11, 1.054571817e-34
D = lambda name: json.load(open(f"{bd.OUT}/{name}.json"))
ALLOWED = 6e-15                                                              # sliding less bending, twice the slowest the merger of 2017 lets the waves be
out = dict(evenness=[], ticks=[], sizes=[])


def over(x, dx, y, dy):
    return x / y, abs(x / y) * np.hypot(dx / x, dy / y)


for name, a in (("thrown", 0.8), ("stirred_0.6", 0.6), ("stirred_0.8", 0.8), ("stirred_0.9", 0.9), ("stirred_0.95", 0.95)):
    if not (os.path.exists(f"{bd.OUT}/bend_{name}.json") and os.path.exists(f"{bd.OUT}/slide_{name}.json")):
        continue
    f, s = D("bend_" + name)["fits"], D("slide_" + name)["125"]["cut 0.2"]
    w, p, n = f["noise, whole lines"], f["noise, tick 0.0"], f["blocks a voxel"]
    r, dr = over(-w["slope"], w["slope_error"], s["cost"], s["error"])
    rp, drp = over(-p["slope"], p["slope_error"], s["cost"], s["error"])
    out["evenness"].append(dict(name=name, a=a, sliding=s["cost"], sliding_error=s["error"], on_small_walls=s["on_small_walls"] / s["cost"], bending=-w["slope"], bending_error=w["slope_error"],
                                bending_plain=-p["slope"], bending_plain_error=p["slope_error"], ratio=r, ratio_error=dr, ratio_plain=rp, ratio_plain_error=drp,
                                contacts=2 * (n["flat"] + 1), contacts_lost=-2 * n["slope"], noise=w["flat"], noise_plain=p["flat"], chi=[w["chi"], p["chi"], n["chi"]]))
    print(f"{name:13s} sliding {s['cost']:.3f}({s['error']:.3f}), bending {-w['slope']:.3f}({w['slope_error']:.3f}) with whole lines, {-p['slope']:.3f}({p['slope_error']:.3f}) plain; "
          f"ratio {r:.2f}({dr:.2f}), {rp:.2f}({drp:.2f}); on small walls {s['on_small_walls']/s['cost']:.2f}; contacts {2*(n['flat']+1):.2f}, lost {-2*n['slope']:.2f}")

f, add, sl = D("bend_thrown")["fits"], D("ticks_noise"), D("ticks_foams")
for T in ("0.0", "0.25", "0.5", "1.0", "1.5", "2.0"):
    p = f["noise, tick " + T]
    if T == "0.0":
        w = f["noise, whole lines"]
        bend, err = -w["slope"], w["slope_error"]
    else:
        bend, err = -(p["slope"] + add[T]["slope"]), float(np.hypot(p["slope_error"], add[T]["slope_error"]))
    r, dr = over(bend, err, sl[T]["sliding"], sl[T]["error"])
    out["ticks"].append(dict(tick=float(T), bending=bend, bending_error=err, bending_plain=-p["slope"], sliding=sl[T]["sliding"], sliding_error=sl[T]["error"], ratio=r, ratio_error=dr))
    print(f"tick {T}: bending {bend:.3f}({err:.3f}), sliding {sl[T]['sliding']:.3f}({sl[T]['error']:.3f}), ratio {r:.2f}({dr:.2f})")
t = [q["tick"] for q in out["ticks"]]
r = [np.log(q["ratio"]) for q in out["ticks"]]
out["tick_at_match"] = float(np.interp(0, r, t))
e = out["evenness"][0]
year = 3.15576e7
for s in (3.5e-29, 1e-31, 2e-32, bd.PLANCK):
    share = 16 * np.pi * (bd.PLANCK / s) ** 2
    lag = [share * (e["sliding"] - b) / 2 for b in (e["bending"], e["bending_plain"], 0)]
    out["sizes"].append(dict(s=s, beat=HBAR * C / s, share=share, lag=lag, over=[q / (ALLOWED / 2) for q in lag], match=e["sliding"] * share / ALLOWED,
                             late_hours=[q * 40e6 * 3.0857e16 / C / 3600 for q in lag]))
    print(f"{s:.3g} m: lag {lag[0]:.3g} or {lag[1]:.3g} ({lag[2]:.3g} without bending), {lag[0]/3e-15:.3g} or {lag[1]/3e-15:.3g} times what is allowed; a match has to be right to 1 in {out['sizes'][-1]['match']:.2g}")
print("tick at which the two are equal on foams as they fell:", round(out["tick_at_match"], 3))
json.dump(out, open(f"{bd.OUT}/match.json", "w"), indent=1)
