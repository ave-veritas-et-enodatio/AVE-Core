"""What do the ends gather into by themselves? The lowest state of the mean field with all orders that have no direction in space (Q744).
Usage: gr_settle.py <seed> <media> <starts> [pairs]
With "pairs" (added after) loads are left out of the forces, and only media are kept in which like pairs come first.
The net and the four forces are those of gr_first.py. An order without a direction is a matrix R of 16 x 16 made of a load X (8 x 8, takes turns from grain to grain) and a pair part Y (8 x 8, even):
R = [[X, Y], [Y*, -X^T]]. Its eigenvalues come as plus and minus r_j, j = 1 to 8, one for each kind of end that is held, and none can pass 1/2.
Energy of a grain = sum over j of K(r_j) + sum over the orders of (strength of the order) x (its part of R)^2. K is what the hopping loses when a kind is held; it is worked on the net.
Media are drawn as in gr_first.py and kept if an order without a direction comes first. The forces are then set to 1.5 and to 3 times the least strength at which anything gathers."""
import itertools, json, math, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize, minimize_scalar

T = json.load(open("first_table.json"))["strength of an order for a unit of each force"]; NAMES, TABLE = list(T), np.array(list(T.values())); FLAT = [n for n in NAMES if n.endswith("spin 0")]          # pairs: like, unlike; loads: alike alike, alike differ, differ alike, differ differ
x, w = np.polynomial.legendre.leggauss(48); t = (x + 1) / 2; k1, w1 = math.pi / 2 * t ** 2, w / 2 * 2 * t; S2 = (np.sin(k1) ** 2)[:, None, None] + (np.sin(k1) ** 2)[None, :, None] + (np.sin(k1) ** 2)[None, None, :]; W3 = w1[:, None, None] * w1[None, :, None] * w1[None, None, :]; S2, W3 = S2.ravel(), W3.ravel()      # points crowd where the waves have no energy
ANSWER = float((W3 / np.sqrt(S2)).sum()); u = np.linspace(0, .999, 3001)
def held(m): root = np.sqrt(S2 + m * m); return float((W3 * m / root).sum()) / 2, float((W3 * (np.sqrt(S2) - S2 / root)).sum())        # how far a kind is held by a field m, and what the hopping loses by it
both = np.array([held(z / (1 - z)) for z in u]); r_of, lost = CubicSpline(u, both[:, 0]), CubicSpline(u, both[:, 1])
ru = lambda m: np.sign(m) * r_of(abs(m) / (1 + abs(m))); slope = lambda m: r_of(abs(m) / (1 + abs(m)), 1) / (1 + abs(m)) ** 2; cost = lambda m: lost(abs(m) / (1 + abs(m)))

EYE4, EYE2 = np.eye(4), np.eye(2)
def parts(X, Y):
    """The six orders in X and Y."""
    x = X.reshape(4, 2, 4, 2); d = np.trace(X) / 8 * np.eye(8); lab = np.kron(EYE4, np.einsum("aman->mn", x) / 4) - d; st = np.kron(np.einsum("ambm->ab", x) / 2, EYE2) - d; y = Y.reshape(4, 2, 4, 2).transpose(2, 1, 0, 3).reshape(8, 8); return [(Y + y) / 2, (Y - y) / 2, d, lab, st, X - d - lab - st]


def whole(X, Y): return np.block([[X, Y], [Y.conj().T, -X.T]])


def unpack(v):
    a = v[:64].reshape(8, 8); X = (np.triu(a) + np.triu(a, 1).T + 1j * (np.tril(a, -1).T - np.tril(a, -1))); b = v[64:]; Y = np.zeros((8, 8), complex); Y[IU] = b[:36] + 1j * b[36:]; return X, Y + Y.T - np.diag(np.diag(Y))
IU = np.triu_indices(8)


