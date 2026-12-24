"""Network analyzer: steady-state reflection and transmission of a chain of sections.

Nothing is stepped in time. Each section is a two-port with a known ABCD matrix;
the chain is their product. Units are free: frequencies in the same unit as the
cutoffs, lengths in the same unit as the speeds times one over frequency.

Sections (a dict each, "kind" says which):
  line    z, length, v=1, loss=0      plain line (loss in nepers per length)
  cutoff  z, length, v=1, fc          line that carries waves only above |fc|.
                                      The sign of fc says which part cuts off:
                                      + makes it look open, - makes it look
                                      shorted, just below cutoff (TM and TE type).
  series  r=0, l=0, c=None            one element in the line
  shunt   r=None, l=None, c=0         one element across the line
A list under "repeat" with a "times" repeats a group.

Command line:
  analyzer.py <network.json> [--out NAME] [--no-figure]
writes NAME.json, NAME.s2p (Touchstone, magnitude and angle) and NAME.png.
"""
import argparse
import json

import numpy as np


def expand(sections):
    """The chain with every repeated group written out."""
    out = []
    for s in sections:
        if "repeat" in s:
            out += expand(s["repeat"]) * int(s["times"])
        else:
            out.append(s)
    return out


def _uniform(series_x, shunt_b, length):
    """ABCD of a uniform line from its series impedance and shunt admittance per length."""
    theta = length * np.sqrt(-series_x * shunt_b + 0j)
    ratio = np.where(abs(theta) < 1e-9, 1 - theta**2 / 6, np.sin(theta) / np.where(abs(theta) < 1e-9, 1, theta))
    return np.cos(theta), series_x * length * ratio, shunt_b * length * ratio, np.cos(theta)


def section_abcd(s, f):
    """ABCD matrix of one section at every (possibly complex) frequency f."""
    f = np.asarray(f, complex)
    w, one, nil = 2 * np.pi * f, np.ones_like(f), np.zeros_like(f)
    kind = s["kind"]
    if kind == "line":
        z, v, a = s["z"], s.get("v", 1.0), s.get("loss", 0.0)
        g = a + 1j * w / v
        return _uniform(g * z, g / z, s["length"])
    if kind == "cutoff":
        z, v, wc = s["z"], s.get("v", 1.0), 2 * np.pi * s["fc"]
        return _uniform(1j * (w + wc) * z / v, 1j * (w - wc) / (z * v), s["length"])
    if kind == "series":
        x = s.get("r", 0.0) + 1j * w * s.get("l", 0.0)
        if s.get("c"):
            x = x + 1 / (1j * w * s["c"])
        return one, x, nil, one
    if kind == "shunt":
        y = 1j * w * s.get("c", 0.0) + nil
        if s.get("r"):
            y = y + 1 / s["r"]
        if s.get("l"):
            y = y + 1 / (1j * w * s["l"])
        return one, nil, y, one
    raise ValueError(f"unknown section kind: {kind}")


def chain(sections, f):
    a, b, c, d = np.ones_like(f, complex), np.zeros_like(f, complex), np.zeros_like(f, complex), np.ones_like(f, complex)
    for s in expand(sections):
        p, q, r, t = section_abcd(s, f)
        a, b, c, d = a * p + b * r, a * q + b * t, c * p + d * r, c * q + d * t
    return a, b, c, d


def _denominator(sections, f, z_in, z_out):
    a, b, c, d = chain(sections, f)
    return a * z_out + b + c * z_in * z_out + d * z_in


def sweep(sections, f, z_in=1.0, z_out=1.0):
    """S11, S21, S12, S22 at real frequencies f between two matched ends z_in and z_out."""
    f = np.asarray(f, float)
    a, b, c, d = chain(sections, f)
    n = a * z_out + b + c * z_in * z_out + d * z_in
    root = 2 * np.sqrt(z_in * z_out)
    s11 = (a * z_out + b - c * z_in * z_out - d * z_in) / n
    s22 = (-a * z_out + b - c * z_in * z_out + d * z_in) / n
    return s11, root / n, root * (a * d - b * c) / n, s22


