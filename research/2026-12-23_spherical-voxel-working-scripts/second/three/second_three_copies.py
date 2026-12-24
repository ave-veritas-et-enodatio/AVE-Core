#!/usr/bin/env python3
"""
second_three_copies.py -- two homes that hold three copies of the moving unit, tested on paper.

What it tests.  Lines M18 and M19 of the test note
"A second state at the muon ratio, with the link taken as measured" (2026-12-23/24).
M18: the diamond net with a two-state unit that makes half a turn at each corner
(definition D15).  The 4x4 Bloch matrix is built twice, once from real-space hops (a plain
hop on each contact; a two-step hop through the shared neighbour with matrix
i c sigma.(d1 x d2)) and once from D15's closed form, and the two are compared at random
wave vectors.  Then: (a) where the two middle levels meet, by a scan of the whole zone;
(b) the speeds at an X point and the sizes of lambda that make them equal; (c) the rest
rates given by unequal contact strengths, and the shape of the levels near each X;
(d) the rates given by sliding one colour of sphere against the other; (e) what a level
that alternates between the two colours does; (f) the arithmetic of the three X points
modulo the net's own wave vectors; and the kept number, on the eight-sphere cube cell.
M19: the simple cubic net with one state on a sphere and a third of a turn through every
square (definition D16).  The Bloch matrix is built on a cell of 3 x 3 x 1 spheres (nine
states) and, for comparison, on 3 x 3 x 3 (27 states) and on the nine-sphere cell whose
shifts commute with every shift of the rule.  Then: (a) how often each level comes;
(b) where levels 3 and 4 of the nine meet (one-third filling) and whether that set is
points or lines; (c) the speeds at a meeting; (d) whether any change of gauge makes the
rule equal to its own reverse in time.

How.  Arithmetic only: eigenvalues of fixed 4x4, 9x9, 16x16 and 27x27 Hermitian matrices,
finite counts, and root finding on closed forms.  No time stepping.  Units: hop t = 1;
cube side 1 on diamond; spacing d = 1 on simple cubic; hbar = 1.  All random numbers come
from fixed seeds.

Run:   PYTHONPATH=/tmp/pylib python3 second_three_copies.py
Writes second_three_copies.json beside this file.
"""
import itertools
import json
import math
import os
import time
from fractions import Fraction

import numpy as np
from scipy.optimize import brentq, least_squares

T0 = time.time()
TWO_PI = 2.0 * math.pi
I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
SIG = np.array([SX, SY, SZ])
PAULI4 = [I2, SX, SY, SZ]
PAULI_NAMES = ["1", "x", "y", "z"]

OUT = {
    "what": "lines M18 and M19: homes with three copies (diamond with the corner-turning "
            "unit; simple cubic with a third of a turn)",
    "units": "t = 1, hbar = 1; diamond: cube side 1; simple cubic: spacing 1",
    "every_figure_is": "computed by this script unless a key says otherwise",
}


def sdot(v):
    """v . sigma for a real 3-vector v."""
    return v[0] * SX + v[1] * SY + v[2] * SZ


def clean(o):
    """Make numpy objects JSON serialisable."""
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, np.ndarray):
        return clean(o.tolist())
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, complex):
        return {"re": o.real, "im": o.imag}
    if isinstance(o, Fraction):
        return str(o)
    return o


# =====================================================================================
# PART A.  DIAMOND WITH THE CORNER-TURNING UNIT (D15)
# =====================================================================================
D = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], dtype=float) / 4.0
PAIRS = [(m, n) for m in range(4) for n in range(m + 1, 4)]
CROSS = {(m, n): np.cross(D[m], D[n]) for (m, n) in PAIRS}
DIFF = {(m, n): D[m] - D[n] for (m, n) in PAIRS}
BREC = TWO_PI * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]], dtype=float)  # rows b1,b2,b3
BREC_INV = np.linalg.inv(BREC)
XPTS = TWO_PI * np.eye(3)
XNAMES = ["X_x = 2 pi (1,0,0)", "X_y = 2 pi (0,1,0)", "X_z = 2 pi (0,0,1)"]
# sign of each contact in the rest rate at each X:  f(X_a) = i * sum_n S[a][n] t_n
XSIGN = np.array([[1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]], dtype=float)


def f_closed(k, t4):
    return sum(t4[n] * np.exp(1j * (k @ D[n])) for n in range(4))


def u_closed(k, lam):
    u = np.zeros(3)
    for p in PAIRS:
        u += math.sin(k @ DIFF[p]) * CROSS[p]
    return -32.0 * lam * u


def H_closed(k, t4, lam, mu=0.0):
    """D15's closed form, basis (A up, A down, B up, B down); mu is a level +mu on A, -mu on B."""
    f = f_closed(k, t4)
    us = sdot(u_closed(k, lam))
    H = np.zeros((4, 4), dtype=complex)
    H[:2, :2] = us + mu * I2
    H[2:, 2:] = -us - mu * I2
    H[:2, 2:] = f * I2
    H[2:, :2] = np.conj(f) * I2
    return H


def dH_closed(k, t4, lam):
    """Rates of change of D15's matrix with k_x, k_y, k_z (exact derivatives)."""
    out = []
    for i in range(3):
        df = sum(t4[n] * 1j * D[n][i] * np.exp(1j * (k @ D[n])) for n in range(4))
        du = np.zeros(3)
        for p in PAIRS:
            du += math.cos(k @ DIFF[p]) * DIFF[p][i] * CROSS[p]
        du *= -32.0 * lam
        G = np.zeros((4, 4), dtype=complex)
        G[:2, :2] = sdot(du)
        G[2:, 2:] = -sdot(du)
        G[:2, 2:] = df * I2
        G[2:, :2] = np.conj(df) * I2
        out.append(G)
    return out


def hops_primitive(t4, c):
    """Real-space hops of the two-sphere cell.  Each entry: (end colour, start colour,
    r_start - r_end, 2x2 matrix) with the matrix the amplitude <end|H|start>.
    Colour 0 = A, 1 = B; a B sphere sits at an A sphere plus a contact vector d_n.
    Two-step hop: the unit leaves a sphere along contact vector d1, then along d2 (the two
    displacement vectors in the order traversed); its matrix is i c sigma.(d1 x d2)."""
    L = []
    for n in range(4):
        L.append((0, 1, D[n].copy(), t4[n] * I2))      # B at r_A + d_n  ->  A at r_A
        L.append((1, 0, -D[n].copy(), t4[n] * I2))     # A at r_A        ->  B at r_A + d_n
    for m in range(4):
        for n in range(4):
            if m == n:
                continue
            d1, d2 = D[m], -D[n]        # from A: out along d_m, on along -d_n
            L.append((0, 0, -(d1 + d2), 1j * c * sdot(np.cross(d1, d2))))
            d1, d2 = -D[m], D[n]        # from B: out along -d_m, on along +d_n
            L.append((1, 1, -(d1 + d2), 1j * c * sdot(np.cross(d1, d2))))
    return L


def H_from_hops(k, hops, sign=+1.0):
    """Bloch matrix from hops, H_ab(k) = sum <a|H|b> exp(i sign k.(r_b - r_a)).
    sign = +1 is the convention of states exp(+i k.r), the one in which the contact
    block reads f = sum t_n exp(+i k.d_n) as in D15."""
    H = np.zeros((4, 4), dtype=complex)
    for (a, b, vec, M) in hops:
        H[2 * a:2 * a + 2, 2 * b:2 * b + 2] += M * np.exp(1j * sign * (k @ vec))
    return H


def energy_grid(K, t4, lam):
    """sqrt(|f|^2 + |u|^2) for many wave vectors K (rows)."""
    f = np.zeros(K.shape[0], dtype=complex)
    for n in range(4):
        f += t4[n] * np.exp(1j * (K @ D[n]))
    u = np.zeros((K.shape[0], 3))
    for p in PAIRS:
        u += np.sin(K @ DIFF[p])[:, None] * CROSS[p][None, :]
    u *= -32.0 * lam
    return np.sqrt(np.abs(f) ** 2 + np.sum(u * u, axis=1))


def resid5(k, t4, lam):
    f = f_closed(k, t4)
    u = u_closed(k, lam)
    return np.array([f.real, f.imag, u[0], u[1], u[2]])


def frac_mod(k):
    """Coordinates of k along b1, b2, b3, reduced to [0,1)."""
    s = k @ BREC_INV
    s = s - np.floor(s)
    s[s > 1.0 - 5e-7] = 0.0
    return s


