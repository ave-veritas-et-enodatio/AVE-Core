"""Volume 9's three-bond net (srs) and its mirror image, with the wall between them.

Dots are voxels, sticks are Volume 9's bonds inside each net. The wall is drawn smooth, as the gyroid
sin x cos y + sin y cos z + sin z cos x = 0; the flat walls of the voxels themselves lie within
0.07 of a bond of it (foam_checks5.py). Ray tracing in plain numpy, nothing measured.
usage: draw_sponge.py out.png font [pixels traced a side, default 2000]
"""
import itertools, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

INK, INK2 = "#191919", "#5c5c5c"
BLUE, ORANGE = np.array([0x25, 0x7d, 0xe0]) / 255, np.array([0xf4, 0x72, 0x30]) / 255
L = float(os.environ.get("CUBE", 1.0))         # edge of the cube shown, in net cells
LO, HI = np.zeros(3), np.full(3, L)
H = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
W = H
AZ, EL, DIST, ZOOM = np.radians(float(os.environ.get("AZ", 25))), np.radians(float(os.environ.get("EL", 20))), 7.5, float(os.environ.get("ZOOM", 1.72))
fwd = np.array([np.cos(EL) * np.cos(AZ), np.cos(EL) * np.sin(AZ), np.sin(EL)])
rgt = np.array([-np.sin(AZ), np.cos(AZ), 0])
upv = np.cross(fwd, rgt)
eye = (LO + HI) / 2 + DIST * fwd
R_STICK, R_DOT = 0.021, 0.048


def nets():
    b = np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8
    a = np.concatenate([b, (b + .5) % 1])
    out = []
    for p in (a, (-a) % 1):
        q = np.concatenate([p + s for s in itertools.product(range(-1, 3), repeat=3)])
        q = q[np.all((q > LO - .4) & (q < HI + .4), axis=1)]
        d = np.linalg.norm(q[:, None] - q[None], axis=2)
        i, j = np.where(np.triu(abs(d - np.sqrt(2) / 4) < 1e-9))
        out.append((q, np.stack([q[i], q[j]], 1)))
    return out


NETS = nets()


def shade(n, v, base):
    lamp = np.array([0.45, -0.15, 0.88]); lamp = lamp / np.linalg.norm(lamp)
    lamp = 0.75 * lamp + 0.45 * fwd; lamp = lamp / np.linalg.norm(lamp)
    dif = np.clip(n @ lamp, 0, 1)
    hv = lamp - v; hv = hv / np.linalg.norm(hv, axis=-1, keepdims=True)
    spec = np.clip((n * hv).sum(-1), 0, 1) ** 40
    return np.clip(base * (0.50 + 0.58 * dif)[..., None] + 0.22 * spec[..., None], 0, 1)


def strip(rows):
    y, x = np.meshgrid(np.arange(*rows), np.arange(W), indexing="ij")
    sx, sy = (x.ravel() + .5) / W - .5, .5 - (y.ravel() + .5) / H
    dirv = -DIST * fwd + ZOOM * (sx[:, None] * rgt + sy[:, None] * upv)
    dirv = dirv / np.linalg.norm(dirv, axis=1, keepdims=True)
    n = len(dirv)
    col = np.ones((n, 3))
    with np.errstate(divide="ignore", invalid="ignore"):
        a, b = (LO - eye) / dirv, (HI - eye) / dirv
    t0, t1 = np.minimum(a, b).max(1), np.maximum(a, b).min(1)
    face = np.minimum(a, b).argmax(1)
    ok = np.where(t1 > t0)[0]
    if len(ok) == 0:
        return col.reshape(rows[1] - rows[0], W, 3)
    d, t0, t1, face = dirv[ok], t0[ok], t1[ok], face[ok]
    best, nrm, base = np.full(len(ok), np.inf), np.zeros((len(ok), 3)), np.zeros((len(ok), 3))
    fn = -np.sign(d[np.arange(len(ok)), face])[:, None] * np.eye(3)[face]
    for (q, seg), c in zip(NETS, (BLUE, ORANGE)):
        for p in q:
            oc = eye - p
            bb = d @ oc
            disc = bb ** 2 - (oc @ oc - R_DOT ** 2)
            h = np.where(disc > 0)[0]
            s = np.sqrt(disc[h])
            ta, tb = -bb[h] - s, -bb[h] + s
            st = np.maximum(ta, t0[h])
            g = (st < np.minimum(tb, t1[h])) & (st < best[h])
            k = h[g]
            best[k] = st[g]
            cut = st[g] == t0[k]
            nrm[k] = np.where(cut[:, None], fn[k], (eye + d[k] * st[g][:, None] - p) / R_DOT)
            base[k] = np.where(cut[:, None], 0.55 * c + 0.45, c)
        for p0, p1 in seg:
            ax = (p1 - p0) / np.linalg.norm(p1 - p0)
            oc = eye - p0
            dp, op = d - (d @ ax)[:, None] * ax, oc - (oc @ ax) * ax
            A, B, C = (dp ** 2).sum(1), dp @ op, op @ op - R_STICK ** 2
            disc = B ** 2 - A * C
            h = np.where(disc > 0)[0]
            s = np.sqrt(disc[h])
            ta, tb = (-B[h] - s) / A[h], (-B[h] + s) / A[h]
            u0, u1 = (0 - oc @ ax) / (d[h] @ ax), (np.linalg.norm(p1 - p0) - oc @ ax) / (d[h] @ ax)
            st = np.maximum.reduce([ta, np.minimum(u0, u1), t0[h]])
            g = (st < np.minimum.reduce([tb, np.maximum(u0, u1), t1[h]])) & (st < best[h])
            k = h[g]
            best[k] = st[g]
            cut = st[g] == t0[k]
            x3 = eye + d[k] * st[g][:, None] - p0
            nrm[k] = np.where(cut[:, None], fn[k], (x3 - (x3 @ ax)[:, None] * ax) / R_STICK)
            base[k] = np.where(cut[:, None], 0.55 * c + 0.45, c)
    hit = np.isfinite(best)
    under = np.ones((len(ok), 3))
    under[hit] = shade(nrm[hit], d[hit], base[hit])
    # the wall: crossings of the gyroid, front to back
    end = np.minimum(best, t1)
    N = 84
    out, left = np.zeros((len(ok), 3)), np.ones(len(ok))

    def f(p):
        s, c = np.sin(2 * np.pi * p), np.cos(2 * np.pi * p)
        return s[:, 0] * c[:, 1] + s[:, 1] * c[:, 2] + s[:, 2] * c[:, 0]
    step = (t1 - t0) / N
    prev = f(eye + d * t0[:, None])
    for k in range(1, N + 1):
        t = t0 + k * step
        cur = f(eye + d * t[:, None])
        x = np.where((prev > 0) != (cur > 0))[0]
        if len(x):
            tc = t[x] - step[x] * cur[x] / (cur[x] - prev[x])
            g = tc < end[x]
            x, tc = x[g], tc[g]
            p = eye + d[x] * tc[:, None]
            s, c = np.sin(2 * np.pi * p), np.cos(2 * np.pi * p)
            gr = np.stack([c[:, 0] * c[:, 1] - s[:, 2] * s[:, 0], c[:, 1] * c[:, 2] - s[:, 0] * s[:, 1], c[:, 2] * c[:, 0] - s[:, 1] * s[:, 2]], 1)
            gr /= np.linalg.norm(gr, axis=1, keepdims=True)
            cosv = (gr * d[x]).sum(1)
            nn = np.where(cosv[:, None] > 0, -gr, gr)
            plus = prev[x] > 0
            tint = np.where(plus[:, None], 0.36 * BLUE + 0.68, 0.36 * ORANGE + 0.70)
            colr = shade(nn, d[x], tint)
            al = 1 - (1 - 0.34) ** (1 / np.maximum(abs(cosv), 0.08))
            rim = np.minimum(p - LO, HI - p).min(1) < 0.0075
            colr = np.where(rim[:, None], 0.42 * tint, colr)
            al = np.where(rim, 0.9, al)
            out[x] += (left[x] * al)[:, None] * colr
            left[x] *= 1 - al
        prev = cur
    col[ok] = out + left[:, None] * under
    return col.reshape(rows[1] - rows[0], W, 3)


