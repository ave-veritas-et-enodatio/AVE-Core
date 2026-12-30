"""Test 13 of the plan (lines Q2759 to Q2771): the surveys, the growth of space, and the ways for the vacuum's level to run.

The data are read from public clones and are NOT copied here. Under the folder named by DRIFT_DATA (default /home/user):
  cobayasampler/bao_data          github.com/CobayaSampler/bao_data            commit bb0c1c9   DESI's second release, 13 distances
  cobayasampler/sn_data           github.com/CobayaSampler/sn_data             commit 61d9643   Pantheon+ and the Dark Energy Survey as first told, DES-Dovekie
  tjhoyt/panplus_correctedlowz    github.com/tjhoyt/panplus_CorrectedLowZ      commit 59ccc4b   Pantheon+ with its near host galaxies weighed anew
  rubind/union3_release           github.com/rubind/union3_release             commit f5c3873   Union3 and Union3.1 (UNITY1.8)
The early sky is three numbers with their errors, as DESI's second release sums it up in its appendix A.

Lengths are sums over redshift. No voxel is in here, only the level u(a) that gravity reads. The space is flat."""
import csv
import functools
import hashlib
import math
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np                                                   # noqa: E402
from scipy.integrate import cumulative_simpson                       # noqa: E402
from scipy.interpolate import CubicSpline                            # noqa: E402
from scipy.optimize import least_squares                             # noqa: E402

ROOT = os.environ.get("DRIFT_DATA", "/home/user")
CKMS = 299792.458                                                    # light, km/s; CKMS / 100 is its way in Mpc while a universe with h = 1 grows by one e

FILES = {
    "bao": "cobayasampler/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt",
    "baocov": "cobayasampler/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt",
    "pp": "cobayasampler/sn_data/PantheonPlus/Pantheon+SH0ES.dat",
    "ppcov": "cobayasampler/sn_data/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov",
    "ppnew": "tjhoyt/panplus_correctedlowz/Pantheon+SH0ES_HoytFixLowZbiasCorr.dat",
    "u3": "rubind/union3_release/mu_mat_union3_cosmo=2_mu.fits",
    "u31": "rubind/union3_release/mu_mat_union3.1_UNITY1.8_template_cosmo=2_0_mu.fits",
    "des": "cobayasampler/sn_data/DESY5/DES-SN5YR_HD.csv",
    "descov": "cobayasampler/sn_data/DESY5/covsys_000.txt",
    "dov": "cobayasampler/sn_data/DES-Dovekie/DES-Dovekie_HD.csv",
    "dovinv": "cobayasampler/sn_data/DES-Dovekie/covtot_inv_000.npz",
}
NEW = ["Pantheon+", "Union3.1", "DES-Dovekie"]                       # today's calibration; they share supernovae, so one at a time
OLD = ["Pantheon+ 2022", "Union3 2023", "DES 2024"]                  # as first told, for the check against published fits


def path(key):
    return os.path.join(ROOT, FILES[key])


