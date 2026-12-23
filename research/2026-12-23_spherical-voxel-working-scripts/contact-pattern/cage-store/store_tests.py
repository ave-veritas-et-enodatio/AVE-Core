"""What a locked cage can store: the tests W1 to W4 and the reports W5 to W9 of the note of 2026-12-23, as
fixed beforehand. Static only: ranks and null vectors of fixed tables built from fixed arrangements of equal
spheres (diameter 1), and static searches for those arrangements. Nothing is stepped in time.
The arrangements are those of the rolling-contact test, rebuilt by its own code and seed.
Usage: store_tests.py        (writes store_tests.json beside this file)"""
import json, os, math, itertools, collections
import numpy as np
from scipy.optimize import linprog, least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
ROLL = os.path.join(HERE, "..", "rolling-cage")
exec(open(os.path.join(ROLL, "roll_tests.py")).read().split("# ---- L1")[0])    # its functions and its arrangements, nothing of its tests
was = json.load(open(os.path.join(ROLL, "roll_tests.json")))["arrangements"]
assert (len(sevens), len(eights), tried7, tried8) == (was["seven"], was["eight"], was["searches_for_seven"], was["searches_for_eight"])
W = {"arrangements": dict(seven=len(sevens), eight=len(eights), same_searches_as_the_rolling_test=True)}
TOL = 1e-9


def tangents(u):
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = np.cross(u, a); e1 /= np.linalg.norm(e1); return e1, np.cross(u, e1)


def conditions(X, C, alone, twist=False):
    """One row for each independent condition. Slide along e at a contact (a, b, u), d = 1:
    e.(u_b - u_a) - (1/2)(th_a + th_b).(u x e). Alone: a push row u.(u_b - u_a) as well. Twist gripped: (th_b - th_a).u.
    Returns the table and, for each row, (contact, kind, direction)."""
    ns = len(X); per = 6 if alone else 3; o = 3 if alone else 0; rows = []; tag = []
    for ci, (a, b, u) in enumerate(C):
        if alone:
            r = np.zeros(per*ns); r[6*b:6*b+3] = u; r[6*a:6*a+3] = -u; rows.append(r); tag.append((ci, "push", u))
        for e in tangents(u):
            r = np.zeros(per*ns); w = -0.5*np.cross(u, e); r[per*a+o:per*a+o+3] = w; r[per*b+o:per*b+o+3] = w
            if alone: r[6*b:6*b+3] += e; r[6*a:6*a+3] -= e
            rows.append(r); tag.append((ci, "slide", e))
        if twist:
            r = np.zeros(per*ns); r[per*b+o:per*b+o+3] = u; r[per*a+o:per*a+o+3] = -u; rows.append(r); tag.append((ci, "twist", u))
    return np.array(rows), tag


def kept(A):
    """Free motions, kept states (number), and an orthonormal set of kept states (columns)."""
    U, s, Vt = np.linalg.svd(A); r = int((s > TOL*s[0]).sum())
    return A.shape[1] - r, A.shape[0] - r, U[:, r:]


def counts(P, twist=False, **kw):
    X, C = cage(P, **kw)
    fh, kh, _ = kept(conditions(X, C, False, twist)[0]); fa, ka, _ = kept(conditions(X, C, True, twist)[0])
    return dict(contacts=len(C), held=dict(free=fh, kept=kh), alone=dict(free_beyond_six=fa - 6, kept=ka))


def tally(vals): return {str(k): v for k, v in sorted(collections.Counter(vals).items())}


al = math.asin(math.sqrt(1/3)); tri = np.array([[math.sin(al)*math.cos(t), math.sin(al)*math.sin(t), math.cos(al)] for t in (0, 2*math.pi/3, 4*math.pi/3)])
two_tri = np.vstack([tri, -tri])                                                # the antiprism of the rolling result
assert len(cage(two_tri, all_touching=True)[1]) == 12

