"""Test 16: every payer fitted to galaxies, early sky and one supernova set at a time (Q2774, Q2776, Q2777, Q2780, Q2781).
Chi squared is given against a steady level on the same data: a minus means better than steady."""
import json
import math
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hz_payers import CELL, D, N, Flow, Holes, Horizon, Leaves, drawn, highest, np, pace, stars_md, stars_mf      # noqa: E402

FLOWS = {"light, from outside": (4, "outside"), "slow, from outside": (3, "outside"), "light, out of matter": (4, "matter"), "slow, out of matter": (3, "matter")}
RHO1 = 2.77536627e11                                                 # critical density for h = 1, suns per cubic megaparsec
YR = 9.77792e9                                                       # 1/H for h = 1, in years


def bg(p):
    h2 = p[0] ** 2
    return (p[1] + D.ONU0) / h2, (D.OG + 2 * D.ONU) / h2, (h2 - p[1] - D.OREST) / h2


def one(sn):
    sky = D.Sky(sn, True)
    st = sky.best("steady")
    two = sky.best("two", (-0.8, -0.6))
    out = {"steady": st["chi2"], "p": [float(x) for x in st["p"]], "two": two["chi2"] - st["chi2"], "matter": D.matter(st["p"]), "h": float(st["p"][0]), "flows": {}, "drift": {}}
    for nm, (n, born) in FLOWS.items():
        for zs in (0.1, 0.2, 0.3, 0.5, 1.0, 2.0):
            b, up, p = highest(sky, Flow(zs, n, born), st, top=0.95 if born == "outside" else 0.6)
            out["flows"][f"{nm} | {zs}"] = {"best": float(b["dials"][0]), "gain": st["chi2"] - b["chi2"], "at most": float(up), "p there": [float(x) for x in p]}
        best = None
        if (n, born) != (3, "matter"):                               # that one is test 13's sudden change of cost
            for zs in np.concatenate([np.arange(0.04, 0.4, 0.02), np.arange(0.4, 1.0, 0.04), np.arange(1.0, 2.31, 0.1)]):
                mk = Flow(float(zs), n, born)
                b = sky.best(mk, (0.03,), low=[0.0], high=[0.95 if born == "outside" else 0.6])
                if best is None or b["chi2"] < best[0]["chi2"]:
                    best = (b, float(zs), mk)
            b, zs, mk = best
            om, orad, ol = bg(b["p"])
            f = float(b["dials"][0])
            out["drift"][nm] = {"gain": st["chi2"] - b["chi2"], "behind two": b["chi2"] - two["chi2"], "zs": zs, "share": f, "stroke": float(mk.stroke(f, om, ol)), "p": [float(x) for x in b["p"]],
                                "level": [float(x) for x in mk.level((f,), 1 / (1 + np.array([(1 + zs) * math.exp(-CELL) - 1, 0.2, 0.0])), om, orad, ol) / ol]}
    b, up, pl = highest(sky, Leaves(), st, top=0.9, first=0.01)
    om, orad, ol = bg(b["p"])

    def cover(f):
        g, u, M, start = Leaves().books(f, om, orad, ol)
        return {"share": f, "covers": float(f * (om - M[-1]) * g[-1] / u[-1]), "begins": math.exp(-start) - 1, "of all matter": float(M[-1] / om)}
    out["leaves"] = {"gain": st["chi2"] - b["chi2"], "best": cover(float(b["dials"][0])) if b["dials"][0] > 1e-4 else None, "at most": cover(up),
                     "p there": [float(x) for x in pl]}
    out["holes"] = {}
    for nm, stars in (("Madau and Dickinson", stars_md), ("Madau and Fragos", stars_mf)):
        mk = Holes(stars)
        b = sky.best(mk)
        om, orad, ol = bg(b["p"])
        u, M, k = mk.books(om, orad, ol)
        made = float(np.trapezoid(mk.made / pace(om, orad, ol, None), N)) * YR / b["p"][0]       # suns per cubic megaparsec, all stars ever made
        ate = float(M[-1]) * RHO1 * b["p"][0] ** 2
        out["holes"][nm] = {"against steady": b["chi2"] - st["chi2"], "p": [float(x) for x in b["p"]], "level at .5, 1, 2": [float(x) for x in drawn(u, 1 / (1 + np.array([0.5, 1.0, 2.0])), 0.0) / u[-1]],
                            "h": float(b["p"][0]), "matter": float(om - M[-1]), "of all atoms": float(M[-1] / (b["p"][2] / b["p"][0] ** 2)), "for each sun of stars": ate / made,
                            "weigh, suns per Mpc3": float(u[-1]) * RHO1 * b["p"][0] ** 2, "stars ever made": made}
    ev = sky.best(Horizon("event"), (0.7,), low=[0.2], high=[3.0])
    om, orad, ol = bg(ev["p"])
    c = float(ev["dials"][0])
    z = np.array([0.5, 1.0, 2.0])
    out["event"] = {"against steady": ev["chi2"] - st["chi2"], "p": [float(x) for x in ev["p"]], "dial": c, "w today": -1 / 3 - 2 / (3 * c) * math.sqrt(ol), "h": float(ev["p"][0]),
                    "level at .5, 1, 2": [float(x) for x in Horizon("event").level((c,), 1 / (1 + z), om, orad, ol) / ol]}
    fa = sky.best(Horizon("farthest"), (5.0,), low=[0.2], high=[1e4], most=40)
    out["farthest"] = {"against steady": fa["chi2"] - st["chi2"], "dial": float(fa["dials"][0])}
    re = sky.best(Horizon("recede"))
    bare = D.Sky(sn, False)
    st0, fa0, re0 = bare.best("steady"), bare.best(Horizon("farthest"), (5.0,), low=[0.2], high=[1e4], most=40), bare.best(Horizon("recede"))
    ev0 = bare.best(Horizon("event"), (0.7,), low=[0.2], high=[3.0])
    out["recede"] = {"against steady": re["chi2"] - st["chi2"]}
    out["without the early sky"] = {"event": ev0["chi2"] - st0["chi2"], "event dial": float(ev0["dials"][0]), "farthest": fa0["chi2"] - st0["chi2"], "recede": re0["chi2"] - st0["chi2"]}
    return str(sn), out


