"""A second way for the numbers of the step 'one voxel, two filters': the project's own network analyzer and scikit-rf for light's ladder, the analyzer and the
four-port net itself for the electron's band-pass, closed forms for the clamp and the loads. Then the curves that the page draws."""
from ci_tables import *
sys.path.insert(0, os.path.join(HERE, '..', 'signal_tools'))
import analyzer                                                              # noqa: E402
import skrf                                                                  # noqa: E402
import warnings                                                              # noqa: E402
from scipy.special import ellipk, ellipe                                     # noqa: E402

warnings.filterwarnings('ignore')
out = {}


def chain(sections, w):
    """the analyzer's chain between lines of 1 ohm: share of the power through and back"""
    M = [np.ones_like(w, complex), np.zeros_like(w, complex), np.zeros_like(w, complex), np.ones_like(w, complex)]
    for s in analyzer.expand(sections):
        a, b, c, d = analyzer.section_abcd(s, w / 2 / np.pi)
        M = [M[0] * a + M[1] * c, M[0] * b + M[1] * d, M[2] * a + M[3] * c, M[2] * b + M[3] * d]
    den = M[0] + M[1] + M[2] + M[3]
    return abs(2 / den) ** 2, abs((M[0] + M[1] - M[2] - M[3]) / den) ** 2


def through(N, x):
    th = np.arccos(1 - 2 * np.asarray(x) ** 2 + 0j); s = np.sin(th)
    u = np.where(abs(s) < 1e-9, N, np.sin(N * th) / np.where(abs(s) < 1e-9, 1, s))
    return 1 / (1 + x ** 6 * (u ** 2).real)


# ---------------------------------------------------------------- light's ladder, twice more
x = np.linspace(.05, 1.4, 271)
res = {}
f = skrf.Frequency.from_f(x / np.pi, unit='hz')                              # w = 2 x with coil 1 H and capacitor 1 F a section
med = skrf.media.DefinedGammaZ0(f, z0=1, gamma=1j * 2 * np.pi * f.f)
for N in (1, 2, 5, 10):
    t, r = chain([dict(repeat=[dict(kind='shunt', c=.5), dict(kind='series', l=1.), dict(kind='shunt', c=.5)], times=N)], 2 * x)
    sec = med.shunt_capacitor(.5) ** med.inductor(1.) ** med.shunt_capacitor(.5)
    net = sec
    for _ in range(N - 1):
        net = net ** sec
    s21 = abs(net.s[:, 1, 0]) ** 2
    res[N] = dict(analyzer=float(abs(t - through(N, x)).max()), scikit_rf=float(abs(s21 - through(N, x)).max()), lost=float(abs(t + r - 1).max()))
out['light'] = res

# ---------------------------------------------------------------- the electron's band-pass: smooth law, analyzer, and the voxels themselves
def band(y, ell):
    """share of the power through a stretch of ell electron lengths between lines without a tie; y is the beat over the edge"""
    q = np.sqrt(np.asarray(y, complex) ** 2 - 1)
    s = np.where(abs(q) < 1e-9, ell, np.sin(q * ell) / np.where(abs(q) < 1e-9, 1, q))
    return 1 / (1 + (s ** 2).real)


y = np.linspace(.02, 4, 200)
res = {}
for ell in (1., 3., 10.):
    t, r = chain([dict(kind='cutoff', z=1., length=ell, fc=1 / (2 * np.pi))], y)
    res[ell] = dict(analyzer=float(abs(t - band(y, ell)).max()), lost=float(abs(t + r - 1).max()))
out['electron_smooth'] = res


def cell(S0, E):
    """one voxel of each kind across a cube axis as a pair of 8 by 8 tables: (from left, from right) to (to left, to right), 4 waves on each side"""
    S = S0 * np.exp(1j * E * TC)
    A = [ix(DN), ix(UP)]; B = [ix(UP), ix(DN)]                               # (back ports, ahead ports) of voxel A and of voxel B
    return [tuple(S[np.ix_(p[i], p[j])] for i, j in ((0, 0), (0, 1), (1, 0), (1, 1))) for p in (A, B)]


def join(a, b):
    """two stretches in a row, as tables r_left, t_back, t_ahead, r_right"""
    I = np.eye(4)
    x1 = np.linalg.solve(I - b[0] @ a[3], b[0] @ a[2]); x2 = np.linalg.solve(I - a[3] @ b[0], a[2])
    y1 = np.linalg.solve(I - a[3] @ b[0], a[3] @ b[1]); y2 = np.linalg.solve(I - b[0] @ a[3], b[1])
    return a[0] + a[1] @ x1, a[1] @ y2, b[2] @ x2, b[3] + b[2] @ y1


def stretch(S0, E, layers):
    A, B = cell(S0, E)
    unit, n = join(A, B), layers // 2
    tot = None
    while n:
        if n & 1:
            tot = unit if tot is None else join(tot, unit)
        unit = join(unit, unit); n >>= 1
    return tot


