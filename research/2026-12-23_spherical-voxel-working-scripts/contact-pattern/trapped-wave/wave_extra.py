"""Added after the tests of wave_tests.py were worked (so nothing here was fixed beforehand).
X1 the one arrangement in which the mixed-kind count came out one higher: how nearly two of its contacts are opposite,
   how weak the weakest condition is there, and the count with a tighter zero.
X2 the spread of the outer spheres' moves when the trapped sphere swells (seven round one alone).
Static, as wave_tests.py. Run: python3 wave_extra.py (about two minutes; writes wave_extra.json)."""
import os, json
__file__ = os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__), "wave_tests.py")).read().split("# ---- P1 seven round one, the count")[0])
X = {}
expM7 = [max(0, 2*l+1-21) for l in range(1, LMAX_M+1)]; g = np.random.default_rng(1)
least_cos = [float((Q @ Q.T).min()) for Q in sevens]; rows = []; tight = 0
for i, Q in enumerate(sevens):
    q = Q @ good_rot(Q, g).T; sv = {l: np.linalg.svd(tableM(l, q), compute_uv=False) for l in range(10, LMAX_M+1)}
    c9 = [0]*9 + [int((s <= 1e-9*s[0]).sum()) + max(0, 2*l+1-21) for l, s in sv.items()]; c12 = [0]*9 + [int((s <= 1e-12*s[0]).sum()) + max(0, 2*l+1-21) for l, s in sv.items()]
    tight += (c12 == expM7)
    if c9 != expM7: rows.append(dict(arrangement=i, count_with_zero_at_1e_9=c9, count_with_zero_at_1e_12=c12, least_cosine_between_two_contacts=least_cos[i],
                                    angle_short_of_opposite_in_degrees=math.degrees(math.pi - math.acos(max(-1.0, least_cos[i]))),
                                    weakest_condition_over_strongest={str(l): float(s[-1]/s[0]) for l, s in sv.items()}, next_weakest_over_strongest_at_l_10=float(sv[10][-2]/sv[10][0])))
srt = sorted(least_cos)
X["X1"] = dict(arrangements_off_with_zero_at_1e_9=rows, arrangements_as_expected_with_zero_at_1e_12=int(tight), of=len(sevens),
               least_cosine_between_contacts_lowest_three_arrangements=srt[:3], angle_short_of_opposite_next_nearest_in_degrees=math.degrees(math.pi - math.acos(srt[1])))
def swell(pts, **kw):                                                                  # as in wave_tests.py, P6
    Xc, C = cage(pts, **kw); A, tag = conditions(Xc, C, True); t = len(Xc) - 1; A = A[:, :6*t]
    b = np.array([1.0 if (kind == "push" and C[ci][0] == t) else 0.0 for (ci, kind, e) in tag])
    x = np.linalg.lstsq(A, b, rcond=None)[0]; assert np.linalg.norm(A @ x - b) < 1e-9
    return dict(greatest_move=float(max(np.linalg.norm(x[6*i:6*i+3]) for i in range(t))))
mv = sorted(swell(Q)["greatest_move"] for Q in sevens)
X["X2"] = dict(greatest_move_per_unit_swelling=dict(least=mv[0], quarter=mv[len(mv)//4], median=mv[len(mv)//2], three_quarters=mv[3*len(mv)//4], greatest=mv[-1], above_100=int(sum(v > 100 for v in mv)), of=len(mv)))
json.dump(X, open(os.path.join(os.path.dirname(__file__), "wave_extra.json"), "w"), indent=1); print(json.dumps(X)[:1500])
