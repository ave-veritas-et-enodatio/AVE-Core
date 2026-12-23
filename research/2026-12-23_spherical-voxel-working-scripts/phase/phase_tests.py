"""A phase in the link: the fixed lines N0 to N9 and the reported items R2 of the test note.
Usage: phase_tests.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <out json>
Eigenvalues and null spaces of small fixed matrices and searches for least values of fixed functions.
Nothing is stepped in time. Levels are eigenvalues of the neighbour matrix (hop t = 1); lengths in sphere diameters d.
The classes and the builder of the two meetings are taken unchanged from link_tests.py (everything before its first case)."""
import os, sys, json, itertools, time
import numpy as np
from scipy.optimize import minimize_scalar

CP, SRC, LINK, OUTP = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
sys.argv = [sys.argv[0], CP, SRC, os.devnull]
exec(compile(open(LINK).read().split("# ---- simple cubic")[0], "link_definitions", "exec"), globals())
res = {}
RNG = np.random.default_rng(20261224)
R_MU = 206.7682827

def rank(Mx, tol=1e-9): return int((np.linalg.svd(Mx, compute_uv=False) > tol).sum()) if Mx.size else 0

def clean_links(mt, Vs, tol=1e-9):
    """the independent clean links of a family, each as (the link, its action, its coefficients on the members scaled to unit size)"""
    A = np.array([mt.coef(mt.act(V)) for V in Vs]).T
    sz = np.array([fro(V(mt.k0)) for V in Vs]); A = A / sz
    smax = np.linalg.svd(A, compute_uv=False).max()
    Aperp = A - mt.PiR @ A
    u, s, vt = np.linalg.svd(Aperp); s = np.concatenate([s, np.zeros(vt.shape[0] - len(s))])
    Nc = vt[s < tol * smax].T; out = []
    if Nc.size:
        ua, sa, vta = np.linalg.svd(A @ Nc, full_matrices=False)
        for j in np.nonzero(sa > tol * max(1.0, sa.max()))[0]:
            c = Nc @ vta[j]; V = combo(Vs, c / sz); out.append((V, mt.act(V), c))
    return out

