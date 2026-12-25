"""Data for the moving picture, from the recorded runs on foam A. usage: fr_picture.py folder_with_the_pictures_data folder_for_the_page

A cut through the middle of the foam, straight through the electron: every bubble it meets shows as a cell with straight sides, its true outline there.
  cells.json                    the outlines: how many corners each cell has, and for each cell its first corner and the steps from corner to corner, in fiftieths of a spacing
  foam_pushed.png, foam_rest.png one grey pixel for each cell, one row for each look (every second tick): 255 x the root of the electron's share there,
                                for the voxel's room, over the largest one of all
  foam.json                     one record for each tick: energies in keV, places in the electron's own lengths; at every look light's field along the box, 176 places
"""
import struct
import zlib
from fr_read import *

SRC, DST = sys.argv[1], sys.argv[2]
PLACES = 176


def png(path, img):
    h, w = img.shape
    raw = b''.join(b'\0' + img[i].tobytes() for i in range(h))
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 0, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))


def cut(f, z0, half):
    """the cells in which the plane z = z0 meets the bubbles, for middles within `half` of the box's middle line: voxel numbers and their corners in order"""
    e0, e1 = (np.array(e, float) for e in f.ends)
    z = [e[:, 2] - z0 for e in (e0, e1)]
    got = []
    for j in (-1, 0, 1):                                                       # a seam may stand in the box's next image
        hit = np.flatnonzero((z[0] - j * f.L[2] > 0) != (z[1] - j * f.L[2] > 0))
        u = (z[0][hit] - j * f.L[2]) / (z[0][hit] - z[1][hit])
        got.append((hit, e0[hit] + u[:, None] * (e1[hit] - e0[hit])))
    seam, p = np.concatenate([g[0] for g in got]), np.concatenate([g[1] for g in got])
    v = f.voxels3[seam].reshape(-1)
    p = np.repeat(p, 3, axis=0)[:, :2]
    p -= f.L[:2] * np.rint((p - f.x[v, :2]) / f.L[:2])                         # each cell's corners next to its own middle
    n = np.bincount(v, minlength=f.N)
    m = np.stack([np.bincount(v, weights=p[:, d], minlength=f.N) for d in (0, 1)], 1) / np.maximum(n, 1)[:, None]
    turn = np.arctan2(p[:, 1] - m[v, 1], p[:, 0] - m[v, 0])
    o = np.lexsort((turn, v))
    cells = [(i, q) for i, q in zip(np.unique(v), np.split(p[o], np.cumsum(n[n > 0])[:-1])) if len(q) >= 3 and abs(m[i, 1] - f.L[1] / 2) < half]
    return np.array([c[0] for c in cells]), [c[1] for c in cells]


P = json.load(open(os.path.join(HERE, 'out', 'paper.json')))['foam']
box = SIDES * (P['voxels'] / np.prod(SIDES)) ** (1 / 3)
f = Foam(thrown(P['voxels'], box, 101), box)
half = f.L[0] * 92 / 176 / 2 + 1.2                                             # a little more than the picture shows
who, corners = cut(f, f.L[2] / 2, half)
whole = sum(abs(np.dot(q[:, 0], np.roll(q[:, 1], -1)) - np.dot(q[:, 1], np.roll(q[:, 0], -1))) / 2 for q in corners)
print('cells', len(who), 'corners a cell %.2f' % np.mean([len(q) for q in corners]), 'area over what the strip has %.4f' % (whole / (f.L[0] * 2 * half)))
os.makedirs(DST, exist_ok=True)
steps = []
for q in corners:                                                              # the first corner as it lies, then the steps from corner to corner
    q = np.rint(50 * (q - [0, f.L[1] / 2])).astype(int)
    steps += [*q[0], *np.diff(q, axis=0).reshape(-1)]
with open(os.path.join(DST, 'cells.json'), 'w') as h:
    json.dump(dict(side=round(float(f.L[0]), 4), corners=[len(q) for q in corners], steps=[int(q) for q in steps]), h, separators=(',', ':'))