def tones(sections, f, z_in=1.0, z_out=1.0, limit=20):
    """The chain's own ringing tones inside the swept range: frequency and Q.

    A tone is a complex frequency at which the chain rings with nothing coming in.
    Starts are the dips of the denominator along the sweep; each is refined by the
    secant method. Q = Re f / (2 Im f). A tone at nought has no Q in that sense;
    its half width is given instead.
    """
    f = np.asarray(f, float)
    g = lambda x: _denominator(sections, np.atleast_1d(np.asarray(x, complex)), z_in, z_out)[0]
    size = abs(_denominator(sections, f.astype(complex), z_in, z_out))
    starts = [i for i in range(1, len(f) - 1) if size[i] <= size[i - 1] and size[i] <= size[i + 1]]
    step, found = f[1] - f[0], []
    for i in starts:
        x0, x1 = f[i] + 0j, f[i] + 0.3j * step
        g0, g1 = g(x0), g(x1)
        for _ in range(80):
            if g1 == g0 or abs(x1 - x0) < 1e-15 * max(1, abs(x1)):
                break
            x0, g0, x1 = x1, g1, x1 - g1 * (x1 - x0) / (g1 - g0)
            g1 = g(x1)
        good = np.isfinite(x1) and f[0] - step < x1.real < f[-1] + step and abs(g1) < 1e-6 * np.median(size)
        if good and all(abs(x1 - y) > 1e-9 + 1e-6 * step for y in found):
            found.append(x1)
    found.sort(key=lambda x: abs(x.imag))
    return [
        {"f": float(x.real), "half_width": float(abs(x.imag)), "Q": float(abs(x.real) / (2 * abs(x.imag))) if x.imag else None}
        for x in found[:limit]
    ]


def ping(sections, f_top, points=4096, z_in=1.0, z_out=1.0, port="through", edge=0.1):
    """What comes back (port="back") or through after a short pulse, with no simulation.

    The chain is linear, so the answer to a pulse is the inverse Fourier transform of
    the sweep. The top `edge` of the band is rolled off so that the pulse does not ring
    by itself. Returns times and the signal.
    """
    f = np.arange(points + 1) * f_top / points
    f[0] = f[1] * 1e-6
    s11, s21, _, _ = sweep(sections, f, z_in, z_out)
    x = np.clip((f / f_top - (1 - edge)) / edge, 0, 1)
    h = np.fft.irfft((s11 if port == "back" else s21) * np.cos(np.pi * x / 2) ** 2)
    return np.arange(len(h)) / (2 * f_top), h


def stopbands(f, s21, floor_db=-20.0):
    """Ranges of the sweep in which less than floor_db gets through."""
    low = 20 * np.log10(np.maximum(abs(s21), 1e-300)) < floor_db
    edges = np.flatnonzero(np.diff(np.r_[False, low, False].astype(int)))
    return [(float(f[a]), float(f[b - 1])) for a, b in zip(edges[::2], edges[1::2])]


def write_touchstone(path, f, s, z=50.0, unit="Hz"):
    """Two-port Touchstone file, magnitude and angle, for any analyzer software."""
    s11, s21, s12, s22 = s
    with open(path, "w") as out:
        out.write(f"# {unit} S MA R {z}\n")
        for i, x in enumerate(f):
            row = [x] + [v for p in (s11[i], s21[i], s12[i], s22[i]) for v in (abs(p), np.degrees(np.angle(p)))]
            out.write(" ".join("%.9g" % v for v in row) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("network")
    ap.add_argument("--out", default=None)
    ap.add_argument("--no-figure", action="store_true")
    a = ap.parse_args()
    net = json.load(open(a.network))
    f = np.linspace(*net["sweep"][:2], int(net["sweep"][2]))
    zi, zo = net.get("z_in", 1.0), net.get("z_out", 1.0)
    s = sweep(net["sections"], f, zi, zo)
    name = a.out or a.network.rsplit(".", 1)[0] + "_sweep"
    res = {"title": net.get("title", ""), "stopbands_below_-20_dB": stopbands(f, s[1]), "tones": tones(net["sections"], f, zi, zo)}
    json.dump(res, open(name + ".json", "w"), indent=1)
    write_touchstone(name + ".s2p", f, s, z=zi)
    print(json.dumps(res, indent=1))
    if not a.no_figure:
        from figures import sweep_figure

        sweep_figure(name + ".png", f, s, res, net.get("title", ""), net.get("x_label", "frequency"))


if __name__ == "__main__":
    main()