def through_voxels(m, layers, E, b=1.0):
    """an electron that comes straight in on voxels without a tie, meets a stretch with it, and goes on. The waves of the free net are found from one cell"""
    free = join(*cell(electron(0, 0., b), E))
    # waves of the free net: (u, v) on a contact, u to the right, v to the left; one cell further on they are the same up to a phase
    r1, tb, ta, r2 = free
    I = np.eye(4); O = np.zeros((4, 4))
    # u' = ta u + r2 v', v = r1 u + tb v'  ->  [[ta, 0], [r1, -1]] (u, v) = -[[r2, -1], [tb, 0]] (v', u')
    L = np.block([[ta, O], [r1, -I]]); R = -np.block([[-I, r2], [O, tb]])
    from scipy.linalg import eig
    w, X = eig(L, R)                                                         # L z = w R z with z' = w z
    ok = np.isfinite(w)
    flux = (abs(X[:4]) ** 2).sum(0) - (abs(X[4:]) ** 2).sum(0)
    run = ok & (abs(abs(w) - 1) < 1e-7)
    ahead = [i for i in range(8) if (run[i] and flux[i] > 1e-9) or (ok[i] and abs(w[i]) < 1 - 1e-7)]
    back = [i for i in range(8) if i not in ahead]
    inn = [i for i in ahead if run[i]]
    assert len(ahead) == 4 and len(inn) == 2, (len(ahead), len(inn), abs(w))
    rL = X[:4][:, back] @ np.linalg.inv(X[4:][:, back])                      # what a free half space on the left sends back: u = rL v
    rR = X[4:][:, ahead] @ np.linalg.inv(X[:4][:, ahead])                    # and on the right: v = rR u
    s = stretch(electron(0, m, b), E, layers)
    got = []
    for i in inn:
        u0 = X[:4, i] - rL @ X[4:, i]
        # unknown u (into the stretch), v (out of it, left), p (out, right), q (into it, from the right)
        # v = s0 u + s1 q ; p = s2 u + s3 q ; u = u0 + rL v ; q = rR p
        M = np.block([[I, -rL, O, O], [-s[0], I, O, -s[1]], [-s[2], O, I, -s[3]], [O, O, -rR, I]])
        z = np.linalg.solve(M, np.concatenate([u0, np.zeros(12)]))
        p, q = z[8:12], z[12:]
        got.append(((abs(p) ** 2).sum() - (abs(q) ** 2).sum()) / flux[i])
    return float(min(got)), float(max(got))


rows = []
for m, layers in ((.02, 86), (.01, 174), (.005, 346)):
    ell = layers / RT3 * m
    for y0 in (.3, .7, .999, 1.2, 1.6, 2.5):
        lo, hi = through_voxels(m, layers, y0 * m)
        rows.append([m, layers, ell, y0, lo, hi, float(band(y0, ell)), max(abs(lo - band(y0, ell)), abs(hi - band(y0, ell)))])
out['electron_on_voxels'] = dict(columns='w0 in c/d, layers, length in electron lengths, beat over the edge, share through (least, largest of the two spins), smooth law, miss', rows=rows,
                                 worst={m: max(r[7] for r in rows if r[0] == m) for m in (.02, .01, .005)})

# ---------------------------------------------------------------- closed forms
rest = json.load(open(os.path.join(HERE, 'out', 'rest.json')))
gam = np.array([.3, 1., rest['Q1910']['gamma_with_half']])
mm = gam ** 2 / (1 + gam ** 2)
gform = 4 / np.pi * np.sqrt(1 + gam ** 2) / gam ** 2 * (ellipk(mm) - ellipe(mm))


def slope_closed(q):
    """slope of the one-loop load for each neper of the squared wave number over its last value, from the closed form of the loop"""
    def loop(t):
        a = np.sqrt(1 + 4 / t)
        return -5 / 3 + 4 / t + (1 - 2 / t) * a * np.log((a + 1) / (a - 1))
    h = 1e-4
    t = q * q
    return (loop(t * np.exp(h)) - loop(t * np.exp(-h))) / (2 * h)


out['closed_forms'] = dict(clamp=[float(v) for v in gform], clamp_by_integral=[None, rest['Q1910']['exponent_at_gamma_1'], .5],
                           load_half_slope=float(slope_closed(rest['Q1909']['half_slope_at_electron_weights'])))

# ---------------------------------------------------------------- how high the electron's band goes on these two boxes
uu = np.vstack([dirs(60, 77), [[1, 0, 0]], [[1, 1, 1] / RT3], [[1, 1, 0] / np.sqrt(2)]])
kk = np.linspace(.05, 3.2, 127)
tops = {}
for b in (1., -1.):
    hard = []
    for u in uu:
        e = np.array([x[(x > 0) & np.isfinite(x)][0] for x in levels(kk[:, None] * u, 1e-6, b=b)])
        i = np.nonzero(np.diff(e) < 0)[0]
        hard.append(e[i[0]] if len(i) else e[-1])
    t2 = []
    for u in uu:
        a = np.sort(np.angle(np.linalg.eigvals(np.conj(np.swapaxes(turns_e(kk[:, None] * u), 1, 2)) @ electron(0, 0., b) @ turns_e(kk[:, None] * u) @ electron(0, 0., b))), axis=1)
        e = np.array([np.sort(np.concatenate([-q, -q + 2 * np.pi])[np.concatenate([-q, -q + 2 * np.pi]) > 1e-9])[0] for q in a]) / (2 * TC)
        i = np.nonzero(np.diff(e) < 0)[0]
        t2.append(e[i[0]] if len(i) else e[-1])
    tops[b] = dict(tanks_in_the_voxel=[float(min(hard)), float(max(hard))], store_in_the_contacts=[float(min(t2)), float(max(t2))])
out['electron_hard_edge_c_over_d'] = tops

# ---------------------------------------------------------------- curves for the page
gx = np.logspace(-1, np.log10(4), 241)
gy = np.logspace(-1, 1, 361)
dB = lambda p: [round(float(v), 3) for v in 10 * np.log10(np.maximum(p, 1e-30))]
out['curves'] = dict(light_x=[round(float(v), 5) for v in gx], light={N: dB(through(N, gx)) for N in (1, 10)},
                     electron_x=[round(float(v), 5) for v in gy], electron={ell: dB(band(gy, ell)) for ell in (1, 5)})
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
json.dump(out, open(os.path.join(HERE, 'out', 'check.json'), 'w'), indent=1, default=float)
out.pop('curves')
print(json.dumps(out, indent=1, default=float))