def digest(key):
    m = hashlib.sha256()
    with open(path(key), "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            m.update(b)
    return m.hexdigest()[:16]


# ------------------------------------------------------------------------------------------------ the data
def bao():
    z, v, kind = [], [], []
    for ln in open(path("bao")):
        if ln.strip() and not ln.startswith("#"):
            a, b, c = ln.split()
            z.append(float(a)), v.append(float(b)), kind.append(c)
    cov = np.loadtxt(path("baocov"))
    return np.array(z), np.array(v), kind, np.linalg.cholesky(np.linalg.inv(cov)).T


def columns(key, names, sep):
    """the named columns of a table with a head line, as numbers"""
    with open(path(key), newline="") as f:
        rows = list(csv.reader(f)) if sep == "," else [ln.split() for ln in f]
    at = [rows[0].index(n) for n in names]
    return [np.array([float(r[i]) for r in rows[1:] if r]) for i in at]


def square(key):
    """a covariance written as one number per line, the first being its side"""
    c = np.fromfile(path(key), sep="\n")
    n = int(c[0])
    return c[1:].reshape(n, n)


def fits_square(key):
    """a FITS picture read without a library: cards of 80 letters in blocks of 2880, then numbers with the high byte first.
    First row redshifts, first column distance moduli, the rest the inverse covariance"""
    raw = open(path(key), "rb").read()
    card, at, done = {}, 0, False
    while not done:
        for i in range(36):
            c = raw[at + 80 * i: at + 80 * i + 80].decode("ascii")
            if c[:8].strip() == "END":
                done = True
                break
            if c[8:10] == "= ":
                card[c[:8].strip()] = c[10:].split("/")[0].strip()
        at += 2880
    n1, n2, bits = int(card["NAXIS1"]), int(card["NAXIS2"]), int(card["BITPIX"])
    a = np.frombuffer(raw, dtype={-64: ">f8", -32: ">f4"}[bits], count=n1 * n2, offset=at).astype(float).reshape(n2, n1)
    return a[0, 1:], a[1:, 0], a[1:, 1:]


def supernovae(name):
    """redshift against the oldest light, redshift as seen from Earth, brightness as a magnitude, inverse covariance"""
    if name in ("Pantheon+", "Pantheon+ 2022"):
        z, zh, m = columns("ppnew" if name == "Pantheon+" else "pp", ("zHD", "zHEL", "m_b_corr"), " ")
        keep = z > 0.01                                              # as its makers do
        return z[keep], zh[keep], m[keep], np.linalg.inv(square("ppcov")[np.ix_(keep, keep)])
    if name in ("Union3.1", "Union3 2023"):
        z, mu, inv = fits_square("u31" if name == "Union3.1" else "u3")
        return z, z, mu, inv
    if name == "DES 2024":
        z, zh, mu, e = columns("des", ("zHD", "zHEL", "MU", "MUERR_FINAL"), ",")
        return z, zh, mu, np.linalg.inv(square("descov") + np.diag(e ** 2))
    if name == "DES-Dovekie":
        z, zh, mu = columns("dov", ("zHD", "zHEL", "MU"), ",")
        d = np.load(path("dovinv"), allow_pickle=False)
        n = len(z)
        inv = np.zeros((n, n))
        inv[np.triu_indices(n)] = d["cov"]
        return z, zh, mu, inv + inv.T - np.diag(np.diag(inv))
    raise ValueError(name)


# the angle the sound's way fills on the oldest light, ordinary matter, ordinary and dark matter together (both times h^2)
SKY = np.array([0.0104110, 0.02223, 0.14208])
SKYCOV = 1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]])
SKYROOT = np.linalg.cholesky(np.linalg.inv(SKYCOV)).T
ATOMS = (0.02223, math.sqrt(21.344e-9))                              # ordinary matter alone, when the early sky is left out

# ------------------------------------------------------------------------------------------------ what space holds besides the level
OG = 2.47282e-5                                                      # light of 2.7255 K, times h^2
ONU = OG * 0.2271 * 3.044 / 3                                        # one weightless neutrino
WARM = 0.3173 * 0.06 / (1.6764e-4 * (3.044 / 3) ** 0.25)             # weight of the one heavy neutrino (0.06 eV) over its warmth today


def neutrinos(a):
    """two weightless and one of 0.06 eV; the fit formula is good to better than a hundredth of it"""
    return ONU * a ** -4 * (2 + (1 + (WARM * a) ** 1.83) ** (1 / 1.83))


ONU0 = float(neutrinos(1.0))
OREST = OG + ONU0

LG = np.linspace(0, math.log(1 + 1300.0), 4001)                      # ln(1+z), today to before the oldest light
AG = np.exp(-LG)
NEAR = 900                                                           # the first so many reach redshift 4
LE = np.linspace(math.log(1 + 900.0), math.log(1e9), 1601)           # for the sound's way
AE = np.exp(-LE)