# ---- W1 the counts
c7 = [counts(P) for P in sevens]; c8 = [counts(P) for P in eights]; ct = counts(two_tri, all_touching=True)
W["W1"] = dict(seven_held=tally(c["held"]["kept"] for c in c7), seven_alone=tally(c["alone"]["kept"] for c in c7),
               eight_held=tally(c["held"]["kept"] for c in c8), eight_alone=tally(c["alone"]["kept"] for c in c8),
               two_triangles_held=ct["held"]["kept"], two_triangles_alone=ct["alone"]["kept"],
               stored_seven=c7[0], zigzag_eight=c8[0], two_triangles=ct)
W["W1_holds"] = bool(W["W1"]["seven_held"] == {"4": len(sevens)} and W["W1"]["seven_alone"] == {"0": len(sevens)} and W["W1"]["eight_held"] == {"6": len(eights)}
                     and W["W1"]["eight_alone"] == {"1": len(eights)} and ct["held"]["kept"] == 3 and ct["alone"]["kept"] == 0)

# ---- W2 seven alone keeps nothing (push and slide equally stiff)
worst = 0.0
for P in sevens:
    X, C = cage(P); A, tag = conditions(X, C, True); Q = A @ np.linalg.pinv(A, rcond=TOL)
    worst = max(worst, max(abs(1 - Q[i, i]) for i, t in enumerate(tag) if t[1] == "slide"))
W["W2"] = dict(greatest_kept_fraction_of_a_unit_re_seat=float(worst), re_seats_tried=28*len(sevens))
W["W2_holds"] = bool(worst < 1e-9)

# ---- W3, W4, W5, W6 seven with centres held
def held_study(P):
    X, C = cage(P); A, tag = conditions(X, C, False); f, k, U0 = kept(A); Pj = U0 @ U0.T; nc = len(C); n = len(P)
    Aa, taga = conditions(X, C, True); cols = [6*i + j for i in range(len(X)) for j in range(3)]
    Bt = Aa[[i for i, t in enumerate(taga) if t[1] == "slide"]][:, cols]; Bn = Aa[[i for i, t in enumerate(taga) if t[1] == "push"]][:, cols]
    F = Bt.T @ U0                                                               # forces on the centres, one column a kept state
    Qn, _ = np.linalg.qr(Bn.T); left = F - Qn @ (Qn.T @ F); sl = np.linalg.svd(left, compute_uv=False); sF = np.linalg.svd(F, compute_uv=False)
    G = [Pj[2*c:2*c+2, 2*c:2*c+2] for c in range(nc)]; ev = [np.linalg.eigh(g) for g in G]
    lam = np.array([e[0] for e in ev]); chain, hub = lam[:n], lam[n:]
    radial = []; cap = []
    for c in range(nc):
        e1, e2 = tag[2*c][2], tag[2*c+1][2]
        for j in range(2):
            if ev[c][0][j] < 1e-9: continue
            t2 = ev[c][1][:, j]; t3 = t2[0]*e1 + t2[1]*e2
            if c < n:
                m = X[C[c][0]] + X[C[c][1]]; radial.append(abs(float(t3 @ m)/np.linalg.norm(m)))
            g = max(np.linalg.norm(Pj[2*cc:2*cc+2, 2*c:2*c+2] @ t2) for cc in range(nc)); cap.append(int(math.ceil(1/(2*g) - 1e-12)) - 1)
    M = [sum(np.outer(X[i], F[3*i:3*i+3, k]) for i in range(len(X))) for k in range(U0.shape[1])]
    Mmap = np.array([m.ravel() for m in M]).T
    return dict(kept=k, free=f, left_least_over_greatest=float(sl[-1]/sl[0]), force_least_over_greatest=float(sF[-1]/sF[0]),
                lam_max=float(lam.max()), lam_chain=chain, lam_hub=hub, hub_share=float(hub.sum()/lam.sum()), trace=float(lam.sum()),
                dirs_chain=tally(int((c > 1e-9).sum()) for c in chain), dirs_hub=tally(int((h > 1e-9).sum()) for h in hub),
                radial=radial, cap=cap,
                net_force=float(max(np.linalg.norm(F[:, k].reshape(-1, 3).sum(0)) for k in range(U0.shape[1]))),
                net_moment=float(max(np.linalg.norm(sum(np.cross(X[i], F[3*i:3*i+3, k]) for i in range(len(X)))) for k in range(U0.shape[1]))),
                first_moment_sizes=[float(np.linalg.norm(m)) for m in M], first_moment_trace=float(max(abs(np.trace(m)) for m in M)),
                first_moment_skew=float(max(np.linalg.norm(m - m.T) for m in M)),
                first_moment_map=[float(x) for x in np.linalg.svd(Mmap, compute_uv=False)],
                trapped_force_map=[float(x) for x in np.linalg.svd(F[3*n:3*n+3, :], compute_uv=False)],
                centre_force_map=[float(x) for x in sF])