def part_A():
    A = {}
    rng = np.random.default_rng(20261224)
    t_eq = np.ones(4)

    # ---------------------------------------------------------------- two builds agree
    # Fix c: with c = 1 and no contact hop, the hop-built matrix is D15's with lambda = lam_eff.
    ratios = []
    for _ in range(20):
        k = rng.uniform(-10, 10, 3)
        Hh = H_from_hops(k, hops_primitive(np.zeros(4), 1.0))
        Hc = H_closed(k, np.zeros(4), 1.0)
        ratios.append(float(np.real(np.vdot(Hc, Hh) / np.vdot(Hc, Hc))))
    lam_eff = float(np.mean(ratios))
    ratios_m = []
    for _ in range(20):
        k = rng.uniform(-10, 10, 3)
        Hh = H_from_hops(k, hops_primitive(np.zeros(4), 1.0), sign=-1.0)
        Hc = H_closed(k, np.zeros(4), 1.0)
        ratios_m.append(float(np.real(np.vdot(Hc, Hh) / np.vdot(Hc, Hc))))
    worst = 0.0
    worst_generic_t = 0.0
    for _ in range(200):
        k = rng.uniform(-20, 20, 3)
        lam = rng.uniform(-1, 1)
        Hh = H_from_hops(k, hops_primitive(t_eq, 16.0 * lam))
        worst = max(worst, float(np.max(np.abs(Hh - H_closed(k, t_eq, lam)))))
        t4 = 1.0 + rng.uniform(-0.5, 0.5, 4)
        Hh = H_from_hops(k, hops_primitive(t4, 16.0 * lam))
        worst_generic_t = max(worst_generic_t, float(np.max(np.abs(Hh - H_closed(k, t4, lam)))))
    # hermiticity of the hop list: reverse hop is the conjugate transpose
    hl = hops_primitive(t_eq, 2.0)
    herm = max(float(np.max(np.abs(H_from_hops(k, hl) - H_from_hops(k, hl).conj().T)))
               for k in rng.uniform(-9, 9, (10, 3)))
    A["two_builds"] = {
        "lambda_given_by_c_equal_1": lam_eff,
        "spread_of_that_ratio_over_20_wave_vectors": float(np.ptp(ratios)),
        "so_c_over_lambda": 1.0 / lam_eff,
        "c_over_lambda_with_the_opposite_Bloch_sign": 1.0 / float(np.mean(ratios_m)),
        "max_abs_difference_hops_minus_closed_form_200_random_k_equal_contacts": worst,
        "max_abs_difference_hops_minus_closed_form_200_random_k_unequal_contacts": worst_generic_t,
        "hop_built_matrix_minus_its_conjugate_transpose": herm,
        "size_of_d1_cross_d2": float(np.linalg.norm(np.cross(D[0], -D[1]))),
        "two_step_amplitude_in_units_of_lambda": float(16.0 * np.linalg.norm(np.cross(D[0], -D[1]))),
        "convention": "amplitude <end|H|start> = i c sigma.(d1 x d2), d1 then d2 the two "
                      "displacement vectors actually traversed (from an A sphere d1 = +d_m, "
                      "d2 = -d_n; from a B sphere d1 = -d_m, d2 = +d_n); Bloch states "
                      "exp(+i k.r), so H_ab(k) = sum <a|H|b> exp(i k.(r_b - r_a)) and the "
                      "contact block is f = sum t_n exp(+i k.d_n) as D15 writes it.  Then "
                      "c = +16 lambda with the SAME c on both colours; the opposite sign of "
                      "the two diagonal blocks of D15 comes from the reversed contact "
                      "vectors of the B spheres, not from a second constant.  With states "
                      "exp(-i k.r) the same hops need c = -16 lambda.",
    }

    # ---------------------------------------------------------------- (a) where the middle levels meet
    def scan(lam, N, shift):
        g = [(np.arange(N) + shift[i]) / N for i in range(3)]
        S = np.stack(np.meshgrid(g[0], g[1], g[2], indexing="ij"), axis=-1).reshape(-1, 3)
        K = S @ BREC
        gap = 2.0 * energy_grid(K, t_eq, lam)
        G3 = gap.reshape(N, N, N)
        ismin = np.ones_like(G3, dtype=bool)
        for sh in itertools.product((-1, 0, 1), repeat=3):
            if sh == (0, 0, 0):
                continue
            ismin &= G3 <= np.roll(G3, sh, axis=(0, 1, 2))
        cand = set(np.flatnonzero(ismin.ravel()).tolist())
        cand |= set(np.argsort(gap)[:300].tolist())        # also the 300 lowest grid points
        zeros, others = {}, {}
        for idx in sorted(cand):
            sol = least_squares(resid5, K[idx], args=(t_eq, lam), method="lm",
                                xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=2000)
            kk = sol.x
            g_ref = 2.0 * float(np.linalg.norm(resid5(kk, t_eq, lam)))
            s = frac_mod(kk)
            key = tuple(np.round(s, 6).tolist())
            if g_ref < 1e-6:
                zeros[key] = min(zeros.get(key, 1e9), g_ref)
            else:
                others[key] = min(others.get(key, 1e9), g_ref)
        xfrac = [tuple(np.round(frac_mod(x), 6).tolist()) for x in XPTS]
        zero_keys = sorted(zeros.keys())
        # distance of each zero from the nearest X, in wave-vector units, after refinement
        dist = []
        for key in zero_keys:
            best = 1e9
            for xf in xfrac:
                ds = np.array(key) - np.array(xf)
                ds = ds - np.round(ds)
                best = min(best, float(np.linalg.norm(ds @ BREC)))
            dist.append(best)
        # least gap on the raw grid outside balls of radius 0.5 around the X points
        dmin = np.full(K.shape[0], 1e9)
        for xf in xfrac:
            ds = S - np.array(xf)[None, :]
            ds = ds - np.round(ds)
            dmin = np.minimum(dmin, np.linalg.norm(ds @ BREC, axis=1))
        far = dmin > 0.5
        return {
            "lambda": lam, "grid_points_a_side": N, "grid_shift_in_grid_steps": list(shift),
            "grid_local_minima_and_lowest_points_refined": len(cand),
            "distinct_meeting_points_gap_below_1e-6": len(zero_keys),
            "meeting_points_in_units_of_b1_b2_b3": [list(k) for k in zero_keys[:12]],
            "their_refined_gaps": [zeros[k] for k in zero_keys[:12]],
            "their_distance_from_the_nearest_X": dist[:12],
            "all_meeting_points_are_X_points": bool(len(zero_keys) > 0 and max(dist) < 1e-6)
            if zero_keys else False,
            "the_three_X_are_all_found": bool(set(xfrac) <= set(zero_keys)),
            "refined_minima_that_are_not_meetings": len(others),
            "least_gap_among_those": (min(others.values()) if others else None),
            "least_gap_on_the_grid_farther_than_0.5_from_every_X": float(gap[far].min()),
            "least_gap_on_the_grid": float(gap.min()),
        }

    scans = []
    for lam in (0.125, -0.125, 0.02, 0.05, 0.3, 1.0):
        scans.append(scan(lam, 40, (0.0, 0.0, 0.0)))
        scans.append(scan(lam, 40, (0.37, 0.11, 0.73)))
    control = scan(0.0, 40, (0.37, 0.11, 0.73))
    # four levels at each X, and the levels there
    lev_at_X = [np.linalg.eigvalsh(H_closed(x, t_eq, 0.125)).tolist() for x in XPTS]
    # closed-form backstop: on a line where f = 0 the gap is 32 |lambda| |sin(phi)|
    # the line: k.(d0-d1) = pi, k.(d0-d2) = phi, k.(d0-d3) = phi + pi
    Mline = np.array([D[0] - D[1], D[0] - D[2], D[0] - D[3]])
    worst_line_f, worst_line_gap = 0.0, 0.0
    for lam in (0.125, 0.02, 1.0):
        for phi in np.linspace(0.0, TWO_PI, 97):
            k = np.linalg.solve(Mline, np.array([math.pi, phi, phi + math.pi]))
            worst_line_f = max(worst_line_f, abs(f_closed(k, t_eq)))
            gapk = 2.0 * float(np.linalg.norm(resid5(k, t_eq, lam)))
            worst_line_gap = max(worst_line_gap, abs(gapk - 32.0 * abs(lam) * abs(math.sin(phi))))
    A["a_meetings"] = {
        "scans": scans,
        "control_lambda_zero_same_scan": {
            "distinct_meeting_points_gap_below_1e-6": control["distinct_meeting_points_gap_below_1e-6"],
            "all_meeting_points_are_X_points": control["all_meeting_points_are_X_points"],
            "note": "with lambda = 0 the middle levels meet along lines, and the same scan "
                    "finds many meeting points that are not X points; so the scan can see lines",
        },
        "levels_at_each_X_lambda_1_over_8": lev_at_X,
        "on_the_lines_where_the_contact_sum_vanishes": {
            "max_abs_f_on_the_line": worst_line_f,
            "max_abs_of_gap_minus_32_abs_lambda_abs_sin_phi": worst_line_gap,
            "reading": "f = 0 needs the four unit phases to cancel in two opposite pairs, "
                       "which is three families of lines through the X points; on them the "
                       "gap is 32 |lambda| |sin phi|, zero only at phi = 0 and pi, the X points",
        },
    }

    # ---------------------------------------------------------------- (b) one speed
    def speed_tensor(lam, x):
        G = dH_closed(x, t_eq, lam)
        M = np.zeros((3, 3))
        dev = 0.0
        for i in range(3):
            for j in range(3):
                ac = G[i] @ G[j] + G[j] @ G[i]
                M[i, j] = float(np.real(np.trace(ac))) / 8.0
                dev = max(dev, float(np.max(np.abs(ac - 2.0 * M[i, j] * np.eye(4)))))
        return M, dev

    b = {}
    M8, dev8 = speed_tensor(0.125, XPTS[0])
    b["speed_squared_tensor_at_X_x_lambda_1_over_8"] = M8.tolist()
    b["anticommutators_of_slopes_minus_multiple_of_unit_matrix"] = dev8
    per_lambda = []
    for lam in (0.02, 0.05, 0.1, 0.125, -0.125, 0.2, 0.5, 1.0):
        row = {"lambda": lam}
        for a in range(3):
            M, dev = speed_tensor(lam, XPTS[a])
            ev = np.sqrt(np.clip(np.linalg.eigvalsh(M), 0, None))
            row["speeds_at_" + "xyz"[a]] = ev.tolist()
            row["own_axis_speed_at_" + "xyz"[a]] = float(math.sqrt(M[a, a]))
        per_lambda.append(row)
    b["speeds_by_lambda"] = per_lambda

    def aniso(lam):
        M, _ = speed_tensor(lam, XPTS[0])
        return M[1, 1] - M[0, 0]          # across-axis speed squared minus own-axis speed squared

    lam_grid = np.linspace(-3.0, 3.0, 6001)
    vals = np.array([aniso(l) for l in lam_grid])
    roots = []
    for i in range(len(lam_grid) - 1):
        if vals[i] == 0.0:
            roots.append(float(lam_grid[i]))
        elif vals[i] * vals[i + 1] < 0:
            roots.append(float(brentq(aniso, lam_grid[i], lam_grid[i + 1], xtol=1e-15)))
    b["values_of_lambda_with_one_speed_found_between_-3_and_3"] = roots
    # the two transverse speeds are always equal; check M_yy = M_zz = 64 lambda^2, M_xx = 1, off-diagonals 0
    worst_form = 0.0
    for lam in rng.uniform(-3, 3, 50):
        for a in range(3):
            M, _ = speed_tensor(lam, XPTS[a])
            target = 64.0 * lam * lam * np.eye(3)
            target[a, a] = 1.0
            worst_form = max(worst_form, float(np.max(np.abs(M - target))))
    b["max_abs_of_speed_squared_tensor_minus_diag_form_t2_64lam2_64lam2"] = worst_form
    # direct: slopes of the levels at lambda = +-1/8 in 500 random directions at each X
    direct = {}
    for lam in (0.125, -0.125):
        worst_s = 0.0
        for a in range(3):
            for _ in range(500):
                n = rng.normal(size=3)
                n /= np.linalg.norm(n)
                q = 1e-5 * n
                ev = np.linalg.eigvalsh(H_closed(XPTS[a] + q, t_eq, lam))
                worst_s = max(worst_s, float(np.max(np.abs(np.abs(ev) / 1e-5 - 1.0))))
        direct[str(lam)] = worst_s
    b["max_abs_of_slope_minus_1_in_500_random_directions_at_each_X_offset_1e-5"] = direct
    # direction dependence away from 1/8
    lam = 0.05
    sl = []
    for _ in range(500):
        n = rng.normal(size=3)
        n /= np.linalg.norm(n)
        ev = np.linalg.eigvalsh(H_closed(XPTS[0] + 1e-5 * n, t_eq, lam))
        sl.append(float(np.max(ev)) / 1e-5)
    b["at_lambda_0.05_slopes_in_500_random_directions_min_max"] = [min(sl), max(sl)]
    b["speed_in_units_of_t_times_cube_side_over_hbar"] = 1.0
    b["speed_in_units_of_t_times_contact_length_over_hbar"] = 4.0 / math.sqrt(3.0)
    A["b_one_speed"] = b

    # ---------------------------------------------------------------- (c) rest rates
    c = {}
    lam = 0.125
    worst_exact, worst_fo = 0.0, 0.0
    for _ in range(200):
        dl = 1e-4 * rng.uniform(-1, 1, 4)
        t4 = 1.0 + dl
        for a in range(3):
            ev = np.linalg.eigvalsh(H_closed(XPTS[a], t4, lam))
            m_pred = abs(float(XSIGN[a] @ dl))
            worst_exact = max(worst_exact, float(np.max(np.abs(np.abs(ev) - m_pred))))
    # fixed patterns at exactly 1e-4
    fixed = []
    for dl in (1e-4 * np.array([1, 0, 0, 0.]), 1e-4 * np.array([1, -1, 0, 0.]),
               1e-4 * np.array([1, 0.5, -0.25, 0.3]), 1e-4 * np.array([1, 1, 1, 1.])):
        row = {"delta": dl.tolist(), "levels_at_X": [], "predicted_rest_rates": []}
        for a in range(3):
            ev = np.linalg.eigvalsh(H_closed(XPTS[a], 1.0 + dl, lam))
            row["levels_at_X"].append(ev.tolist())
            row["predicted_rest_rates"].append(abs(float(XSIGN[a] @ dl)))
        fixed.append(row)
    c["rest_rate_at_X_minus_abs_signed_sum_200_random_delta_up_to_1e-4"] = worst_exact
    c["fixed_patterns_at_1e-4"] = fixed
    # is the least gap near X really at X?  minimise the gap near each X for delta of 1e-4 and 4e-3
    shift_rows = []
    for size in (1e-4, 4e-3):
        dl = size * np.array([1.0, 0.6, -0.3, 0.2])
        for a in range(3):
            sol = least_squares(resid5, XPTS[a] + np.array([3e-3, -2e-3, 1e-3]),
                                args=(1.0 + dl, lam), method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15)
            shift_rows.append({
                "delta_scale": size, "X": "xyz"[a],
                "least_level_near_X": float(np.linalg.norm(resid5(sol.x, 1.0 + dl, lam))),
                "level_at_X": float(np.linalg.norm(resid5(XPTS[a], 1.0 + dl, lam))),
                "distance_of_the_least_from_X": float(np.linalg.norm(sol.x - XPTS[a])),
            })
    c["least_level_near_each_X"] = shift_rows

    # the shape of the levels near each X: sqrt((speed*offset)^2 + rest^2), speed = 1
    dirs = [np.array(v, dtype=float) for v in
            ((1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1))]
    for _ in range(300):
        n = rng.normal(size=3)
        dirs.append(n / np.linalg.norm(n))
    OFF = 2e-3

    def shape_test(dl):
        """For one pattern of deltas: per X, the rest rate and the worst |level - form|."""
        rows = []
        for a in range(3):
            m = abs(float(XSIGN[a] @ dl))
            worst_abs = 0.0
            for n in dirs:
                ev = np.linalg.eigvalsh(H_closed(XPTS[a] + OFF * n, 1.0 + dl, lam))
                form = math.sqrt(OFF * OFF + m * m)
                worst_abs = max(worst_abs, float(np.max(np.abs(np.abs(ev) - form))))
            rows.append((m, worst_abs))
        return rows

    readings = {}
    # reading 1: one contact changed by +-4e-3
    r1 = []
    for n in range(4):
        for sg in (1.0, -1.0):
            dl = np.zeros(4)
            dl[n] = sg * 4e-3
            for (m, w) in shape_test(dl):
                r1.append((m, w))
    readings["one_contact_changed_by_4e-3"] = {
        "cases_times_X": len(r1),
        "rest_rates": sorted(set(round(m, 12) for m, _ in r1)),
        "worst_departure_over_rest_rate": max(w / m for m, w in r1),
        "worst_departure_absolute": max(w for _, w in r1),
    }
    # reading 2: every contact changed by +-4e-3, all 16 choices of sign
    r2 = []
    for sg in itertools.product((1.0, -1.0), repeat=4):
        dl = 4e-3 * np.array(sg)
        for (m, w) in shape_test(dl):
            r2.append((m, w))
    nz = [(m, w) for m, w in r2 if m > 1e-12]
    zz = [(m, w) for m, w in r2 if m <= 1e-12]
    readings["every_contact_changed_by_plus_or_minus_4e-3_all_16_sign_choices"] = {
        "cases_times_X": len(r2),
        "with_a_rest_rate": len(nz),
        "rest_rates_found": sorted(set(round(m, 12) for m, _ in r2)),
        "worst_departure_over_rest_rate_where_there_is_one": max(w / m for m, w in nz),
        "cases_times_X_with_no_rest_rate": len(zz),
        "worst_departure_absolute_where_there_is_none": max(w for _, w in zz) if zz else None,
        "note": "where the signed sum vanishes there is no rest rate and a tolerance of "
                "2 per cent of it is nought; the levels there follow speed times offset "
                "to the absolute figure given",
    }
    # reading 3: each delta drawn evenly between -4e-3 and +4e-3, 200 draws
    r3 = []
    for _ in range(200):
        dl = 4e-3 * rng.uniform(-1, 1, 4)
        for (m, w) in shape_test(dl):
            r3.append((m, w))
    fails = [(m, w) for m, w in r3 if w > 0.02 * m]
    passes = [(m, w) for m, w in r3 if w <= 0.02 * m]
    readings["each_delta_drawn_evenly_between_-4e-3_and_4e-3_200_draws"] = {
        "cases_times_X": len(r3),
        "within_2_per_cent_of_the_rest_rate": len(passes),
        "outside": len(fails),
        "largest_rest_rate_among_those_outside": max(m for m, _ in fails) if fails else None,
        "smallest_rest_rate_among_those_within": min(m for m, _ in passes) if passes else None,
        "worst_departure_over_rest_rate": max(w / m for m, w in r3),
        "median_departure_over_rest_rate": float(np.median([w / m for m, w in r3])),
        "worst_departure_absolute": max(w for _, w in r3),
        "worst_departure_over_rest_rate_among_rest_rates_above_2e-3":
            max((w / m for m, w in r3 if m > 2e-3), default=None),
    }
    # reading 4: a pattern of length 4e-3 in a random direction among the four contacts, 200 draws
    r4 = []
    for _ in range(200):
        v = rng.normal(size=4)
        dl = 4e-3 * v / np.linalg.norm(v)
        for (m, w) in shape_test(dl):
            r4.append((m, w))
    fails4 = [(m, w) for m, w in r4 if w > 0.02 * m]
    readings["a_pattern_of_overall_size_4e-3_in_a_random_direction_200_draws"] = {
        "cases_times_X": len(r4),
        "outside_2_per_cent": len(fails4),
        "largest_rest_rate_among_those_outside": max(m for m, _ in fails4) if fails4 else None,
        "worst_departure_over_rest_rate": max(w / m for m, w in r4),
    }
    c["shape_near_X_offsets_2e-3_speed_1_lambda_1_over_8"] = readings
    c["directions_used_per_X"] = len(dirs)
    # where the departure comes from: the contacts' change also changes the slope
    dl = 4e-3 * np.array([1.0, 0.6, -0.3, 0.2])
    G = dH_closed(XPTS[0], 1.0 + dl, lam)
    Mx = np.array([[float(np.real(np.trace(G[i] @ G[j] + G[j] @ G[i]))) / 8.0 for j in range(3)]
                   for i in range(3)])
    c["speed_squared_tensor_at_X_x_with_deltas_4e-3_times_1_0.6_-0.3_0.2"] = Mx.tolist()
    A["c_rest_rates"] = c

    # ---------------------------------------------------------------- (d) sliding one colour
    d = {}
    dlen = float(np.linalg.norm(D[0]))
    worst_prop, worst_true = 0.0, 0.0
    for _ in range(200):
        uu = rng.normal(size=3)
        uu *= 1e-3 / np.linalg.norm(uu)
        dl_lin = np.array([uu @ D[n] / dlen for n in range(4)])         # first-order change of length
        dl_true = np.array([np.linalg.norm(D[n] + uu) - dlen for n in range(4)])
        for a in range(3):
            ev = np.linalg.eigvalsh(H_closed(XPTS[a], 1.0 + dl_lin, lam))
            worst_prop = max(worst_prop, abs(float(np.max(ev)) - abs(uu[a]) / dlen))
            ev2 = np.linalg.eigvalsh(H_closed(XPTS[a], 1.0 + dl_true, lam))
            worst_true = max(worst_true, abs(float(np.max(ev2)) - abs(uu[a]) / dlen))
    d["rate_minus_abs_u_a_over_contact_length_200_random_slides_of_1e-3_first_order_lengths"] = worst_prop
    d["the_same_with_exact_changed_lengths"] = worst_true
    d["constant_of_proportion_rate_over_abs_u_a_for_unit_strength_per_unit_length"] = 1.0 / dlen
    d["sum_of_signed_contact_vectors_at_each_X"] = [(XSIGN[a] @ D).tolist() for a in range(3)]
    # the cube's own directions: axes of its 24 turns
    axes = {}
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            R = np.zeros((3, 3))
            for i in range(3):
                R[i, perm[i]] = sg[i]
            if abs(np.linalg.det(R) - 1.0) > 1e-9 or np.allclose(R, np.eye(3)):
                continue
            w, V = np.linalg.eig(R)
            ax = np.real(V[:, np.argmin(np.abs(w - 1.0))])
            ax = ax / np.max(np.abs(ax))
            ax = np.round(ax, 9)
            if ax[np.flatnonzero(np.abs(ax) > 1e-9)[0]] < 0:
                ax = -ax
            axes[tuple(float(v) + 0.0 for v in ax)] = True
    fam = {}
    for ax in axes:
        key = tuple(sorted(abs(v) for v in ax))
        fam.setdefault(key, []).append(ax)
    d["axes_of_the_cubes_24_turns"] = len(axes)
    d["families_by_sizes_of_components"] = {str(k): len(v) for k, v in fam.items()}
    rates_by_family = {}
    for key, members in fam.items():
        got = set()
        for ax in members:
            uu = 1e-3 * np.array(ax) / np.linalg.norm(ax)
            dl = np.array([uu @ D[n] / dlen for n in range(4)])
            r = [float(np.max(np.linalg.eigvalsh(H_closed(XPTS[a], 1.0 + dl, lam)))) for a in range(3)]
            r = np.array(sorted(r))
            got.add(tuple(np.round(r / r.max(), 9).tolist()))
        rates_by_family[str(key)] = [list(g) for g in sorted(got)]
    d["rates_sorted_and_scaled_to_the_largest_for_a_slide_along_each_family"] = rates_by_family
    A["d_slide"] = d

    # ---------------------------------------------------------------- (e) the two-colour level
    e = {}
    lam = 0.125

    def parts(W, G):
        """Split W into the part that anticommutes with all three slopes (rest rate), the
        part that commutes with all three (level), and the remainder, using the sixteen
        products of a colour matrix and a unit matrix as the basis."""
        Wm = np.zeros((4, 4), dtype=complex)
        Ws = np.zeros((4, 4), dtype=complex)
        Wr = np.zeros((4, 4), dtype=complex)
        ambiguous = 0
        for a in range(4):
            for bb in range(4):
                P = np.kron(PAULI4[a], PAULI4[bb])
                coef = np.trace(P @ W) / 4.0
                signs = []
                for Gi in G:
                    if np.allclose(P @ Gi, Gi @ P, atol=1e-12):
                        signs.append(+1)
                    elif np.allclose(P @ Gi, -Gi @ P, atol=1e-12):
                        signs.append(-1)
                    else:
                        signs.append(0)
                        ambiguous += 1
                if all(s == -1 for s in signs):
                    Wm += coef * P
                elif all(s == +1 for s in signs):
                    Ws += coef * P
                else:
                    Wr += coef * P
        return Wm, Ws, Wr, ambiguous

    rows = []
    for a in range(3):
        G = dH_closed(XPTS[a], t_eq, lam)
        tau_z = np.kron(SZ, I2)                                     # +1 on A, -1 on B
        Wm, Ws, Wr, amb = parts(tau_z, G)
        row = {"X": "xyz"[a],
               "two_colour_level_rest_rate_part_norm": float(np.linalg.norm(Wm)),
               "two_colour_level_level_part_norm": float(np.linalg.norm(Ws)),
               "two_colour_level_remainder_norm": float(np.linalg.norm(Wr)),
               "products_neither_commuting_nor_anticommuting_with_a_slope": amb,
               "anticommutes_with_slope_xyz": [bool(np.allclose(tau_z @ g, -g @ tau_z)) for g in G],
               "commutes_with_slope_xyz": [bool(np.allclose(tau_z @ g, g @ tau_z)) for g in G]}
        # the contact changes, for comparison: dH/dt_n at X
        cl = []
        for n in range(4):
            t4 = np.zeros(4)
            t4[n] = 1.0
            V = H_closed(XPTS[a], t4, 0.0)
            Vm, Vs, Vr, _ = parts(V, G)
            cl.append([float(np.linalg.norm(Vm)), float(np.linalg.norm(Vs)), float(np.linalg.norm(Vr))])
        row["each_contact_change_norms_rest_level_remainder"] = cl
        # how many of the sixteen products are rest-rate parts here
        cnt = 0
        names = []
        for aa in range(4):
            for bb in range(4):
                P = np.kron(PAULI4[aa], PAULI4[bb])
                if all(np.allclose(P @ g, -g @ P) for g in G):
                    cnt += 1
                    names.append("colour_" + PAULI_NAMES[aa] + " x unit_" + PAULI_NAMES[bb])
        row["rest_rate_products_among_the_sixteen"] = names
        rows.append(row)
    e["parts_at_each_X"] = rows
    # what the level does to the meeting: levels at X, and where the middle levels still meet
    mu = 0.01
    e["mu"] = mu
    e["levels_at_X_x_with_the_level"] = np.linalg.eigvalsh(H_closed(XPTS[0], t_eq, lam, mu)).tolist()

    def mid_gap(k):
        ev = np.linalg.eigvalsh(H_closed(k, t_eq, lam, mu))
        return float(ev[2] - ev[1])

    found = []
    for axis in (1, 2):
        for sg in (1.0, -1.0):
            def g1(s, axis=axis, sg=sg):
                q = np.zeros(3)
                q[axis] = sg * s
                ev = np.linalg.eigvalsh(H_closed(XPTS[0] + q, t_eq, lam))
                return float(np.max(ev)) - mu          # level of the unit without mu, minus mu
            s_star = brentq(g1, 1e-6, 0.3, xtol=1e-15)
            q = np.zeros(3)
            q[axis] = sg * s_star
            found.append({"offset_from_X_x": q.tolist(), "middle_gap_there": mid_gap(XPTS[0] + q)})
    e["middle_levels_still_meet_at"] = found
    e["offset_expected_mu_over_8_lambda"] = mu / (8 * lam)
    ring = []
    for ang in np.linspace(0, TWO_PI, 9)[:-1]:
        q = (mu / (8 * lam)) * np.array([0.0, math.cos(ang), math.sin(ang)])
        ring.append(mid_gap(XPTS[0] + q))
    e["middle_gap_round_the_ring_of_that_radius_8_angles"] = ring
    e["least_middle_gap_on_a_fine_scan_near_X_x"] = None
    gg = np.linspace(-0.2, 0.2, 81)
    best = 1e9
    for qy in gg:
        for qz in gg:
            best = min(best, mid_gap(XPTS[0] + np.array([0.0, qy, qz])))
    e["least_middle_gap_on_a_fine_scan_near_X_x"] = best
    A["e_two_colour_level"] = e

    # ---------------------------------------------------------------- (f) the X points modulo the net's vectors
    f = {}
    binv = [[Fraction(0), Fraction(1, 2), Fraction(1, 2)],
            [Fraction(1, 2), Fraction(0), Fraction(1, 2)],
            [Fraction(1, 2), Fraction(1, 2), Fraction(0)]]
    bint = [[-1, 1, 1], [1, -1, 1], [1, 1, -1]]
    # check binv is the inverse:  sum_j binv[i][j] * b_j = e_i
    chk = [[sum(binv[i][j] * bint[j][c2] for j in range(3)) for c2 in range(3)] for i in range(3)]
    f["inverse_checked"] = bool(all(chk[i][j] == (1 if i == j else 0) for i in range(3) for j in range(3)))

    def coords(v):       # v in units of 2 pi; returns coefficients along b1,b2,b3
        return [sum(Fraction(v[i]) * binv[i][j] for i in range(3)) for j in range(3)]

    def is_rec(v):
        return all(cc.denominator == 1 for cc in coords(v))

    X = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    f["each_X_in_units_of_b"] = [[str(cc) for cc in coords(x)] for x in X]
    f["each_X_is_itself_a_net_vector"] = [is_rec(x) for x in X]
    f["twice_each_X_in_units_of_b"] = [[str(cc) for cc in coords(tuple(2 * xx for xx in x))] for x in X]
    f["twice_each_X_is_a_net_vector"] = [is_rec(tuple(2 * xx for xx in x)) for x in X]
    f["sum_of_the_three_in_units_of_b"] = [str(cc) for cc in coords((1, 1, 1))]
    f["sum_of_the_three_is_a_net_vector"] = is_rec((1, 1, 1))
    f["difference_of_two_X_is_a_net_vector"] = [is_rec(tuple(X[i][c2] - X[j][c2] for c2 in range(3)))
                                                for (i, j) in ((0, 1), (0, 2), (1, 2))]
    f["X_x_plus_X_y_minus_X_z_is_a_net_vector"] = is_rec((1, 1, -1))
    prim = [(0, Fraction(1, 2), Fraction(1, 2)), (Fraction(1, 2), 0, Fraction(1, 2)),
            (Fraction(1, 2), Fraction(1, 2), 0)]
    signs = []
    for x in X:
        row = []
        for a in prim:
            turns = sum(Fraction(x[i]) * a[i] for i in range(3))     # in units of 2 pi
            row.append(1 if turns.denominator == 1 else (-1 if (2 * turns).denominator == 1 else None))
        signs.append(row)
    f["signs_under_the_three_shortest_shifts_of_the_net"] = signs
    f["product_of_the_three_signs"] = [int(np.prod(r)) for r in signs]
    f["reading"] = "the three X with the zone centre form the group of two signs: each is " \
                   "its own reverse, any two add to the third; a copy is named by its signs " \
                   "under two of the three shortest shifts, the third being their product"
    A["f_label"] = f

    # ---------------------------------------------------------------- the kept number, on the cube cell
    kn = {}
    FCC = np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]])
    pos = [FCC[j] for j in range(4)] + [FCC[j] + D[0] for j in range(4)]

    def locate(r):
        for a2, p in enumerate(pos):
            v = r - p
            if np.allclose(v, np.round(v), atol=1e-9):
                return a2
        raise RuntimeError("not a sphere of the net")

    def H_cube(q, T, c16, level=None, second=None):
        """16x16 Bloch matrix of the eight-sphere cube cell.  T[j][n]: strength of the
        contact from A sphere j along d_n.  level[a]: a level on sphere a.  second[a]:
        a factor on the two-step hops that start on sphere a (kept Hermitian by averaging)."""
        H = np.zeros((16, 16), dtype=complex)
        for j in range(4):
            for n in range(4):
                bidx = locate(pos[j] + D[n])
                ph = np.exp(1j * (q @ D[n]))
                H[2 * j:2 * j + 2, 2 * bidx:2 * bidx + 2] += T[j][n] * I2 * ph
                H[2 * bidx:2 * bidx + 2, 2 * j:2 * j + 2] += T[j][n] * I2 * np.conj(ph)
        for a2 in range(8):
            sgn = 1.0 if a2 < 4 else -1.0
            for m in range(4):
                for n in range(4):
                    if m == n:
                        continue
                    d1, d2 = sgn * D[m], -sgn * D[n]
                    e2 = locate(pos[a2] + d1 + d2)
                    fac = 1.0
                    if second is not None:
                        fac = 0.5 * (second[a2] + second[e2])
                    Mh = 1j * c16 * fac * sdot(np.cross(d1, d2))
                    H[2 * e2:2 * e2 + 2, 2 * a2:2 * a2 + 2] += Mh * np.exp(-1j * (q @ (d1 + d2)))
        if level is not None:
            for a2 in range(8):
                H[2 * a2:2 * a2 + 2, 2 * a2:2 * a2 + 2] += level[a2] * I2
        return H

    KS = [np.zeros(3), XPTS[0], XPTS[1], XPTS[2]]
    U = np.zeros((16, 16), dtype=complex)
    for ik, K in enumerate(KS):
        for col in range(2):
            for s in range(2):
                for j in range(4):
                    a2 = j + 4 * col
                    U[2 * a2 + s, 4 * ik + 2 * col + s] = 0.5 * np.exp(1j * (K @ pos[a2]))
    kn["plane_wave_basis_is_unitary"] = float(np.max(np.abs(U.conj().T @ U - np.eye(16))))

    def blocks(Hc):
        Hb = U.conj().T @ Hc @ U
        off_xx = 0.0          # between different X points
        off_gx = 0.0          # between the zone centre and an X
        for i in range(4):
            for j in range(4):
                if i == j:
                    continue
                v = float(np.max(np.abs(Hb[4 * i:4 * i + 4, 4 * j:4 * j + 4])))
                if i > 0 and j > 0:
                    off_xx = max(off_xx, v)
                else:
                    off_gx = max(off_gx, v)
        return Hb, off_xx, off_gx

    lam = 0.125
    # (i) contact strengths t + delta_n, the same in every two-sphere cell
    w_block, w_xx, w_gx = 0.0, 0.0, 0.0
    for trial in range(200):
        dl = rng.uniform(-0.3, 0.3, 4) if trial % 2 else 1e-3 * rng.uniform(-1, 1, 4)
        T = np.tile(1.0 + dl, (4, 1))
        q = np.zeros(3) if trial < 100 else rng.uniform(-math.pi, math.pi, 3)
        Hb, oxx, ogx = blocks(H_cube(q, T, 16.0 * lam))
        w_xx, w_gx = max(w_xx, oxx), max(w_gx, ogx)
        for ik, K in enumerate(KS):
            w_block = max(w_block, float(np.max(np.abs(
                Hb[4 * ik:4 * ik + 4, 4 * ik:4 * ik + 4] - H_closed(q + K, 1.0 + dl, lam)))))
    kn["contacts_t_plus_delta_n_same_in_every_two_sphere_cell_200_cases"] = {
        "half_at_the_cube_cells_zero_wave_vector_half_at_random_ones": True,
        "largest_element_joining_two_different_X": w_xx,
        "largest_element_joining_an_X_to_the_zone_centre": w_gx,
        "each_diagonal_block_minus_D15_closed_form_at_that_wave_vector": w_block,
    }
    # (ii) anything that repeats with the two-sphere cell: also a level on each colour, and a
    #      different strength of the two-step hop on each colour
    w_xx2 = 0.0
    for trial in range(100):
        dl = rng.uniform(-0.3, 0.3, 4)
        T = np.tile(1.0 + dl, (4, 1))
        la, lb = rng.uniform(-0.3, 0.3, 2)
        level = np.array([la] * 4 + [lb] * 4)
        sa, sb = 1.0 + rng.uniform(-0.3, 0.3, 2)
        second = np.array([sa] * 4 + [sb] * 4)
        q = rng.uniform(-math.pi, math.pi, 3) if trial % 2 else np.zeros(3)
        _, oxx, ogx = blocks(H_cube(q, T, 16.0 * lam, level=level, second=second))
        w_xx2 = max(w_xx2, oxx, ogx)
    kn["contacts_levels_and_two_step_strengths_repeating_with_the_two_sphere_cell_100_cases"] = {
        "largest_element_joining_different_wave_vectors": w_xx2}
    # (iii) patterns that repeat with the cube cell but not with the two-sphere cell
    eps = 1e-4
    w_gen = []
    for trial in range(100):
        dT = eps * rng.uniform(-1, 1, (4, 4))             # sixteen independent contact strengths
        _, oxx, ogx = blocks(H_cube(np.zeros(3), 1.0 + dT, 16.0 * lam))
        w_gen.append(oxx)
    kn["sixteen_independent_contact_strengths_in_the_cube_cell_size_1e-4_100_cases"] = {
        "largest_element_joining_two_different_X_min_over_cases": float(min(w_gen)),
        "median": float(np.median(w_gen)),
        "max": float(max(w_gen)),
        "in_units_of_the_size_of_delta_median": float(np.median(w_gen)) / eps,
    }
    # a pattern with one wave vector: contact strengths that alternate as exp(i X_z . R)
    which = {}
    for ia, name in enumerate(("X_x", "X_y", "X_z")):
        dl = eps * np.array([1.0, 0.6, -0.3, 0.2])
        sgn = np.array([np.real(np.exp(1j * (XPTS[ia] @ FCC[j]))) for j in range(4)])
        T = 1.0 + sgn[:, None] * dl[None, :]
        Hb, oxx, ogx = blocks(H_cube(np.zeros(3), T, 16.0 * lam))
        pairs = {}
        lab = ["centre", "X_x", "X_y", "X_z"]
        for i in range(4):
            for j in range(i + 1, 4):
                pairs[lab[i] + " with " + lab[j]] = float(np.max(np.abs(Hb[4 * i:4 * i + 4, 4 * j:4 * j + 4])))
        # the twelve levels that sat at zero: with and without the joining blocks
        low_full = np.sort(np.abs(np.linalg.eigvalsh(Hb)))[:12]
        Hd = np.zeros_like(Hb)
        for i in range(4):
            Hd[4 * i:4 * i + 4, 4 * i:4 * i + 4] = Hb[4 * i:4 * i + 4, 4 * i:4 * i + 4]
        low_diag = np.sort(np.abs(np.linalg.eigvalsh(Hd)))[:12]
        which["contacts_alternating_with_wave_vector_" + name] = {
            "sign_on_the_four_two_sphere_cells": sgn.tolist(),
            "largest_element_between": pairs,
            "twelve_lowest_levels_sizes": low_full.tolist(),
            "the_same_with_the_joining_blocks_struck_out": low_diag.tolist(),
        }
    kn["contacts_alternating_among_the_four_two_sphere_cells_of_the_cube"] = which
    # a level on each of the eight spheres of the cube cell
    w_lev = []
    for trial in range(50):
        level = eps * rng.uniform(-1, 1, 8)
        _, oxx, ogx = blocks(H_cube(np.zeros(3), np.ones((4, 4)), 16.0 * lam, level=level))
        w_lev.append(oxx)
    kn["a_level_on_each_of_the_eight_spheres_size_1e-4_50_cases"] = {
        "largest_element_joining_two_different_X_median_in_units_of_the_size": float(np.median(w_lev)) / eps}
    kn["reading"] = ("The X points 2 pi (1,0,0) and so on are all wave vectors of the CUBE "
                     "cell's own net 2 pi (integers).  So a pattern that repeats with the "
                     "two-sphere cell (shifts by half a cube side along two axes at once) "
                     "never joins different X points, but a pattern that repeats only with "
                     "the cube cell can: one alternating with wave vector X_c joins the "
                     "other two X points at first order.")
    A["kept_number"] = kn

    # extra, outside the lines: if sliding one colour also changes the corner of the two-step hop
    ex = {}
    worst_x = 0.0
    for _ in range(50):
        uu = rng.normal(size=3)
        uu *= 1e-2 / np.linalg.norm(uu)
        hl = []
        for m in range(4):
            for n in range(4):
                if m == n:
                    continue
                d1, d2 = D[m] + uu, -(D[n] + uu)
                hl.append((0, 0, -(d1 + d2), 1j * 2.0 * sdot(np.cross(d1, d2))))
                d1, d2 = -(D[m] + uu), D[n] + uu
                hl.append((1, 1, -(d1 + d2), 1j * 2.0 * sdot(np.cross(d1, d2))))
        for a in range(3):
            worst_x = max(worst_x, float(np.max(np.abs(H_from_hops(XPTS[a], hl)))))
    ex["two_step_block_at_each_X_when_the_contact_vectors_in_the_cross_product_are_the_slid_ones"] = worst_x
    ex["reading"] = "a slide of 1e-2 changes d1 x d2 in every two-step hop, yet the two-step " \
                    "block at each X stays nought: the slide's rest rates come from the contacts alone"
    A["extra_slide_and_the_two_step_hop"] = ex
    return A


