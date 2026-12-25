"""Q1623: with no layer. The sort of wave that reaches the end of one line, checked at random places by differences:
(1) its two parts always point along the line of sight (against it for the opposite charge), (2) on it the motion operator sigma.pi
is -i d/dr (+i d/dr), so a left half only runs in and a right half only runs out (the other way about). pi = -i grad - A, A the turn of one line."""
import numpy as np

from sh_lib import save

S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])]


def potential(x):
    r = np.linalg.norm(x)
    return 0.5 * np.array([-x[1], x[0], 0.0]) / (r * (r + x[2]))          # one whole turn in all, none on the upper axis


def parts(x, sign):
    r = np.linalg.norm(x)
    up, down = np.sqrt((r + x[2]) / (2 * r)), (x[0] + 1j * x[1]) / np.sqrt(2 * r * (r + x[2]))
    return np.array([up, down]) if sign > 0 else np.array([-np.conj(down), np.conj(up)])


def wave(x, f, sign):
    r = np.linalg.norm(x)
    return f(r) / r * parts(x, sign)


def motion(x, f, sign, h=1e-4):
    out = np.zeros(2, complex)
    for i in range(3):
        e = np.eye(3)[i] * h
        slope = (8 * (wave(x + e, f, sign) - wave(x - e, f, sign)) - (wave(x + 2 * e, f, sign) - wave(x - 2 * e, f, sign))) / (12 * h)
        out += S[i] @ (-1j * slope - sign * potential(x)[i] * wave(x, f, sign))
    return out


rng = np.random.default_rng(5)
f, df = (lambda r: np.exp(-(r - 2) ** 2) * np.exp(1.7j * r)), (lambda r: (-2 * (r - 2) + 1.7j) * np.exp(-(r - 2) ** 2) * np.exp(1.7j * r))
worst = {}
for sign in (1, -1):
    miss = sightmiss = 0.0
    for _ in range(200):
        x = rng.normal(size=3)
        x *= rng.uniform(1, 3) / np.linalg.norm(x)
        r = np.linalg.norm(x)
        if r + x[2] < 0.1:
            continue
        sight = sum(S[i] * x[i] / r for i in range(3))
        sightmiss = max(sightmiss, float(np.abs(sight @ parts(x, sign) - sign * parts(x, sign)).max()))
        miss = max(miss, float(np.abs(motion(x, f, sign) + sign * 1j * df(r) / r * parts(x, sign)).max()))
    worst["charge %+d: parts along the line of sight times the charge; motion is -i d/dr times the charge" % sign] = [sightmiss, miss]
save("oneway", {"largest miss at 200 random places": worst,
                "reading": "charge +1, left half: i d/dt f = + i df/dr, so f runs in only; right half: i d/dt f = - i df/dr, so f runs out only; charge -1 the other way about"})