H = [held_study(P) for P in sevens]
W["W3"] = dict(least_over_greatest_force_left_after_pushes_min_max=[min(h["left_least_over_greatest"] for h in H), max(h["left_least_over_greatest"] for h in H)],
               least_over_greatest_force_on_centres_min_max=[min(h["force_least_over_greatest"] for h in H), max(h["force_least_over_greatest"] for h in H)])
W["W3_holds"] = bool(W["W3"]["least_over_greatest_force_left_after_pushes_min_max"][0] > 1e-6 and all(h["kept"] == 4 for h in H))
W["W4"] = dict(greatest_kept_fraction_min_max=[min(h["lam_max"] for h in H), max(h["lam_max"] for h in H)], stored_arrangement=H[0]["lam_max"],
               arrangements_with_a_fraction_of_one_half_or_more=int(sum(h["lam_max"] >= 0.5 for h in H)))
W["W4_holds"] = bool(W["W4"]["greatest_kept_fraction_min_max"][1] < 0.5)
allc = np.concatenate([h["lam_chain"].ravel() for h in H]); allh = np.concatenate([h["lam_hub"].ravel() for h in H]); pos = lambda v: v[v > 1e-9]
caps = [c for h in H for c in h["cap"]]; rad = [r for h in H for r in h["radial"]]
W["W5"] = dict(hub_share_min_max=[min(h["hub_share"] for h in H), max(h["hub_share"] for h in H)], hub_share_stored=H[0]["hub_share"],
               sum_of_kept_fractions_min_max=[min(h["trace"] for h in H), max(h["trace"] for h in H)],
               storing_directions_at_a_chain_contact=tally(k for h in H for k, v in h["dirs_chain"].items() for _ in range(v)),
               storing_directions_at_a_hub_contact=tally(k for h in H for k, v in h["dirs_hub"].items() for _ in range(v)),
               chain_storing_direction_cosine_with_the_line_to_the_centre_min=float(min(rad)),
               kept_fraction_chain_min_max=[float(pos(allc).min()), float(pos(allc).max())], kept_fraction_hub_min_max=[float(pos(allh).min()), float(pos(allh).max())],
               kept_fraction_stored=dict(chain=[float(x) for x in H[0]["lam_chain"][:, 1]], hub_lesser=[float(x) for x in H[0]["lam_hub"][:, 0]], hub_greater=[float(x) for x in H[0]["lam_hub"][:, 1]]),
               whole_steps_one_contact_holds=tally(caps), whole_steps_min_max=[int(min(caps)), int(max(caps))])