def pack_gradient(GX, GY):
    """The gradient for the numbers of unpack, if a change dX, dY changes the energy by Tr GX dX + Re Tr GY* dY."""
    a = np.triu(2 * GX.real, 1) + np.diag(np.diag(GX).real) + np.tril(2 * GX.imag.T, -1); f = np.where(IU[0] == IU[1], 1., 2.); return np.concatenate([a.ravel(), (GY.real[IU]) * f, (GY.imag[IU]) * f])


def energy(v, s):
    """Energy of a grain and its slope; v holds the field that holds the ends, R follows from it."""
    X, Y = unpack(v); m, U = np.linalg.eigh(whole(X, Y)); r = ru(m); R = (U * r) @ U.conj().T; RX, RY = R[:8, :8], R[:8, 8:]; p = parts(RX, RY); LX, LY = sum(a * q for a, q in zip(s[2:], p[2:])), s[0] * p[0] + s[1] * p[1]
    E = cost(m).sum() / 2 + np.trace(LX @ RX).real + np.trace(LY @ RY.conj().T).real; G = 2 * (whole(X, Y) + whole(LX, LY)); d = m[:, None] - m[None, :]; near = abs(d) < 1e-9; F = np.where(near, slope((m[:, None] + m[None, :]) / 2), (r[:, None] - r[None, :]) / np.where(near, 1, d)); G = U @ (F * (U.conj().T @ G @ U)) @ U.conj().T; return float(E), pack_gradient(G[:8, :8], G[:8, 8:]), R


def turns():
    out = []
    for i, j in itertools.combinations(range(4), 2): a = np.zeros((4, 4), complex); a[i, j] = a[j, i] = 1; b = np.zeros((4, 4), complex); b[i, j], b[j, i] = -1j, 1j; out += [a, b]
    return [np.kron(t, EYE2) for t in out + [np.diag([1., -1, 0, 0]), np.diag([1., 1, -2, 0]) / 3 ** .5, np.diag([1., 1, 1, -3]) / 6 ** .5]]
TURNS = turns()


def look(R):
    """How many of the 15 turns of strands leave the state as it is, what is held on each strand, and which orders are in it."""
    X, Y = R[:8, :8], R[:8, 8:]; rows = np.array([np.concatenate([z.ravel() for z in (1j * (t @ X - X @ t), 1j * (t @ Y + Y @ t.T))]) for t in TURNS]); rows = np.concatenate([rows.real, rows.imag], 1); sv = np.linalg.svd(rows, compute_uv=False); r2 = (R @ R)[:8, :8]; strands = np.linalg.eigvalsh(np.einsum("ambm->ab", r2.reshape(4, 2, 4, 2)))
    p = parts(X, Y); size = [float(np.trace(q @ q.conj().T).real) for q in p]; return {"turns kept": int((sv < 1e-4 * max(sv[0], 1e-9)).sum()) if sv[0] > 1e-6 else 15, "held on each strand": (strands[::-1] / strands.sum()).round(5).tolist(), "orders in it": dict(zip(FLAT, [round(q / sum(size), 6) for q in size])), "held, each kind": np.sort(abs(np.linalg.eigvalsh(R)))[::-2].round(5).tolist()}


def numbers(X, Y): return np.concatenate([(np.triu(X.real) + np.tril(X.imag.T, -1)).ravel(), Y.real[IU], Y.imag[IU]])


O = np.zeros((8, 8)); HALVES, UPDOWN = np.diag([1., 1, -1, -1]), np.diag([1., -1]); ODD4, ODD2 = np.kron(np.array([[0, 1.], [-1, 0]]), EYE2), np.array([[0, 1.], [-1, 0]])
EVENEST = [numbers(X + 0j, Y + 0j) for X, Y in ((O, np.eye(8)), (O, np.kron(ODD4, ODD2)), (np.eye(8), O), (np.kron(EYE4, UPDOWN), O), (np.kron(HALVES, EYE2), O), (np.kron(HALVES, UPDOWN), O))]                # each order with all eight kinds held alike


