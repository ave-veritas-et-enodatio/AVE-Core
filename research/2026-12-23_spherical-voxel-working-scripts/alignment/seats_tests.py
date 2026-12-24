"""Fixed lines Q35 to Q39: four ports at fixed places, seats, how far a turn reaches, and whether a finite pattern of seats is held.
Usage: seats_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json>
Counts, sums over fixed arrangements and a list of single changes with their costs. Nothing is stepped in time or relaxed."""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "align_defs.py")).read(), "align_defs", "exec"), globals())
VC = {s: np.array([c[2] for c in dia.nb[s]]) for s in (0, 1)}; ang = lambda M: float(np.degrees(np.arccos(np.clip((np.trace(M) - 1) / 2, -1, 1))))
# ---- the twelve turns that carry four contact lines into themselves
T12 = [np.eye(3)]; gen = [rot(spin(v, T120)) for v in VC[0]]; todo = [np.eye(3)]
while todo:
    a = todo.pop()
    for g in gen:
        b = g @ a
        if not any(np.allclose(b, c) for c in T12): T12.append(b); todo.append(b)
T12 = np.array(T12); which = lambda M: int(np.argmin([np.abs(M - c).max() for c in T12])); isin = lambda M: min(np.abs(M - c).max() for c in T12) < 1e-9; ANG = np.array([[ang(a.T @ b) for b in T12] for a in T12]).round(6)
# ---- Q35
seated = all(isin(FR[i]) for i in range(16)); off = sorted(ANG[0]); n_off = {str(int(a)): int((np.array(off).round() == a).sum()) for a in (0, 120, 180)}
def levels(h, k, rip):
    H = np.zeros((16, 2, 16, 2), complex)
    for i in range(16):
        for (b, T, v) in D2.nb[i]: U, t = lifts(((FR[b] @ h) @ (FR[i] @ h).T)[None]); H[b, :, i, :] += U[0] * np.exp(-1j * k @ np.array(T)); assert abs(t[0] - T120) < 1e-9
    H = H.reshape(32, 32); return np.linalg.eigvalsh((H + H.conj().T) / 2 + np.diag(np.repeat(rip * (1 - 2.0 * (np.arange(16) % 2)), 2)))
ks = [np.array([0.3, 1.1, -0.7]), np.array([2.0, -0.4, 0.9]), np.zeros(3)]; same = max(np.abs(levels(h, k, 0.3) - levels(np.eye(3), k, 0.3)).max() for h in T12 for k in ks)
steps = [sorted(ang(M) * np.sign(np.dot(v, [M[2, 1] - M[1, 2], M[0, 2] - M[2, 0], M[1, 0] - M[0, 1]]) + 1e-15) for M in T12 if np.allclose(M @ v, v)) for v in VC[0]]
res["Q35"] = dict(turns=len(T12), background_seated=bool(seated), off_by=n_off, levels_differ_by=float(same), steps_about_each_contact=[[round(x, 6) for x in s] for s in steps], holds=bool(len(T12) == 12 and seated and n_off == {"0": 1, "120": 8, "180": 3} and same < 1e-12 and all(np.allclose(s, [-120, 0, 120]) for s in steps))); log("Q35", res["Q35"])
# ---- Q36: one of the three alike networks, with a hold on every voxel
def fade(P, N=48):
    f = np.arange(N) / N; K = np.array(list(itertools.product(f, f, f))); kk = K @ dia.G; S = sum(np.exp(1j * kk @ (np.array(T) @ dia.A)) for (b, T, v) in dia.nb[0]); den = (4 + P) ** 2 - abs(S) ** 2; r, g = [], []
    for s, R in [(s, R) for s in (0, 1) for R in ([(n, 0, 0) for n in range(1, 10)] + [(n, n, -n) for n in range(1, 6)] + [(n, -n, 0) for n in range(1, 8)] + [(-n, 0, 0) for n in range(1, 10)])]:
        x = float(np.linalg.norm(dia.B[s] + np.array(R) @ dia.A - dia.B[0]))
        if 4 <= x <= 10: ph = np.exp(1j * (kk @ (np.array(R) @ dia.A))); r.append(x); g.append((ph * ((4 + P) if s == 0 else S.conj()) / den).real.mean())
    c = np.polyfit(r, np.log(np.array(r) * np.array(g)), 1); return float(-1 / c[0]), min(g) > 0