if __name__ == "__main__":
    with Pool(4) as pool:
        res = dict(pool.map(one, [None] + D.NEW, chunksize=1))
    json.dump(res, open(os.path.join(HERE, "out", "fits.json"), "w"), indent=1)
    names = list(res)
    print("chi squared of a steady level:", ", ".join(f"{k} {res[k]['steady']:.2f}" for k in names), "| two numbers gain", ", ".join(f"{-res[k]['two']:.2f}" for k in names))
    print("\nMOST THAT A FLOW MAY PAY, in per cent of dark energy's bill since it set in, at two sigma (best share and its gain in brackets)")
    print(f"{'':30s}" + "".join(f"{k:>24s}" for k in names))
    for key in res["None"]["flows"]:
        print(f"{key:30s}" + "".join(f"{100 * res[k]['flows'][key]['at most']:9.2f} ({100 * res[k]['flows'][key]['best']:5.2f}, {res[k]['flows'][key]['gain']:4.2f})" for k in names))
    print("\nIF THE DRIFT IS REAL: a flow with two dials, its share and when it set in")
    for nm in res["None"]["drift"]:
        for k in names:
            d = res[k]["drift"][nm]
            print(f"  {nm:22s} {k:12s} gain {d['gain']:5.2f}, behind the two numbers {d['behind two']:5.2f}; set in at redshift {d['zs']:.2f}, pays {100 * d['share']:.1f} %, takes {100 * d['stroke']:.1f} % of all matter then; "
                  f"level just after {d['level'][0]:.3f}, at redshift .2 {d['level'][1]:.3f}")
    print("\nMATTER THAT RECEDES OVER THE EVENT HORIZON TURNS INTO LEVEL")
    for k in names:
        d = res[k]["leaves"]
        bst = d["best"]
        print(f"  {k:12s} gain {d['gain']:.2f}" + (f" with {100 * bst['share']:.2f} % of it (covers {100 * bst['covers']:.2f} % of the bill)" if bst else " at nought") +
              f"; at most {100 * d['at most']['share']:.2f} %, covers {100 * d['at most']['covers']:.2f} % of the bill today, begins at redshift {d['at most']['begins']:.1f}, takes {100 * d['at most']['of all matter']:.1f} % of all matter")
    print("\nHOLES WHOSE INSIDE PULLS, no dial")
    for nm in res["None"]["holes"]:
        for k in names:
            d = res[k]["holes"][nm]
            print(f"  {nm:20s} {k:12s} against steady {d['against steady']:+.2f}; level at redshift .5, 1, 2: " + ", ".join(f"{100 * x:.1f}" for x in d["level at .5, 1, 2"]) +
                  f" %; took {100 * d['of all atoms']:.0f} % of all atoms, {d['for each sun of stars']:.2f} suns for each sun of stars; weigh {d['weigh, suns per Mpc3']:.3g} suns per Mpc3; stars ever made {d['stars ever made']:.3g}")
    print("\nTHE HORIZON SETS THE LEVEL, chi squared against steady (plus is worse)")
    for k in names:
        d, w = res[k], res[k]["without the early sky"]
        print(f"  {k:12s} event horizon {d['event']['against steady']:+.1f} (dial {d['event']['dial']:.3f}, w today {d['event']['w today']:.2f}, h {d['event']['h']:.3f}, level at .5, 1, 2: " +
              ", ".join(f"{x:.2f}" for x in d["event"]["level at .5, 1, 2"]) + f"); farthest light {d['farthest']['against steady']:+.0f}; light's speed {d['recede']['against steady']:+.0f}"
              f" | without the early sky {w['event']:+.1f} (dial {w['event dial']:.2f}), {w['farthest']:+.0f}, {w['recede']:+.0f}")
