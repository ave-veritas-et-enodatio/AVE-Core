"""One film whose bend differs from place to place: the plain formula of the four-port net with its level let vary along one cube axis,
level(z) = c0 + c1 cos(2 pi z / length), length = n cube edges. Directions and bend from the formula itself, the slope of the level included."""
import numpy as np
from skimage.measure import marching_cubes
from bd_film import terms, value, slope, second, R
PI = np.pi
def film(c0, c1, n, per=18):
    t = terms("plain") + ([(np.array([0, 0, 1 / n]), -c1 + 0j)] if c1 else []); A = PI * np.array([[1, 1, 0], [1, -1, 0], [0, 0, 2 * n]], float); g = [np.arange(m + 1) / m for m in (per, per, int(round(per * 2 ** .5 * n)))]; q = np.stack(np.meshgrid(*g, indexing="ij"), -1); v, tr, _, _ = marching_cubes(value(t, q @ A), c0); v = v / np.array([len(x) - 1 for x in g]) @ A
    def onto(p):
        for _ in range(5): s = slope(t, p); p = p - ((value(t, p) - c0) / (s ** 2).sum(1))[:, None] * s
        return p
    v = onto(v); a, b, d = v[tr[:, 0]], v[tr[:, 1]], v[tr[:, 2]]; ar = np.linalg.norm(np.cross(b - a, d - a), axis=1) / 2; ok = ar > 1e-10; m, ar = onto(((a + b + d) / 3)[ok]), ar[ok]; s = slope(t, m); h = second(t, m); l = np.linalg.norm(s, axis=1); H = -(np.trace(h, axis1=1, axis2=2) - np.einsum("pi,pij,pj->p", s, h, s) / l ** 2) / l / 2
    return dict(X=m, N=-s / l[:, None], w=ar, H=H, A=A)
def bend(c): f = film(c, 0, 1, 30); return float(f["w"] @ f["H"] / f["w"].sum() * R)
def line(h, L, k=0.0, N=60, v=2 / 3):
    """The long-wave description: a two-part wave along a line with rest rate h(z), in 1/R; levels nearest nought. k: wave number along the wall."""
    z = (np.arange(4 * N) + .5) / (4 * N) * L; q = 2 * PI / L * np.arange(-N, N + 1); m = np.array([[np.mean(h(z) * np.exp(-1j * (a - b) * z)) for b in q] for a in q]); X, Y, Z = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); M = np.kron(X, np.diag(v * q)) + np.kron(Y, np.eye(len(q)) * v * k) + np.kron(Z, m); e = np.linalg.eigvalsh(M); return e[np.argsort(np.abs(e))][:4]
if __name__ == "__main__":
    import json, sys
    cs = np.linspace(-.6, .6, 13); hs = [bend(c) for c in cs]; print([(round(c, 2), round(h, 4)) for c, h in zip(cs, hs)]); P = np.polyfit(cs, hs, 5); print("fit", np.round(P, 4), "worst", max(abs(np.polyval(P, c) - h) for c, h in zip(cs, hs)))
    out = dict(levels=cs.tolist(), bends=hs, fit=P.tolist(), cases=[])
    for c0, c1, n in ((.15, .15, 2), (.15, .15, 4), (.25, .25, 4), (0, .25, 2), (0, .25, 4), (0, .4, 4), (.4, 0, 4)):
        L = 4.0 * n; f = lambda z: np.polyval(P, c0 + c1 * np.cos(2 * PI * z / L)); g = film(c0, c1, n); S = g["w"].sum(); z = np.linspace(0, L, 400, endpoint=False)
        o = dict(c0=c0, c1=c1, edges=n, points=len(g["w"]), mean=float(g["w"] @ g["H"] / S * R), line_mean=float(f(z).mean()), low=float(f(z).min()), high=float(f(z).max()), line=line(f, L).tolist(), along=[line(f, L, k).tolist()[0] for k in (.1, .2)]); out["cases"].append(o); print({k: (np.round(v, 4).tolist() if not isinstance(v, int) else v) for k, v in o.items()}, flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