lam = 3.8615926744e-13; d = 5e-28; fd = {str(P): dict(read=fade(P)[0], read_smaller_block=fade(P, 36)[0], formula=float(np.sqrt(2 / (3 * P)))) for P in (0.05, 0.02)}; hold = 4e-26; reach = float(np.sqrt(2 / (3 * hold)))
res["Q36"] = dict(fade=fd, reach_at_the_least_hold_in_d=reach, share_of_the_electrons_length=reach * d / lam, hold_that_reaches_it=float(2 / 3 * (d / lam) ** 2), holds=bool(all(abs(x["read"] / x["formula"] - 1) < 0.03 for x in fd.values()) and reach * d / lam < 0.01)); log("Q36", res["Q36"])
# ---- Q37
def equal_steps(group):
    found = {}
    for M in group[1:]:
        a = ang(M); m = round(360 / a); ax = np.linalg.svd(M - np.eye(3))[2][-1]; ax = ax * np.sign(ax[np.argmax(abs(ax) > 1e-6)]); assert abs(m * a - 360) < 1e-6 and np.allclose(np.linalg.matrix_power(M, m), np.eye(3)); u = np.linalg.matrix_power(spin(ax, np.radians(a)), m); found.setdefault(m, set()).add(tuple(ax.round(6))); assert np.allclose(u, -np.eye(2))
    return {str(k): len(v) for k, v in sorted(found.items())}
e = np.array([[np.cos(t), np.sin(t), 0] for t in 2 * np.pi * np.arange(3) / 3]); D3 = [np.eye(3)] + [rot(spin(np.array([0, 0, 1.0]), t)) for t in (T120, 2 * T120)] + [rot(spin(v, np.pi)) for v in e]; assert all(any(np.allclose(M @ v, w) for w in e) for M in D3 for v in e)
four, three = equal_steps(list(T12)), equal_steps(D3); res["Q37"] = dict(steps_and_axes_four_ports=four, steps_and_axes_three_flat_ports=three, holds=bool(four == {"2": 3, "3": 4} and set(three) == {"2", "3"})); log("Q37", res["Q37"])
# ---- Q38: the rule for every case, then patches undone one voxel at a time
ahead = [[int((VC[s][:, a] * sg > 1e-9).sum()) for a in range(3) for sg in (1, -1)] for s in (0, 1)]
def worst(c120, c180):
    c = np.where(ANG > 150, c180, np.where(ANG > 60, c120, 0.0)); return max(2 * c[0, w] * -1 + c[0, a] + c[0, b] - c[w, a] - c[w, b] for w in range(1, 12) for a in range(12) for b in range(12))
cosine = 1 - np.cos(np.radians(ANG)); rule = dict(cosine_law=float(worst(1.5, 2.0)), half_turn_twice=float(worst(1.0, 2.0)), half_turn_2_5_times=float(worst(1.0, 2.5))); demos = {}
for name, pq, L, rad in (("(1,1)", (1, 1), 4.0, 20.0), ("(2,3)", (2, 3), 2.2, 24.0)):
    X, kind, RR, con = ball(rad); q = q_rot(knot(X - np.array([0.31, 0.17, 0.23]), L, *pq)); seat = np.argmax(np.einsum("nab,cab->nc", q, T12), axis=1); n0 = int((seat != 0).sum()); rmax = float(np.linalg.norm(X[seat != 0], axis=1).max()); nbr = [[] for _ in range(len(X))]
    for i, j in con: nbr[i].append(j); nbr[j].append(i)
    start = float(cosine[seat[con[:, 0]], seat[con[:, 1]]].sum()); used = len(set(seat.tolist())); E = start; up = -9.0; free = 0; seat = seat.tolist(); C = cosine.tolist()
    for i in np.argsort(-X[:, 0]):
        if seat[i] == 0: continue
        dE = sum(C[0][seat[j]] - C[seat[i]][seat[j]] for j in nbr[i]); up = max(up, dE); free += abs(dE) < 1e-9; seat[i] = 0; E += dE
    demos[name] = dict(voxels_in_the_ball=len(X), wrong_seats=n0, seats_in_use=used, farthest_wrong_seat=rmax, ball_radius=rad, cost_at_start_in_K=start, cost_at_end=float(E), dearest_step=float(up), steps_that_cost_nothing=int(free)); log(demos[name])
