"""The cage of seven round one: the tests K1 to K7 of the note of 2026-12-23, as fixed beforehand.
Static only: sums over fixed frames, least values of fixed tables, and searches for the resting
states of a fixed energy of a few frames. Nothing is stepped in time.
Frames are unit sets of four numbers q = (w, x, y, z); q and -q are the same frame.
Usage: cage_tests.py        (writes cage_tests.json beside this file)"""
import json, os, math, itertools, collections
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
J = 1.0
out = {}
rng = np.random.default_rng(2026122303)


def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return np.array([w1*w2 - x1*x2 - y1*y2 - z1*z2, w1*x2 + x1*w2 + y1*z2 - z1*y2,
                     w1*y2 - x1*z2 + y1*w2 + z1*x2, w1*z2 + x1*y2 - y1*x2 + z1*w2])


def qinv(a): return np.array([a[0], -a[1], -a[2], -a[3]])
def qz(t): return np.array([math.cos(t/2), 0, 0, math.sin(t/2)])
def qy(t): return np.array([math.cos(t/2), 0, math.sin(t/2), 0])
def q_E(phi, th, psi): return qmul(qmul(qz(phi), qy(th)), qz(psi))
def q_K(al, be, th): return np.array([math.cos(th/2)*math.cos(al), -math.sin(th/2)*math.sin(be), math.sin(th/2)*math.cos(be), -math.cos(th/2)*math.sin(al)])
def tangent(q):
    w, x, y, z = q
    return np.array([[-x, -y, -z], [w, -z, y], [z, w, -x], [-y, x, w]])
def rand_q(n=None):
    v = rng.normal(size=(4,) if n is None else (n, 4)); return v / np.linalg.norm(v, axis=-1, keepdims=True)


def pattern(N, a, b, th, reading):
    x = 2*np.pi*np.arange(N)/N
    if reading == "E": return np.array([q_E(a*xx, th, b*xx) for xx in x])
    return np.array([q_K(a*xx, b*xx, th) for xx in x])


def wheel(N, law):
    """Links (i, j, sign): the chain 0..N-1 and the trapped sphere N. T- puts one sign on the closing link."""
    L = [(j, (j+1) % N, -1.0 if (law == "T-" and j == N-1) else 1.0) for j in range(N)]
    return L + [(N, j, 1.0) for j in range(N)]


def energy(Q, links, law):
    E = 0.0
    for i, j, sg in links:
        s = sg*float(Q[i] @ Q[j]); E += 2*J*(1 - s*s) if law == "F" else J*(1 - s)
    return E


def grad_q(Q, links, law):
    G = np.zeros_like(Q)
    for i, j, sg in links:
        s = sg*float(Q[i] @ Q[j]); fp = -4*J*s if law == "F" else -J
        G[i] += fp*sg*Q[j]; G[j] += fp*sg*Q[i]
    return G


def grad_turn(Q, links, law):
    """First differences per unit turn of each frame about its own three axes."""
    G = grad_q(Q, links, law)
    return 0.5*np.concatenate([tangent(Q[i]).T @ G[i] for i in range(len(Q))])


def hess_turn(Q, links, law):
    n = len(Q); H = np.zeros((3*n, 3*n)); T = [tangent(q) for q in Q]
    for i, j, sg in links:
        s = sg*float(Q[i] @ Q[j]); fp = -4*J*s if law == "F" else -J; fpp = -4*J if law == "F" else 0.0
        ai = T[i].T @ (sg*Q[j]); aj = T[j].T @ (sg*Q[i])
        H[3*i:3*i+3, 3*i:3*i+3] += fpp*np.outer(ai, ai) - fp*s*np.eye(3)
        H[3*j:3*j+3, 3*j:3*j+3] += fpp*np.outer(aj, aj) - fp*s*np.eye(3)
        B = fpp*np.outer(ai, aj) + fp*sg*(T[i].T @ T[j])
        H[3*i:3*i+3, 3*j:3*j+3] += B; H[3*j:3*j+3, 3*i:3*i+3] += B.T
    return 0.25*H


def turned(Q, eps):
    R = []
    for i, q in enumerate(Q):
        e = eps[3*i:3*i+3]; n = np.linalg.norm(e)
        r = np.array([1.0, 0, 0, 0]) if n < 1e-300 else np.r_[math.cos(n/2), math.sin(n/2)*e/n]
        R.append(qmul(q, r))
    return np.array(R)


