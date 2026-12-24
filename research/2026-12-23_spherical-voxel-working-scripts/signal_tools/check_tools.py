"""Checks of the signal tools against answers known beforehand. No simulation.

check_tools.py [reader|analyzer|bands]   (all three by default); writes checks_<part>.json
Every record used here is made up from a formula, or is the inverse transform of a sweep.
"""
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyzer as an  # noqa: E402
import record_reader as rr  # noqa: E402

ROWS = []


def check(what, got, want, within, relative=True):
    off = abs(got - want) / (abs(want) if relative and want else 1)
    ROWS.append({"check": what, "got": float(got), "known": float(want), "off": float(off), "allowed": within, "ok": bool(off <= within)})


def reader():
    rng = np.random.default_rng(1)
    dt = 0.1
    t = np.arange(6000) * dt
    y = np.exp(-math.pi * 0.21 / 50 * t) * np.cos(2 * math.pi * 0.21 * t + 0.4) + 1e-3 * rng.standard_normal(len(t))
    p = [q for q in rr.ring_down(y, dt, 0.21) if q["kept"]][0]
    check("one ringing tone with noise at -60 dB: frequency", p["f"], 0.21, 1e-4)
    check("the same: Q", p["Q"], 50, 0.01)
    check("the same: size at the start", p["size"], 1, 0.01)
    y = np.exp(-0.004 * t[:3000]) * np.cos(2 * math.pi * 0.2000 * t[:3000]) + 0.6 * np.exp(-0.006 * t[:3000]) * np.cos(2 * math.pi * 0.2030 * t[:3000] + 1)
    got = sorted(q["f"] for q in rr.ring_down(y, dt, 0.2015, half=0.03, poles=2) if q["kept"])
    check("two tones closer (0.0030) than the FFT's finest step (0.0033): lower", got[0], 0.2000, 1e-4)
    check("the same: upper", got[-1], 0.2030, 1e-4)
    x = 0.8 * np.sin(2 * math.pi * 0.1 * t)
    h = rr.harmonics(x + 0.05 * x**3, dt, 0.1)
    third = 0.05 * 0.8**3 / 4
    check("third harmonic of a cubic, dB", h["dB"]["3"], 20 * math.log10(third / (0.8 + 3 * third)), 0.01, False)
    x = 0.5 * (np.sin(2 * math.pi * 0.31 * t) + np.sin(2 * math.pi * 0.34 * t))
    m = rr.mixing(x + 0.02 * x**3, dt, 0.31, 0.34)
    a = 0.5 + 0.02 * 0.5**3 * (3 / 4 + 3 / 2)
    dB = {q["product"]: q["dB"] for q in m["products"]}
    check("two-tone test, product at 2 f1 - f2, dB", dB["+2f1-1f2"], 20 * math.log10(0.75 * 0.02 * 0.125 / a), 0.01, False)
    quiet = max(v for k, v in dB.items() if sum(abs(int(z)) for z in k.replace("f1", " ").replace("f2", " ").split()) in (2, 4))
    check("the same: products a cubic cannot make stay below -200 dB (excess)", max(0.0, quiet + 200), 0, 0, False)
    y = np.cos(2 * math.pi * (0.2 * t + 0.5 * 2e-5 * t**2))
    d = rr.drift(y, dt, 0.2)
    check("a tone that slides: rate of sliding", np.polyfit([q["t"] for q in d], [q["f"] for q in d], 1)[0], 2e-5, 0.02)
    nx, nt, dx = 64, 1024, 1.0
    k = np.arange(1, 25) / (nx * dx)
    u = sum(np.cos(2 * math.pi * (q * np.arange(nx) * dx - np.sqrt(0.1**2 + (0.8 * q) ** 2) * np.arange(nt)[:, None] * 0.5) + i * i) for i, q in enumerate(k))
    _, kk, _, ridge = rr.wave_map(u, 0.5, dx)
    fc, v = rr.cutoff_and_speed(kk, ridge, slice(1, 25))
    check("map of waves with a cutoff: the cutoff", fc, 0.1, 0.01)
    check("the same: the top speed", v, 0.8, 0.01)


