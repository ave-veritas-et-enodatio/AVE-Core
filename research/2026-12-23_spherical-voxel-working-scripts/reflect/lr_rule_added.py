"""Added after the lines were run. Q2513 fails for nearly all colors: 30 colors are 60 conditions on 80 parts, and a fast search wanders off along the free ones. Here (1) the slope itself is followed, as the rule says, and (2) 200 colors are used, so that nothing is left free."""
from lr_lib import *
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

N = 40


def start(seed=3):
    rng = np.random.default_rng(seed); x = np.arange(N); smooth = np.exp(-((x[:, None] - x[None]) ** 2) / (2 * 3. ** 2)); f = lambda: smooth @ rng.normal(size=N); a, b = f(), f()
    return np.concatenate([.1 * a / a.std(), .1 * b / b.std()])


def back(v, w):
    """Mean share sent back over the colors w, and its slope; all colors at once."""
    C, L = np.exp(v[:N]), np.exp(v[N:]); h = np.exp(1j * np.arcsin(w / 2)); c = 2 * np.cos(np.arcsin(w / 2)); V = np.zeros((N + 1, len(w)), complex); I = np.zeros((N + 1, len(w)), complex)
    V[N] = 1.; I[N] = h - 1j * w
    for j in range(N - 1, -1, -1):
        V[j] = V[j + 1] - 1j * w * L[j] * I[j + 1]; I[j] = I[j + 1] - 1j * w * C[j] * V[j]
    a = (I[0] + V[0] * h) / c; r = V[0] / a - 1; V, I = V[:N] / a, I[1:] / a
    dr = np.concatenate([1j * w * C[:, None] * V * V, -1j * w * L[:, None] * I * I]) / c
    return (abs(r) ** 2).mean(), 2 * np.real(np.conj(r) * dr).mean(1)


ohms = lambda v: .5 * (v[N:-1] - .5 * (v[:N - 1] + v[1:N])); delay = lambda v: .5 * (v[N:-1] + .5 * (v[:N - 1] + v[1:N])); rms = lambda x: float(np.sqrt((x ** 2).mean()))


def state(v, v0, w):
    return {"power back, start over now": back(v0, w)[0] / back(v, w)[0], "ohms uneven, now over start": rms(ohms(v)) / rms(ohms(v0)), "delays, correlation with the start": float(np.corrcoef(delay(v0), delay(v))[0, 1])}


if __name__ == "__main__":
    few, many = np.linspace(.05, 1.5, 30), np.linspace(.02, 1.5, 200); out = {}
    for seed in (3, 4, 5):
        v0 = start(seed)
        for name, w in (("30 colors", few), ("200 colors", many)):
            j0 = back(v0, w)[0]; hit = lambda goal: (lambda t, v: math.log(back(v, w)[0] / j0 * goal))
            e1, e2 = hit(1e3), hit(1e5); e2.terminal = True; r = solve_ivp(lambda t, v: -back(v, w)[1], (0, 1e7), v0, method="LSODA", events=(e1, e2), rtol=1e-6, atol=1e-9, max_step=np.inf)
            out["down the slope, start %d, %s" % (seed, name)] = {"at 1,000 times less": state(r.y_events[0][0], v0, w) if len(r.y_events[0]) else None, "at the end of the run": state(r.y[:, -1], v0, w)}
    v0 = start(3); path = []
    r = minimize(lambda v: tuple(1e4 * y for y in back(v, many)), v0, jac=True, method="L-BFGS-B", callback=lambda v: path.append(back(v, many)[0]), options=dict(maxiter=6000, maxfun=12000, maxcor=60, ftol=1e-18, gtol=1e-13))
    out["fast search with 200 colors, start 3, to the end"] = dict(state(r.x, v0, many), steps=r.nit)
    save("rule_added", out)
