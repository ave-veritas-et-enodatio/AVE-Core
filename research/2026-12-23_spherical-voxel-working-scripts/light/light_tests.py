"""Would light notice the circulation: the fixed lines V0, V1, V2, V4 and V5 of the test note (V3 is a comparison with
looked-up measurements and is worked in the note itself, from figures passed to light_mknote.py).
Usage: light_tests.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <path of phase_tests.py>
                      <path of the phase step's saved output phase_tests.json> <out json>
Determinants and eigenvalues of small fixed matrices, one two-by-two linear solve, and arithmetic.
Nothing is stepped in time. The classes and the builder of the two meetings are taken unchanged from link_tests.py
(everything before its first case); rank and clean_links are taken unchanged from phase_tests.py."""
import os, sys, json
import numpy as np

CP, SRC, LINK, PHASE, PJSON, OUTP = sys.argv[1:7]
sys.argv = [sys.argv[0], CP, SRC, os.devnull]
exec(compile(open(LINK).read().split("# ---- simple cubic")[0], "link_definitions", "exec"), globals())
_ps = open(PHASE).read()
exec(compile(_ps[_ps.index("def rank"):_ps.index("def edge_signs")], "phase_definitions", "exec"), globals())
res = {}
RNG = np.random.default_rng(20261225)
R_MU = 206.7682827
ALPHA = 1 / 137.035999

def wrap(x): return float((x + np.pi) % (2 * np.pi) - np.pi)