looks, rec, top = {}, {}, 0
for s in ('rest', 'x'):
    d = np.load(os.path.join(SRC, f'foam_{s}.npz'))
    looks[s] = d['n'][:, who] / f.room[who]
    top = max(top, float((d['n'] / f.room).max()))
    r = J[('foam', s)]
    n, lam, c, mu = r['ticks'], r['lam'], r['c'], r['mu']
    S, paid, lent, W, gap = books(r)
    F = np.array(r['force']) * mu ** 2 / c
    p = (np.concatenate([[0], np.cumsum(F)[:-1]]) + F / 2) * lam
    walk = np.array(r['walk'])
    # where Einstein's law puts the same cloud under the same push
    Lb = np.array(r['sides']) / lam
    k = 2 * np.pi * np.stack(np.meshgrid(*[np.arange(-7, 8)] * 3, indexing='ij'), -1).reshape(-1, 3) / Lb
    E = np.sqrt(1 + (k ** 2).sum(1))
    wt = np.exp(-2 * (k ** 2).sum(1) * CLOUD ** 2) * (((E + 1) / (2 * E)) ** 2 + (k ** 2).sum(1) / (4 * E ** 2)); wt /= wt.sum()
    law, a = [0.0], 0.0
    for t in range(n):
        a += F[t] * lam
        q = k + [a, 0, 0]
        law.append(law[-1] + mu * float(wt @ (q[:, 0] / np.sqrt(1 + (q ** 2).sum(1)))))
    lm = field = None
    if r['light_middle']:
        lm = np.array(r['light_middle']); lm = lm + r['sides'][0] * np.cumsum(np.concatenate([[0], np.diff(lm) < -r['sides'][0] / 2]))
        lm = (np.interp(np.arange(n + 1), r['at'], lm) - r['start'][0]) / lam
        at = np.minimum((f.x[:, 0] / f.L[0] * PLACES).astype(int), PLACES - 1)
        field = np.stack([np.bincount(at, weights=e * f.room, minlength=PLACES) / np.bincount(at, weights=f.room, minlength=PLACES) for e in d['E']])
        field /= abs(field).max()
    out_, b = [], round(.8 / mu)
    for t in range(n + 1):
        lo, hi = max(0, t - b), min(n, t + b)
        e = dict(t=t, S=S[t] * KEV, tie=(r['instep'][t] - r['follow'][t]) * KEV, P=p[t] * KEV, paid=paid[t] * KEV, lent=lent[t] * KEV, own=(W[t] - W[0]) * KEV, x=walk[t, 0] / lam, y=walk[t, 1] / lam, v=(walk[hi, 0] - walk[lo, 0]) / (hi - lo) / c, law=law[t])
        if lm is not None:
            e['light'] = lm[t]
            if t % 2 == 0:
                e['field'] = [int(round(q * 99)) for q in field[t // 2]]
        out_.append({q: (round(float(v), 4) if isinstance(v, (float, np.floating)) else v) for q, v in e.items()})
    rec[s] = out_
for s, nm in (('rest', 'foam_rest'), ('x', 'foam_pushed')):
    img = np.rint(255 * np.sqrt(looks[s] / top)).astype(np.uint8)
    png(os.path.join(DST, nm + '.png'), img)
    print(nm, img.shape, os.path.getsize(os.path.join(DST, nm + '.png')))
with open(os.path.join(DST, 'foam.json'), 'w') as h:
    h.write('[\n' + ',\n'.join(json.dumps(dict(run=nm, **e), separators=(',', ':')) for s, nm in (('x', 'pushed'), ('rest', 'rest')) for e in rec[s]) + '\n]\n')
print({q: os.path.getsize(os.path.join(DST, q)) for q in ('cells.json', 'foam.json')}, 'start', r['start'], 'sides', r['sides'])
print(rec['x'][0]); print({q: v for q, v in rec['x'][-1].items() if q != 'field'}); print(rec['rest'][-1])