# ------------------------------------------------------------------------------------------------ the makes
@functools.lru_cache(maxsize=8)
def run_down(kind, x, om, orad, ol, steps=420):
    """leak and swing, stepped in n = ln(growth) from n = -7 to today by the classical fourth-order rule; the start is hunted
    until today's level comes out.
      leak:  dV/dn = -x V/E,  d(heat)/dn = -3 heat + x V/E        x = 1/(H0 tc)
      swing: phi'' + (3 + dlnE/dn) phi' + x phi/E^2 = 0           x = (m/H0)^2, phi over the reduced Planck mass
    returns n, level, first and second quantity"""
    n0 = -7.0
    dn = -n0 / steps

    def rate(n, v, q):
        m, r = om * math.exp(-3 * n), orad * math.exp(-4 * n)
        if kind == "leak":
            e = math.sqrt(m + r + v + q)
            return -x * v / e, -3 * q + x * v / e
        still = x * v * v / 6
        e2 = (m + r + still) / (1 - q * q / 6)
        slow = -1.5 * (m + 4 * r / 3 + 2 * e2 * q * q / 6) / e2
        return q, -(3 + slow) * q - x * v / e2

    def lev(n, v, q):
        if kind == "leak":
            return v + q
        m, r, still = om * math.exp(-3 * n), orad * math.exp(-4 * n), x * v * v / 6
        return (m + r + still) / (1 - q * q / 6) - m - r

    def go(v):
        q, n = 0.0, n0
        rec = [(n, lev(n, v, q), v, q)]
        for _ in range(steps):
            a1, b1 = rate(n, v, q)
            a2, b2 = rate(n + dn / 2, v + dn / 2 * a1, q + dn / 2 * b1)
            a3, b3 = rate(n + dn / 2, v + dn / 2 * a2, q + dn / 2 * b2)
            a4, b4 = rate(n + dn, v + dn * a3, q + dn * b3)
            v += dn / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
            q += dn / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
            n += dn
            rec.append((n, lev(n, v, q), v, q))
        return rec

    s0 = ol * (1 + 0.6 * x) if kind == "leak" else math.sqrt(6 * ol / x) * (1 + 0.1 * x)
    s1 = s0 * 1.01
    f0, f1 = go(s0)[-1][1] - ol, go(s1)[-1][1] - ol
    for _ in range(30):
        if abs(f1) < 1e-13 * ol or f1 == f0:
            break
        s0, f0, s1 = s1, f1, s1 - f1 * (s1 - s0) / (f1 - f0)
        f1 = go(s1)[-1][1] - ol
    return np.array(go(s1))


def drawn(rec, a):
    n = np.log(a)
    return np.where(n < rec[0, 0], rec[0, 1], CubicSpline(rec[:, 0], rec[:, 1])(np.clip(n, rec[0, 0], 0.0)))


@functools.lru_cache(maxsize=8)
def fill(x, om, orad, ol, dark, d, steps=300):
    """ADDED AFTER. The vacuum holds nothing until matter that is not made of atoms begins to hand over the share d of its energy
    for each e of growth; what the vacuum holds may leak as above.
      dV/dn = d dark e^(-(3+d)n) - x V/E,   d(heat)/dn = -3 heat + x V/E
    The beginning is hunted until today's level comes out; before it that matter thins evenly. So the level is never under nought,
    which it would be before redshift 14 if the same share had been handed over at all times ('fed').
    returns n from the beginning on, level, held, heat"""
    def go(s):
        n = -math.log(s) / (3 + d)
        dn = -n / steps
        v = q = 0.0
        rec = [(n, 0.0, 0.0, 0.0)]

        def rate(n, v, q):
            c = dark * math.exp(-(3 + d) * n)
            f = x * v / math.sqrt((om - dark) * math.exp(-3 * n) + c + orad * math.exp(-4 * n) + v + q)
            return d * c - f, -3 * q + f
        for _ in range(steps):
            a1, b1 = rate(n, v, q)
            a2, b2 = rate(n + dn / 2, v + dn / 2 * a1, q + dn / 2 * b1)
            a3, b3 = rate(n + dn / 2, v + dn / 2 * a2, q + dn / 2 * b2)
            a4, b4 = rate(n + dn, v + dn * a3, q + dn * b3)
            v += dn / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
            q += dn / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
            n += dn
            rec.append((n, v + q, v, q))
        return rec
    s0 = 1 + ol * (1 + 0.6 * x) * (3 + d) / (d * dark)
    s1 = s0 * 1.02
    f0, f1 = go(s0)[-1][1] - ol, go(s1)[-1][1] - ol
    for _ in range(30):
        if abs(f1) < 1e-12 * ol or f1 == f0:
            break
        s0, f0, s1 = s1, f1, max(1.05, s1 - f1 * (s1 - s0) / (f1 - f0))
        f1 = go(s1)[-1][1] - ol
    return np.array(go(s1))


