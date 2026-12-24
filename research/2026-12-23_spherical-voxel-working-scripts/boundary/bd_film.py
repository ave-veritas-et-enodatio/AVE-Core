"""Films given by a formula on the four-port net's repeat, with directions and both bends from the formula itself. The same connection, three shapes:
'plain' (the usual formula), 'cubic' (bent, all turns of the cube kept), 'uneven' (bent with no turn, mirror or half-turn left)."""
import numpy as np
from skimage.measure import marching_cubes
PI = np.pi; A = PI * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.]]); V = 2 * PI ** 3; R = .5 * (V / 2) ** (1 / 3)
# every film is a sum of amplitude * cos(q.x + phase); q must be all odd or all even
def terms(kind):
    # fit the plain formula on the eight odd waves exactly, by its values
    q = np.array([(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)], float); x = np.random.default_rng(0).random((60, 3)) * 2 * PI; s, c = np.sin(x), np.cos(x)
    f = s[:, 0] * s[:, 1] * s[:, 2] + s[:, 0] * c[:, 1] * c[:, 2] + c[:, 0] * s[:, 1] * c[:, 2] + c[:, 0] * c[:, 1] * s[:, 2]; M = np.concatenate([np.cos(x @ q.T), np.sin(x @ q.T)], 1); y, r, *_ = np.linalg.lstsq(M, f, rcond=None); assert np.abs(M @ y - f).max() < 1e-12
    t = [(q[i], y[i] - 1j * y[4 + i]) for i in range(4)]                                                          # Re(a exp(i q.x))
    if kind == "cubic":       # sin2x sin2y + ... = half of cos(2x-2y) - cos(2x+2y) ...
        for i, j in ((0, 1), (1, 2), (0, 2)):
            for sg in (-1, 1): v = np.zeros(3); v[i], v[j] = 2, 2 * sg; t.append((v, -.5 * sg * .30 + 0j))
    if kind == "uneven":
        for v, a, p in (((1, 1, -1), .30, .4), ((2, 0, 0), .22, 1.1), ((0, 2, 0), .12, -.7), ((2, 2, 0), .16, .3), ((0, 2, -2), .12, 2.0)): t.append((np.array(v, float), a * np.exp(1j * p)))
    return t
def value(t, x): return sum((a * np.exp(1j * (x @ q))).real for q, a in t)
def slope(t, x): return sum(((1j * a * np.exp(1j * (x @ q))).real)[..., None] * q for q, a in t)
def second(t, x): return sum(((-a * np.exp(1j * (x @ q))).real)[..., None, None] * np.outer(q, q) for q, a in t)
def cut(t, share):
    j = np.arange(1, 1000001)[:, None]; f = np.sort(value(t, (j * np.array([.8191725134, .6710436067, .5497004779]) % 1) @ A))      # an even scatter with no pattern in step with the film
    return float(np.interp(1 - share, (np.arange(len(f)) + .5) / len(f), f))
def film(kind, share, n):
    t = terms(kind); c = cut(t, share); g = np.arange(n + 1) / n; q = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1); v, tr, _, _ = marching_cubes(value(t, q @ A), c); v = v / n @ A
    def onto(p):
        for _ in range(5): s = slope(t, p); p = p - ((value(t, p) - c) / (s ** 2).sum(1))[:, None] * s
        return p
    v = onto(v); a, b, d = v[tr[:, 0]], v[tr[:, 1]], v[tr[:, 2]]; m = (a + b + d) / 3; nv = np.cross(b - a, d - a) / 2; ar = np.linalg.norm(nv, axis=1); ok = ar > 1e-10; m, ar, nv = m[ok], ar[ok], nv[ok]; m = onto(m)
    s = slope(t, m); h = second(t, m); l = np.linalg.norm(s, axis=1); N = -s / l[:, None]; lap = np.trace(h, axis1=1, axis2=2); H = -(lap - np.einsum("pi,pij,pj->p", s, h, s) / l ** 2) / l / 2
    adj = np.stack([np.cross(h[:, 1], h[:, 2]), np.cross(h[:, 2], h[:, 0]), np.cross(h[:, 0], h[:, 1])], 1); K = np.einsum("pi,pij,pj->p", s, adj, s) / l ** 4      # both bends multiplied
    return dict(X=m, N=N, w=ar, H=H, K=K, c=c, t=t, kind=kind, share=share)
def facts(f):
    w = f["w"]; S = w.sum(); mean = w @ f["H"] / S; return dict(kind=f["kind"], share=f["share"], points=len(w), area=S * R / V, turning=float(w @ f["K"] / (4 * PI)), mean_bend=mean * R, low=f["H"].min() * R, high=f["H"].max() * R, rms=float(np.sqrt(w @ f["H"] ** 2 / S)) * R, nn=np.round(np.einsum("p,pi,pj->ij", w, f["N"], f["N"]) / S, 4).tolist())
if __name__ == "__main__":
    import sys, json
    G = [facts(film(k, s, 40)) for k, s in (("plain", .5), ("plain", .45), ("cubic", .45), ("uneven", .5), ("uneven", .45), ("plain", .05))]; json.dump([{k: (float(v) if hasattr(v, "dtype") else v) for k, v in g.items()} for g in G], open(sys.argv[1], "w"), indent=1); [print({k: (round(float(v), 4) if k not in ("kind", "nn") else v) for k, v in g.items()}) for g in G]
