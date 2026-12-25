"""Q1712: does the ledger still close when a body with a sag of its own is pushed?

Law B, sag only: one pace and extra voxels near a load, the medium itself at rest, nothing that answers to the flow
of energy. Small parts of rest mass m move by (c = 1)
    L = - sum m e^{-u} sqrt(1 - e^{4u} v^2) + (F/2) int [ (du/dt)^2/cs^2 - (grad u)^2 ].

(1) By letters: a body that moves as a whole at V while its parts move inside it, to first order in its own sag.
(2) By numbers: 400 parts that hold each other by their own pull; the inertia is read off from L with and without a push.
(3) By the standard list of parameters (Will, 2014): eta = 4 beta - gamma - 3 - alpha1 + (2/3) alpha2.

W is the size of the body's own pull energy, (F/2) int (grad u)^2 = (1/2) sum m u.
"""

import numpy as np
import sympy as sp


def by_letters():
    w, mu, u, cs, s, V, W = sp.symbols("w mu u c_s s V W", positive=True)  # mu: cosine between V and w
    # w^2 and u are of one size, marked by s
    v2 = V**2 + 2 * V * sp.sqrt(s) * w * mu + s * w**2
    lag = -sp.exp(-s * u) * sp.sqrt(1 - sp.exp(4 * s * u) * v2)
    push = sp.series(lag, V, 0, 3).removeO().coeff(V, 2)
    push = sp.expand(sp.series(push, s, 0, 2).removeO())
    push = sp.expand(sp.integrate(push, (mu, -1, 1)) / 2)
    print("(1) energy of the push over m V^2, for one part, averaged over the direction of its own motion:", push)
    # balance: sum m u = 2 W and sum m w^2 = W
    own = 2 * (push.coeff(s, 1).coeff(u, 1) * 2 * W + push.coeff(s, 1).coeff(w, 2) * W)
    store = 2 * W / (3 * cs**2)  # (F/2) int (V.grad u)^2 / cs^2 = V^2 W / (3 cs^2)
    print("    inertia M0 +", own, "+", store, "(the last from the store of the moving sag)")
    print("    weight  M0 -", W / 2, "(the whole energy at rest)")
    gap = sp.simplify(own + store + W / 2)
    print("    gap", gap, "; no store:", sp.limit(gap, cs, sp.oo), "; a store that runs at light's speed:", gap.subs(cs, 1))


def by_numbers(n=400, soft=0.01, h=1e-2):
    rng = np.random.default_rng(5)
    x = rng.normal(size=(n, 3))
    d = x[:, None] - x[None]
    r = np.sqrt((d**2).sum(-1) + soft**2)
    np.fill_diagonal(r, np.inf)
    G = 1e-6 / n
    u = (G / r).sum(1)
    W = 0.5 * u.sum()
    pull = -(G * d / r[..., None] ** 3).sum(1)
    w = rng.normal(size=(n, 3))
    w -= w.mean(0)
    # motions alike in all directions, and as strong as balance asks: sum m w^2 = - sum m x.pull
    val, vec = np.linalg.eigh(w.T @ w)
    w = w @ vec @ np.diag(val**-0.5) @ vec.T * np.sqrt(-(x * pull).sum() / 3)
    # (F/2) int (V.grad u)^2 = V.T.V, sum over ordered pairs of G/(4 r) (1 - xx/r^2)
    T = 0.25 * (np.eye(3) * (G / r).sum() - np.einsum("ij,ija,ijb->ab", G / r**3, d, d))

    def lag(push, store):
        v2 = ((w + push) ** 2).sum(1)
        return (0.5 * v2 + v2**2 / 8 + 1.5 * u * v2).sum() + store * push @ T @ push

    for name, store in (("no store", 0.0), ("a store that runs at light's speed", 1.0)):
        m = np.mean([(lag(h * a, store) + lag(-h * a, store) - 2 * lag(0 * a, store)) / h**2 for a in np.eye(3)])
        over = (m - n * (1 + h**2 / 4)) / W  # h^2/4: what v^4/8 gives for parts at rest
        weight = 0.5 * (w**2).sum() / W - 1
        print("(2) %d parts, %s: inertia M0 %+.4f W, weight M0 %+.4f W, gap %.4f W" % (n, name, over, weight, over - weight))


def by_the_list():
    for name, a2 in (("no store", -1.0), ("a store that runs at light's speed", 0.0)):
        print("(3) standard list, %s: alpha1 = -8, alpha2 = %+d, eta = %.4f" % (name, a2, 4 - 1 - 3 + 8 + 2 / 3 * a2))


if __name__ == "__main__":
    by_letters()
    by_numbers()
    by_the_list()
    eta = 22 / 3
    unlike, room = eta * (4.64e-10 - 0.19e-10), 2.1e-14 + 2 * 2.4e-14
    print("Earth and Moon would fall unlike by %.2e; allowed %.1e; too much by %.2g" % (unlike, room, unlike / room))
    print("a neutron star, a tenth of its weight in its own sag, and a white dwarf: %.2f; allowed %.1e; too much by %.2g" % (eta * 0.1, 2.3e-6, eta * 0.1 / 2.3e-6))
    print("alpha1 = -8; allowed %.1e; too much by %.2g" % (3.5e-5, 8 / 3.5e-5))