def edge_signs(net2, sign):
    es = np.zeros(len(net2.edges)); h = 0
    for s in range(net2.n):
        for (b, T, v) in net2.nb[s]:
            key = (s, b, T); e = net2.eidx[key] if key in net2.eidx else net2.eidx[(b, s, tuple(-t for t in T))]
            es[e] = sign[h]; h += 1
    return es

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
    # ---- N0
    c0, _ = copies(mt, bases["levels, contacts and second neighbours"])
    out["N0"] = dict(levels_in_the_meeting=nn, spread=mt.spread, clifford_miss=mt.clifford, rest_rate_space=mt.dR, level_space=mt.dS,
                     clean_links_in_L_C_S=r["families"]["levels, contacts and second neighbours"]["clean"], largest_miss_of_an_anticommutator=c0["largest_miss_of_an_anticommutator"])
    out["N0"]["holds"] = bool(nn == 8 and mt.clifford < 1e-10 and mt.dR == 8 and mt.dS == 8 and out["N0"]["clean_links_in_L_C_S"] == 4 and c0["largest_miss_of_an_anticommutator"] < 1e-9)
    log(name, "N0", out["N0"])
    # ---- N1
    Q = mt.P.conj().T @ mt.P.conj(); rev = lambda W: Q.T @ W.conj() @ Q.conj()
    def parity(Vs):
        ev = od = 0.0
        for V in Vs:
            W = mt.act(V); f = fro(W)
            if f < 1e-12 * fro(V(mt.k0)): continue
            ev = max(ev, fro(rev(W) - W) / f); od = max(od, fro(rev(W) + W) / f)
        return dict(largest_miss_from_even=float(ev), largest_miss_from_odd=float(od))
    par = {k: parity(Vs) for k, Vs in (("L", lv), ("C", ct), ("S", sn), ("T", tr), ("PC", PC), ("PS", PS), ("PT", PT))}
    Tm = np.array([mt.coef(rev(b)) for b in mt.HB]).T; I = np.eye(len(mt.HB)); Ev = 0.5 * (I + Tm); Od = 0.5 * (I - Tm)
    fT = mt.family(lv + ct + sn + tr)[0]
    out["N1"] = dict(largest_imaginary_part_of_the_matrix_at_k0=float(np.abs(M(mt.k0).imag).max()), Q_unitary_miss=float(fro(Q @ Q.conj().T - np.eye(nn))),
                     twice_backwards_is_the_identity_miss=float(fro(Q @ Q.conj() - np.eye(nn))), parity=par,
                     slopes_odd_miss=float(max(fro(rev(g) + g) for g in mt.G)), X_even_miss=float(fro(rev(mt.X) - mt.X)),
                     reversal_keeps_the_rest_rate_space_miss=float(fro(mt.PiR @ Tm - Tm @ mt.PiR)),
                     rest_rate_space_even=rank(mt.PiR @ Ev), rest_rate_space_odd=rank(mt.PiR @ Od), level_space_even=rank(mt.PiS @ Ev), level_space_odd=rank(mt.PiS @ Od),
                     real_families_with_T=fT)
    out["N1"]["a_holds"] = bool(out["N1"]["largest_imaginary_part_of_the_matrix_at_k0"] < 1e-10)
    out["N1"]["b_holds"] = bool(all(par[k]["largest_miss_from_even"] < 1e-9 for k in ("L", "C", "S", "T")) and all(par[k]["largest_miss_from_odd"] < 1e-9 for k in ("PC", "PS", "PT")))
    log(name, "N1", {k: out["N1"][k] for k in out["N1"] if k != "parity"}); log(name, "N1 parity", par)
    # ---- N2
    worst = 0.0; wact = 0.0; wsz = 1e30; wstr = 0.0
    for s in range(n):
        Vr = Hops(n, M.rows, M.cols, 1j * ((M.rows == s).astype(float) - (M.cols == s).astype(float)) * M.amps, M.disp)
        worst = max(worst, fro(mt.act(Vr)) / fro(Vr(mt.k0)))
        wact = max(wact, fro(mt.act(Vr))); wsz = min(wsz, fro(Vr(mt.k0))); wstr = max(wstr, fro(mt.act(Vr)) / Vr.strength())
    out["N2"] = dict(largest_action_of_a_relabelling_over_its_size=float(worst), holds=bool(worst < 1e-9),
                     added_after=dict(largest_action=float(wact), least_size_at_the_meeting=float(wsz), largest_action_over_strength=float(wstr), size_of_the_whole_matrix_at_the_meeting=float(fro(M(mt.k0)))))
    log(name, "N2", out["N2"])
    # ---- N3
    n3 = {}
    for nm_, Vs in (("PC", PC), ("PS", PS), ("PT", PT), ("PC, PS and PT together", PC + PS + PT)):
        n3[nm_] = mt.family(Vs)[0]; log(name, "N3", nm_, n3[nm_])
    odd = clean_links(mt, PC + PS + PT); even = clean_links(mt, lv + ct + sn + tr)
    share = []
    for (V, W, c) in odd:
        w = c ** 2; share.append(dict(size_of_action=size(W), share_on_contacts=float(w[:len(PC)].sum() / w.sum()), share_on_second=float(w[len(PC):len(PC) + len(PS)].sum() / w.sum()), share_on_third=float(w[len(PC) + len(PS):].sum() / w.sum())))
    out["N3"] = dict(families=n3, clean_links_with_a_phase=len(odd), where_each_sits=share,
                     verdict="A CLEAN LINK WITH A PHASE EXISTS" if odd else "NO CLEAN LINK WITH A PHASE WITHIN THE THIRD SEPARATION")
    log(name, "N3 verdict", out["N3"]["verdict"], len(odd), share)
    # ---- R2c
    out["R2c"] = dict(clean_links_in_L_C_S_T=len(even), real_third_neighbours_alone=mt.family(tr)[0])
    # ---- N4
    allc, cb = copies(mt, [W for (_, W, _) in even] + [W for (_, W, _) in odd])
    alone = copies(mt, [W for (_, W, _) in odd])[0] if odd else dict(clean=0)
    verdict = "HELD EQUAL" if allc.get("equal") else ("PARTED AND ONE-SIDED" if allc.get("differ") and allc["largest_contrast"] > 1 - 1e-6 else ("PARTED" if allc.get("differ") and allc["largest_contrast"] > 1e-6 else "NEITHER, REPORTED"))
    out["N4"] = dict(all_clean_links=allc, clean_links_with_a_phase_alone=alone, verdict=verdict); log(name, "N4", out["N4"])
    if not odd:
        res[name] = out; return out, None
    # ---- N5
    worst = 0.0; spread = 0.0; smax = 0.0; smin = 1.0
    for _ in range(200):
        A = sum(c * W for c, (_, W, _) in zip(RNG.normal(size=len(even)), even)); B = sum(c * W for c, (_, W, _) in zip(RNG.normal(size=len(odd)), odd))
        a, b = size(A), size(B); cs = ip(A, Jinv(B)) / (a * b); sn_ = np.sqrt(max(1 - cs * cs, 0.0))
        ev = np.sort(np.linalg.eigvalsh((A + B) @ (A + B)).real); tot = a * a + b * b
        worst = max(worst, abs(ev[4:].mean() - (tot + 2 * a * b * sn_)) / tot, abs(ev[:4].mean() - (tot - 2 * a * b * sn_)) / tot)
        spread = max(spread, np.ptp(ev[4:]) / tot, np.ptp(ev[:4]) / tot); smax = max(smax, sn_); smin = min(smin, sn_)
    out["N5"] = dict(largest_miss_over_the_sum_of_squares=float(worst), largest_spread_inside_a_four=float(spread), sines_drawn_from=float(smin), sines_drawn_to=float(smax),
                     holds=bool(worst < 1e-9 and spread < 1e-9)); log(name, "N5", out["N5"])
    # ---- the pair with the largest sine: one clean link with a phase, and a real clean link at a right angle to it turned back
    best = None
    for jb, (VB, WB, cB) in enumerate(odd):
        g = np.array([ip(WE, Jinv(WB)) / (size(WE) * size(WB)) for (_, WE, _) in even])
        for j0 in range(len(even)):
            a = np.zeros(len(even)); a[j0] = 1.0
            if g @ g > 1e-20: a = a - g[j0] * g / (g @ g)
            if np.linalg.norm(a) < 1e-6: continue
            a = a / np.linalg.norm(a)
            VA = combo([V for (V, _, _) in even], [ai / size(W) for ai, (_, W, _) in zip(a, even)]); WA = mt.act(VA)
            cs = ip(WA, Jinv(WB)) / (size(WA) * size(WB)); sn_ = float(np.sqrt(max(1 - cs * cs, 0.0)))
            if best is None or sn_ > best[0] + 1e-12: best = (sn_, VA, WA, VB, WB, jb, a)
    sn_, VA, WA, VB, WB, jb, acoef = best
    VA = VA.scaled(1 / size(WA)); VB = VB.scaled(1 / size(WB)); WA = mt.act(VA); WB = mt.act(VB)
    evp = np.sort(np.linalg.eigvalsh((WA + WB) @ (WA + WB)).real); r1 = np.sqrt(evp[4:].mean()); r2 = np.sqrt(max(evp[:4].mean(), 0))
    out["pair"] = dict(sine=sn_, the_link_with_a_phase_is_number=jb, mix_of_the_real_clean_links=[float(x) for x in acoef], commutator_miss=float(fro(WA @ WB - WB @ WA)),
                       contrast_at_equal_sizes_by_construction=float((r1 - r2) / (r1 + r2)), strength_of_the_real_link=VA.strength(), strength_of_the_link_with_a_phase=VB.strength(),
                       parts_of_the_real_link={k: v for k, v in mt.parts(VA).items()}, parts_of_the_link_with_a_phase={k: v for k, v in mt.parts(VB).items()})
    # added after the lines were worked: does running time backwards carry the heavier copy's states into the lighter copy's (a description, not a test)
    Wm = combo([VA, VB], [1.0, 0.3]); Wa = mt.act(Wm); wv, U = np.linalg.eigh(Wa @ Wa); light, heavy = U[:, :4], U[:, 4:]; back = Q @ heavy.conj()
    out["pair"]["time_backwards_added_after"] = dict(share_of_the_heavier_copy_carried_into_the_lighter=float(fro(light.conj().T @ back) ** 2 / 4), share_left_in_the_heavier=float(fro(heavy.conj().T @ back) ** 2 / 4))
    log(name, "pair, time backwards", out["pair"]["time_backwards_added_after"])
    log(name, "pair", {k: out["pair"][k] for k in ("sine", "the_link_with_a_phase_is_number", "commutator_miss", "contrast_at_equal_sizes_by_construction", "strength_of_the_real_link", "strength_of_the_link_with_a_phase")})
    # ---- N6
    V6 = combo([VA, VB], [1.0e-3, 0.3e-3]); rates = [1.3e-3, 0.7e-3]
    def near(k):
        w = np.linalg.eigvalsh(M(k) + V6(k)); return np.sort(w[np.argsort(np.abs(w - mt.level))[:nn]] - mt.level)
    want = np.sort(np.concatenate([[x, x, -x, -x] for x in rates])); at = float(np.abs(near(mt.k0) - want).max() / 1e-3); away = []
    q = 1e-3 / mt.v
    for nvec in (np.array([1.0, 0, 0]), np.array([0, 1.0, 1.0]) / np.sqrt(2), np.array([1.0, 2.0, -2.0]) / 3):
        wq = np.sort(np.concatenate([[np.sqrt(1e-6 + x * x)] * 2 + [-np.sqrt(1e-6 + x * x)] * 2 for x in rates])); sel = near(mt.k0 + q * nvec)
        away.append(float((np.abs(sel - wq) / np.abs(wq)).max()))
    out["N6"] = dict(levels_at_the_meeting=[float(x) for x in near(mt.k0)], miss_at_the_meeting_over_1e_3=at, away=away, holds=bool(sn_ > 1 - 1e-6 and at < 0.02 and max(away) < 0.02)); log(name, "N6", out["N6"])
    # ---- N7
    def gap(x):
        a = 0.02 / (1 + x); V = combo([VA, VB], [a, a * x]); return zone_least_gap(lambda k: M(k) + V(k), net2.G, 3)
    tab = []
    for x in (0.5, 0.8, 0.9, 0.95, 0.98, 1.0, 1.02, 1.05, 1.1, 1.2, 1.5):
        g_ = gap(x); tab.append(dict(x=x, least_gap=float(g_), first_order=0.04 * abs(1 - x) / (1 + x))); log(name, "N7", tab[-1])
    a1 = 0.01; V1 = combo([VA, VB], [a1, a1]); w1 = np.linalg.eigvalsh(M(mt.k0) + V1(mt.k0)); lev1 = np.sort(w1[np.argsort(np.abs(w1 - mt.level))[:nn]] - mt.level)
    so = minimize_scalar(gap, bounds=(0.5, 1.5), method="bounded", options=dict(xatol=1e-10, maxiter=80))
    below = sum(t["least_gap"] < 1e-7 for t in tab)
    out["N7"] = dict(table=tab, levels_at_the_meeting_at_x_1=[float(x) for x in lev1], least_gap_found_over_x=float(so.fun), at_x=float(so.x), listed_settings_below_1e_7=int(below),
                     verdict="WEIGHTLESS OVER A RANGE OF THE DIAL" if below >= 2 else ("THE LIGHTER COPY CAN BE MADE WEIGHTLESS" if min(so.fun, min(t["least_gap"] for t in tab)) < 1e-7 else "NOT WEIGHTLESS AT ANY SETTING TRIED"))
    log(name, "N7", {k: out["N7"][k] for k in out["N7"] if k != "table"})
    res[name] = out
    return out, dict(net2=net2, M=M, mt=mt, fams=fams, sign=sign, PC=PC, PS=PS, PT=PT, sp2=sp2, sp3=sp3, even=even, odd=odd, size=size, ip=ip, Jinv=Jinv, rev=rev, VA=VA, VB=VB, gap=gap)

