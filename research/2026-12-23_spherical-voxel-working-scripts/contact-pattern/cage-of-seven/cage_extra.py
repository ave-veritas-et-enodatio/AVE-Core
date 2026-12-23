"""Added AFTER the tests of the cage note of 2026-12-23 were run; none of this was fixed beforehand.
(a) the one resting state of the cage with a sign built into a contact (T-): are its turns all about one axis?
(b) the chain of seven with NO trapped sphere: what resting states does it have, free and with the tilt held?
Static only. Usage: cage_extra.py   (writes cage_extra.json beside this file)"""
import json, os, math, collections
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
J = 1.0; out = {}; rng = np.random.default_rng(77)


def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return np.array([w1*w2 - x1*x2 - y1*y2 - z1*z2, w1*x2 + x1*w2 + y1*z2 - z1*y2,
                     w1*y2 - x1*z2 + y1*w2 + z1*x2, w1*z2 + x1*y2 - y1*x2 + z1*w2])
def qinv(a): return np.array([a[0], -a[1], -a[2], -a[3]])
def tangent(q):
    w, x, y, z = q
    return np.array([[-x, -y, -z], [w, -z, y], [z, w, -x], [-y, x, w]])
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
    G = grad_q(Q, links, law); return 0.5*np.concatenate([tangent(Q[i]).T @ G[i] for i in range(len(Q))])
def hess_turn(Q, links, law):
    n = len(Q); H = np.zeros((3*n, 3*n)); T = [tangent(q) for q in Q]
    for i, j, sg in links:
        s = sg*float(Q[i] @ Q[j]); fp = -4*J*s if law == "F" else -J; fpp = -4*J if law == "F" else 0.0
        ai = T[i].T @ (sg*Q[j]); aj = T[j].T @ (sg*Q[i])
        H[3*i:3*i+3, 3*i:3*i+3] += fpp*np.outer(ai, ai) - fp*s*np.eye(3); H[3*j:3*j+3, 3*j:3*j+3] += fpp*np.outer(aj, aj) - fp*s*np.eye(3)
        B = fpp*np.outer(ai, aj) + fp*sg*(T[i].T @ T[j]); H[3*i:3*i+3, 3*j:3*j+3] += B; H[3*j:3*j+3, 3*i:3*i+3] += B.T
    return 0.25*H
def turned(Q, eps):
    R = []
    for i, q in enumerate(Q):
        e = eps[3*i:3*i+3]; n = np.linalg.norm(e)
        R.append(qmul(q, np.array([1.0, 0, 0, 0]) if n < 1e-300 else np.r_[math.cos(n/2), math.sin(n/2)*e/n]))
    return np.array(R)
def find(nodes, links, law):
    def fg(v):
        V = v.reshape(nodes, 4); nrm = np.linalg.norm(V, axis=1, keepdims=True); Q = V/nrm
        G = grad_q(Q, links, law); G = (G - (G*Q).sum(axis=1, keepdims=True)*Q)/nrm
        return energy(Q, links, law), G.ravel()
    r = minimize(fg, rng.normal(size=4*nodes), jac=True, method="BFGS", options=dict(gtol=1e-11, maxiter=5000))
    Q = r.x.reshape(nodes, 4); Q /= np.linalg.norm(Q, axis=1, keepdims=True)
    for it in range(30):
        g = grad_turn(Q, links, law)
        if np.abs(g).max() < 1e-13: break
        Q = turned(Q, -np.linalg.pinv(hess_turn(Q, links, law), rcond=1e-9) @ g); Q /= np.linalg.norm(Q, axis=1, keepdims=True)
    return Q


# (a) the signed cage
def wheel(N, law, hub=True):
    L = [(j, (j+1) % N, -1.0 if (law == "T-" and j == N-1) else 1.0) for j in range(N)]
    return L + ([(N, j, 1.0) for j in range(N)] if hub else [])