W["W6"] = dict(net_force_greatest=max(h["net_force"] for h in H), net_moment_greatest=max(h["net_moment"] for h in H),
               first_moment_trace_greatest=max(h["first_moment_trace"] for h in H), first_moment_skew_greatest=max(h["first_moment_skew"] for h in H),
               first_moment_size_min_max=[min(min(h["first_moment_sizes"]) for h in H), max(max(h["first_moment_sizes"]) for h in H)],
               first_moment_map_least_min_max=[min(h["first_moment_map"][-1] for h in H), max(h["first_moment_map"][-1] for h in H)],
               first_moment_map_greatest_min_max=[min(h["first_moment_map"][0] for h in H), max(h["first_moment_map"][0] for h in H)],
               first_moment_map_stored=H[0]["first_moment_map"], centre_force_map_stored=H[0]["centre_force_map"],
               force_on_trapped_centre_map_stored=H[0]["trapped_force_map"],
               force_on_trapped_centre_greatest_min_max=[min(h["trapped_force_map"][0] for h in H), max(h["trapped_force_map"][0] for h in H)],
               force_on_trapped_centre_third_min_max=[min(h["trapped_force_map"][2] for h in H), max(h["trapped_force_map"][2] for h in H)])

# ---- W7 the one state eight keeps alone
def eight_study(P):
    X, C = cage(P); n = len(P); A, tag = conditions(X, C, True); f, k, U0 = kept(A); assert k == 1; g = U0[:, 0]
    push = np.array([g[i] for i, t in enumerate(tag) if t[1] == "push"]); sl = np.array([g[i] for i, t in enumerate(tag) if t[1] == "slide"]).reshape(-1, 2)
    side = []
    for c in range(n):                                                          # chain contacts: the part of the slide force square to the line to the centre
        e1, e2 = [t[2] for t in tag if t[0] == c and t[1] == "slide"]; v = sl[c, 0]*e1 + sl[c, 1]*e2
        m = X[C[c][0]] + X[C[c][1]]; m /= np.linalg.norm(m); w = np.cross(C[c][2], m); side.append((float(v @ w), float(v @ m)))
    side = np.array(side)
    Ah, _ = conditions(X, C, False); fh, kh, Uh = kept(Ah); cols = [6*i + j for i in range(len(X)) for j in range(3)]
    Bt = A[[i for i, t in enumerate(tag) if t[1] == "slide"]][:, cols]; Bn = A[[i for i, t in enumerate(tag) if t[1] == "push"]][:, cols]
    F = Bt.T @ Uh; Qn, _ = np.linalg.qr(Bn.T); s = np.linalg.svd(F - Qn @ (Qn.T @ F), compute_uv=False)
    return dict(push_chain=float(np.abs(push[:n]).max()), push_hub=float(np.abs(push[n:]).max()), slide_chain=float(np.linalg.norm(sl[:n], axis=1).max()),
                slide_hub=float(np.linalg.norm(sl[n:], axis=1).max()), sideways=side[:, 0], radial=float(np.abs(side[:, 1]).max()),
                alternates=float(max(abs(side[j, 0] + side[(j+1) % n, 0]) for j in range(n))/np.abs(side[:, 0]).max()),
                slide_share=float((sl**2).sum()), taken_up=int((s < 1e-9*s[0]).sum()), held_kept=kh)
E = [eight_study(P) for P in eights]; z = E[0]
mm = lambda key: [float(min(e[key] for e in E)), float(max(e[key] for e in E))]
W["W7"] = dict(zigzag=dict(greatest_push_chain=z["push_chain"], greatest_push_hub=z["push_hub"], greatest_slide_chain=z["slide_chain"], greatest_slide_hub=z["slide_hub"],
                           sideways_slide_force_round_the_chain=[float(x) for x in z["sideways"]], greatest_slide_force_along_the_line_to_the_centre=z["radial"], share_of_its_square_in_slide=z["slide_share"]),
               greatest_push_chain_min_max=mm("push_chain"), greatest_push_hub_min_max=mm("push_hub"), greatest_slide_chain_min_max=mm("slide_chain"), greatest_slide_hub_min_max=mm("slide_hub"),
               sideways_force_fails_to_alternate_by_min_max=mm("alternates"), share_of_its_square_in_slide_min_max=mm("slide_share"),
               held_mixes_taken_up_by_pushes=tally(e["taken_up"] for e in E), held_kept=tally(e["held_kept"] for e in E))