def analyzer():
    f = np.linspace(0.5, 1.5, 1001)
    s = an.sweep([dict(kind="line", z=math.sqrt(2), length=0.25)], f, 1, 2)
    check("quarter-wave match from 1 to 2: nothing comes back", abs(s[0][500]), 0, 1e-12, False)
    net = [dict(kind="line", z=3, length=0.3), dict(kind="shunt", c=0.2), dict(kind="cutoff", z=1.4, length=0.8, fc=0.9), dict(kind="series", l=0.1, c=0.5), dict(kind="cutoff", z=0.7, length=0.5, fc=-0.8)]
    s = an.sweep(net, f, 1, 2)
    check("no loss: what comes back and what gets through add to one (worst)", max(abs(abs(s[0]) ** 2 + abs(s[1]) ** 2 - 1)), 0, 1e-12, False)
    check("it passes alike both ways (worst)", max(abs(s[1] - s[2])), 0, 1e-12, False)
    s = an.sweep([dict(kind="cutoff", z=1, length=40, fc=1.0)], np.array([0.999999, 1e-9]))
    check("just below cutoff, + kind: looks open, comes back as +1", s[0][0].real, 1, 0.01)
    s = an.sweep([dict(kind="cutoff", z=1, length=40, fc=-1.0)], np.array([0.999999, 1e-9]))
    check("just below cutoff, - kind: looks shorted, comes back as -1", s[0][0].real, -1, 0.01)
    s = an.sweep([dict(kind="cutoff", z=1, length=0.5, fc=1.0)], np.array([1e-12]))
    check("through a wall of cutoff line at nought", abs(s[1][0]), 1 / math.cosh(2 * math.pi * 0.5), 1e-9)
    ind, cap = 50 / (2 * math.pi), 1 / (2 * math.pi * 50)
    q = an.tones([dict(kind="series", l=ind, c=cap)], np.linspace(0.8, 1.2, 401), 0.5, 0.5)[0]
    exact = 1j * 0.5 / (2 * math.pi * ind) + math.sqrt(1 - (0.5 / (2 * math.pi * ind)) ** 2)
    check("LC tank with Q = 50: its tone", q["f"], exact.real, 1e-9)
    check("the same: its Q", q["Q"], exact.real / (2 * exact.imag), 1e-9)
    pair = [dict(repeat=[dict(kind="line", z=1, length=0.25), dict(kind="line", z=1.5, length=0.25)], times=400)]
    f = np.linspace(0.6, 1.4, 16001)
    band = max(an.stopbands(f, an.sweep(pair, f, 1, 1)[1], -60), key=lambda b: b[1] - b[0])
    check("line of alternating sections: width of its stopband", band[1] - band[0], 4 / math.pi * math.asin(0.5 / 2.5), 0.02)
    wall = lambda fc, n: dict(kind="cutoff", z=1, length=n, fc=fc)
    q = an.tones([wall(1, 0.6), wall(-1, 0.6)], np.linspace(-0.5, 0.5, 2001))
    check("cutoff that changes sign: a tone held at nought", q[0]["f"], 0, 1e-9, False)
    e = brentq(lambda x: math.tan(math.pi * math.sqrt(x * x - 0.09) * 0.6) - math.sqrt((1 - x) * (x + 0.3) / ((1 + x) * (x - 0.3))), 0.3001, 0.885)
    trap = [wall(1, 3), wall(0.3, 0.6), wall(1, 3)]
    q = an.tones(trap, np.linspace(0.05, 0.99, 4001))
    near = min(q, key=lambda r: abs(r["f"] - e))
    check("trap: a stretch with a lower cutoff between walls: its tone", near["f"], e, 1e-6)
    thin = [wall(1, 0.45), wall(0.3, 0.6), wall(1, 0.45)]
    q = max(an.tones(thin, np.linspace(0.05, 0.99, 4001)), key=lambda r: r["Q"] or 0)
    time, y = an.ping(thin, 8.0, points=16384)
    got = max((r for r in rr.ring_down(y[(time > 2) & (time < 60)], time[1], q["f"], half=0.2) if r["kept"]), key=lambda r: r["Q"] or 0)
    check("the two tools agree: a pinged trap rings at the analyzer's tone", got["f"], q["f"], 1e-3)
    check("the same: and with its Q", got["Q"], q["Q"], 0.02)
    try:
        import skrf
    except ImportError:
        return
    f = np.linspace(1e9, 3e9, 201)
    media = skrf.media.DefinedGammaZ0(skrf.Frequency.from_f(f, unit="hz"), z0=75, gamma=2j * np.pi * f / 2e8)
    ref = media.line(0.03, "m", z0=75) ** media.shunt_capacitor(1e-12) ** media.line(0.02, "m", z0=75)
    ref.renormalize(50)
    s = an.sweep([dict(kind="line", z=75, v=2e8, length=0.03), dict(kind="shunt", c=1e-12), dict(kind="line", z=75, v=2e8, length=0.02)], f, 50, 50)
    check("against scikit-rf, a line with a capacitor (worst)", max(np.abs(ref.s[:, 0, 0] - s[0]).max(), np.abs(ref.s[:, 1, 0] - s[1]).max()), 0, 1e-9, False)


def bands():
    import band_map as bm
    from fm_tests import Film

    film = Film("four", 0.45, 12)
    u = np.array([1.0, 0, 0]) / film.R
    check("electron: the edge of the first stopband is the surface's bend", bm.electron(film, 0 * u, 2)[0], film.H0 * film.R, 0.03)
    film = Film("four", 0.5, 12)
    check("electron, no bend: top speed two thirds of the surface speed, default covering", bm.electron(film, 0.1 * u, 2)[0] / 0.1, 2 / 3, 0.02)
    check("the same, finer covering", bm.electron(Film("four", 0.5, 20), 0.1 * u, 2)[0] / 0.1, 2 / 3, 0.01)
    r = bm.light(film, 0.1 * u, 2)
    check("light: scaled to the same speed, first wave", r[0] / 0.1, 2 / 3, 0.01)
    check("light: second wave alike", r[1] / 0.1, 2 / 3, 0.01)
    check("gaps: two bands with one stopband between them", bm.gaps([[0.1, 0.9], [0.5, 1.2]])[1][1], 0.9, 1e-12)


if __name__ == "__main__":
    for part in sys.argv[1:] or ["reader", "analyzer", "bands"]:
        ROWS.clear()
        globals()[part]()
        json.dump(ROWS, open(f"checks_{part}.json", "w"), indent=1)
        for r in ROWS:
            print("ok  " if r["ok"] else "FAIL", part, "|", r["check"], "| got %.6g, known %.6g" % (r["got"], r["known"]))
