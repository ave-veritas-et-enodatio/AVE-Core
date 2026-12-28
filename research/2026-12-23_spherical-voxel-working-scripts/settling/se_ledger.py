"""Energy in, stored and out for each result of the settling test, for voxels of 1e-31 m."""
from se_lib import *
from wl_lib import N0
from se_ports import LAWS, answer, parts, whole
from wl_grip import Springs
from wl_lib import moved, slopes

say = Say("se_ledger.txt")
v3 = S ** 3
lev = LEVEL * v3
own = 3 * C ** 2 * H0 ** 2 / (8 * np.pi * G)
say("1. one new voxel in a vacuum that grows: in from the pull that is measured %.3e J; it holds %.3e J of light's noise alone, %.2e to %.2e J with a film of 1 N; out nothing; not paid %.3e J, all but 1 part in %.1e" % (lev, N, 2 * N, 3 * N, N - lev, N / lev))
say("   had gravity read the noise: in %.3e J from growth's own account, stored the same, no gap; that account holds %.1e J in a cubic meter today and would have to give %.1e J for each new one" % (N, own, N / v3))
for name, K, held in (("film 1 N, vapor at one temperature", 5 / 9, 2.0), ("film 1 N, a trapped wave", 2 / 3, 3.0), ("favorite size 3 N", 3 + 4 / 9, 1.019)):
    say("2. a foam of a given number, squeezed by 1 per cent of its room (%s): in %.0f J a voxel by whoever squeezed it, stored the same on top of %.2e J, given off as it settles, %.0f J, no gap" % (name, K * 5e-5 * N, held * N, K * 5e-5 * N))
one = BEAT / S ** 2
for t, what in ((.39, "film 2 N, settled"), (2.47, "film 2 N, cut square to the edge"), (13.7, "film 7 N, settled"), (19.44, "film 7 N, cut square to the edge")):
    A = 4 * np.pi * EDGE ** 2
    say("3. skin of a ball of 14.5 billion light-years (%s): it holds %.1e J; the measured level in the same ball %.1e J, %.0e times less; the skin's push on the inside %.1e J/m^3 is paid by the skin as it shrinks" % (what, t * one * A, LEVEL * A * EDGE / 3, t * one * 3 / EDGE / LEVEL, 2 * t * one / EDGE))
B = Springs("54")
F = hd.Foam(B.X, np.zeros(B.n), B.L)
x = .01 * N0 / A1
hexa = int(np.argmax(F.A))
for name in ("film 1 N, vapor at one temperature", "favorite size 3 N"):
    H = whole(B, parts(LAWS[name]))
    gX, gw = slopes(F, EA=np.eye(F.m)[hexa])
    y = answer(F, H, x * np.c_[gX, gw].ravel())
    up, dn = moved(F, y[:, :3], y[:, 3]), moved(F, -y[:, :3], -y[:, 3])
    dA = (up.A[hexa] - dn.A[hexa]) / 2
    q = x * F.A[hexa] * BEAT
    out = -.5 * x * dA * BEAT
    say("4. one six-sided wall pulls one per cent harder (%s): in %.0f J by whatever makes it pull harder, stored %.0f J, given off as the foam settles %.1f J, no gap" % (name, q, q - out, out))
for name, K in (("film 1 N, vapor at one temperature", 5 / 9), ("film 1 N, a trapped wave", 2 / 3)):
    q = .01 * N
    out = (.02 / 3) ** 2 / (2 * K) * N
    say("5. all walls one per cent harder (%s): in %.0f J a voxel, stored %.0f J, given off %.0f J, no gap" % (name, q, q - out, out))
f = .137
ks = 2 * np.pi * S / 400e-9
say("6. violet light at a step of one per cent in width: of 1 J there come back %.0e J and the rest goes on; with a gap of its own that is one per cent wider %.1e J come back" % ((f * .01 * ks ** 2) ** 2, .005 ** 2))
say("   an x-ray of 10 keV: %.0e J; the hardest photon seen, 1.4e15 eV: %.0e J" % tuple((f * .01 * (E * 1.602176634e-19 * S / HC) ** 2) ** 2 for E in (1e4, 1.4e15)))
say("7. the settled vacuum's answer to the push of the light that fills space: %.2e J in each cubic meter, taken from that light as its own push does its work; %.1e of the measured level" % (CMB / 3, CMB / 3 / LEVEL))
say.keep()