# ================================================================== simple cubic
oc, kc = work("simple cubic", (1, 1, 1), [np.pi / 2] * 3, 2.0, np.sqrt(2.0), np.sqrt(3.0), False)
net2c = None
if True:
    # rebuild what N8 and R2 need even when no clean link with a phase was found
    r_, net2c, Mc, mtc, famc, basc, bestc_, Dc, colc, signc = cubic_or_diamond("simple cubic", (1, 1, 1), [np.pi / 2] * 3, list(range(8)), 2.0, np.sqrt(2.0), False)
n = net2c.n; es = edge_signs(net2c, signc)
def along(e):
    s, b, T = net2c.edges[e]; v = net2c.B[b] + np.array(T) @ net2c.A - net2c.B[s]; ax = int(np.argmax(np.abs(v)))
    return ax, (1.0 if v[ax] > 0 else -1.0), (net2c.B[s] if v[ax] > 0 else net2c.B[b] + np.array(T) @ net2c.A)
# ---- N8
n8 = {}
for ax in range(3):
    cleanp = None
    for pvec in itertools.product((0, 1), repeat=3):
        cs = [es[e] * (-1.0) ** int(round(np.dot(pvec, along(e)[2]))) if along(e)[0] == ax else 0.0 for e in range(len(net2c.edges))]
        p_ = mtc.parts(combo(famc["contacts"], cs))
        if p_["rest"] > 1e-6 and p_["level"] < 1e-9 and p_["remainder"] < 1e-9: cleanp = (pvec, cs); break
    assert cleanp is not None
    pvec, cs = cleanp; rows = []
    for phi in (0, 15, 30, 45, 60, 75, 90):
        V = combo([join(n, s, b, np.array(T) @ net2c.A, tau=np.exp(1j * np.radians(phi) * along(e)[1])) for e, (s, b, T) in enumerate(net2c.edges)], cs)
        p_ = mtc.parts(V); r1, r2 = p_["rates"]
        rows.append(dict(phi=phi, action=p_["action"], rest=p_["rest"], level=p_["level"], remainder=p_["remainder"], alongX=p_["alongX"], rates=[r1, r2], contrast=float((r1 - r2) / (r1 + r2)) if r1 + r2 > 1e-12 else 0.0))
    n8["axis %d, alternation %s" % (ax, "".join(map(str, pvec)))] = rows; log("sc N8 axis", ax, pvec, [(x["phi"], round(x["rest"], 9), round(x["level"], 9), round(x["remainder"], 9), round(x["contrast"], 9)) for x in rows])