def work(name, bits, kstart, v, dist2, dist3, searched):
    r, net2, M, mt, fams, bases, bestc, D, colour, sign = cubic_or_diamond(name, bits, kstart, list(range(8)), v, dist2, searched)
    n = net2.n; nn = mt.n; out = {}
    size = lambda W: float(np.sqrt(max(np.trace(W @ W).real, 0) / nn)); ip = lambda U, V: float(np.trace(U @ V).real / nn)
    Jinv = lambda B: -1j * B @ mt.X
    lv, ct, sn = fams["levels"], fams["contacts"], fams["second neighbours"]
    sp2 = second_pairs(net2, dist2); sp3 = second_pairs(net2, dist3)
    tr = [join(n, s, b, Tv) for (s, b, Tv, vv) in sp3]
    PC = [join(n, s, b, np.array(T) @ net2.A, tau=1j) for (s, b, T) in net2.edges]
    PS = [join(n, s, b, Tv, tau=1j) for (s, b, Tv, vv) in sp2]
    PT = [join(n, s, b, Tv, tau=1j) for (s, b, Tv, vv) in sp3]
    even = [W for (_, W, _) in clean_links(mt, lv + ct + sn + tr)]; odd = [W for (_, W, _) in clean_links(mt, PC + PS + PT)]
    out["clean_links"] = dict(real=len(even), with_a_phase=len(odd))
    # the two spaces of the hand X (definition F1)
    w, U = np.linalg.eigh(mt.X); Um, Up = U[:, w < 0], U[:, w > 0]; assert Um.shape[1] == 4 and Up.shape[1] == 4
    blk = lambda W: Up.conj().T @ W @ Um
    out["a_clean_action_joins_only_the_two_hands_miss"] = float(max(max(fro(Up.conj().T @ W @ Up), fro(Um.conj().T @ W @ Um)) / fro(W) for W in even + odd))
    W0 = even[0]; d0 = np.linalg.det(blk(W0))
    # ---- V0
    a_miss = b_miss = 0.0; b_pos = True; least_ratio = 1e9; rows = []
    for _ in range(200):
        A = sum(c * W for c, W in zip(RNG.normal(size=len(even)), even)); B = sum(c * W for c, W in zip(RNG.normal(size=len(odd)), odd))
        a, b = size(A), size(B)
        ev = np.sort(np.linalg.eigvalsh((A + B) @ (A + B)).real); m1 = np.sqrt(ev[4:].mean()); m2 = np.sqrt(max(ev[:4].mean(), 0.0))
        dW = np.linalg.det(blk(A + B)); a_miss = max(a_miss, abs(abs(dW) - (m1 * m2) ** 2) / (m1 * m2) ** 2); least_ratio = min(least_ratio, m2 / m1)
        qa = np.linalg.det(blk(A)) / d0; b_miss = max(b_miss, abs(qa.imag) / abs(qa)); b_pos = b_pos and qa.real > 0
        rows.append((np.angle(dW / d0), np.arctan2(2 * ip(A, Jinv(B)), a * a - b * b)))
    rows = np.array(rows); c_miss = {s: float(max(abs(wrap(x - 2 * s * y)) for x, y in rows)) for s in (1, -1)}
    s_best = min(c_miss, key=c_miss.get)
    out["V0"] = dict(a_largest_miss_of_the_size_over_the_squared_product=float(a_miss), least_ratio_of_the_two_rates_among_the_draws=float(least_ratio),
                     b_largest_imaginary_part_over_size=float(b_miss), b_all_positive=bool(b_pos),
                     c_largest_miss_in_radians_with_sign_plus=c_miss[1], c_largest_miss_in_radians_with_sign_minus=c_miss[-1], c_sign=int(s_best),
                     c_angles_drawn_from=float(rows[:, 1].min()), c_angles_drawn_to=float(rows[:, 1].max()),
                     a_holds=bool(a_miss < 1e-9), b_holds=bool(b_miss < 1e-9 and b_pos), c_holds=bool(c_miss[s_best] < 1e-9))
    out["V0"]["holds"] = bool(out["V0"]["a_holds"] and out["V0"]["b_holds"] and out["V0"]["c_holds"])
    log(name, "V0", out["V0"])
    # ---- added after the lines were fixed (a description, not a test): the two-by-two matrix itself, which fixes the angle and not only twice it
    def frame(Uh, sgn):
        g = [sgn * Uh.conj().T @ G @ Uh / mt.v for G in mt.G]                     # Pauli matrices on this hand, times the unit on the copies
        wz, Vz = np.linalg.eigh(0.5 * (g[2] + g[2].conj().T)); e = Vz[:, wz > 0]; f = g[0] @ e
        Fr = np.concatenate([e, f], axis=1)
        pauli = [np.kron(sx, np.eye(2)) for sx in (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]]))]
        miss = max(fro(Fr.conj().T @ g[i] @ Fr - pauli[i]) for i in range(3))
        return Uh @ Fr, float(miss)
    Bp, mp = frame(Up, +1.0); Bm, mm = frame(Um, -1.0)
    def two(W):
        K = Bp.conj().T @ W @ Bm; Mx = 0.5 * (K[:2, :2] + K[2:, 2:])
        return Mx, float((fro(K[:2, 2:]) + fro(K[2:, :2]) + fro(K[:2, :2] - K[2:, 2:])) / fro(K))
    M0, f0 = two(W0); t0 = np.linalg.det(M0)
    form = 0.0; ang_miss = {1: 0.0, -1: 0.0}; real_miss = 0.0; real_pos = True; sv_miss = 0.0
    for _ in range(200):
        A = sum(c * W for c, W in zip(RNG.normal(size=len(even)), even)); B = sum(c * W for c, W in zip(RNG.normal(size=len(odd)), odd))
        a, b = size(A), size(B); Mx, fm = two(A + B); form = max(form, fm)
        ev = np.sort(np.linalg.eigvalsh((A + B) @ (A + B)).real); sv = np.linalg.svd(Mx, compute_uv=False)
        sv_miss = max(sv_miss, abs(sv[0] - np.sqrt(ev[4:].mean())) / sv[0], abs(sv[1] - np.sqrt(max(ev[:4].mean(), 0))) / sv[0])
        th = np.angle(np.linalg.det(Mx) / t0); want = np.arctan2(2 * ip(A, Jinv(B)), a * a - b * b)
        for s in (1, -1): ang_miss[s] = max(ang_miss[s], abs(wrap(th - s * want)))
        qa = np.linalg.det(two(A)[0]) / t0; real_miss = max(real_miss, abs(qa.imag) / abs(qa)); real_pos = real_pos and qa.real > 0
    s2 = min(ang_miss, key=ang_miss.get)
    pure = [float(np.angle(np.linalg.det(two(W)[0]) / t0)) for W in odd]
    out["two_by_two_added_after"] = dict(frames_miss=[mp, mm], form_miss_of_the_block=float(max(form, f0)), its_two_sizes_are_the_two_rates_miss=float(sv_miss),
                                         angle_itself_largest_miss_with_sign_plus=float(ang_miss[1]), with_sign_minus=float(ang_miss[-1]), sign=int(s2),
                                         real_links_largest_imaginary_part_over_size=float(real_miss), real_links_all_positive=bool(real_pos),
                                         angle_of_each_clean_link_with_a_phase_alone=pure)
    log(name, "two by two (added after)", out["two_by_two_added_after"])
    # ---- added after: the three settings of V2 built from this net's own clean actions (a description, not a test)
    Bn = odd[0] / size(odd[0]); Jh = Jinv(Bn)                                      # a unit real clean action: the link with a phase turned back
    cj = np.array([ip(W, Jh) for W in even]); gram = np.array([[ip(W1, W2) for W2 in even] for W1 in even])
    span_miss = float(np.sqrt(max(1 - cj @ np.linalg.solve(gram, cj), 0.0)))
    Pp = None
    for W in even:
        Pq = W - ip(W, Jh) * Jh
        if size(Pq) > 1e-6: Pp = Pq / size(Pq); break
    sets = []
    for th in (0.0, np.pi / 2, np.pi):
        a2 = ((R_MU ** 2 + 1) / 2 + R_MU * np.cos(th)) / 2; b2 = ((R_MU ** 2 + 1) / 2 - R_MU * np.cos(th)) / 2; a, b = np.sqrt(a2), np.sqrt(b2)
        cT = R_MU * np.sin(th) / (2 * a * b); sT = np.sqrt(max(1 - cT * cT, 0.0))
        Wt = a * (cT * Jh + sT * Pp) + b * Bn
        ev = np.sort(np.linalg.eigvalsh(Wt @ Wt).real); ratio = float(np.sqrt(ev[4:].mean() / ev[:4].mean()))
        ang = float(np.angle(np.linalg.det(two(Wt)[0]) / t0))
        sets.append(dict(angle_set=float(th), ratio_of_the_two_rates=ratio, ratio_minus_R_over_R=float(ratio / R_MU - 1), angle_found_times_sign=float(s2 * ang)))
    out["settings_on_this_net_added_after"] = dict(the_link_turned_back_lies_in_the_real_clean_links_miss=span_miss, rows=sets)
    log(name, "the three settings on this net (added after)", out["settings_on_this_net_added_after"])
    res[name] = out