# =====================================================================================
# PART B.  SIMPLE CUBIC WITH A THIRD OF A TURN (D16)
# =====================================================================================
PHI = TWO_PI / 3.0


def amp_D16(r, mu):
    """Amplitude <r + e_mu | H | r> of the rule D16, t = 1."""
    x, y, z = r
    if mu == 0:
        return 1.0 + 0j
    if mu == 1:
        return np.exp(1j * PHI * x)
    return np.exp(1j * PHI * (y - x))


def amp_alt(r, mu):
    """The same flux in a gauge that repeats under the shift (1,1,1): hops along x plain,
    along y with phase phi (x - z), along z with phase phi (z - x)."""
    x, y, z = r
    if mu == 0:
        return 1.0 + 0j
    if mu == 1:
        return np.exp(1j * PHI * (x - z))
    return np.exp(1j * PHI * (z - x))


def ring_phase(amp, r, mu, nu):
    """Phase, in turns, picked up round the square from r: +mu, +nu, -mu, -nu."""
    r = np.array(r)
    e = np.eye(3, dtype=int)
    w = amp(r, mu) * amp(r + e[mu], nu) * np.conj(amp(r + e[nu], mu)) * np.conj(amp(r, nu))
    return float(np.angle(w) / TWO_PI)


def H_cell(L, q, amp=amp_D16, with_dH=False):
    """Bloch matrix on a cell of L = (Lx, Ly, Lz) spheres, states exp(i q.r) on every sphere,
    so every hop along +mu carries exp(-i q_mu)."""
    Lx, Ly, Lz = L
    N = Lx * Ly * Lz

    def idx(x, y, z):
        return ((x % Lx) * Ly + (y % Ly)) * Lz + (z % Lz)

    Hh = np.zeros((N, N), dtype=complex)
    dh = [np.zeros((N, N), dtype=complex) for _ in range(3)]
    e = np.eye(3, dtype=int)
    for x in range(Lx):
        for y in range(Ly):
            for z in range(Lz):
                i = idx(x, y, z)
                for mu in range(3):
                    j = idx(x + e[mu][0], y + e[mu][1], z + e[mu][2])
                    a = amp((x, y, z), mu) * np.exp(-1j * q[mu])
                    Hh[j, i] += a
                    dh[mu][j, i] += -1j * a
    H = Hh + Hh.conj().T
    if with_dH:
        return H, [g + g.conj().T for g in dh]
    return H


