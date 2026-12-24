"""Record reader: tones, Q, harmonics, mixing products and wave maps from a time record.

It only reads records; it runs nothing. Ring-down poles come from the repository's own
matrix-pencil analyzer, src/ave/topological/tone_analyzer.py; the rest is plain FFT and
least squares.

Command line:
  record_reader.py <record.csv|record.npy> --dt DT [--column N] [--drive F1 [F2]] [--out NAME]
A 1-D record gives tones and ring-down, and with --drive harmonics or mixing products.
A 2-D .npy record (time, place) with --dx gives the map of frequency against wavelength.
"""
import argparse
import json
import os
import sys

import numpy as np

_here = os.path.dirname(os.path.abspath(__file__))
_src = os.path.abspath(os.path.join(_here, "..", "..", "..", "src"))
if os.path.isdir(_src) and _src not in sys.path:
    sys.path.insert(0, _src)


def spectrum(y, dt, pad=4):
    """Amplitude spectrum (Hann window): a steady tone of size A shows a peak of height A."""
    y = np.asarray(y, float) - np.mean(y)
    w = np.hanning(len(y))
    n = pad * len(y)
    return np.fft.rfftfreq(n, dt), 2 * abs(np.fft.rfft(y * w, n)) / w.sum()


def peaks(y, dt, count=10, floor_db=-80.0):
    """The strongest tones by FFT: frequency (between bins, by a parabola in dB) and size."""
    f, a = spectrum(y, dt)
    d = 20 * np.log10(np.maximum(a, 1e-300))
    i = np.flatnonzero((d[1:-1] > d[:-2]) & (d[1:-1] >= d[2:]) & (d[1:-1] > d.max() + floor_db)) + 1
    clear = 2 / (len(y) * dt)  # half the main lobe of the window
    out = []
    for j in i[np.argsort(-d[i])]:
        q = 0.5 * (d[j - 1] - d[j + 1]) / (d[j - 1] - 2 * d[j] + d[j + 1])
        x = f[j] + q * (f[1] - f[0])
        if all(abs(x - p["f"]) > clear * 1.5 for p in out):
            out.append({"f": float(x), "size": float(10 ** ((d[j] - 0.25 * (d[j - 1] - d[j + 1]) * q) / 20))})
        if len(out) == count:
            break
    return out


def _band(y, dt, center, half):
    """The part of the record near `center`, moved down to nought, smoothed and thinned out.

    The smoothing is a plain moving average with a bell-shaped weight, kept only where it
    lies wholly inside the record. It scales each decaying tone and leaves its frequency
    and decay exactly as they were. Returns the band, its step and the smoothing's weights.
    """
    n = len(y)
    if n * dt * half > 20:  # long record: a weight with side lobes below -90 dB
        size, terms = 4 / half, (0.35875, -0.48829, 0.14128, -0.01168)
    else:
        size, terms = 2 / half, (0.5, -0.5)
    m = max(3, int(round(size / dt)))
    x = 2 * np.pi * (np.arange(m) + 0.5) / m
    w = sum(c * np.cos(j * x) for j, c in enumerate(terms))
    w /= w.sum()
    z = 2 * y * np.exp(-2j * np.pi * center * dt * np.arange(n))
    pad = n + m - 1
    z = np.fft.ifft(np.fft.fft(z, pad) * np.fft.fft(w, pad))[m - 1 : n]
    step = max(1, int(1 / (dt * 6 * half)))
    return z[::step], dt * step, w


def ring_down(y, dt, around, half=None, poles=3, most=500):
    """Frequency, decay rate and Q of the tones near `around`.

    The record is cut to a band and thinned. A tone is `kept` only if it comes back from
    the first 70 per cent of the record alone and from a shifted window: the rule of the
    repository's analyzer. `size` is the tone's size at the start of the record.
    """
    from ave.topological.tone_analyzer import analyze

    y = np.asarray(y, float)
    half = half or 0.25 * around
    z, d, w = _band(y, dt, around, half)
    if len(z) > most:
        z = z[:most]
    if len(z) < 24:
        raise ValueError("record too short for this band: widen it or record for longer")

    def run(part):
        # the analyzer writes a decaying tone as exp(-i w t), so the band is conjugated
        return [(around + p.Omega / (2 * np.pi), p.Gamma, p.amplitude) for p in analyze(np.conj(part), d, n_poles_max=poles)]

    full, head, late = run(z), run(z[: int(0.7 * len(z))]), run(z[int(0.2 * len(z)):])
    out = []
    for f, g, a in full:
        if abs(f - around) > half or a < 1e-3 * full[0][2]:
            continue
        near = [min(r, key=lambda p: abs(p[0] - f)) for r in (head, late) if r]
        width = max(abs(g) / (2 * np.pi), 1e-6 * around)
        same = len(near) == 2 and all(abs(p[0] - f) < 0.2 * width and abs(p[1] - g) < 0.2 * abs(g) for p in near)
        # undo what the smoothing did to this tone's size; the weights run backward in time
        late_by = np.arange(len(w))[::-1] * dt
        a = a / abs((w * np.exp((2j * np.pi * (f - around) - g) * late_by)).sum())
        out.append({"f": float(f), "decay_rate": float(g), "Q": float(np.pi * f / g) if g > 0 else None, "size": float(a), "kept": bool(same)})
    return out