if __name__ == "__main__":
    cuts = np.linspace(0, H, 33).astype(int)
    with Pool(4) as pool:
        img = np.concatenate(pool.map(strip, [(a, b) for a, b in zip(cuts[:-1], cuts[1:])]))
    img = (img * 255 + .5).astype(np.uint8)
    if H % 2 == 0:                        # two traced pixels to one drawn
        img = img.reshape(H // 2, 2, W // 2, 2, 3).astype(np.uint16).sum((1, 3)).astype(np.float32) / 1020
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    plt.rcParams["font.family"] = sys.argv[2] if len(sys.argv) > 2 else "DejaVu Sans"
    fig = plt.figure(figsize=(16, 9), dpi=125, facecolor="white")
    ax = fig.add_axes([0.028, 0.082, 0.80 * 9 / 16, 0.80])
    ax.imshow(img, interpolation="bilinear")
    ax.axis("off")
    fig.text(0.030, 0.930, "A sponge from Volume 9's three-port net", fontsize=26, fontweight="bold", color=INK, va="center")
    x0 = 0.560

    def item(y, head, lines, draw):
        a = fig.add_axes([x0, y - 0.034, 0.068 * 9 / 16, 0.068])
        a.set_xlim(0, 1); a.set_ylim(0, 1); a.axis("off")
        draw(a)
        fig.text(x0 + 0.056, y, head, fontsize=22, fontweight="bold", color=INK, va="center")
        for k, t in enumerate(lines):
            fig.text(x0 + 0.056, y - 0.052 - 0.040 * k, t, fontsize=15.5, color=INK2, va="center")

    def joint(c):
        def draw(a):
            for g in np.radians([90, 210, 330]):
                a.plot([.5, .5 + .44 * np.cos(g)], [.45, .45 + .44 * np.sin(g)], color=c, lw=6, solid_capstyle="butt")
            a.plot(.5, .45, "o", ms=17, color=c)
        return draw

    def film(a):
        a.add_patch(Rectangle((.04, .12), .46, .76, fc=0.36 * BLUE + 0.64, ec="none"))
        a.add_patch(Rectangle((.50, .12), .46, .76, fc=0.36 * ORANGE + 0.64, ec="none"))
        a.add_patch(Rectangle((.04, .12), .92, .76, fc="none", ec=INK2, lw=1.4))

    item(0.770, "Plus voxels", ["Volume 9's three-port net.", "It has a hand, like a screw thread."], joint(BLUE))
    item(0.560, "Minus voxels", ["The same net in the mirror,", "wound the other way."], joint(ORANGE))
    item(0.350, "The wall between them", ["One sheet that never ends or forks, the gyroid.", "Its blue side faces plus, its orange side minus."], film)
    fig.text(0.030, 0.050, "Dots are voxels. Swelled until they fill space, each has 3 walls to its own kind and 14 to the other. "
             "The wall is drawn smooth.", fontsize=15, color=INK2, va="center")
    fig.savefig(sys.argv[1], facecolor="white")
    print("saved", sys.argv[1])
