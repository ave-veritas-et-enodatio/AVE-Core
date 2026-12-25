"""What LEP2 measured, and the count to set against it: light and the Z between halves of either hand. Used by ap_measured.py and ap_after.py.
Table 3.4 of arXiv:1302.3415 (four LEP groups together), 189 to 207 GeV: rate or lean, statistical and systematic error, the standard theory's value there."""
import math
import numpy as np

MW, MZ, GZ, S2 = 80.3625, 91.1879, 2.4955, .2315                                                           # GeV; the mixing as measured at the Z
TABLE = {                                                                                                  # GeV: hadrons pb; muons pb; lean of the muons; taus pb; lean of the taus
    189: ((22.492, .206, .119, 22.184), (3.150, .075, .016, 3.207), (.571, .020, .005, .569), (3.204, .107, .032), (.590, .026, .007)),
    192: ((22.064, .507, .107, 21.259), (2.926, .181, .018, 3.096), (.551, .051, .007, .566), (2.860, .246, .032), (.590, .067, .008)),
    196: ((20.307, .294, .096, 20.148), (2.994, .110, .018, 2.961), (.592, .030, .005, .562), (2.961, .152, .029), (.464, .044, .008)),
    200: ((19.170, .283, .095, 19.105), (3.072, .108, .018, 2.833), (.519, .031, .005, .558), (2.952, .148, .029), (.539, .041, .007)),
    202: ((18.873, .408, .098, 18.569), (2.709, .146, .017, 2.766), (.547, .045, .005, .556), (2.838, .208, .022), (.535, .058, .009)),
    205: ((18.137, .282, .087, 17.832), (2.464, .098, .015, 2.673), (.556, .034, .004, .553), (2.783, .149, .028), (.618, .040, .008)),
    207: ((17.316, .212, .083, 17.482), (2.618, .078, .014, 2.628), (.535, .028, .004, .552), (2.502, .109, .029), (.590, .034, .010))}
SC = math.sqrt(S2 * (1 - S2))
g = lambda label, charge: (label - charge * S2) / SC                                                       # the Z's hold on a half, over e
HALVES = {"lepton": (-1., g(-.5, -1.), g(0, -1.)), "up": (2 / 3, g(.5, 2 / 3), g(0, 2 / 3)), "down": (-1 / 3, g(-.5, -1 / 3), g(0, -1 / 3))}      # charge, left, right


def pushes(kind, E, light_alone=False):
    """Left on left, right on right, left on right, right on left: the electron's half first. Over light's push on whole charges."""
    q, l, r = HALVES[kind]; qe, le, re = HALVES["lepton"]; s = E * E; z = 0 if light_alone else s / complex(s - MZ * MZ, s / MZ * GZ)
    return np.array([qe * q + a * b * z for a, b in ((le, l), (re, r), (le, r), (re, l))])


unlike = lambda p: math.sqrt((abs(p[2]) ** 2 + abs(p[3]) ** 2) / (abs(p[0]) ** 2 + abs(p[1]) ** 2))
lean = lambda u: .75 * (1 - u * u) / (1 + u * u)                                                           # forward over backward, from the ratio
ratio = lambda A: math.sqrt((1 - 4 * A / 3) / (1 + 4 * A / 3))
rate = lambda kind, E, alone=False: float((np.abs(pushes(kind, E, alone)) ** 2).sum())
strong = lambda E: 1 + 1 / (1 / .1180 + 23 / (6 * math.pi) * math.log(E / MZ)) / math.pi
hadrons = lambda E, alone=False: 3 * (2 * rate("up", E, alone) + 3 * rate("down", E, alone)) / rate("lepton", E, alone) * strong(E)