def fit(y, dt, freqs):
    """Sizes of steady tones at the given frequencies, by least squares (no leakage)."""
    t = np.arange(len(y)) * dt
    m = np.concatenate([[np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)] for f in freqs] + [[np.ones_like(t)]]).T
    c = np.linalg.lstsq(m, np.asarray(y, float), rcond=None)[0]
    left = np.asarray(y, float) - m @ c
    return np.hypot(c[0:-1:2], c[1:-1:2]), float(left.std())


def harmonics(y, dt, f0, highest=7):
    """Size of each harmonic of f0 against the first, in dB."""
    top = min(highest, int(0.5 / (dt * f0) * 0.999))
    a, left = fit(y, dt, [n * f0 for n in range(1, top + 1)])
    return {"size": float(a[0]), "dB": {str(n + 1): float(20 * np.log10(max(a[n], 1e-300) / a[0])) for n in range(1, top)}, "left_over": left}


def mixing(y, dt, f1, f2, order=5):
    """Every product m f1 + n f2 up to the order, in dB against the first drive tone."""
    names, freqs = [], []
    for m in range(-order, order + 1):
        for n in range(-order, order + 1):
            f = m * f1 + n * f2
            if 0 < abs(m) + abs(n) <= order and 0 < f < 0.499 / dt and all(abs(f - g) > 1.5 / (len(y) * dt) for g in freqs):
                names.append(f"{m:+d}f1{n:+d}f2")
                freqs.append(f)
    a, left = fit(y, dt, freqs)
    base = a[names.index("+1f1+0f2")]
    rows = [{"product": s, "f": float(f), "dB": float(20 * np.log10(max(x, 1e-300) / base))} for s, f, x in zip(names, freqs, a)]
    return {"size": float(base), "products": sorted(rows, key=lambda r: -r["dB"]), "left_over": left}


def drift(y, dt, around, pieces=8):
    """The strongest tone near `around` in successive pieces: does it move as it rings down?"""
    n = len(y) // pieces
    out = []
    for i in range(pieces):
        p = [q for q in peaks(y[i * n:(i + 1) * n], dt, 5) if abs(q["f"] - around) < 0.3 * around]
        if p:
            out.append({"t": float((i + 0.5) * n * dt), **p[0]})
    return out


def wave_map(field, dt, dx):
    """Frequency against wave number from a record in time and place: axes, power and ridge.

    Power is per (wave number >= 0, frequency of either sign folded together). The ridge
    is the strongest frequency at each wave number.
    """
    u = np.asarray(field, float)
    nt, nx = u.shape
    p = abs(np.fft.fft2(u * np.hanning(nt)[:, None], (2 * nt, nx))) ** 2
    f, k = np.fft.fftfreq(2 * nt, dt), np.fft.fftfreq(nx, dx)
    pos = f >= 0
    flip = (-np.arange(nx)) % nx
    power = p[pos] + p[pos][:, flip]
    keep = k >= 0
    f, k, power = f[pos], k[keep], power[:, keep]
    ridge = []
    for j in range(len(k)):
        i = int(np.argmax(power[:, j]))
        x = f[i]
        if 0 < i < len(f) - 1:
            a, b, c = np.log(power[i - 1:i + 2, j] + 1e-300)
            x += 0.5 * (a - c) / (a - 2 * b + c) * (f[1] - f[0])
        ridge.append(float(x))
    return f, k, power, np.array(ridge)


def cutoff_and_speed(k, ridge, use=None):
    """Fits f^2 = fc^2 + (v k)^2 to a ridge."""
    use = slice(None) if use is None else use
    m = np.c_[np.ones_like(k[use]), k[use] ** 2]
    a, b = np.linalg.lstsq(m, ridge[use] ** 2, rcond=None)[0]
    return float(np.sqrt(max(a, 0))), float(np.sqrt(max(b, 0)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("record")
    ap.add_argument("--dt", type=float, required=True)
    ap.add_argument("--dx", type=float)
    ap.add_argument("--column", type=int, default=0)
    ap.add_argument("--drive", type=float, nargs="+", default=[])
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    y = np.load(a.record) if a.record.endswith(".npy") else np.loadtxt(a.record, delimiter=",", ndmin=2)[:, a.column]
    if y.ndim == 2 and a.dx:
        f, k, _, ridge = wave_map(y, a.dt, a.dx)
        fc, v = cutoff_and_speed(k, ridge)
        res = {"cutoff": fc, "speed": v, "ridge": [[float(x), float(z)] for x, z in zip(k, ridge)]}
    else:
        if y.ndim == 2:
            y = y[:, a.column]
        top = peaks(y, a.dt)
        res = {"finest_step_of_the_FFT": 1 / (len(y) * a.dt), "tones": top, "ring_down": {}}
        for p in top[:3]:
            try:
                res["ring_down"]["%.6g" % p["f"]] = ring_down(y, a.dt, p["f"])
            except ValueError as e:
                res["ring_down"]["%.6g" % p["f"]] = str(e)
        if len(a.drive) == 1:
            res["harmonics"] = harmonics(y, a.dt, a.drive[0])
        if len(a.drive) == 2:
            res["mixing"] = mixing(y, a.dt, *a.drive)
    json.dump(res, open((a.out or a.record.rsplit(".", 1)[0] + "_read") + ".json", "w"), indent=1)
    print(json.dumps(res, indent=1)[:4000])


if __name__ == "__main__":
    main()