def level(make, dials, a, om, orad, ol):
    """the level at growth a over today's critical density; om matter, orad light and what is as light, ol today's level"""
    if make == "steady":
        return np.full_like(a, ol)
    if make == "w":                                                  # one number for all times
        return ol * a ** (-3 * (1 + dials[0]))
    if make == "two":                                                # the surveys' yardstick w0 + wa z/(1+z), no make
        w0, wa = dials
        return ol * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))
    base = om * a ** -3 + orad * a ** -4
    if make == "late":                                               # one over the steepness: u goes as the pace of growth to that power
        p = dials[0]
        e = np.sqrt(base + ol)
        for _ in range(80):
            d = (e * e - base - ol * e ** p) / (2 * e - p * ol * e ** (p - 1))
            e = e - d
            if np.max(np.abs(d / e)) < 1e-14:
                break
        return ol * e ** p
    if make == "inner":                                              # late as a battery with an inner resistance, of share r today
        r = dials[0]
        e = (ol * r + np.sqrt((ol * r) ** 2 + 4 * (base + ol * (1 - r)))) / 2
        return ol * (1 - r + r * e)
    if make in ("leak", "swing"):
        x = dials[0]
        if x <= 1e-7:                                                # the side below nought means nothing here
            return np.full_like(a, ol)
        return drawn(run_down(make, float(x), float(om), float(orad), float(ol)), a)
    if make == "young":                                              # since redshift zs a new voxel costs r times what one cost before
        zs, r = dials
        s = 1 / (1 + zs)
        c0 = ol / (r + (1 - r) * s ** 3)
        return np.where(a < s, c0, c0 * (r + (1 - r) * (s / a) ** 3))
    raise ValueError(make)


def space(make, dials, a, h, wbc, wb):
    """growth's pace squared times h^2, the level times h^2, and ordinary and dark matter as the oldest light saw it"""
    h2 = h * h
    ol = h2 - wbc - OREST
    rest = OG * a ** -4 + neutrinos(a)
    if make == "fed":                                                # dark matter thins as a^-(3+d) and the vacuum takes what is missing
        d = dials[0]
        wc = wbc - wb
        lev = ol + d / (3 + d) * wc * (1 - a ** (-3 - d))
        return wb * a ** -3 + wc * a ** (-3 - d) + rest + lev, lev, wb + wc * 1091.0 ** d
    if make == "fill":                                               # ADDED AFTER: matter fills an empty vacuum, which may leak
        d, x = dials[0], (max(dials[1], 0.0) if len(dials) > 1 else 0.0)
        wc = wbc - wb
        rec = fill(float(x), float((wbc + ONU0) / h2), float((OG + 2 * ONU) / h2), float(ol / h2), float(wc / h2), float(d))
        first = math.exp(rec[0, 0])
        lev = h2 * drawn(rec, a)
        return wb * a ** -3 + wc * np.maximum(a, first) ** -d * a ** -3 + rest + lev, lev, wb + wc * first ** -d
    if make == "none":                                               # no level at all; h is then not free
        return wbc * a ** -3 + rest, np.zeros_like(a), wbc
    if callable(make):                                               # any shape: today's level times make(dials, a)
        lev = ol * make(dials, a)
    else:
        lev = h2 * level(make, dials, a, (wbc + ONU0) / h2, (OG + 2 * ONU) / h2, ol / h2)
    return wbc * a ** -3 + rest + lev, lev, wbc


def zstar(wb, wm):
    """redshift of the oldest light, the usual fit formula"""
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763)
    g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)