res["simple cubic"]["N8"] = dict(rows=n8, verdict="A RIPPLE OF CONTACTS WITH A PHASE OFFSET PARTS THE COPIES" if any(x["contrast"] > 1e-6 for rows in n8.values() for x in rows) else "IT DOES NOT")
# ---- R2a on simple cubic: plain patterns with a phase
def scan(net2, mt, pairs, dirs, signs=None):
    found = {}
    for dvec in dirs:
        dv = np.array(dvec, float)
        for pvec in itertools.product((0, 1), repeat=3):
            for own in ((False, True) if signs is not None else (False,)):
                hl = []; cs = []
                for e, (s, b, Tv, vv) in enumerate(pairs):
                    if np.linalg.norm(np.cross(vv, dv)) > 1e-6: continue
                    o = 1.0 if vv @ dv > 0 else -1.0; lo = net2.B[s] if o > 0 else net2.B[s] + vv
                    hl.append(join(net2.n, s, b, Tv, tau=1j * o)); cs.append((signs[e] if own else 1.0) * (-1.0) ** int(round(np.dot(pvec, lo))))
                if not hl: continue
                p_ = mt.parts(combo(hl, cs))
                key = "direction %s, alternation %s%s" % (str(tuple(int(x) for x in dvec)), "".join(map(str, pvec)), ", with the contact's own sign" if own else "")
                if p_["rest"] > 1e-9 and p_["level"] < 1e-9 and p_["remainder"] < 1e-9: found[key] = dict(clean=True, rest=p_["rest"], size=p_["size"], rates=p_["rates"])
                elif p_["rest"] > 1e-9: found[key] = dict(clean=False, rest=p_["rest"], level=p_["level"], remainder=p_["remainder"], size=p_["size"])
    return found