def start(rng, n):
    """First each of the six orders at its evenest, a little disturbed; then chance fields, every third with three strands alike and one odd."""
    if n < 6: return EVENEST[n] + 1e-3 * rng.normal(size=136)
    if n % 3 == 2:
        a, b = rng.normal(size=(2, 2, 2)); A = [z + z.T for z in (a, b)]; X = np.kron(np.diag([1., 1, 1, 0]), A[0]) + np.kron(np.diag([0, 0, 0, 1.]), A[1]); c = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); Y = np.kron(np.diag([0, 0, 0, 1.]), c + c.T); f = rng.uniform(.1, 1)
        return f * numbers(X, Y) + 1e-3 * rng.normal(size=136)
    return rng.normal(size=136) * rng.uniform(.05, 1)


if __name__ == "__main__":
    seed, media, starts = map(int, sys.argv[1:4]); only = sys.argv[4:] == ["pairs"]; rng = np.random.default_rng(seed); rows = []; flat = [NAMES.index(n) for n in FLAT]
    v = rng.normal(size=136); s = rng.normal(size=6); g = energy(v, s)[1]; h = 1e-5; test = max(abs((energy(v + h * e, s)[0] - energy(v - h * e, s)[0]) / (2 * h) - g[i]) for i, e in list(enumerate(np.eye(136)))[::7]); assert test < 1e-6, test      # the slope is right
    drawn = 0
    while len(rows) < media:
        g = rng.normal(size=4); drawn += 1; s = TABLE @ g
        if only: s[4:] = 0
        first = NAMES[int(s.argmin())]
        if first not in FLAT or only and first != FLAT[0]: continue
        own = np.random.default_rng([seed, drawn])
        for times in (1.5, 3.):
            q = s[flat] / -s.min() * times * 2 / ANSWER; found = [minimize(lambda v: energy(v, q)[:2], start(own, n), jac=True, method="L-BFGS-B", options={"maxiter": 800, "ftol": 1e-15, "gtol": 1e-9}) for n in range(starts)]; best = min(found, key=lambda f: f.fun); chance = min(f.fun for f in found[6:])
            even = minimize_scalar(lambda m: 8 * (float(cost(m)) + q.min() * float(ru(m)) ** 2), bounds=(1e-6, 60), method="bounded", options={"xatol": 1e-11}).fun                                                                 # no state can lie lower than this: all eight kinds held alike by the best order
            rows.append({"first": first, "strength": times, "energy": float(best.fun), "no state can lie below": float(even), "starts that reach it": sum(f.fun < best.fun + 1e-7 * abs(best.fun) for f in found), "chance starts find it": bool(chance < best.fun + 1e-7 * abs(best.fun)), **look(energy(best.x, q)[2]), "forces": g.tolist()}) if times == 1.5 else rows[-1].update({"at 3 times": {"energy": float(best.fun), "no state can lie below": float(even), "starts that reach it": sum(f.fun < best.fun + 1e-7 * abs(best.fun) for f in found), "chance starts find it": bool(chance < best.fun + 1e-7 * abs(best.fun)), **look(energy(best.x, q)[2])}})
    out = {"media": media, "drawn": drawn, "starts": starts, "net's answer": ANSWER, "slope checked to": float(test), "rows": rows}; json.dump(out, open("settle_%s%d.json" % ("pairs_" * only, seed), "w")); count = lambda f: {str(k): sum(f(r) == k for r in rows) for k in sorted({f(r) for r in rows}, key=str)}
    print({"drawn": drawn, "first": count(lambda r: r["first"]), "kept at 1.5": count(lambda r: r["turns kept"]), "kept at 3": count(lambda r: r["at 3 times"]["turns kept"]), "largest miss to the bound": max(max(abs(z["energy"] - z["no state can lie below"]) / abs(z["energy"]) for z in (r, r["at 3 times"])) for r in rows)})