# ---- W8 more touches than a chain
def bent_seven(pair, want=20, cap=4000):
    n = 7; nonadj = [(i, j) for i in range(n) for j in range(i+1, n) if (i - j) % n not in (1, n-1) and (i, j) != pair]
    def pts(a):
        a = a.reshape(n, 2); return np.c_[np.sin(a[:, 0])*np.cos(a[:, 1]), np.sin(a[:, 0])*np.sin(a[:, 1]), np.cos(a[:, 0])]
    def resid(a):
        q = pts(a)
        return np.array([np.linalg.norm(q[j] - q[(j+1) % n]) - 1 for j in range(n)] + [np.linalg.norm(q[pair[0]] - q[pair[1]]) - 1]
                        + [max(0.0, 1.0 - np.linalg.norm(q[i] - q[j])) for (i, j) in nonadj])
    got = []; tried = 0
    while len(got) < want and tried < cap:
        tried += 1
        a0 = np.c_[np.arccos(rng.uniform(-1, 1, n)), rng.uniform(0, 2*np.pi, n)].ravel()
        r = least_squares(resid, a0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400); q = pts(r.x)
        if np.abs(resid(r.x)[:n+1]).max() < 1e-9 and min(np.linalg.norm(q[i] - q[j]) for (i, j) in nonadj) >= 1 + 1e-4 and fixes(q): got.append(q)
    return got, tried
rng = np.random.default_rng(2026122313); W8 = {}
for name, pair in (("seven round one, with spheres two apart in the chain also touching", (0, 2)), ("seven round one, with spheres three apart in the chain also touching", (0, 3))):
    got, tried = bent_seven(pair); cs = [counts(q, all_touching=True) for q in got]
    W8[name] = dict(arrangements=len(got), searches=tried, contacts=tally(c["contacts"] for c in cs), alone_free_beyond_six=tally(c["alone"]["free_beyond_six"] for c in cs),
                    alone_kept=tally(c["alone"]["kept"] for c in cs), held_free=tally(c["held"]["free"] for c in cs), held_kept=tally(c["held"]["kept"] for c in cs))
co = np.array([p for p in itertools.product((-1, 0, 1), repeat=3) if sum(abs(c) for c in p) == 2], float)/math.sqrt(2)
W8["shell of twelve round one"] = counts(co, all_touching=True)
W["W8"] = W8

# ---- W9 twist gripped
g7 = [counts(P, twist=True) for P in sevens]; g8 = [counts(P, twist=True) for P in eights]; gt = counts(two_tri, twist=True, all_touching=True)
W["W9"] = dict(seven_alone=tally(c["alone"]["kept"] for c in g7), seven_held=tally(c["held"]["kept"] for c in g7), seven_alone_free=tally(c["alone"]["free_beyond_six"] for c in g7),
               eight_alone=tally(c["alone"]["kept"] for c in g8), eight_held=tally(c["held"]["kept"] for c in g8), eight_alone_free=tally(c["alone"]["free_beyond_six"] for c in g8),
               two_triangles=gt)

def plain(o):
    if isinstance(o, dict): return {k: plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [plain(v) for v in o]
    if isinstance(o, np.ndarray): return plain(o.tolist())
    if isinstance(o, (np.floating, np.integer)): return o.item()
    return o
json.dump(plain(W), open(os.path.join(HERE, "store_tests.json"), "w"), indent=1)
for k in ("arrangements", "W1", "W1_holds", "W2", "W2_holds", "W3", "W3_holds", "W4", "W4_holds", "W5", "W6", "W7", "W8", "W9"): print(k, json.dumps(plain(W[k])))