res["Q38"] = dict(contacts_ahead_along_cube_axes=ahead, dearest_case_of_all=rule, patches=demos, holds=bool(all(x == 2 for a in ahead for x in a) and rule["cosine_law"] <= 1e-12 and rule["half_turn_twice"] <= 1e-12 and all(v["dearest_step"] <= 1e-9 and abs(v["cost_at_end"]) < 1e-6 and v["wrong_seats"] >= 3000 and v["farthest_wrong_seat"] < v["ball_radius"] - 1.1 for v in demos.values()))); log("Q38", res["Q38"]["holds"], rule, ahead)
# ---- Q39
KC = 14.501274586570007; lone = sorted(float(4 * cosine[0, w]) for w in range(1, 12)); halves = {}
for i in range(16): halves[i] = [sum(ang(FR[b] @ (FR[i] @ T12[w]).T) > 179.9 for (b, T, v) in D2.nb[i]) for w in range(1, 12)]
# added after: the twelve six-rings through a voxel, for each wrong seat with no contact at half a turn
X, kind, RR, con = ball(4.2); F0 = frames(kind, RR); ix = {(int(k), *map(int, r)): i for i, (k, r) in enumerate(zip(kind, RR))}; ringset = {}
for ring in find_rings(dia, 6):
    for r0 in itertools.product(range(-3, 4), repeat=3):
        c = [ix.get((s, *(x + y for x, y in zip(R, r0)))) for s, R in ring]
        if None not in c: ringset[frozenset(c)] = c
flips = {}
for s in (0, 1):
    o = ix[(s, 0, 0, 0)]; mine = [c for c in ringset.values() if o in c]; assert len(mine) == 12
    for w in range(1, 12):
        if sum(ang(FR[b] @ (FR[s] @ T12[w]).T) > 179.9 for (b, T, v) in D2.nb[s]): continue
        F = F0.copy(); F[o] = F[o] @ T12[w]; n = 0
        for c in mine: a = np.array(c); n += np.trace(np.linalg.multi_dot(lifts(F[np.roll(a, -1)] @ np.swapaxes(F[a], 1, 2))[0][::-1])).real > 0
        flips.setdefault(str(int(round(ang(T12[w])))), []).append(int(n))
log("rings flipped by a wrong seat, of twelve", flips)
two = [[int(round(ang(T12[w]))), halves[0][w - 1]] for w in range(1, 12)]; res["Q39"] = dict(rings_flipped_of_twelve_added_after=flips, cost_in_K=lone, weight_in_electrons=[float(KC * lam / d * x) for x in (lone[0], lone[-1])], half_turn_contacts_by_wrong_seat=two, total_for_each_voxel=[sum(h) for h in halves.values()], least_in_a_wrong_seat=min(min(h) for h in halves.values()),
    holds=bool(np.allclose(sorted(set(np.round(lone, 9))), [6, 8]) and KC * lam / d * 6 > 1e16 and all(sum(h) == 12 for h in halves.values()) and min(min(h) for h in halves.values()) >= 1)); log("Q39", res["Q39"])
json.dump(res, open(OUTFILE, "w"), indent=1, default=float); log("written")