def H_cell_batch(L, Q):
    """Levels for many wave vectors Q (rows) on a cell L with the rule D16."""
    Lx, Ly, Lz = L
    N = Lx * Ly * Lz

    def idx(x, y, z):
        return ((x % Lx) * Ly + (y % Ly)) * Lz + (z % Lz)

    e = np.eye(3, dtype=int)
    Hh = np.zeros((Q.shape[0], N, N), dtype=complex)
    for x in range(Lx):
        for y in range(Ly):
            for z in range(Lz):
                i = idx(x, y, z)
                for mu in range(3):
                    j = idx(x + e[mu][0], y + e[mu][1], z + e[mu][2])
                    Hh[:, j, i] += amp_D16((x, y, z), mu) * np.exp(-1j * Q[:, mu])
    H = Hh + np.conj(np.transpose(Hh, (0, 2, 1)))
    return np.linalg.eigvalsh(H)


def H_centre_cell(kappa):
    """Nine-sphere cell of the net of shifts {(a,b,c): a = b = c modulo 3}, in the gauge
    amp_alt, which repeats under those shifts.  A sphere (x,y,z) belongs to the class
    (x - z, y - z) modulo 3."""
    def idx(cx, cy):
        return (cx % 3) * 3 + (cy % 3)

    Hh = np.zeros((9, 9), dtype=complex)
    for x in range(3):
        for y in range(3):
            i = idx(x, y)
            r = (x, y, 0)
            Hh[idx(x + 1, y), i] += amp_alt(r, 0) * np.exp(-1j * kappa[0])
            Hh[idx(x, y + 1), i] += amp_alt(r, 1) * np.exp(-1j * kappa[1])
            Hh[idx(x - 1, y - 1), i] += amp_alt(r, 2) * np.exp(-1j * kappa[2])   # (x,y,1) ~ (x-1,y-1,0)
    return Hh + Hh.conj().T


