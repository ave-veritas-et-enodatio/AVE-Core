"""Added after the fixed lines: the port equation as a line's own two equations, volts and amps, with the two branches tuned apart;
the same split on the four-port voxel; and where a port's own front-to-back ratio falls short of the electron's."""
import numpy as np
from ur_lib import *

rng = np.random.default_rng(1)
out = {}
# forward and backward -> volts-like (in step) and amps-like (out of step)
N = 1000
f, b, fs, bs = (crand(rng, N) for _ in range(4))
c, th, an, w0 = 1.7, rng.normal(size=N), rng.normal(size=N), rng.uniform(0, 3, N)
ft = -c * fs - 1j * (th - c * an) * f - 1j * w0 * b
bt = +c * bs - 1j * (th + c * an) * b - 1j * w0 * f
V, ZI, Vt, ZIt, Vs, ZIs = (f + b) / np.sqrt(2), (f - b) / np.sqrt(2), (ft + bt) / np.sqrt(2), (ft - bt) / np.sqrt(2), (fs + bs) / np.sqrt(2), (fs - bs) / np.sqrt(2)
e1 = Vt + c * (ZIs - 1j * an * ZI) + 1j * (th + w0) * V                      # the voxel's branch: rings w0 above the carrier
e2 = ZIt + c * (Vs - 1j * an * V) + 1j * (th - w0) * ZI                     # the contact's branch: w0 below
out['volts_and_amps_form_worst'] = float(max(abs(e1).max(), abs(e2).max()))
# an electron in motion: amps over volts is tanh(eta/2), v/c = 2 r/(1 + r^2)
w = 0
for bb in np.linspace(0, 0.9999, 500):
    g = 1 / np.sqrt(1 - bb * bb)
    e, v = np.linalg.eigh(np.array([[g * bb, 1], [1, -g * bb]]))
    F, B = abs(v[:, 1])
    r = (F - B) / (F + B)
    w = max(w, abs(r - np.tanh(np.arctanh(bb) / 2)), abs(2 * r / (1 + r * r) - bb), abs(((F + B) ** 2 / 2) - (1 + 1 / g) / 2))
out['amps_over_volts_is_tanh_half_rapidity'] = float(w)
# the port's own front-to-back ratio against the electron's: kd/6 = 1/(2 gamma)
lam = 1.054571817e-34 / (9.1093837139e-31 * 299792458.0)
rows = []
for name, E in (('LEP 104.5 GeV', 104.5e9), ('Crab 2.3 PeV', 2.3e15)):
    g = E / 0.51099895069e6
    k = g / lam
    rows.append(dict(electron=name, gamma=g, front_to_back_dB=float(20 * np.log10(2 * g)), spacing_where_the_port_is_as_good=float(3 * lam / g ** 2),
                     port_dB={str(d): float(20 * np.log10(6 / (k * d))) for d in (3.5e-29, 7e-32, 1.616e-35)}))
out['port_against_electron'] = rows
# speeds add in decibels
w = 0
dB_ = lambda v: 10 * np.log10((1 + v) / (1 - v))
for _ in range(1000):
    a, b_ = rng.uniform(-0.999, 0.999, 2)
    w = max(w, abs(dB_(a) + dB_(b_) - dB_((a + b_) / (1 + a * b_))))
out['decibels_add_worst'] = float(w)
# mean reluctance torque of a salient machine against the rate at which the tie feeds the electron's forward half
w = 0
t = np.linspace(0, 2 * np.pi, 2001)[:-1]
for _ in range(200):
    f_, b_ = crand(rng, 2)
    th_ = rng.uniform(0, 7)
    i = f_ * np.exp(1j * t) + b_ * np.exp(-1j * t)
    torque = np.mean(np.imag(np.conj(i) * (1.3 * i + 0.4 * np.exp(2j * th_) * np.conj(i))))
    w = max(w, abs(torque - 2 * np.real(np.conj(f_) * (-1j * 0.4 * np.exp(2j * th_) * np.conj(b_)))))
out['mean_torque_is_the_ties_feed_worst'] = float(w)
print(json.dumps(out, indent=1))
save('line.json', out)