A = {}
for N in (7, 8):
    lk = wheel(N, "T-"); Q = find(N+1, lk, "T-"); E = energy(Q, lk, "T-")
    sgn = {(i, j): sg for i, j, sg in lk}
    body = [qmul(qinv(Q[j]), sgn[(j, (j+1) % N)]*Q[(j+1) % N]) for j in range(N)]
    space = [qmul(sgn[(j, (j+1) % N)]*Q[(j+1) % N], qinv(Q[j])) for j in range(N)]
    hubt = [qmul(qinv(Q[N]), Q[j]) for j in range(N)]
    def spread_of_axes(rs):
        ax = [r[1:]/np.linalg.norm(r[1:]) for r in rs if np.linalg.norm(r[1:]) > 1e-9]
        return float(max(np.linalg.norm(np.cross(a, ax[0])) for a in ax))
    ref = body[np.argmax([np.linalg.norm(r[1:]) for r in body])][1:]; ref = ref/np.linalg.norm(ref)
    signed = [math.degrees(2*math.atan2(float(r[1:] @ ref), float(r[0]))) for r in body]
    frame_turn = [math.degrees(2*math.acos(min(1.0, abs(float(Q[j] @ Q[(j+1) % N]))))) for j in range(N)]
    A[str(N)] = dict(energy=E, axes_differ_by_seen_from_the_sphere=spread_of_axes(body), axes_differ_by_seen_from_outside=spread_of_axes(space),
                     axes_of_turns_to_trapped_differ_by=spread_of_axes(hubt + [body[0]]),
                     signed_turns_round_chain_deg=[round(s, 4) for s in signed], their_sum_deg=float(sum(signed)),
                     turn_between_the_frames_at_each_contact_deg=[round(a, 4) for a in frame_turn],
                     energy_of_the_signed_contact=float(1 + Q[N-1] @ Q[0]), energy_of_the_other_contacts=float(E - (1 + Q[N-1] @ Q[0])))
out["signed_cage"] = A

# (b) the chain of seven alone
N = 7; B = {}
for law in ("F", "T+"):
    lk = wheel(N, law, hub=False); groups = {}
    for t in range(300):
        Q = find(N, lk, law); g = grad_turn(Q, lk, law); w = np.linalg.eigvalsh(hess_turn(Q, lk, law)); E = energy(Q, lk, law)
        if np.abs(g).max() < 1e-7 and w[0] > -1e-7:
            key = round(E, 6)
            if key not in groups:
                tr = sorted(round(math.degrees(2*math.acos(min(1.0, abs(float(Q[j] @ Q[(j+1) % N]))))), 4) for j in range(N))
                groups[key] = dict(energy=E, starts=0, turns_round_chain_deg=tr, motions_that_cost_nothing=int((np.abs(w) < 1e-7).sum()))
            groups[key]["starts"] += 1
    B[f"every turn allowed, {law}"] = sorted(groups.values(), key=lambda d: d["energy"])
C = 1/math.sqrt(2)
def qa(al, be): return np.array([C*math.cos(al), -C*math.sin(be), C*math.cos(be), -C*math.sin(al)])
for law in ("F", "T+"):
    lk = wheel(N, law, hub=False); groups = {}
    def fg(x):
        al, be = x[:N], x[N:]; Q = np.array([qa(al[j], be[j]) for j in range(N)]); G = grad_q(Q, lk, law)
        ga = [G[j] @ np.array([-C*math.sin(al[j]), 0, 0, -C*math.cos(al[j])]) for j in range(N)]
        gb = [G[j] @ np.array([0, -C*math.cos(be[j]), -C*math.sin(be[j]), 0]) for j in range(N)]
        return energy(Q, lk, law), np.r_[ga, gb]
    def hess(x, h=1e-5):
        H = np.zeros((2*N, 2*N))
        for a in range(2*N):
            d = np.zeros(2*N); d[a] = h; H[:, a] = (fg(x + d)[1] - fg(x - d)[1])/(2*h)
        return 0.5*(H + H.T)
    def counts(x):
        al, be = x[:N], x[N:]; wa = wb = 0.0
        for j in range(N):
            da = al[(j+1) % N] - al[j]; db = be[(j+1) % N] - be[j]
            if law == "F" and (math.cos(da) + math.cos(db)) < 0: da += math.pi; db += math.pi
            wa += (da + math.pi) % (2*math.pi) - math.pi; wb += (db + math.pi) % (2*math.pi) - math.pi
        return round(wa/(2*math.pi), 3), round(wb/(2*math.pi), 3)
    for t in range(600):
        r = minimize(fg, rng.uniform(0, 2*np.pi, 2*N), jac=True, method="BFGS", options=dict(gtol=1e-11, maxiter=5000)); x = r.x
        for it in range(30):
            g = fg(x)[1]
            if np.abs(g).max() < 1e-12: break
            x = x - np.linalg.pinv(hess(x), rcond=1e-8) @ g
        E, g = fg(x); w = np.linalg.eigvalsh(hess(x))
        if np.abs(g).max() < 1e-7 and w[0] > -1e-7:
            c = counts(x); key = (round(E, 6), abs(c[0]), abs(c[1]))
            if key not in groups:
                groups[key] = dict(energy=E, counts_two_phases=[abs(c[0]), abs(c[1])], counts_direction_twist=[abs(abs(c[1]) - abs(c[0])), abs(c[0]) + abs(c[1])], starts=0)
            groups[key]["starts"] += 1
    B[f"tilt held, {law}"] = sorted(groups.values(), key=lambda d: d["energy"])
out["chain_of_seven_alone"] = B
json.dump(out, open(os.path.join(HERE, "cage_extra.json"), "w"), indent=1)
print(json.dumps(out, indent=0)[:5000])
