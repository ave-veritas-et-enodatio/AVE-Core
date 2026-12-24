"""Fixed lines Q32, Q33 and Q34: a knot laid on diamond, what it costs at each size and whether a charge feels it; a closed line.
Usage: align_knots.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> size | charge | line
Static sums over fixed arrangements and levels of fixed matrices. Nothing is stepped in time or relaxed."""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "align_defs.py")).read(), "align_defs", "exec"), globals())
PART = sys.argv[6]; CEN = {"a voxel": np.zeros(3), "a contact": 0.5 * dia.nb[0][0][2], "a point of no symmetry": np.array([0.31, 0.17, 0.23]), "a cell": np.array([1.0, 1, 1]) * 2 / np.sqrt(3) / 1.0}
def cost(q, con): c = np.abs((q[con[:, 0]] * q[con[:, 1]]).sum(1)); c = np.minimum(c, 1); return 2 * (1 - c * c), 2 * np.degrees(np.arccos(c))
if PART == "size":
    RAD = 26.0; X, kind, RR, con = ball(RAD + 1.6); rows = []
    for nm_, cen in CEN.items():
        Y = X - cen; mid = np.linalg.norm(0.5 * (Y[con[:, 0]] + Y[con[:, 1]]), axis=1) <= RAD
        for pq in ((1, 1), (2, 3)):
            for L in ([8, 7, 6, 5, 4.5, 4.25, 4, 3.75, 3.5, 3.25, 3, 2.75, 2.5] if pq == (1, 1) else [16, 14, 12, 10, 9, 8, 7, 6]):
                e, t = cost(knot(Y, L, *pq), con[mid]); full = 2 * A_ * {(1, 1): 12 * np.pi ** 2}.get(pq, np.nan) * L
                tail = 2 * A_ * 48 * np.pi * L * L * (np.pi / (4 * L) - 0.5 * (np.arctan(RAD / L) / L - RAD / (RAD ** 2 + L * L))) if pq == (1, 1) else 0.0
                rows.append(dict(centre=nm_, knot=str(pq), size=L, energy=float(e.sum() + tail), smooth=float(full), largest_misturn=float(t.max())))
    r = [x for x in rows if x["knot"] == "(1, 1)"]; slip = {}; mono = True; below = True
    for nm_ in CEN:
        s_ = [x for x in r if x["centre"] == nm_]; lo, hi = 2.0, 8.0; Y = X - CEN[nm_]
        for _ in range(30):
            m = (lo + hi) / 2; lo, hi = (lo, m) if cost(knot(Y, m), con)[1].max() < 60 else (m, hi)
        slip[nm_] = hi; use = [x for x in s_ if x["size"] >= hi]; mono &= all(a["energy"] > b["energy"] for a, b in zip(use, use[1:])); below &= all(x["energy"] < x["smooth"] for x in use)
    res["Q32"] = dict(voxels=len(X), rows=rows, first_slip_at_size=slip, falls_all_the_way=bool(mono), below_the_smooth_formula=bool(below), holds=bool(mono and below and all(3 <= v <= 5 for v in slip.values()))); log("Q32", {k: v for k, v in res["Q32"].items() if k != "rows"}); [log(x) for x in r if x["centre"] == "a point of no symmetry"]
if PART == "charge":
    X, kind, RR, con = ball(6.6, CEN["a point of no symmetry"]); F0 = frames(kind, RR); n = len(X)
    def levels(q, rip):
        F = F0 @ q_rot(q); U, t = lifts(F[con[:, 1]] @ np.swapaxes(F[con[:, 0]], 1, 2)); H = np.zeros((n, 2, n, 2), complex); H[con[:, 1], :, con[:, 0], :] = U; H = H.reshape(2 * n, 2 * n); H = H + H.conj().T + np.diag(np.repeat(rip * (1 - 2.0 * kind), 2)); return np.linalg.eigvalsh(H), t
    calm = np.tile([1.0, 0, 0, 0], (n, 1)); rows = []
    for L in (5.0, 2.0):
        q = knot(X - CEN["a point of no symmetry"], L); mt = cost(q, con)[1].max()
        for rip in (0.0, 0.3): a, b = levels(q, rip)[0], levels(calm, rip)[0]; rows.append(dict(size=L, ripple=rip, largest_misturn=float(mt), largest_difference=float(np.abs(a - b).max()))); log(rows[-1])
    res["Q33"] = dict(voxels=n, rows=rows, holds=bool(n >= 700 and all(r["largest_difference"] < 1e-9 for r in rows if r["size"] == 5.0))); log("Q33", res["Q33"]["holds"], n)