cpairs = [(s, b, np.array(T) @ net2c.A, net2c.B[b] + np.array(T) @ net2c.A - net2c.B[s]) for (s, b, T) in net2c.edges]
r2a = dict(contacts=scan(net2c, mtc, cpairs, [(1, 0, 0), (0, 1, 0), (0, 0, 1)], es),
           second=scan(net2c, mtc, second_pairs(net2c, np.sqrt(2.0)), [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]),
           third=scan(net2c, mtc, second_pairs(net2c, np.sqrt(3.0)), [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]))
res["simple cubic"]["R2a"] = r2a
for k_, v_ in r2a.items(): log("sc R2a", k_, {a: (b["clean"], round(b["rest"], 6)) for a, b in v_.items()})
# do the plain clean patterns span the clean links with a phase found
if kc is not None and kc["odd"]:
    named = []
    for fam_, pairs_, dirs_, sg_ in (("contacts", cpairs, [(1, 0, 0), (0, 1, 0), (0, 0, 1)], es), ("second", second_pairs(net2c, np.sqrt(2.0)), [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)], None),
                                     ("third", second_pairs(net2c, np.sqrt(3.0)), [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)], None)):
        for key, d_ in r2a[fam_].items():
            if not d_["clean"]: continue
            dvec = np.array(eval(key.split("direction ")[1].split(", alternation")[0]), float); pvec = [int(c) for c in key.split("alternation ")[1][:3]]; own = key.endswith("own sign")
            hl = []; cs = []
            for e, (s, b, Tv, vv) in enumerate(pairs_):
                if np.linalg.norm(np.cross(vv, dvec)) > 1e-6: continue
                o = 1.0 if vv @ dvec > 0 else -1.0; lo = net2c.B[s] if o > 0 else net2c.B[s] + vv
                hl.append(join(n, s, b, Tv, tau=1j * o)); cs.append((sg_[e] if own else 1.0) * (-1.0) ** int(round(np.dot(pvec, lo))))
            named.append(mtc.coef(mtc.act(combo(hl, cs))))
    if named:
        Nm = np.array(named).T; Oc = np.array([mtc.coef(W) for (_, W, _) in kc["odd"]]).T
        res["simple cubic"]["R2a"]["independent_plain_clean_patterns"] = rank(Nm / np.linalg.norm(Nm, axis=0))
        res["simple cubic"]["R2a"]["largest_part_of_a_clean_link_with_a_phase_outside_their_span"] = float(fro(Oc - Nm @ np.linalg.lstsq(Nm, Oc, rcond=None)[0]) / fro(Oc))
        log("sc R2a span", res["simple cubic"]["R2a"]["independent_plain_clean_patterns"], res["simple cubic"]["R2a"]["largest_part_of_a_clean_link_with_a_phase_outside_their_span"])