# ---- self-check of the closed forms against central differences
Q0 = rand_q(8); chk = {}
for law in ("F", "T+", "T-"):
    lk = wheel(7, law); h = 1e-4; n = 24
    g = grad_turn(Q0, lk, law); H = hess_turn(Q0, lk, law)
    gn = np.zeros(n); Hn = np.zeros((n, n)); f0 = energy(Q0, lk, law)
    for a in range(n):
        e = np.zeros(n); e[a] = h; fp = energy(turned(Q0, e), lk, law); fm = energy(turned(Q0, -e), lk, law)
        gn[a] = (fp - fm)/(2*h); Hn[a, a] = (fp - 2*f0 + fm)/h**2
    for a in range(n):
        for b in range(a+1, n):
            e = np.zeros(n); e[a] = h; e[b] = h; fpp = energy(turned(Q0, e), lk, law)
            e[b] = -h; fpm = energy(turned(Q0, e), lk, law); e[a] = -h; fmm = energy(turned(Q0, e), lk, law); e[b] = h; fmp = energy(turned(Q0, e), lk, law)
            Hn[a, b] = Hn[b, a] = (fpp - fpm - fmp + fmm)/(4*h*h)
    # note: two successive turns about different axes do not commute, so the mixed central difference on one
    # sphere equals the symmetric part of the closed form; the closed form is symmetric by construction
    chk[law] = dict(first=float(np.abs(g - gn).max()), second=float(np.abs(H - Hn).max()))
out["closed_form_check_max_difference"] = chk

# ---------------- K1
N = 7; TH = math.pi/2
cases = [("E", "F"), ("E", "T-"), ("K", "F"), ("K", "T+")]
K1 = {}
hubs = rand_q(2000)
for reading, law in cases:
    P = pattern(N, 2, 3, TH, reading)
    s = hubs @ P.T
    Es = (2*J*(1 - s*s)).sum(axis=1) if law == "F" else (J*(1 - s)).sum(axis=1)
    K1[f"{reading} under {law}"] = dict(min=float(Es.min()), max=float(Es.max()), spread=float(Es.max() - Es.min()))
out["K1"] = K1
out["K1_holds"] = bool(K1["E under F"]["spread"] < 1e-9 and K1["K under F"]["spread"] < 1e-9 and K1["K under T+"]["spread"] < 1e-9
                       and abs(K1["E under F"]["min"] - 10.5) < 1e-9 and abs(K1["K under F"]["min"] - 10.5) < 1e-9 and abs(K1["K under T+"]["min"] - 7) < 1e-9
                       and K1["E under T-"]["spread"] > 1e-3)

# ---------------- K2
def held_dirs(P, reading, th=TH):
    """The two angle directions of each chain sphere with the tilt held. Reading E: per unit turn about the
    axis in space and about the frame's own axis. Reading K: per radian of each phase."""
    D = []
    for j, q in enumerate(P):
        if reading == "E":
            D.append((0.5*qmul(np.array([0, 0, 0, 1.0]), q), 0.5*qmul(q, np.array([0, 0, 0, 1.0]))))
        else:
            w, x, y, z = q
            D.append((np.array([z, 0, 0, -w]), np.array([0, -y, x, 0])))
    return D


K2 = {}
for reading, law in cases:
    P = pattern(N, 2, 3, TH, reading); lk = wheel(N, law); D = held_dirs(P, reading)
    def firsts(qc, held):
        Q = np.vstack([P, qc/np.linalg.norm(qc)])
        if not held: return grad_turn(Q, lk, law)
        G = grad_q(Q, lk, law)
        g = [G[j] @ D[j][0] for j in range(N)] + [G[j] @ D[j][1] for j in range(N)] + list(0.5*tangent(Q[N]).T @ G[N])
        return np.array(g)
    row = {}
    for held in (False, True):
        best = min(float(np.abs(firsts(h, held)).max()) for h in hubs)
        for t in range(200):
            r = minimize(lambda v: float((firsts(v, held)**2).sum()), rng.normal(size=4), method="BFGS", options=dict(gtol=1e-12))
            best = min(best, float(np.abs(firsts(r.x, held)).max()))
        # the chain alone, with no trapped sphere, for comparison
        lk0 = [l for l in lk if l[0] != N]
        if held:
            G = grad_q(P, lk0, law); alone = max(max(abs(G[j] @ D[j][0]), abs(G[j] @ D[j][1])) for j in range(N))
        else:
            alone = float(np.abs(grad_turn(P, lk0, law)).max())
        row["tilt held" if held else "every turn allowed"] = dict(least_largest_first_difference=best, chain_alone=float(alone))
    K2[f"{reading} under {law}"] = row
