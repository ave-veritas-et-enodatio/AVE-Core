"""Data for the moving picture, from the recorded runs. usage: vb_picture.py folder_with_the_pictures_data folder_for_the_page

One slab through the middle, one cube of eight voxels thick, so that seen from above every voxel has a place of its own:
places (X, Y) in steps of 1/sqrt3 of a contact with X + Y even. No voxel is averaged with another one.
  pushed.png, rest.png  one grey pixel for each voxel: 255 x the root of the electron's share there over the largest share (a dot's radius).
                        88 voxels wide, 51 looks of ROWS rows below one another
  run.json              one record for each tick: energies in keV, places in contacts; at every third tick the pulse's field on the 176 planes
"""
import zlib
import struct
from vb_block import *

SRC, DST = sys.argv[1], sys.argv[2]
HALF = 45                                                                     # rows kept above and below the middle


def png(path, img):
    h, w = img.shape
    raw = b''.join(b'\0' + img[i].tobytes() for i in range(h))
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))


b = Block(BLOCKS['coarse']['cells'])
ra, rb = b.r % b.L, (b.r + 1) % b.L
z0, y0 = b.L[2] // 2, b.L[1] // 2
place = {}
for which, r in (('a', ra), ('b', rb)):
    in_ = (r[:, 2] >= z0 - 2) & (r[:, 2] < z0 + 2) & (abs(r[:, 1] - y0) <= HALF)
    for i in np.flatnonzero(in_):
        place[(r[i, 1], r[i, 0])] = (which, i)
keys = sorted(place)
rows, wide = 2 * HALF + 1, b.L[0] // 2
assert len(keys) == rows * wide and all((x + y) % 2 == 0 for y, x in keys)
ia = np.array([place[q][1] for q in keys]); isa = np.array([place[q][0] == 'a' for q in keys])

rec, looks, top = {}, {}, 0
for s in ('rest', 'axis'):
    d = np.load(os.path.join(SRC, f'coarse_{s}.npz'))
    na, nb = d['na'], d['nb']
    looks[s] = np.where(isa, na[:, np.where(isa, ia, 0)], nb[:, np.where(isa, 0, ia)])
    top = max(top, looks[s].max())
    r = json.load(open(os.path.join(HERE, 'out', f'coarse_{s}.json')))
    n, lam, c, mu = r['ticks'], r['lam'], r['c'], r['mu']
    S = np.array(r['energy']) * MEC2
    F = np.array(r['force']) * mu ** 2 / c
    P = (np.concatenate([[0], np.cumsum(F)[:-1]]) + F / 2) * lam * MEC2
    paid = np.concatenate([[0], np.cumsum(r['work_push'])]) * MEC2
    lent = (np.concatenate([[0], np.cumsum(r['work_pulse'])]) if r['work_pulse'] else np.zeros(n + 1)) * MEC2
    own = (np.array(r['W_own']) - r['W_own'][0]) * MEC2
    tie = (np.array(r['instep']) - np.array(r['follow'])) * MEC2
    walk = np.array(r['walk'])
    # where Einstein's law puts the same cloud under the same push
    M, k, w, psi, _ = cloud_waves(mu, c, BLOCKS['coarse']['cells'])
    wt = (abs(psi) ** 2).sum(1)
    law = [0.0]
    for t in range(n):
        p = k * lam + np.array([P[t] / MEC2 + F[t] / 2 * lam, 0, 0])
        law.append(law[-1] + c * float(wt @ (p[:, 0] / np.sqrt(1 + (p ** 2).sum(1)))))
    lm = None
    if s == 'axis':
        q = np.array(r['light_middle']); q = q + r['sides'][0] * np.cumsum(np.concatenate([[0], np.diff(q) < -r['sides'][0] / 2]))
        lm = np.interp(np.arange(n + 1), r['at'], q)
        pulse = d['pulse']
        Ea = np.einsum('fjv,j->fv', pulse, N4[:, 1]) * .75
        Eb = np.zeros_like(Ea)
        for j in range(4):
            Eb[:, b.nb[j]] += .75 * N4[j, 1] * pulse[:, j]
        E = np.zeros((len(pulse), b.L[0]))
        for X in range(b.L[0]):
            sel, src = (ra[:, 0] == X, Ea) if X % 2 == 0 else (rb[:, 0] == X, Eb)
            v = src[:, sel]
            assert np.ptp(v, axis=1).max() < 1e-6
            E[:, X] = v.mean(1)
        E /= abs(E).max()
    out = []
    for t in range(n + 1):
        lo, hi = max(0, t - 8), min(n, t + 8)                                  # sixteen ticks are one beat of the faint swing after the push
        e = dict(t=t, S=S[t], tie=tie[t], P=P[t], paid=paid[t], lent=lent[t], own=own[t], x=walk[t, 0], y=walk[t, 1], v=float((walk[hi, 0] - walk[lo, 0]) / (hi - lo) / c), law=law[t])
        if lm is not None:
            e['light'] = lm[t] - r['start'][0]
            if t % 3 == 0:
                e['field'] = [int(round(q * 99)) for q in E[t // 3]]
        out.append({q: (round(float(v), 4) if isinstance(v, (float, np.floating)) else v) for q, v in e.items()})
    rec[s] = out
os.makedirs(DST, exist_ok=True)
for s, nm in (('rest', 'rest'), ('axis', 'pushed')):
    img = np.round(255 * np.sqrt(looks[s] / top)).astype(np.uint8).reshape(-1, wide)
    png(os.path.join(DST, nm + '.png'), img)
    print(nm, img.shape, os.path.getsize(os.path.join(DST, nm + '.png')))
with open(os.path.join(DST, 'run.json'), 'w') as f:
    f.write('[\n' + ',\n'.join(json.dumps(dict(run=nm, **e), separators=(',', ':')) for s, nm in (('axis', 'pushed'), ('rest', 'rest')) for e in rec[s]) + '\n]\n')
print('run.json', os.path.getsize(os.path.join(DST, 'run.json')), 'start', r['start'], 'sides', r['sides'], 'rows', rows, 'wide', wide, 'largest share of one voxel', top)
print(rec['axis'][0]); print({q: v for q, v in rec['axis'][-1].items() if q != 'field'}); print({q: v for q, v in rec['rest'][-1].items()})
