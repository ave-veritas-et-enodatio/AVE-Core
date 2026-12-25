"""Q1209: what the filled levels of the electron's kind (the sea) add to the two sides of light's line.

A slow, long wave of the potential with wave vector k along z is laid on the filled net and the change of the net's energy is read in second order.
Electric side: A_0 varies along z. The sea adds eps = 2 S(k)/k^2 to 1/e^2. Magnetic side: A_x varies along z. The sea adds 1/mu = [T2(k) - 2 S_x(k)]/k^2 to 1/e^2.
Light's speed squared is (1/e^2 + 1/mu) / (1/e^2 + eps). All loads below are times 4 pi, so in units of one over alpha.
The vertices are those of hw_push.py: 'shared' (six-port cells with shared charge, two four-part waves) and 'fine' (light on every step of the finer net, eight four-part waves).
Static; no voxel has a state of its own, the filled state belongs to the whole net. Run: hw_loads.py shared | fine NS NA (points along and across each pyramid of the sum, such as 56 16)
"""
import json, os, sys
import numpy as np
from hw_push import Shared, Fine, grid, D, DT, A4, OUT, E2


def P(net, h, E, s):
    return (np.eye(net.n)[None] + s * h / E[:, None, None]) / 2


def loads(net, m, k, G):
    q, w = G; kv = np.array([0., 0., k]); K = np.broadcast_to(kv, q.shape)
    h0 = net.H0(q, m); E0 = np.sqrt(np.real(np.einsum("nab,nba->n", h0, h0)) / net.n); p = q + K; h1 = net.H0(p, m); E1 = np.sqrt(np.real(np.einsum("nab,nba->n", h1, h1)) / net.n)
    lo, up = P(net, h0, E0, -1), P(net, h1, E1, 1); I = np.eye(net.n, dtype=complex)
    if net is Shared:
        F = net.form(kv[None])[0]; R = np.broadcast_to(np.diag(F).astype(complex), lo.shape)
        V = 1j * (np.cos(q[:, 0] / 2)[:, None, None] * (D[0] @ np.diag(F))[None] - np.cos(p[:, 0] / 2)[:, None, None] * (np.diag(F) @ DT[0])[None])
        M2 = 2j * np.sin(q[:, 0] / 2)[:, None, None] * (D[0] @ np.diag(F ** 2) - np.diag(F ** 2) @ DT[0])[None] / 4          # second-order term of the hop, times the mean square 2 a^2 of the wave: -(1/8) * 2 = -1/4
    else:
        R = np.broadcast_to(I, lo.shape); V = np.cos((p + q)[:, 0] / 2)[:, None, None] * A4[0][None]; M2 = np.sin(q[:, 0])[:, None, None] * A4[0][None]
    tr = lambda O: np.real(np.einsum("nab,nbc,ncd,nad->n", up, O, lo, np.conj(O)))                                        # Tr[P+ O P- O^+]
    S0, Sx = (w * tr(R) / (E0 + E1)).sum(), (w * tr(V) / (E0 + E1)).sum()
    T2 = -(w * np.real(np.einsum("nab,nba->n", M2, lo))).sum()
    kh2 = (2 * np.sin(k / 2)) ** 2
    return 2 * S0, T2 - 2 * Sx, kh2


if __name__ == "__main__":
    out = {}; GRID = tuple(int(x) for x in sys.argv[2:4]) or (40, 12); which = sys.argv[1]
    for name, net, waves in ((("shared", Shared, 2),) if which == "shared" else (("fine", Fine, 8),)):
        rows = []
        for m in (.2, .1, .05, .025, .0125):
            if name == "shared":
                G = grid(m, *GRID)
            else:                                                                                                         # eight alike places; one eighth of the cube holds one of them
                q, w = grid(m, *GRID); f = lambda q: q / 2; G = (f(q), w / 8 * 8)
            zero = loads(net, m, 0., G); miss = zero[1]                                                                   # a constant potential costs nothing: this number is nought but for the grid
            a, b = [(np.array(loads(net, m, f * m, G)[:2]) - zero[:2]) / (2 * np.sin(f * m / 2)) ** 2 * 4 * np.pi for f in (.3, .6)]; r = (4 * a - b) / 3
            rows.append([m, r[0] / waves, r[1] / waves, float(miss), float(zero[0])]); print(name, m, "per four-part wave: electric %.5f magnetic %.5f  surplus %.5f" % (r[0] / waves, r[1] / waves, (r[1] - r[0]) / waves), flush=True)
        R = np.array(rows); per2 = np.diff(R[:, 1:3], axis=0)
        surplus = R[-1, 2] - R[-1, 1]; C = 2 / (3 * np.pi)
        const_E = R[-1, 1] - C * np.log(1 / R[-1, 0])
        out[name] = {"rows m, electric, magnetic per four-part wave, in 1/alpha": rows, "per factor of 2 in m": per2.tolist(), "surplus of the magnetic side": float(surplus), "electric side = 0.2122 ln(1/m d) +": float(const_E),
                     "pull of the sea of one four-part wave on light's speed at 1/137": float(np.sqrt((137.035999 + surplus) / 137.035999) - 1), "pull of all the waves of the net": float(np.sqrt((137.035999 + waves * surplus) / 137.035999) - 1), "waves": waves}
        lam = 3.8615926744e-13
        for d in (5e-28, 3.5e-29, 1.616e-35):
            L = C * np.log(lam / d) + const_E; out[name]["light made of nothing else, spacing %.4g m" % d] = {"electric load per wave": float(L), "waves needed for 137": float(137.035999 / L), "light's speed over the electron's free one, less 1": float(np.sqrt((L + surplus) / L) - 1)}
    json.dump(out, open(os.path.join(OUT, "loads_%s_%d_%d.json" % (which, *GRID)), "w"), indent=1); print(json.dumps(out, indent=1))
