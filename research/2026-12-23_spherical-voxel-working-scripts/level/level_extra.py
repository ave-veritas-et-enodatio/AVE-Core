"""Added after the tests of the level step were worked: how soft our net is inside the slope Cassini allows.

Usage: level_extra.py <folder holding cp_bloch.py> <folder holding level_tests.py> <out json>
Eigenvalues of fixed matrices only.
"""
import sys, json, math, io, contextlib
sys.argv, args = [sys.argv[0], sys.argv[1], "/dev/null"], sys.argv
sys.path.insert(0, args[2])
with contextlib.redirect_stdout(io.StringIO()):
    import level_tests as lt
out = {"srs": []}
for x in (2.5e-5, 1e-3, 1e-2):
    g = lt.grid_count(lt.SRS, x); m = lt.moduli(lt.SRS, x)
    out["srs"].append(dict(x=x, smallest=g["smallest"], failing=g["failing"], smallest_over_x=g["smallest"] / x,
                           B11=m["B11"], B44=m["B44"], B11_over_x=m["B11"] / x, speed_ratio=math.sqrt(max(m["B11"], 0) / m["B44"])))
out["fcc_x0"] = lt.moduli(lt.FCC, 0.0)
json.dump(out, open(args[3], "w"), indent=1, default=float)
for r in out["srs"]:
    print("srs x=%.1e smallest %.4e (over x %.5f) failing %d | B11 %.4e (over x %.5f) B44 %.6f push-pull speed over sideways %.5f" % (
        r["x"], r["smallest"], r["smallest_over_x"], r["failing"], r["B11"], r["B11_over_x"], r["B44"], r["speed_ratio"]))
