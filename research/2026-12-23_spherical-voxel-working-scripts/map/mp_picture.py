"""The picture for the result note: how fast the energy per volume falls off round the electron's voxel in three kinds of medium, each against its
own value between two and three hops out. No new physics: the numbers are those of mp_field.py, mp_squeeze.py and mp_media.py, shell by shell."""
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mp_lib import *
from mp_field import flows
from mp_squeeze import swollen, W_of, even
from mp_media import green

net = four(); nn = net.vec; V = net.V; C = 6 * V / net.z
edges = np.arange(2, 15, 1.0)


def shells(r, e, w=None):
    """mean energy per volume in shells one hop thick, against the first shell"""
    x, y = [], []
    for a in edges[:-1]:
        s = (r >= a) & (r < a + 1); x.append(float(np.exp(np.log(r[s]).mean()))); y.append(float(e[s].mean()))
    y = np.array(y) / y[0]
    return dict(distance=x, against_first_shell=y.tolist())


out = {}
n = 64
q, rA, *_ = flows(n); mid = rA[..., None, :] + nn / 2; rm = np.linalg.norm(mid, axis=-1)
qc = q + C * np.einsum('...ij,ij->...i', mid / (3 * 2 * n ** 3 * V), nn)
out['contacts that pass on a kept count'] = shells(rm.ravel(), (qc ** 2).ravel())
r, E, t, pair, RR = swollen(48, W_of(1.0, even))
out['an ordinary solid'] = shells(r, E)
lam = 6.0; Cg = V / lam ** 2
A, B, q, idx, err = green(64, Cg)
RA = idx @ net.cell; ra = np.linalg.norm(RA, axis=-1); rb = np.linalg.norm(RA + net.pos[1], axis=-1); rm = np.linalg.norm(RA[..., None, :] + nn / 2, axis=-1)
x, y = [], []
for a in edges[:-1]:
    s = (rm >= a) & (rm < a + 1); u = (ra >= a) & (ra < a + 1); v = (rb >= a) & (rb < a + 1)
    x.append(float(np.exp(np.log(rm[s]).mean()))); y.append(float(2 * (q[s] ** 2 / (2 * C)).mean() + Cg / 2 * np.mean(np.concatenate([A[u], B[v]]) ** 2)))
out['voxels that take up some of the count, range six hops'] = dict(distance=x, against_first_shell=(np.array(y) / y[0]).tolist())
json.dump(out, open('out/falloff.json', 'w'), indent=1)

ink, quiet, grid = '#191919', '#666666', '#e4e4e4'
fig, ax = plt.subplots(figsize=(8.6, 5.2), dpi=150)
colors = {'contacts that pass on a kept count': '#257de0', 'voxels that take up some of the count, range six hops': '#00b894', 'an ordinary solid': '#f47230'}
names = {'contacts that pass on a kept count': "the electron's field: one over\ndistance to the fourth", 'voxels that take up some of the count, range six hops': 'the same, if voxels take up\ncharge within some six hops', 'an ordinary solid': 'an ordinary solid: about\none over distance to the sixth'}
for k, o in out.items():
    ax.plot(o['distance'], o['against_first_shell'], color=colors[k], lw=2, solid_capstyle='round')
    ax.plot(o['distance'][-1], o['against_first_shell'][-1], 'o', color=colors[k], ms=7, mec='white', mew=2)
    ax.annotate(names[k], (o['distance'][-1], o['against_first_shell'][-1]), xytext=(10, 0), textcoords='offset points', va='center', fontsize=9, color=ink)
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(2.3, 33); ax.set_ylim(2e-6, 2)
ax.set_xticks([3, 5, 10, 14]); ax.set_xticklabels(['3', '5', '10', '14 hops']); ax.minorticks_off()
ax.set_yticks([1, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5]); ax.set_yticklabels(['1', '1/10', '1/100', '1/1,000', '1/10,000', '1/100,000'])
ax.hlines([1, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5], 2.3, 14.2, color=grid, lw=1, zorder=0)
for s in ('top', 'right', 'left'):
    ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color('#b8b8b8'); ax.spines['bottom'].set_bounds(2.3, 14.2); ax.tick_params(colors=quiet, length=0, labelsize=9)
fig.text(0.02, 0.965, "A swollen or squeezed spot in a solid fades far too fast to be an electron's field", fontsize=12.5, fontweight='bold', color=ink, va='top')
fig.text(0.02, 0.915, "Energy per volume around the electron's voxel, against its value two to three hops out", fontsize=9.5, color=quiet, va='top')
fig.text(0.02, 0.018, 'Voxels that may change size freely follow the top line too, but there two alike pull each other.', fontsize=9, color=quiet)
fig.subplots_adjust(left=0.105, right=0.985, top=0.85, bottom=0.12)
fig.savefig('is_the_field_a_squeeze.png')
for k, o in out.items():
    print(k, [f'{v:.2e}' for v in o['against_first_shell']], [round(v, 2) for v in o['distance']])