def group_levels(ev, tol):
    """Multiplicities of the levels, grouping neighbours closer than tol."""
    ev = np.sort(ev)
    groups = [[ev[0]]]
    for v in ev[1:]:
        if v - groups[-1][-1] <= tol:
            groups[-1].append(v)
        else:
            groups.append([v])
    return [len(g) for g in groups], [float(np.mean(g)) for g in groups]


def part_B():
    B = {}
    rng = np.random.default_rng(20261225)
    L1 = (3, 3, 1)
    L3 = (3, 3, 3)
    REC1 = np.array([TWO_PI / 3, TWO_PI / 3, TWO_PI])

    # ---------------------------------------------------------------- the flux
    fl = {}
    kinds = {"x_then_y": (0, 1), "y_then_z": (1, 2), "z_then_x": (2, 0)}
    for name, (mu, nu) in kinds.items():
        vals = [ring_phase(amp_D16, (x, y, z), mu, nu)
                for x in range(3) for y in range(3) for z in range(3)]
        fl[name] = {"turns_at_27_places_min": min(vals), "max": max(vals)}
    fl["rule_repeats_under_shifts_3_0_0__0_3_0__0_0_1"] = bool(all(
        abs(amp_D16((x + sx, y + sy, z + sz), mu) - amp_D16((x, y, z), mu)) < 1e-12
        for x in range(3) for y in range(3) for z in range(2) for mu in range(3)
        for (sx, sy, sz) in ((3, 0, 0), (0, 3, 0), (0, 0, 1))))
    fl["rule_repeats_under_shift_1_1_0"] = bool(all(
        abs(amp_D16((x + 1, y + 1, z), mu) - amp_D16((x, y, z), mu)) < 1e-12
        for x in range(3) for y in range(3) for z in range(1) for mu in range(3)))
    fl["rule_repeats_under_shift_1_0_0"] = bool(all(
        abs(amp_D16((x + 1, y, z), mu) - amp_D16((x, y, z), mu)) < 1e-12
        for x in range(3) for y in range(3) for z in range(1) for mu in range(3)))
    # from the 27-sphere matrix itself: product of the four elements round a square
    H27 = H_cell(L3, np.zeros(3))

    def i27(x, y, z):
        return ((x % 3) * 3 + (y % 3)) * 3 + (z % 3)

    e = np.eye(3, dtype=int)
    vals = []
    for x in range(3):
        for y in range(3):
            for z in range(3):
                for (mu, nu) in kinds.values():
                    r0 = np.array([x, y, z])
                    r1, r2, r3 = r0 + e[mu], r0 + e[mu] + e[nu], r0 + e[nu]
                    w = (H27[i27(*r1), i27(*r0)] * H27[i27(*r2), i27(*r1)]
                         * H27[i27(*r3), i27(*r2)] * H27[i27(*r0), i27(*r3)])
                    vals.append(float(np.angle(w) / TWO_PI))
    fl["from_the_27_sphere_matrix_81_squares_turns_min_max"] = [min(vals), max(vals)]
    fl["flux_direction"] = "one third of a turn through the x-y, y-z and z-x squares, each taken " \
                           "in the cyclic sense: the flux lies along (1,1,1)"
    B["flux"] = fl

    # ---------------------------------------------------------------- (a) how often each level comes
    a = {}
    rows = []
    min_spacing = 1e9
    all_single = True
    worst_shift = 0.0
    for _ in range(20):
        q = rng.uniform(0, 1, 3) * REC1
        ev = np.linalg.eigvalsh(H_cell(L1, q))
        mult, _ = group_levels(ev, 1e-9)
        min_spacing = min(min_spacing, float(np.min(np.diff(np.sort(ev)))))
        all_single &= (mult == [1] * 9)
        ev2 = np.linalg.eigvalsh(H_cell(L1, q + np.array([0, 0, TWO_PI / 3])))
        worst_shift = max(worst_shift, float(np.max(np.abs(np.sort(ev) - np.sort(ev2)))))
        if len(rows) < 3:
            rows.append({"q": q.tolist(), "nine_levels": np.sort(ev).tolist(), "multiplicities": mult})
    a["cell_3x3x1_nine_states"] = {
        "wave_vectors": 20,
        "every_level_single_at_every_one_of_them": bool(all_single),
        "least_spacing_between_neighbouring_levels_over_the_20": min_spacing,
        "nine_levels_at_q_and_at_q_shifted_by_a_third_of_the_zone_along_z_max_difference": worst_shift,
        "first_three_cases": rows,
    }
    rows = []
    all_triple = True
    worst_split = 0.0
    for _ in range(20):
        q = rng.uniform(0, 1, 3) * (TWO_PI / 3)
        ev = np.linalg.eigvalsh(H_cell(L3, q))
        mult, _ = group_levels(ev, 1e-9)
        all_triple &= (mult == [3] * 9)
        evs = np.sort(ev).reshape(9, 3)
        worst_split = max(worst_split, float(np.max(evs[:, 2] - evs[:, 0])))
        if len(rows) < 2:
            rows.append({"q": q.tolist(), "multiplicities": mult})
    a["cell_3x3x3_27_states"] = {
        "wave_vectors": 20,
        "every_level_three_times_to_1e-9": bool(all_triple),
        "largest_spread_inside_a_triple": worst_split,
        "first_two_cases": rows,
    }
    # the nine-sphere cell of the shifts that commute with all the rule's shifts
    alt_flux = []
    for (mu, nu) in kinds.values():
        alt_flux += [ring_phase(amp_alt, (x, y, z), mu, nu)
                     for x in range(3) for y in range(3) for z in range(3)]
    alt_rep = bool(all(abs(amp_alt((x + 1, y + 1, z + 1), mu) - amp_alt((x, y, z), mu)) < 1e-12
                       for x in range(3) for y in range(3) for z in range(3) for mu in range(3)))
    all_triple_c = True
    worst_split_c = 0.0
    for _ in range(20):
        kap = rng.uniform(-math.pi, math.pi, 3)
        ev = np.linalg.eigvalsh(H_centre_cell(kap))
        mult, _ = group_levels(ev, 1e-9)
        all_triple_c &= (mult == [3] * 3)
        evs = np.sort(ev).reshape(3, 3)
        worst_split_c = max(worst_split_c, float(np.max(evs[:, 2] - evs[:, 0])))
    a["nine_sphere_cell_of_the_shifts_a_b_c_with_a_equal_b_equal_c_modulo_3"] = {
        "gauge": "hops along x plain, along y with phase phi (x - z), along z with phase phi (z - x)",
        "its_flux_through_every_square_turns_min_max": [min(alt_flux), max(alt_flux)],
        "it_repeats_under_the_shift_1_1_1": alt_rep,
        "wave_vectors": 20,
        "three_levels_each_three_times_to_1e-9": bool(all_triple_c),
        "largest_spread_inside_a_triple": worst_split_c,
    }
    # closed form behind it: every level solves E^3 - 9 E + C = 0 with three values of C at each q
    worstC, worst_mean, worst_cos = 0.0, 0.0, 0.0
    for _ in range(20):
        q = rng.uniform(0, 1, 3) * REC1
        ev = np.sort(np.linalg.eigvalsh(H_cell(L1, q)))
        Cs = np.sort(-(ev ** 3 - 9.0 * ev))
        multC, valsC = group_levels(Cs, 1e-8)
        if multC != [3, 3, 3]:
            worstC = 1e9
            continue
        base = -2.0 * (math.cos(3 * q[0]) + math.cos(3 * q[1]) + math.cos(3 * q[2]))
        worst_mean = max(worst_mean, abs(float(np.mean(valsC)) - base))
        pred = np.sort([base + 6.0 * math.cos(q[0] + q[1] + q[2] + TWO_PI * m / 3) for m in range(3)])
        worst_cos = max(worst_cos, float(np.max(np.abs(np.sort(valsC) - pred))))
    a["closed_form"] = {
        "the_nine_levels_give_three_values_of_C_each_three_times": bool(worstC < 1e8),
        "mean_C_minus_[-2 sum cos 3 q_a]": worst_mean,
        "the_three_C_minus_[-2 sum cos 3 q_a + 6 cos(q_x+q_y+q_z + 2 pi m/3)]": worst_cos,
        "reading": "at a wave vector of the 3x3x1 cell the nine levels are the roots of three "
                   "different cubics E^3 - 9 t^2 E + C_m = 0, m = 0, 1, 2; they are nine "
                   "different numbers.  Shifting q_z by a third of the zone permutes the three "
                   "cubics, so each level recurs at three wave vectors",
    }
    B["a_three_times"] = a

    # ---------------------------------------------------------------- (b) where levels 3 and 4 meet
    b = {}

    def refine(q0):
        q = np.array(q0, dtype=float)
        for it in range(200):
            H, dHs = H_cell(L1, q, with_dH=True)
            w, V = np.linalg.eigh(H)
            P = V[:, [2, 3]]
            gap = w[3] - w[2]
            J = np.zeros((3, 3))
            tilt = np.zeros(3)
            for j in range(3):
                hj = P.conj().T @ dHs[j] @ P
                J[0, j] = hj[1, 0].real
                J[1, j] = hj[1, 0].imag
                J[2, j] = 0.5 * (hj[0, 0].real - hj[1, 1].real)
                tilt[j] = 0.5 * (hj[0, 0].real + hj[1, 1].real)
            if abs(np.linalg.det(J)) < 1e-14:
                return q, gap, J, tilt, w, False
            dq = np.linalg.solve(J, np.array([0.0, 0.0, 0.5 * gap]))
            nrm = np.linalg.norm(dq)
            if nrm > 0.05:
                dq *= 0.05 / nrm
            q = q + dq
            if nrm < 1e-14:
                break
        H, dHs = H_cell(L1, q, with_dH=True)
        w, V = np.linalg.eigh(H)
        P = V[:, [2, 3]]
        for j in range(3):
            hj = P.conj().T @ dHs[j] @ P
            J[0, j] = hj[1, 0].real
            J[1, j] = hj[1, 0].imag
            J[2, j] = 0.5 * (hj[0, 0].real - hj[1, 1].real)
            tilt[j] = 0.5 * (hj[0, 0].real + hj[1, 1].real)
        return q, float(w[3] - w[2]), J, tilt, w, True

    def reduce1(q):
        s = q / REC1
        s = s - np.floor(s)
        s[s > 1 - 5e-8] = 0.0
        return s * REC1

    scans = []
    points = {}
    for (N, shift) in (((24, 24, 72), (0.31, 0.57, 0.13)), ((30, 30, 90), (0.5, 0.5, 0.5))):
        g = [(np.arange(N[i]) + shift[i]) / N[i] * REC1[i] for i in range(3)]
        Q = np.stack(np.meshgrid(g[0], g[1], g[2], indexing="ij"), axis=-1).reshape(-1, 3)
        ev = H_cell_batch(L1, Q)
        gap = (ev[:, 3] - ev[:, 2])
        G3 = gap.reshape(N)
        ismin = np.ones_like(G3, dtype=bool)
        for sh in itertools.product((-1, 0, 1), repeat=3):
            if sh == (0, 0, 0):
                continue
            ismin &= G3 <= np.roll(G3, sh, axis=(0, 1, 2))
        cand = np.flatnonzero(ismin.ravel())
        found_here = {}
        not_zero = []
        for idx in cand:
            qf, gf, J, tilt, w, ok = refine(Q[idx])
            if ok and gf < 1e-9:
                key = tuple(np.round(reduce1(qf), 7).tolist())
                found_here[key] = (qf, gf, J, tilt, w)
            else:
                not_zero.append(float(gf))
        points.update(found_here)
        scans.append({
            "grid": list(N), "shift_in_grid_steps": list(shift),
            "grid_points": int(Q.shape[0]),
            "least_gap_on_the_grid": float(gap.min()),
            "largest_level_3_on_the_grid": float(ev[:, 2].max()),
            "least_level_4_on_the_grid": float(ev[:, 3].min()),
            "grid_local_minima": int(len(cand)),
            "distinct_meeting_points_after_refining": len(found_here),
            "refined_minima_that_are_not_meetings": len(not_zero),
            "grid_points_with_gap_below_0.2": int(np.sum(gap < 0.2)),
            "grid_points_with_gap_below_0.1": int(np.sum(gap < 0.1)),
            "grid_points_with_gap_below_0.05": int(np.sum(gap < 0.05)),
        })
        last_Q, last_gap = Q, gap
    keys = sorted(points.keys())
    plist = []
    for key in keys:
        qf, gf, J, tilt, w = points[key]
        sv = np.linalg.svd(J, compute_uv=False)
        plist.append({
            "q_reduced": list(key),
            "q_in_units_of_pi_over_18": (np.array(key) / (math.pi / 18)).tolist(),
            "gap_after_refining": gf,
            "level_there": float(0.5 * (w[2] + w[3])),
            "nine_levels_there": w.tolist(),
            "singular_values_of_the_slope_matrix": sv.tolist(),
            "tilt": tilt.tolist(),
        })
    b["scans"] = scans
    b["meeting_points"] = plist
    b["count_in_the_reduced_zone_of_the_3x3x1_cell"] = len(keys)
    b["minus_root_3"] = -math.sqrt(3.0)
    b["all_at_level_minus_root_3_to"] = max(abs(p["level_there"] + math.sqrt(3.0)) for p in plist) if plist else None
    b["least_singular_value_over_all_points"] = min(min(p["singular_values_of_the_slope_matrix"]) for p in plist) if plist else None
    # every grid point with a small gap lies close to one of the points (so no lines)
    if plist:
        pts = np.array([p["q_reduced"] for p in plist])
        small = last_gap < 0.2
        Qs = last_Q[small]
        dmin = np.full(Qs.shape[0], 1e9)
        for p in pts:
            dq = Qs - p[None, :]
            dq = dq - np.round(dq / REC1[None, :]) * REC1[None, :]
            dmin = np.minimum(dmin, np.linalg.norm(dq, axis=1))
        vmin = min(min(p["singular_values_of_the_slope_matrix"]) for p in plist)
        b["grid_points_with_gap_below_0.2_farthest_from_a_meeting_point"] = float(dmin.max())
        b["bound_0.2_over_twice_the_least_speed"] = 0.2 / (2.0 * vmin)
        # random sample: share of the zone with gap below eps, for three eps (points: eps^3; lines: eps^2)
        QR = rng.uniform(0, 1, (400000, 3)) * REC1[None, :]
        gR = H_cell_batch(L1, QR)
        gR = gR[:, 3] - gR[:, 2]
        counts = {str(eps): int(np.sum(gR < eps)) for eps in (0.4, 0.2, 0.1)}
        b["random_sample_400000_count_with_gap_below"] = counts
        c4, c2, c1 = counts["0.4"], counts["0.2"], counts["0.1"]
        b["growth_exponent_between_0.1_and_0.2"] = math.log(c2 / c1) / math.log(2) if c1 > 0 else None
        b["growth_exponent_between_0.2_and_0.4"] = math.log(c4 / c2) / math.log(2) if c2 > 0 else None
        # small spheres round each point: the gap stays open on them
        sph = []
        for p in plist:
            q0 = np.array(p["q_reduced"])
            gm = 1e9
            for _ in range(400):
                n = rng.normal(size=3)
                n /= np.linalg.norm(n)
                ev = np.linalg.eigvalsh(H_cell(L1, q0 + 0.02 * n))
                gm = min(gm, float(ev[3] - ev[2]))
            sph.append(gm)
        b["least_gap_on_a_sphere_of_radius_0.02_round_each_point"] = sph
        # the same two points per third of the zone: differences between the points
        b["points_differ_by_a_third_of_the_zone_along_z_in_two_families"] = sorted(
            set((round(k[0], 6), round(k[1], 6)) for k in keys))
    # the levels 1-3 never cross above -sqrt3 and 4 never below
    B["b_touching"] = b

    # ---------------------------------------------------------------- (c) speeds at a meeting
    c = {}
    if plist:
        key = keys[0]
        q0, gf, J, tilt, w = points[key]
        E0 = 0.5 * (w[2] + w[3])
        dirs = [np.array([1, 1, 1.]) / math.sqrt(3), np.array([1, -1, 0.]) / math.sqrt(2),
                np.array([1, 1, -2.]) / math.sqrt(6), np.array([1, 0, 0.]), np.array([0, 1, 0.]),
                np.array([0, 0, 1.])]
        for ang in np.linspace(0, TWO_PI, 37)[:-1]:
            dirs.append(math.cos(ang) * dirs[1] + math.sin(ang) * dirs[2])
        for _ in range(2000):
            n = rng.normal(size=3)
            dirs.append(n / np.linalg.norm(n))
        up, dn, pt_up = [], [], []
        for n in dirs:
            r = 2e-4
            e1 = np.linalg.eigvalsh(H_cell(L1, q0 + r * n))
            e2 = np.linalg.eigvalsh(H_cell(L1, q0 + 0.5 * r * n))
            s_up = 2 * (e2[3] - E0) / (0.5 * r) - (e1[3] - E0) / r       # slope with the bend removed
            s_dn = 2 * (e2[2] - E0) / (0.5 * r) - (e1[2] - E0) / r
            up.append(float(s_up))
            dn.append(float(s_dn))
            pt_up.append(float(n @ tilt + np.linalg.norm(J @ n)))
        up, dn, pt_up = np.array(up), np.array(dn), np.array(pt_up)
        c["point_used"] = list(key)
        c["directions"] = len(dirs)
        c["upper_level_slope_min_max"] = [float(up.min()), float(up.max())]
        c["lower_level_slope_min_max"] = [float(dn.min()), float(dn.max())]
        c["largest_over_smallest_upper"] = float(up.max() / up.min())
        c["largest_over_smallest_lower"] = float(np.abs(dn).max() / np.abs(dn).min())
        c["root_2"] = math.sqrt(2.0)
        c["largest_over_smallest_minus_root_2_relative"] = float(up.max() / up.min() / math.sqrt(2.0) - 1.0)
        c["upper_plus_lower_slope_max_abs"] = float(np.max(np.abs(up + dn)))
        c["slope_along_1_1_1"] = float(up[0])
        c["slopes_round_the_circle_across_1_1_1_min_max"] = [float(up[6:42].min()), float(up[6:42].max())]
        c["root_3"] = math.sqrt(3.0)
        c["root_3_over_2"] = math.sqrt(1.5)
        c["direction_of_the_largest_slope"] = dirs[int(np.argmax(up))].tolist()
        c["slopes_from_differences_minus_slopes_from_the_slope_matrix_max_abs"] = float(np.max(np.abs(up - pt_up)))
        sv_all = [p["singular_values_of_the_slope_matrix"] for p in plist]
        c["principal_speeds_at_every_meeting_point"] = sv_all
        c["largest_over_smallest_at_every_meeting_point"] = [max(s) / min(s) for s in sv_all]
        JtJ = J.T @ J
        wj, vj = np.linalg.eigh(JtJ)
        c["fast_axis_from_the_slope_matrix"] = vj[:, 2].tolist()
        c["unit"] = "t d / hbar"
    B["c_speeds"] = c

    # ---------------------------------------------------------------- (d) backwards in time
    d = {}
    # 1. the phase round a ring is unchanged by any change of gauge; reversing time conjugates it
    d["ring_phase_turns"] = fl["x_then_y"]["max"]
    d["ring_phase_after_reversal_turns"] = -fl["x_then_y"]["max"]
    d["difference_modulo_one_turn"] = float((2 * fl["x_then_y"]["max"]) % 1.0)
    d["a_real_hop_matrix_needs_every_ring_phase_0_or_half_a_turn"] = True
    d["twice_the_ring_phase_modulo_one_turn_for_all_81_squares_min_max"] = [
        float(min((2 * v) % 1.0 for v in vals)), float(max((2 * v) % 1.0 for v in vals))]
    # 2. try it: on the 27-sphere cell make every hop on a spanning tree real, count what is left
    H27 = H_cell(L3, np.zeros(3))
    N = 27
    gam = np.zeros(N)
    seen = np.zeros(N, dtype=bool)
    seen[0] = True
    stack = [0]
    tree = set()
    while stack:
        i = stack.pop()
        for j in range(N):
            if not seen[j] and abs(H27[j, i]) > 1e-12:
                # want exp(i(gam_j - gam_i)) * H[j,i] real positive  (H' = G H G^dagger)
                gam[j] = gam[i] - np.angle(H27[j, i])
                seen[j] = True
                tree.add((min(i, j), max(i, j)))
                stack.append(j)
    Gm = np.diag(np.exp(1j * gam))
    Hp = Gm @ H27 @ Gm.conj().T
    bonds = [(i, j) for i in range(N) for j in range(i + 1, N) if abs(H27[i, j]) > 1e-12]
    nonreal = [(i, j) for (i, j) in bonds if abs(Hp[i, j].imag) > 1e-9]
    d["27_sphere_cell_bonds"] = len(bonds)
    d["bonds_on_the_spanning_tree_made_real"] = len(tree)
    d["bonds_left_that_are_not_real"] = len(nonreal)
    d["largest_imaginary_part_left"] = float(max(abs(Hp[i, j].imag) for (i, j) in bonds))
    d["phases_left_in_turns_distinct"] = sorted(set(round(float(np.angle(Hp[i, j]) / TWO_PI), 6) for (i, j) in bonds))
    # 3. on the 3x3x1 Bloch matrix: reversal sends H(q) to conj(H(-q)).  A change of gauge
    #    leaves the diagonal alone; compare the diagonals sphere by sphere
    worst_diag = 0.0
    lev_diff = 0.0
    for _ in range(20):
        q = rng.uniform(0, 1, 3) * REC1
        Hq = H_cell(L1, q)
        Hr = np.conj(H_cell(L1, -q))
        worst_diag = max(worst_diag, float(np.max(np.abs(np.diag(Hq) - np.diag(Hr)))))
        lev_diff = max(lev_diff, float(np.max(np.abs(np.linalg.eigvalsh(Hq) - np.linalg.eigvalsh(Hr)))))
    d["diagonal_of_H_q_minus_diagonal_of_reversed_matrix_largest_over_20_q"] = worst_diag
    d["levels_of_H_q_minus_levels_of_the_reversed_matrix_largest_over_20_q"] = lev_diff
    # 4. levels at q and at -q
    worst_pm = 0.0
    for _ in range(20):
        q = rng.uniform(0, 1, 3) * REC1
        worst_pm = max(worst_pm, float(np.max(np.abs(
            np.linalg.eigvalsh(H_cell(L1, q)) - np.linalg.eigvalsh(H_cell(L1, -q))))))
    d["levels_at_q_minus_levels_at_minus_q_largest_over_20_q"] = worst_pm
    # 5. the fourth moment of the levels tells the size (not the sign) of the ring phase
    n4 = 12
    g = [(np.arange(n4) + 0.5) / n4 * REC1[i] for i in range(3)]
    Q = np.stack(np.meshgrid(g[0], g[1], g[2], indexing="ij"), axis=-1).reshape(-1, 3)
    ev = H_cell_batch(L1, Q)
    d["mean_fourth_power_of_the_levels"] = float(np.mean(ev ** 4))
    d["fourth_moment_expected_66_plus_24_cos_ring_phase"] = {
        "no_flux": 90.0, "half_a_turn": 42.0, "a_third_of_a_turn": 54.0}
    d["mean_third_power_of_the_levels"] = float(np.mean(ev ** 3))
    d["mean_square"] = float(np.mean(ev ** 2))
    # 6. extra, outside the line: reversal together with the mirror that exchanges x and y
    def i27b(x, y, z):
        return ((x % 3) * 3 + (y % 3)) * 3 + (z % 3)

    Pm = np.zeros((27, 27))
    gdiag = np.zeros(27, dtype=complex)
    for x in range(3):
        for y in range(3):
            for z in range(3):
                Pm[i27b(y, x, z), i27b(x, y, z)] = 1.0
                gdiag[i27b(x, y, z)] = np.exp(1j * PHI * x * y)
    best = None
    for sgn in (+1, -1):
        Gd = np.diag(gdiag ** sgn)
        cand = Gd @ (Pm @ H27 @ Pm.T) @ Gd.conj().T
        dev = float(np.max(np.abs(cand - np.conj(H27))))
        best = dev if best is None else min(best, dev)
    d["reversed_rule_minus_[gauge exp(+-i phi x y) times mirror x<->y of the rule]_max_abs"] = best
    # the plain reverse is not the rule in any gauge: already shown by the rings; record the direct misfit
    d["reversed_rule_minus_rule_max_abs_in_the_given_gauge"] = float(np.max(np.abs(np.conj(H27) - H27)))
    B["d_backwards"] = d
    return B


def main():
    OUT["A_diamond_M18"] = part_A()
    OUT["B_simple_cubic_third_turn_M19"] = part_B()
    OUT["seconds"] = round(time.time() - T0, 1)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "second_three_copies.json"), "w") as fh:
        json.dump(clean(OUT), fh, indent=1)
    print("written", os.path.join(here, "second_three_copies.json"), "in", OUT["seconds"], "s")


if __name__ == "__main__":
    main()
