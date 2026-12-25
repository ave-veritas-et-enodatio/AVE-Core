"""A wave on a row of voxels that runs in toward a black hole and loses its bonds on the way (Q1753 to Q1757).

The equation is that of section 9ED, with any rate a(y) of a voxel and any strength b(y) of the bond above it. P is a
voxel's momentum, so that a P is how fast its value F changes, and R(y) = F(y+1) - F(y) is the stretch of a bond. For a
wave of one fixed rate, exp(-i mu t), a voxel on its way in sees the change D = -i mu - ye d/dy, and

    D P(y) = b(y) R(y) - b(y-1) R(y-1),     D R(y) = a(y+1) P(y+1) - a(y) P(y).

Nothing is stepped in time: all of it is one linear system on a grid in y. What becomes of a voxel below the break:
  cut, alike, alone   it leaves the row when the bond above it is let go, and keeps what it has
  blob                it joins one stuff whose value is nought
  stuck               it stands still, still tied to the one above it (a check: the mirror image of a cut)
Without a break: `none`, whole vacuum, and `step`, bonds that keep a share w of their strength below yb.
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

from eg_common import S, math, smooth

UP, END = S.UP, S.END


class Loss:
    """How the bonds are lost: at yb, over w voxels. Gives a(y), b(y), the grid's lower end lo, the place `leave` where a
    voxel leaves the row, and the height `top` from which on the row is whole vacuum again."""

    def __init__(self, kind, yb=0.0, w=0.0):
        self.kind, self.yb, self.w = kind, yb, w
        whole = lambda y: np.maximum(y, 0.0)
        if w:
            ramp = lambda y: smooth((y - yb) / w + 0.5)
        else:
            ramp = lambda y: np.where(y >= yb, 1.0, 0.0)
        self.a = (lambda y: whole(y) * ramp(y)) if kind == "alike" else whole
        self.b = lambda y: whole(y + 0.5) * ramp(y + 0.5)                  # the bond above a voxel at y has its middle at y + 1/2
        self.leave = self.lo = yb - w / 2 - 0.5
        if kind == "none":                                                 # an unbroken row, voxels past the end stand still
            self.b, self.leave, self.lo = (lambda y: whole(y + 0.5)), -0.5, -0.5
        if kind == "blob":
            self.b, self.leave, self.lo = (lambda y: whole(y + 0.5)), yb, yb
        if kind == "step":                                                 # no break: the bonds keep a share w of their strength below yb
            self.b, self.leave, self.lo = (lambda y: whole(y + 0.5) * np.where(y + 0.5 >= yb, 1.0, w)), -0.5, -0.5
            self.w = 0.0
        if kind == "stuck":
            self.a = lambda y: np.where(y > yb, whole(y), 0.0)
            self.b, self.leave, self.lo = (lambda y: whole(y + 0.5)), yb, yb - 1.0
        self.top = yb + self.w / 2 + 1.0


def slope(n, per):
    """d/dy on n points, leaning upstream, fourth order."""
    rows, cols, vals = [np.zeros(5, int)], [np.arange(5)], [END * per]
    j = np.arange(1, n)
    for off, w in zip(range(-1, 4), UP):
        ok = j + off < n
        rows.append(j[ok]); cols.append(j[ok] + off); vals.append(np.full(ok.sum(), w * per))
    return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))


def solve(mu, ye, how, per=32, near=None, loss=16.0):
    """P and R of the whole wave on the grid y. What comes in is (y + ye)^(-i mu), switched on above the loss."""
    near = near or max(60.0, 7 * mu, 6 * how.top)
    far = 2.6 * near
    n = int(round((far - how.lo) * per))
    y = how.lo + (np.arange(n) + 0.5) / per
    a, b = how.a(y), how.b(y)
    rim = lambda x: np.clip((x - near) / (far - near), 0, 1) ** 3
    fine = np.linspace(near, far, 4001)
    g0 = loss / np.trapezoid(rim(fine) / fine, fine)
    one = sp.identity(n, format="csr")
    up = sp.diags([np.ones(n - per)], [per], shape=(n, n), format="csr")   # the value one voxel further out
    dn = sp.diags([np.ones(n - per)], [-per], shape=(n, n), format="csr")
    dy = slope(n, per)
    A, Bd = sp.diags(a), sp.diags(b)
    blocks = [[-1j * mu * one - ye * dy + sp.diags(g0 * rim(y)), -Bd + dn @ Bd],
              [A - up @ A, -1j * mu * one - ye * dy + sp.diags(g0 * rim(y + 0.5))]]
    if how.kind == "blob":
        # the voxel next to the blob is tied to the value nought: its own value F counts, for one voxel's length
        pick = sp.csr_matrix((np.ones(per), (np.arange(per), np.arange(per))), shape=(per, n))
        Dff = slope(n, per)[:per, :2 * per]
        Dff = Dff[:, :per] + Dff[:, per:2 * per]                           # F one voxel further out is F + R
        Dfr = -ye * slope(n, per)[:per, per:2 * per] @ pick
        blocks = [[blocks[0][0], blocks[0][1], pick.T @ sp.diags(how.b(y[:per] - 1))],
                  [blocks[1][0], blocks[1][1], None],
                  [-pick @ A, Dfr, -1j * mu * sp.identity(per) - ye * Dff]]
    M = sp.bmat(blocks, format="csc")

    # the wave that comes in, switched on smoothly where the row is whole; its P is D F / a, and D P by differences
    y0, y1 = max(how.top, 0.5 * mu), max(how.top + 6.0, 1.5 * mu)

    def Fi(x):
        w = S.step(x, y0, y1)[0]
        return w * np.exp(-1j * mu * np.log(np.where(w > 0, x + ye, 1.0)))

    def Pi(x):
        w, dw = S.step(x, y0, y1)
        z = np.where(w + dw > 0, x + ye, 1.0)
        return np.where(w + dw > 0, (-1j * mu * w * (1 - ye / z) - ye * dw) * np.exp(-1j * mu * np.log(z)) / np.where(x > 0.5, x, 1.0), 0)
    h = 1e-3
    DPi = -1j * mu * Pi(y) - ye * (Pi(y - 2 * h) - 8 * Pi(y - h) + 8 * Pi(y + h) - Pi(y + 2 * h)) / (12 * h)
    Ri = lambda x: Fi(x + 1) - Fi(x)
    src = np.concatenate([b * Ri(y) - np.where(y - 1 > how.lo, how.b(y - 1) * Ri(y - 1), 0) - DPi, np.zeros(M.shape[0] - n)])
    x = sl.spsolve(M, src)
    info = dict(near=near, per=per, lo=how.lo, a=a, b=b, mu=mu, ye=ye, F0=x[2 * n:] if how.kind == "blob" else None)
    return y, x[:n] + Pi(y), x[n:2 * n] + Ri(y), info


def returned(mu, ye, how, per=32, turns=None, near=None):
    """Shares of the power and of the count that come back, at every rate, and of the count that goes in with the voxels."""
    if turns is None:
        turns = int(min(per // 3, max(1, math.ceil(3 / max(ye, 0.05)))))
    y, P, R, info = solve(mu, ye, how, per, near)
    parts, miss = S.sort_out(mu, ye, y, P, R, info, turns)
    came = parts[(0, -1)][1]
    out = {m: (nu, p / came) for (m, way), (nu, p) in parts.items() if way == 1}
    back = sum(p * mu / nu for nu, p in out.values() if abs(nu) > 1e-9)
    F, _ = S.height(mu, ye, y, P, R, info, base=max(6.0, mu, how.top + 1))
    i = int(np.argmin(np.abs(y - how.leave - 0.5 / per)))                  # the last grid point of a voxel that is still in the row
    f = info["F0"][0] if how.kind == "blob" else F[i]
    into = ye * (1j * (np.conj(f) * P[i] - f * np.conj(P[i]))).real / (came / mu)
    return dict(same_rate=out[0][1], power=sum(p for _, p in out.values()), count_back=back, count_in=into, miss=miss,
                by_rate=out, came=came, field=(y, F, P, R, info))


def ledger(got, how, Y):
    """Energy by the voxels' own clocks, per unit of what the wave brings in at Y: what goes in with the voxels, how much of
    that is in bonds, what is given up to the slowing, and what is missing in the sum. Y is a grid point well above the loss."""
    y, F, P, R, info = got["field"]
    per, ye = info["per"], info["ye"]
    a, b = info["a"], info["b"]
    v = a * P
    flow = np.zeros(len(y))                                                # energy that a bond hands inward to the voxel below it
    flow[per:] = 0.5 * (b[:-per] * R[:-per] * np.conj(v[per:])).real
    move, bond = 0.25 * 2 * 0.5 * a * abs(P) ** 2, 0.25 * 2 * 0.5 * b * abs(R) ** 2
    e = move + bond
    j = int(np.argmin(np.abs(y - Y)))
    i = int(np.argmin(np.abs(y - how.leave - 0.5 / per)))
    da, db = np.gradient(a, y), np.gradient(b, y)
    slow = 0.25 * (da * abs(P) ** 2 + db * abs(R) ** 2)
    given = ye * np.trapezoid(slow[i:j + 1], y[i:j + 1])
    inward = np.trapezoid(flow[j:j + per + 1], y[j:j + per + 1]) + ye * e[j]
    return dict(inward=inward, carried=ye * e[i], in_bonds=bond[i] / e[i], slowing=given, missing=(inward - ye * e[i] - given) / abs(inward))


def cut_formula(yb, ye):
    return ((yb - ye) / (yb + ye)) ** 2 if ye < yb else 0.0