out["K2"] = K2
out["K2_holds"] = bool(all(v[k]["least_largest_first_difference"] > 1e-6 for v in K2.values() for k in v))

# ---------------- K3
K3 = {"F": {}, "T+ reading K": {}}; worstF = 0.0; worstT = 0.0
for deg in range(10, 180, 10):
    t = math.radians(deg); formula = 14*J*(1 - max(math.cos(t/2)**2, math.sin(t/2)**2)/2)
    for reading in ("E", "K"):
        P = pattern(N, 2, 3, t, reading); lam = np.linalg.eigvalsh(P.T @ P)[-1]
        val = 2*J*(N - lam); worstF = max(worstF, abs(val - formula)); K3["F"][f"{reading} {deg}"] = float(val)
    P = pattern(N, 2, 3, t, "K"); Es = (J*(1 - hubs[:200] @ P.T)).sum(axis=1)
    worstT = max(worstT, float(np.abs(Es - 7).max())); K3["T+ reading K"][str(deg)] = [float(Es.min()), float(Es.max())]
out["K3"] = K3; out["K3_worst_F"] = worstF; out["K3_worst_T"] = worstT
out["K3_holds"] = bool(worstF < 1e-9 and worstT < 1e-9)

# ---------------- K4, K5, K7: resting states with every frame free
def search(nodes, links, law, starts, chain):
    def fg(v):
        V = v.reshape(nodes, 4); nrm = np.linalg.norm(V, axis=1, keepdims=True); Q = V/nrm
        G = grad_q(Q, links, law); G = (G - (G*Q).sum(axis=1, keepdims=True)*Q)/nrm
        return energy(Q, links, law), G.ravel()
    groups = collections.OrderedDict(); not_rest = 0; not_rest_E = []
    for t in range(starts):
        r = minimize(fg, rng.normal(size=4*nodes), jac=True, method="BFGS", options=dict(gtol=1e-11, maxiter=5000))
        Q = r.x.reshape(nodes, 4); Q /= np.linalg.norm(Q, axis=1, keepdims=True)
        for it in range(30):                                   # polish in the frames' own small turns
            g = grad_turn(Q, links, law)
            if np.abs(g).max() < 1e-13: break
            H = hess_turn(Q, links, law); Q = turned(Q, -np.linalg.pinv(H, rcond=1e-9) @ g)
            Q /= np.linalg.norm(Q, axis=1, keepdims=True)
        g = grad_turn(Q, links, law); w = np.linalg.eigvalsh(hess_turn(Q, links, law)); E = energy(Q, links, law)
        if np.abs(g).max() < 1e-7 and w[0] > -1e-7:
            key = round(E, 6)
            if key not in groups:
                rim = []; spoke = []
                for i, j, sg in links:
                    s = sg*float(Q[i] @ Q[j])
                    ang = 2*math.acos(min(1.0, abs(s))) if law == "F" else 2*math.acos(max(-1.0, min(1.0, s)))
                    (spoke if (chain is not None and nodes - 1 in (i, j)) else rim).append(math.degrees(ang))
                uneq = None
                if chain is not None:
                    sgn = {(i, j): sg for i, j, sg in links}
                    rs = [qmul(qinv(Q[chain[k]]), sgn[(chain[k], chain[(k+1) % len(chain)])]*Q[chain[(k+1) % len(chain)]]) for k in range(len(chain))]
                    uneq = max(min(np.abs(r_ - rs[0]).max(), np.abs(r_ + rs[0]).max()) for r_ in rs)
                groups[key] = dict(energy=E, starts=0, turns_round_chain_deg=sorted(round(a, 4) for a in rim), turns_to_trapped_deg=sorted(round(a, 4) for a in spoke),
                                   motions_that_cost_nothing=int((np.abs(w) < 1e-7).sum()), least_second_difference=float(w[0]),
                                   largest_first_difference=float(np.abs(g).max()), turns_unequal_by=None if uneq is None else float(uneq))
            groups[key]["starts"] += 1
        else:
            not_rest += 1; not_rest_E.append(round(E, 4))
    states = sorted(groups.values(), key=lambda d: d["energy"])
    return dict(starts=starts, resting_states=states, ended_not_at_rest=not_rest, their_energies=sorted(set(not_rest_E))[:10])