# ================================================================== diamond
a_d = 4 / s3
od, kd = work("diamond", (1, 1, 1, 1), [np.pi / (2 * a_d)] * 3, 2 / s3, np.sqrt(8.0 / 3.0), np.sqrt(11.0 / 3.0), True)

# ---- added after the lines were worked: a closer look at the one-sided setting (descriptions, not tests)
def closer(name, k):
    rows = []
    for dx in (-3e-3, -1e-3, -3e-4, -1e-4, -3e-5, -1e-5, 0.0, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3):
        x = 1 + dx; rows.append(dict(x_minus_1=dx, least_gap=float(k["gap"](x)), first_order=0.04 * abs(1 - x) / (1 + x)))
    M, mt, VA, VB = k["M"], k["mt"], k["VA"], k["VB"]; V = combo([VA, VB], [0.01, 0.01]); Mf = lambda q: M(q) + V(q)
    K = GRID @ k["net2"].G; g = np.array([np.diff(lev(Mf, q)[3:5])[0] for q in K]); pts = []
    for i in np.argsort(g)[:6]:
        xq, f = nm(lambda q: float(np.diff(lev(Mf, q)[3:5])[0]), K[i]); dq = xq - mt.k0
        pts.append((float(f), float(np.linalg.norm(dq)), [float(lev(Mf, xq)[j] - mt.level) for j in range(2, 6)], [float(t) for t in (dq / np.linalg.norm(dq) if np.linalg.norm(dq) > 0 else dq)]))
    pts.sort(); res[name]["N7_closer_added_after"] = dict(rows=rows, least_gap_at_x_1=pts[0][0], its_distance_from_k0=pts[0][1], the_four_middle_levels_there=pts[0][2], its_direction_from_k0=pts[0][3])
    log(name, "N7 closer", [(r_["x_minus_1"], r_["least_gap"], r_["first_order"]) for r_ in rows]); log(name, "N7 closer node", pts[0])
