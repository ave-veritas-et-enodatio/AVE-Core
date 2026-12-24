"""Added after the lines were worked: the same questions with one voxel's own store changed instead of a port, on the net whose ports balance the store. Usage: store_place.py <out json>"""
import sys, json; OUTF = sys.argv[1]; sys.argv = ["x", "none", "none"]; exec(open(__file__.replace("store_place.py", "place_tests.py")).read().split('if part == "charge"')[0]); r = {}
for s in (1., 1.5, 3.):
    h0 = hops(s); c = 4 * s / 3; row = {}
    for R, N in ((.2, 28), (.1, 32), (.05, 40)):
        ks, w = crowded(N, 1 - min(.5, max(.03, .3 * R / c))); W, U = np.linalg.eigh(matrix(h0, 4 + R, ks)); at = {}
        for t in (0., .5, .999): mu = np.linalg.eigvals(green(ks, w, W, U, [np.zeros(3)], R * t) @ np.diag([1., 1, -1, -1])); at[t] = sorted(float(1 / m.real) for m in mu)
        row[str(R)] = {str(t): v for t, v in at.items()}
    lo = row["0.05"]["0.999"]; row["store_change_that_holds_a_level"] = row["0.05"]["0.0"][0]; row["window_width_over_leftover"] = {R: (max(row[R]["0.999"]) - min(row[R]["0.999"])) / float(R) for R in ("0.2", "0.1", "0.05")}; ks, w = crowded(28, .85); W, U = np.linalg.eigh(matrix(h0, 4.05, ks)); gx, gw = np.polynomial.legendre.leggauss(36); om = np.tan(np.pi / 4 * (gx + 1)) * 3; ow = gw * np.pi / 4 * 3 / np.cos(np.pi / 4 * (gx + 1)) ** 2; dM = row["store_change_that_holds_a_level"]; tot = lin = 0.
    for o, v in zip(om, ow): g = green(ks, w, W, U, [np.zeros(3)], 1j * o) @ np.diag([1., 1, -1, -1]); tot -= v / np.pi * np.log(abs(np.linalg.det(np.eye(4) - dM * g))); lin += v / np.pi * np.trace(g).real
    row["sea_change"] = float(tot); row["after_the_steady_pull"] = float(tot - dM * lin); r[str(s)] = row
json.dump(r, open(OUTF, "w"), indent=1); print(json.dumps(r, indent=0))