K4 = {}
for law in ("F", "T+", "T-"):
    K4[law] = search(8, wheel(7, law), law, 600, list(range(7)))
out["K4"] = K4
allst = [s for law in K4 for s in K4[law]["resting_states"]]
out["K5_largest_inequality_of_turns"] = max(s["turns_unequal_by"] for s in allst)
out["K5_holds"] = bool(all(s["turns_unequal_by"] < 1e-6 for s in allst))

# larger cages
K7 = {}
for law in ("F", "T+", "T-"):
    K7[f"eight round one, {law}"] = search(9, wheel(8, law), law, 300, list(range(8)))
co = np.array([p for p in itertools.product((-1, 0, 1), repeat=3) if sum(abs(c) for c in p) == 2], float)/math.sqrt(2)
e12 = [(i, j, 1.0) for i in range(12) for j in range(i+1, 12) if abs(np.linalg.norm(co[i] - co[j]) - 1) < 1e-9]
assert len(e12) == 24
for law in ("F", "T+"):
    K7[f"twelve round one, {law}"] = search(13, e12 + [(12, j, 1.0) for j in range(12)], law, 300, None)
out["K7"] = K7

# ---------------- K6: tilt held at the middle
C = 1/math.sqrt(2)
def qa(al, be): return np.array([C*math.cos(al), -C*math.sin(be), C*math.cos(be), -C*math.sin(al)])
def unpack(x):
    al = x[:N]; be = x[N:2*N]; v = x[2*N:]; qc = v/np.linalg.norm(v)
    return al, be, np.vstack([[qa(al[j], be[j]) for j in range(N)], qc]), np.linalg.norm(v)
def held_fg(x, lk, law):
    al, be, Q, nv = unpack(x); G = grad_q(Q, lk, law)
    ga = [G[j] @ np.array([-C*math.sin(al[j]), 0, 0, -C*math.cos(al[j])]) for j in range(N)]
    gb = [G[j] @ np.array([0, -C*math.cos(be[j]), -C*math.sin(be[j]), 0]) for j in range(N)]
    gc = (G[N] - (G[N] @ Q[N])*Q[N])/nv
    return energy(Q, lk, law), np.r_[ga, gb, gc]
def held_g_local(x, lk, law):
    """First differences in the 14 angles and three small turns of the trapped sphere (per unit turn)."""
    al, be, Q, nv = unpack(x); G = grad_q(Q, lk, law)
    ga = [G[j] @ np.array([-C*math.sin(al[j]), 0, 0, -C*math.cos(al[j])]) for j in range(N)]
    gb = [G[j] @ np.array([0, -C*math.cos(be[j]), -C*math.sin(be[j]), 0]) for j in range(N)]
    return np.r_[ga, gb, 0.5*tangent(Q[N]).T @ G[N]]
def held_step(x, d):
    y = x.copy(); y[:2*N] += d[:2*N]; qc = x[2*N:]/np.linalg.norm(x[2*N:]); e = d[2*N:]; n = np.linalg.norm(e)
    r = np.array([1.0, 0, 0, 0]) if n < 1e-300 else np.r_[math.cos(n/2), math.sin(n/2)*e/n]
    y[2*N:] = qmul(qc, r); return y
def held_hess(x, lk, law, h=1e-5):
    n = 2*N + 3; H = np.zeros((n, n))
    for a in range(n):
        d = np.zeros(n); d[a] = h
        H[:, a] = (held_g_local(held_step(x, d), lk, law) - held_g_local(held_step(x, -d), lk, law))/(2*h)
    return 0.5*(H + H.T)
def counts(x, law):
    al, be = x[:N], x[N:2*N]; wa = wb = 0.0
    for j in range(N):
        da = al[(j+1) % N] - al[j]; db = be[(j+1) % N] - be[j]
        flip = (law == "T-" and j == N-1)
        if law == "F": flip = (math.cos(da) + math.cos(db)) < 0
        if flip: da += math.pi; db += math.pi
        wa += (da + math.pi) % (2*math.pi) - math.pi; wb += (db + math.pi) % (2*math.pi) - math.pi
    wa /= 2*math.pi; wb /= 2*math.pi
    return round(wa, 4), round(wb, 4), round(wb - wa, 4), round(-(wa + wb), 4)