if kc is not None: closer("simple cubic", kc)
if kd is not None: closer("diamond", kd)
# ---- added after: plain patterns with a phase on diamond (a description, if one comes out)
if kd is not None:
    net2d, mtd = kd["net2"], kd["mt"]; nprim = net2d.n // 8; offs = list(itertools.product((0, 1), repeat=3))
    def dscan(pairs, like):
        dirs = []
        for (s, b, Tv, vv) in pairs:
            u = vv / np.linalg.norm(vv)
            if not any(abs(abs(u @ w) - 1) < 1e-6 for w in dirs): dirs.append(u)
        found = {}; vecs = []
        for di, dv in enumerate(dirs):
            for pvec in itertools.product((0, 1), repeat=3):
                for csg in ((1, -1) if like else (1,)):
                    hl = []; cs = []
                    for (s, b, Tv, vv) in pairs:
                        if abs(abs(vv @ dv) / np.linalg.norm(vv) - 1) > 1e-6: continue
                        o = 1.0 if vv @ dv > 0 else -1.0; st = s if o > 0 else b
                        hl.append(join(net2d.n, s, b, Tv, tau=1j * o)); cs.append((csg if (st % nprim) % 2 else 1.0) * (-1.0) ** int(np.dot(pvec, offs[st // nprim])))
                    p_ = mtd.parts(combo(hl, cs))
                    if p_["rest"] > 1e-9 and p_["level"] < 1e-9 and p_["remainder"] < 1e-9:
                        key = "direction %s, alternation by cell %s%s" % (str(tuple(round(float(x), 3) for x in dv)), "".join(map(str, pvec)), (", the two colours opposite" if csg < 0 else ", the two colours alike") if like else "")
                        found[key] = dict(rest=p_["rest"], strength=combo(hl, cs).strength()); vecs.append(mtd.coef(mtd.act(combo(hl, cs))))
        return dict(directions=len(dirs), clean_plain_patterns=found, independent=rank(np.array(vecs).T / np.linalg.norm(np.array(vecs), axis=1)) if vecs else 0), vecs
    d2, v2 = dscan(kd["sp2"], True); d3, v3 = dscan(kd["sp3"], False)
    Oc = np.array([mtd.coef(W) for (_, W, _) in kd["odd"]]).T
    def outside(vs):
        if not vs: return 1.0
        Nm = np.array(vs).T; return float(fro(Oc - Nm @ np.linalg.lstsq(Nm, Oc, rcond=None)[0]) / fro(Oc))
    res["diamond"]["R2a"] = dict(second=d2, third=d3, part_of_the_clean_links_with_a_phase_outside_the_span_of_both=outside(v2 + v3))
    log("diamond R2a", {k_: (v_["directions"], len(v_["clean_plain_patterns"]), v_["independent"]) for k_, v_ in (("second", d2), ("third", d3))}, res["diamond"]["R2a"]["part_of_the_clean_links_with_a_phase_outside_the_span_of_both"])
    for k_, v_ in (("second", d2), ("third", d3)): log("diamond R2a", k_, {a: round(b["rest"], 6) for a, b in v_["clean_plain_patterns"].items()})

# ================================================================== R2b arithmetic
res["R2b"] = dict(R=R_MU, ratio_of_the_two_kinds_at_a_right_angle=(R_MU - 1) / (R_MU + 1), shortfall_from_equal_per_cent=100 * (1 - (R_MU - 1) / (R_MU + 1)),
                  sine_at_equal_sizes=(R_MU ** 2 - 1) / (R_MU ** 2 + 1), angle_short_of_a_right_angle_degrees=float(np.degrees(np.arccos((R_MU ** 2 - 1) / (R_MU ** 2 + 1)))))
log("R2b", res["R2b"])
json.dump(res, open(OUTP, "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
log("written", OUTP)
