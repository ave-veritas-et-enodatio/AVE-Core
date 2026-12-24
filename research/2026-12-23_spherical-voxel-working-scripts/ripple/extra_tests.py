"""Checks added after the lines were worked: finer grids for the sea's answers, slow variation in space, what the winning ripple of levels does, how the four ports share the ripple.
Usage: extra_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> <points a side> <folder of align_defs.py and neutral_tests.py>"""
import os, sys, json, itertools, numpy as np
OUTX = sys.argv[5]; NX = int(sys.argv[6]); _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "size_tests.py")).read(); exec(compile(_s[:_s.index("D = dict(a=")], os.path.join(os.path.dirname(os.path.abspath(__file__)), "size_tests.py"), "exec"), globals())
F0 = grid(NX); globals()["F0"] = F0; r = dict(side=NX, own_flow={}, levels={}, charge_widens={}, charge_narrows={}, one_way={})
for nm, f in dict(even=(0, 0, 0), a16=(1, 0, 0), b16=(1, 1, 0), c16=(1, 1, 1), d16=(1, -1, 0)).items():
    q = np.array(f) / 16 @ net2.G; Pq = answer(q); r["own_flow"][nm] = np.linalg.eigvalsh(Pq[n0:, n0:])[-8:].tolist(); r["levels"][nm] = np.linalg.eigvalsh(Pq[:n0, :n0])[-11:].tolist()
    M = np.zeros((nb, n0), complex); np.add.at(M, (np.arange(nb), ends[:, 0]), np.exp(-1j * half @ q)); np.add.at(M, (np.arange(nb), ends[:, 1]), np.exp(1j * half @ q)); V = np.zeros_like(Pq); V[n0:, :n0] = M; V[:n0, n0:] = M.conj().T; x, y = np.linalg.eigh(Pq); s = (y * np.sqrt(np.clip(x, 0, None))) @ y.conj().T; z = np.linalg.eigvalsh(-s @ V @ s); r["charge_widens"][nm] = z[-8:].tolist(); r["charge_narrows"][nm] = (-z[:8]).tolist(); g = np.linalg.eigvals(-M @ Pq[:n0, n0:]); r["one_way"][nm] = [float(g.real.min()), float(g.real.max()), float(abs(g.imag).max())]
    if nm == "even": w0, y0 = np.linalg.eigh(Pq[:n0, :n0])
xb = (np.array([1, 1, 1, 1]) / 2) @ X; r["strong_ports_on_each_voxel"] = [int(sum(xb[j] > 0 for j in range(nb) if s in ends[j])) for s in range(n0)]
r["with_other_signs"] = {str(sg_): sorted(int(sum((np.array(sg_) @ X)[j] > 0 for j in range(nb) if s in ends[j])) for s in range(n0)) for sg_ in ((1, 1, 1, -1), (1, 1, -1, -1))}
p = y0[:, -1].real; p = p / np.sqrt((p ** 2).mean()); r["winning_levels"] = p.round(4).tolist(); r["at_the_meeting_for_0.1"] = (np.linalg.eigvalsh(U.conj().T @ np.diag(0.1 * p) @ U)).round(5).tolist()
f_ = (np.arange(-12, 13)) / 12 * 0.18; KK = K + np.array(list(itertools.product(f_, repeat=3))); h = H(KK); h[:, range(n0), range(n0)] += 0.1 * p; e = np.linalg.eigvalsh(h); r["least_gap_between_filled_and_empty_near_the_meeting_for_0.1"] = float((e[:, 4] - e[:, 3]).min()); r["gap_of_a_clean_ripple_of_the_same_mean_square"] = 0.1
r["best_level_gain_over_clean"] = float(w0[-1] / np.sort(w0)[-10:][0]) if True else None
json.dump(r, open(OUTX, "w"), indent=1, default=float); print(json.dumps(r, default=float))