if PART == "line":
    X, kind, RR, con = ball(13.0); F0 = frames(kind, RR); ix = {(int(k), *map(int, r)): i for i, (k, r) in enumerate(zip(kind, RR))}; cen = CEN["a point of no symmetry"]; nrm = np.array([0.36, 0.48, 0.8]); e1 = np.array([0.8, -0.6, 0.0]); e2 = np.cross(nrm, e1); rows = []
    R6 = find_rings(dia, 6); rings = []
    for ring in R6:
        for r0 in itertools.product(range(-9, 10), repeat=3):
            c = [ix.get((s, *(x + y for x, y in zip(R, r0)))) for s, R in ring]
            if None not in c: rings.append(c)
    rings = np.array(rings)
    for Rl in (3.0, 4.5, 6.0, 7.5):
        Y = X - cen; ph = 2 * np.pi * np.arange(361) / 360; C = Rl * (np.cos(ph)[:, None] * e1 + np.sin(ph)[:, None] * e2); om = np.zeros(len(X)); a = -Y; la = np.linalg.norm(a, axis=1)         # solid angle of the disc from every voxel, by thin triangles
        for u, w in zip(C[:-1], C[1:]):
            b, c = u - Y, w - Y; lb, lc = np.linalg.norm(b, axis=1), np.linalg.norm(c, axis=1); om += 2 * np.arctan2((a * np.cross(b, c)).sum(1), la * lb * lc + (a * b).sum(1) * lc + (a * c).sum(1) * lb + (b * c).sum(1) * la)
        q = np.stack([np.cos(om / 4), 0 * om, 0 * om, np.sin(om / 4)], -1); F = F0 @ q_rot(q); U, t = lifts(F[con[:, 1]] @ np.swapaxes(F[con[:, 0]], 1, 2)); look = {}
        for (i, j), u in zip(con, U): look[(i, j)] = u; look[(j, i)] = u.conj().T
        zc = Y @ nrm; sgn = []; thr = []
        for c in rings:
            M = I2; k = 0
            for i in range(6):
                i1, i2 = c[i], c[(i + 1) % 6]; M = look[(i1, i2)] @ M
                if zc[i1] * zc[i2] < 0: f = zc[i1] / (zc[i1] - zc[i2]); P = Y[i1] + f * (Y[i2] - Y[i1]); k += np.linalg.norm(P - nrm * (P @ nrm)) < Rl
            sgn.append(np.sign(np.trace(M).real)); thr.append(k % 2)
        sgn, thr = np.array(sgn), np.array(thr); e, mt = cost(q, con)
        # added after: circuits that keep clear of the line, and where the flipped rings lie
        inp = np.linalg.norm(Y - np.outer(zc, nrm), axis=1); far = np.sqrt((inp - Rl) ** 2 + zc ** 2); cm = Y[rings].mean(1); zm = cm @ nrm; fm = np.sqrt((np.linalg.norm(cm - np.outer(zm, nrm), axis=1) - Rl) ** 2 + zm ** 2); clear = []
        def through(i, j):
            if zc[i] * zc[j] >= 0: return 0
            f = zc[i] / (zc[i] - zc[j]); P = Y[i] + f * (Y[j] - Y[i]); return int(np.linalg.norm(P - nrm * (P @ nrm)) < Rl)
        for keep in (0.0, 0.5, 1.0, 1.5):
            ok = far > keep; adj = {}
            for i, j in con[ok[con[:, 0]] & ok[con[:, 1]]]: adj.setdefault(i, []).append(j); adj.setdefault(j, []).append(i)
            root = int(np.flatnonzero(ok)[np.argmin(np.linalg.norm(Y[ok], axis=1))]); hol = {root: (I2, 0)}; todo = [root]; tree = set()
            for a_ in todo:
                for b_ in adj.get(a_, []):
                    if b_ not in hol: hol[b_] = (look[(a_, b_)] @ hol[a_][0], (hol[a_][1] + through(a_, b_)) % 2); todo.append(b_); tree.add((a_, b_)); tree.add((b_, a_))
            nc = wind = bad = 0; F0s = {}
            for i, j in con[ok[con[:, 0]] & ok[con[:, 1]]]:
                if (i, j) in tree or i not in hol: continue
                nc += 1; w = (hol[i][1] + hol[j][1] + through(i, j)) % 2; wind += w; M = hol[j][0].conj().T @ look[(i, j)] @ hol[i][0]; F0s[(i, j)] = (M, w)
            clear.append((keep, nc, wind, F0s, hol, adj, root))
        look0 = {}; U0, _ = lifts(F0[con[:, 1]] @ np.swapaxes(F0[con[:, 0]], 1, 2))
        for (i, j), u in zip(con, U0): look0[(i, j)] = u; look0[(j, i)] = u.conj().T
        done = []
        for keep, nc, wind, F0s, hol, adj, root in clear:
            h0 = {root: I2}; todo = [root]
            for a_ in todo:
                for b_ in adj.get(a_, []):
                    if b_ not in h0: h0[b_] = look0[(a_, b_)] @ h0[a_]; todo.append(b_)
            bad = 0
            for (i, j), (M, w) in F0s.items():
                M0 = h0[j].conj().T @ look0[(i, j)] @ h0[i]; s1, s0 = round(np.trace(M).real / 2), round(np.trace(M0).real / 2); bad += int((s1 * s0 < 0) != bool(w))
            done.append(dict(kept_clear_by=keep, circuits=nc, that_go_round_the_line=wind, where_the_sign_disagrees=bad))
        rows.append(dict(circuits_added_after=done, farthest_flipped_ring_centre_from_the_line=float(fm[(sgn > 0)].max()), radius=Rl, rings=len(rings), flipped=int((sgn > 0).sum()), threaded=int(thr.sum()), flipped_not_threaded=int(((sgn > 0) & (thr == 0)).sum()), threaded_not_flipped=int(((sgn < 0) & (thr == 1)).sum()), energy_in_the_ball=float(e.sum()), energy_over_length=float(e.sum() / (2 * np.pi * Rl)), smooth_per_length_without_the_log=float(np.pi * A_))); log(rows[-1])
    lam = 3.8615926744e-13; d = 5e-28; KC = 14.501274586570007; w = float(2 * np.pi * lam / d * np.pi * A_ * KC * np.log(lam / d) * lam / d); res["Q34"] = dict(rows=rows, weight_in_electrons_at_the_electrons_circumference=w, holds=bool(w > 1e30 and all(r["flipped"] == r["threaded"] and r["flipped_not_threaded"] == 0 for r in rows))); log("Q34", res["Q34"]["holds"], w)
json.dump(res, open(OUTFILE, "w"), indent=1, default=float); log("written")