def start_23(reading):
    P = pattern(N, 2, 3, TH, reading)
    return np.array([math.atan2(-q[3], q[0]) for q in P]), np.array([math.atan2(-q[1], q[2]) for q in P])


K6 = {}
for law in ("F", "T+", "T-"):
    lk = wheel(N, law); groups = collections.OrderedDict(); not_rest = 0
    starts = [("random", np.r_[rng.uniform(0, 2*np.pi, 2*N), rng.normal(size=4)]) for t in range(600)]
    for reading in (("E", "K") if law == "F" else (("K",) if law == "T+" else ("E",))):
        a0, b0 = start_23(reading); P = pattern(N, 2, 3, TH, reading)
        hub0 = np.linalg.eigh(P.T @ P)[1][:, -1] if law == "F" else (P.sum(axis=0) if np.linalg.norm(P.sum(axis=0)) > 1e-9 else rand_q())
        for t in range(100):
            k = 0.0 if t == 0 else 0.05
            starts.append((f"near the (2,3) of reading {reading}", np.r_[a0 + rng.uniform(-k, k, N), b0 + rng.uniform(-k, k, N), hub0/np.linalg.norm(hub0) + rng.uniform(-k, k, 4)]))
    for tag, x0 in starts:
        r = minimize(held_fg, x0, args=(lk, law), jac=True, method="BFGS", options=dict(gtol=1e-11, maxiter=5000))
        x = r.x.copy(); x[2*N:] /= np.linalg.norm(x[2*N:])
        for it in range(30):
            g = held_g_local(x, lk, law)
            if np.abs(g).max() < 1e-12: break
            x = held_step(x, -np.linalg.pinv(held_hess(x, lk, law), rcond=1e-8) @ g)
        g = held_g_local(x, lk, law); w = np.linalg.eigvalsh(held_hess(x, lk, law)); E = held_fg(x, lk, law)[0]
        if np.abs(g).max() < 1e-7 and w[0] > -1e-7:
            c = counts(x, law); key = (round(E, 6), abs(c[0]), abs(c[1]))
            if key not in groups:
                groups[key] = dict(energy=E, counts_two_phases=[c[0], c[1]], counts_direction_twist=[c[2], c[3]], from_random=0, from_near_23=0,
                                   motions_that_cost_nothing=int((np.abs(w) < 1e-7).sum()), least_second_difference=float(w[0]))
            groups[key]["from_random" if tag == "random" else "from_near_23"] += 1
        else:
            not_rest += 1
    sts = sorted(groups.values(), key=lambda d: d["energy"])
    def is23(s):
        p = sorted(abs(v) for v in s["counts_two_phases"]); d = sorted(abs(v) for v in s["counts_direction_twist"])
        return p == [2, 3] or d == [2, 3]
    K6[law] = dict(starts=len(starts), resting_states=sts, ended_not_at_rest=not_rest, any_with_counts_of_a_23=bool(any(is23(s) for s in sts)))
    # the evenly spaced (2,3) itself, for the record
    for reading in (("E", "K") if law == "F" else (("K",) if law == "T+" else ("E",))):
        a0, b0 = start_23(reading); K6[law][f"counts_of_the_start_reading_{reading}"] = counts(np.r_[a0, b0, 1, 0, 0, 0], law)
out["K6"] = K6
out["K6_any_23"] = bool(any(K6[l]["any_with_counts_of_a_23"] for l in K6))

json.dump(out, open(os.path.join(HERE, "cage_tests.json"), "w"), indent=1)
print("check", out["closed_form_check_max_difference"])
print("K1", out["K1_holds"], out["K1"]); print("K2", out["K2_holds"], json.dumps(out["K2"]))
print("K3", out["K3_holds"], worstF, worstT)
for law in K4: print("K4", law, json.dumps(K4[law])[:1500])
print("K5", out["K5_holds"], out["K5_largest_inequality_of_turns"])
for k in K6: print("K6", k, json.dumps(K6[k])[:2500])
for k in K7: print("K7", k, json.dumps(K7[k])[:900])