def sound(make, dials, h, wbc, wb, zs):
    """the sound's way up to redshift zs, in today's Mpc"""
    e2, _, _ = space(make, dials, AE, h, wbc, wb)
    c = cumulative_simpson(1 / AE / np.sqrt(e2) / np.sqrt(3 * (1 + 0.75 * wb / OG * AE)), x=LE, initial=0)
    return CKMS / 100 * (c[-1] - float(CubicSpline(LE, c)(math.log(1 + zs))))


def lengths(e2, curved=0.0):
    """way of light in today's Mpc on the grid; curved is the share of curvature times h^2"""
    d = cumulative_simpson(1 / AG / np.sqrt(e2), x=LG, initial=0)
    if curved > 0:
        k = math.sqrt(curved)
        d = np.sinh(k * d) / k
    return CKMS / 100 * d


ZFIX = 1089.92 / zstar(0.02237, 0.14237 + ONU0)                      # one factor each, so that Planck's own numbers come out
TFIX = 1.0


def angle(make, dials, h, wbc, wb, dm, early):
    zs = zstar(wb, early + ONU0) * ZFIX
    return TFIX * sound(make, dials, h, wbc, wb, zs) / float(CubicSpline(LG[-NEAR:], dm[-NEAR:])(math.log(1 + zs)))


def planck():
    """0.6736, 0.02237 and 0.1200 have to give an angle of 0.0104110"""
    return angle("steady", (), 0.6736, 0.14237, 0.02237, lengths(space("steady", (), AG, 0.6736, 0.14237, 0.02237)[0]), 0.14237)


RAW = planck()
TFIX = 0.0104110 / RAW


def yard(wb, early):
    """the sound's way that the galaxies keep, in Mpc (the usual fit formula, 147.06 for Planck's numbers)"""
    return 55.154 * math.exp(-72.3 * (ONU0 + 0.0006) ** 2) / (early ** 0.25351 * wb ** 0.12807)


POSTS = np.concatenate([np.geomspace(0.004, 0.1, 14)[:-1], np.linspace(0.1, 0.8, 22)[:-1], np.linspace(0.8, 2.6, 16)])


@functools.lru_cache(maxsize=16)
def rooted(name, near, floor):
    """one supernova set, made ready. A distance over its redshift is a smooth curve, so 50 posts carry it (to a millionth of a
    magnitude); the misses of all supernovae then shrink to 51 numbers with the same sum of squares. The brightness common to all
    is left free, and with near > 0 that of the ones below this redshift as well"""
    z, zh, m, inv = supernovae(name)
    if floor:                                                        # leave out the near ones: cut the covariance and not its inverse
        k = z >= floor
        inv = np.linalg.inv(np.linalg.inv(inv)[np.ix_(k, k)])
        z, zh, m = z[k], zh[k], m[k]
    root = np.linalg.cholesky((inv + inv.T) / 2).T
    free = [np.ones_like(z)] + ([(z < near).astype(float)] if near else [])
    x = root @ np.array(free).T
    q, _ = np.linalg.qr(x)

    def out(v):
        return v - q @ (q.T @ v)
    carry = CubicSpline(np.log1p(POSTS), np.eye(len(POSTS)))(np.log1p(z))
    b = root @ (m - 5 * np.log10((1 + zh) * z))
    qa, small = np.linalg.qr(out(root @ carry))
    aim = qa.T @ out(b)
    left = math.sqrt(max(0.0, float(np.sum(out(b) ** 2) - np.sum(aim ** 2))))
    return z, small, aim, left, x, b, root @ carry