s3 = np.sqrt(3.0)
work("simple cubic", (1, 1, 1), [np.pi / 2] * 3, 2.0, np.sqrt(2.0), np.sqrt(3.0), False)
a_d = 4 / s3
work("diamond", (1, 1, 1, 1), [np.pi / (2 * a_d)] * 3, 2 / s3, np.sqrt(8.0 / 3.0), np.sqrt(11.0 / 3.0), True)

# ---- V1 the sheet: E continuous; the step of H is the sheet's current; light crossing squarely (definition F4)
eps = np.array([[0.0, 1.0], [-1.0, 0.0]]); v1 = []
for nm_, dth in (("pi/4", np.pi / 4), ("pi/2", np.pi / 2), ("pi", np.pi), ("2 pi", 2 * np.pi)):
    g = 2 * ALPHA * dth / (2 * np.pi)                 # the sideways conductance (dth/2pi) e^2/h times the medium's impedance; Z0 e^2/h = 2 alpha
    T = np.linalg.inv(np.eye(2) + 0.5 * g * eps)      # from E_i + E_r = E_t and E_i - E_r - E_t = Z0 sigma E_t
    Et = T @ np.array([1.0, 0.0]); turned = float(abs(np.arctan2(Et[1], Et[0])))
    tp = np.array([1, 1j]) / np.sqrt(2); tm = np.array([1, -1j]) / np.sqrt(2); cp_, cm_ = tp.conj() @ T @ tp, tm.conj() @ T @ tm
    v1.append(dict(change_of_the_angle=nm_, turned_radians=turned, wanted=float(np.arctan(ALPHA * dth / (2 * np.pi))), miss=float(abs(turned - np.arctan(ALPHA * dth / (2 * np.pi)))),
                   turned_degrees=float(np.degrees(turned)), strengths_of_the_two_circular_waves=[float(abs(cp_)), float(abs(cm_))],
                   half_their_phase_difference=float(abs(np.angle(cp_) - np.angle(cm_)) / 2), mixing_of_the_two_circular_waves=float(abs(tp.conj() @ T @ tm)),
                   share_of_power_passed=float(Et @ Et)))
