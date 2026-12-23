"""What a locked cage can store: additions made AFTER the tests were worked (not part of what was fixed
beforehand). Static only: ranks and null vectors of fixed tables.
Usage: store_extra.py        (writes store_extra.json beside this file)"""
import json, os, math, itertools, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "store_tests.py")).read()
exec(src.split("# ---- W1")[0])                                                 # functions and the same arrangements
exec("def bent_seven" + src.split("def bent_seven")[1].split("rng = np.random.default_rng(2026122313)")[0])
X = {}


def plain(o):
    if isinstance(o, dict): return {k: plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [plain(v) for v in o]
    if isinstance(o, np.ndarray): return plain(o.tolist())
    if isinstance(o, (np.floating, np.integer)): return o.item()
    return o

# X1 the smallest clusters, no trapped sphere: four all touching, and five (two such fours sharing a face)
h = math.sqrt(2/3); t3 = np.array([[math.cos(a), math.sin(a), 0] for a in (0, 2*math.pi/3, 4*math.pi/3)])/math.sqrt(3)
four = np.vstack([t3, [0, 0, h]]); five = np.vstack([t3, [0, 0, h], [0, 0, -h]])
X["X1_small_clusters"] = {"four all touching": counts(four, all_touching=True, hub=False), "five, two fours sharing a face": counts(five, all_touching=True, hub=False)}

# X2 seven round one with one more touch, alone, push and slide equally stiff: how much of a slide re-seat is kept
rng = np.random.default_rng(2026122313); X2 = {}
for name, pair in (("spheres two apart also touching", (0, 2)), ("spheres three apart also touching", (0, 3))):
    got, tried = bent_seven(pair); top = []; share = []; caps = []
    for q in got:
        Xc, C = cage(q, all_touching=True); A, tag = conditions(Xc, C, True); f, k, U0 = kept(A); assert (f - 6, k) == (0, 3)
        Pj = U0 @ U0.T; sl = [i for i, t in enumerate(tag) if t[1] == "slide"]; best = 0.0
        for c in range(len(C)):
            ii = [i for i in sl if tag[i][0] == c]; ev, evec = np.linalg.eigh(Pj[np.ix_(ii, ii)]); best = max(best, float(ev[-1]))
            for j in range(2):
                if ev[j] < 1e-9: continue
                col = Pj[:, ii] @ evec[:, j]                                    # stretch everywhere after one unit step
                g = max(np.linalg.norm(col[[i for i in sl if tag[i][0] == cc]]) for cc in range(len(C))); caps.append(int(math.ceil(1/(2*g) - 1e-12)) - 1)
        top.append(best); share.append(float((U0[sl]**2).sum()/3))
    X2[name] = dict(arrangements=len(got), greatest_kept_fraction_of_a_unit_slide_re_seat_min_max=[min(top), max(top)], share_of_the_kept_states_in_slide_min_max=[min(share), max(share)],
                    whole_steps_one_contact_holds_min_max=[min(caps), max(caps)], one_step_always_holds=bool(max(top) < 0.5))
X["X2_seven_with_one_more_touch_alone"] = X2

# X3 eight alone, push and slide equally stiff: a sideways step at a chain contact
fr = []; cp = []
for P in eights:
    Xc, C = cage(P); n = len(P); A, tag = conditions(Xc, C, True); f, k, U0 = kept(A); g = U0[:, 0]; sl = [i for i, t in enumerate(tag) if t[1] == "slide"]
    for c in range(n):
        ii = [i for i in sl if tag[i][0] == c]; v = g[ii]; lam = float(v @ v); fr.append(lam)
        col = np.outer(g, g)[:, ii] @ (v/np.linalg.norm(v)); gmax = max(np.linalg.norm(col[[i for i in sl if tag[i][0] == cc]]) for cc in range(len(C))); cp.append(int(math.ceil(1/(2*gmax) - 1e-12)) - 1)
X["X3_eight_alone_one_sideways_step_at_a_chain_contact"] = dict(kept_fraction_min_max=[min(fr), max(fr)], kept_fraction_zigzag=fr[0], whole_steps_held_min_max=[min(cp), max(cp)], whole_steps_held_zigzag=cp[0])

# X4 seven held: spread of the kept fractions inside one arrangement, and the near-special arrangement of W3
sp = []
for P in sevens:
    Xc, C = cage(P); A, tag = conditions(Xc, C, False); f, k, U0 = kept(A); Pj = U0 @ U0.T
    ev = np.concatenate([np.linalg.eigvalsh(Pj[2*c:2*c+2, 2*c:2*c+2]) for c in range(len(C))]); ev = ev[ev > 1e-9]; sp.append((float(ev.min()), float(ev.max())))
sp = np.array(sp)
X["X4_seven_held_spread_inside_one_arrangement"] = dict(stored=dict(least=sp[0, 0], greatest=sp[0, 1]), least_min_max=[float(sp[:, 0].min()), float(sp[:, 0].max())],
                                                       greatest_over_least_min_max=[float((sp[:, 1]/sp[:, 0]).min()), float((sp[:, 1]/sp[:, 0]).max())],
                                                       mean_kept_fraction_over_the_21_storing_directions=4/21)
json.dump(plain(X), open(os.path.join(HERE, "store_extra.json"), "w"), indent=1)
for k, v in X.items(): print(k, json.dumps(plain(v)))