class Sky:
    """one choice of data: with or without the early sky, with one supernova set or none; near: those below this redshift have a
    brightness of their own; floor: those below are left out"""

    def __init__(self, sn=None, early=True, near=0.0, floor=0.0):
        self.early, self.sn = early, sn
        self.bz, self.bv, self.bk, self.broot = bao()
        self.count = 13 + (3 if early else 1)
        if sn:
            self.z, self.small, self.aim, self.left, self.x, self.b, self.carry = rooted(sn, near, floor)
            self.count += len(self.z)

    def misses(self, p, make, dials):
        h, wbc, wb = p
        if make == "none":
            h = math.sqrt(wbc + OREST)
        elif make == "empty":                                        # no level, and space may be curved
            h2 = h * h
            e2 = space("none", (), AG, h, wbc, wb)[0] + (h2 - wbc - OREST) * AG ** -2
            return self.compare(e2, lengths(e2, h2 - wbc - OREST), "none", (), h, wbc, wb, wbc)
        e2, _, early = space(make, dials, AG, h, wbc, wb)
        if np.min(e2) <= 0:
            return np.full(14 + 2 * self.early + (len(self.aim) + 1 if self.sn else 0), 1e2)
        return self.compare(e2, lengths(e2), make, dials, h, wbc, wb, early)

    def compare(self, e2, dm, make, dials, h, wbc, wb, early):
        x = np.log1p(self.bz)
        across, along = CubicSpline(LG[:NEAR], dm[:NEAR])(x), CKMS / 100 / np.sqrt(CubicSpline(LG[:NEAR], e2[:NEAR])(x))
        t = np.array([{"DV_over_rs": (z * m * m * k) ** (1 / 3), "DM_over_rs": m, "DH_over_rs": k}[q]
                      for z, m, k, q in zip(self.bz, across, along, self.bk)]) / yard(wb, early)
        out = [self.broot @ (t - self.bv)]
        if self.early:
            out.append(SKYROOT @ (np.array([angle(make, dials, h, wbc, wb, dm, early), wb, early]) - SKY))
        else:
            out.append(np.array([(wb - ATOMS[0]) / ATOMS[1]]))
        if self.sn:
            out.append(self.small @ self.curve(dm) - self.aim)
            out.append(np.array([self.left]))
        return np.concatenate(out)

    def curve(self, dm):
        return 5 * np.log10(CubicSpline(LG[:NEAR], dm[:NEAR])(np.log1p(POSTS)) / POSTS)

    def offsets(self, p, make, dials):
        """the free brightnesses at given numbers, with their errors"""
        c = np.linalg.inv(self.x.T @ self.x)
        r = self.b - self.carry @ self.curve(lengths(space(make, dials, AG, *p)[0]))
        return c @ (self.x.T @ r), np.sqrt(np.diag(c))

    def best(self, make, start=(), fixed=False, p0=None, low=None, high=None, most=None):
        """least squares over h, matter, ordinary matter and, unless they are fixed, the dials. Returns chi squared, the three, the
        dials, and the covariance of all that was fitted"""
        p0 = np.array([0.68, 0.142, 0.02223]) if p0 is None else np.asarray(p0, float)
        k = 0 if fixed else len(start)
        x0 = np.concatenate([p0, np.asarray(start, float)[:k]])
        lo = np.concatenate([[0.2, 0.02, 0.01], np.full(k, -np.inf) if low is None else np.asarray(low, float)[:k]])
        hi = np.concatenate([[2.0, 0.6, 0.04], np.full(k, np.inf) if high is None else np.asarray(high, float)[:k]])
        f = (lambda x: self.misses(x[:3], make, tuple(start))) if fixed or not k else (lambda x: self.misses(x[:3], make, tuple(x[3:])))
        s = least_squares(f, x0, x_scale=np.concatenate([[0.01, 1e-3, 1e-4], np.full(k, 0.1)]), bounds=(lo, hi), xtol=1e-11, ftol=1e-11, gtol=1e-11, max_nfev=most)
        jj = s.jac.T @ s.jac
        cov = np.linalg.pinv(jj)
        return {"chi2": float(2 * s.cost), "p": s.x[:3], "dials": tuple(s.x[3:]) if k else tuple(start), "cov": cov}


def matter(p):
    return (p[1] + ONU0) / p[0] ** 2


def shape(make, dials, p, z):
    """the level at redshift z over today's"""
    z = np.atleast_1d(np.asarray(z, float))
    a = np.concatenate([1 / (1 + z), [1.0]])
    lev = space(make, dials, a, *p)[1]
    return lev[:-1] / lev[-1]