res["V1"] = dict(rows=v1, holds_formula=bool(all(r_["miss"] < 1e-12 and abs(r_["strengths_of_the_two_circular_waves"][0] - r_["strengths_of_the_two_circular_waves"][1]) < 1e-12
                                                  and abs(r_["half_their_phase_difference"] - r_["wanted"]) < 1e-12 for r_ in v1)),
                 degrees_for_pi=v1[2]["turned_degrees"], degrees_for_pi_to_four_places="%.4f" % v1[2]["turned_degrees"], figure_fixed="0.2090",
                 half_alpha_in_degrees=float(np.degrees(ALPHA / 2)))
res["V1"]["holds_figure"] = bool(res["V1"]["degrees_for_pi_to_four_places"] == "0.2090")
log("V1", res["V1"])

# ---- V2 the second dial: arithmetic on the rule
v2 = []
for nm_, th in (("0", 0.0), ("a quarter turn", np.pi / 2), ("half a turn", np.pi)):
    m1, m2 = R_MU, 1.0
    a2 = ((m1 * m1 + m2 * m2) / 2 + m1 * m2 * np.cos(th)) / 2; b2 = ((m1 * m1 + m2 * m2) / 2 - m1 * m2 * np.cos(th)) / 2; a, b = np.sqrt(a2), np.sqrt(b2)
    cT = m1 * m2 * np.sin(th) / (2 * a * b); Th = float(np.arccos(cT)); sT = np.sin(Th)
    back = float(np.sqrt((a2 + b2 + 2 * a * b * sT) / (a2 + b2 - 2 * a * b * sT)))
    v2.append(dict(angle=nm_, ratio_of_the_two_kinds_b_over_a=float(b / a), b_over_a_minus_1=float(b / a - 1), Theta_degrees=float(np.degrees(Th)), short_of_a_right_angle_degrees=float(90 - np.degrees(Th)),
                   ratio_returned=back, miss_over_R=float(abs(back / R_MU - 1))))
res["V2"] = dict(rows=v2, holds=bool(all(r_["miss_over_R"] < 1e-9 for r_ in v2))); log("V2", res["V2"])

# ---- V4 sizes
lam = 3.8615926744e-13; dg = 5e-28
res["V4"] = dict(lambda_bar_m=lam, grain_bound_m=dg, link_over_hop_electron=2 * dg / lam, link_over_hop_heavier_copy=2 * dg / lam * R_MU, square_of_grain_over_500_nm=(dg / 500e-9) ** 2,
                 turning_for_half_a_turn_radians=float(np.arctan(ALPHA / 2)))
log("V4", res["V4"])

# ---- V5 the band on diamond, from the phase step's saved output
pj = json.load(open(PJSON)); rows = pj["diamond"]["N7_closer_added_after"]["rows"]
closed = [abs(r_["x_minus_1"]) for r_ in rows if r_["least_gap"] < 1e-9]; opened = [r_ for r_ in rows if r_["least_gap"] >= 1e-9]
offs = [r_["first_order"] - r_["least_gap"] for r_ in opened if abs(r_["x_minus_1"]) <= 1e-3]
slope = [r_["first_order"] / abs(r_["x_minus_1"]) for r_ in opened if abs(r_["x_minus_1"]) <= 1e-3]
edge = float(np.mean(offs) / np.mean(slope)); xs = [v2[0]["ratio_of_the_two_kinds_b_over_a"], v2[2]["ratio_of_the_two_kinds_b_over_a"]]
res["V5"] = dict(heavier_rate_used_in_hops=0.02, largest_listed_distance_still_closed=float(max(closed)), least_listed_distance_open=float(min(abs(r_["x_minus_1"]) for r_ in opened)),
                 gap_short_of_first_order_mean=float(np.mean(offs)), gap_short_of_first_order_spread=float(np.ptp(offs)), half_width_by_extending_the_open_rows=edge,
                 distance_of_the_settings_for_R_from_1=[float(abs(x - 1)) for x in xs], in_half_widths=[float(abs(x - 1) / edge) for x in xs])
log("V5", res["V5"])
json.dump(res, open(OUTP, "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
log("written", OUTP)
