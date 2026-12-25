"""Line Q830 (section 9HC): one full round of the weak push on the cubic net of section 9H, with the label (a) on the voxels and (b) spread, so that the quaternions act on left-handed waves only.
Net, round and hand are those of grip/gr_twist.py: D the hop, V the quaternions, G the step across the body of a cube with the quaternions on the way.
(a) H = D[V].  (b) H = PL[V] D[V] PL[V] + PR D PR with PL[V] = (1 - G[V])/2 and PR = (1 + G)/2, no quaternion in the right-handed part.
All levels are taken, nothing is stepped in time. Writes out/spread_N.json. Run as: python3 tw_spread.py N [first last] (for a part of the round)."""
import importlib.util, json, os, sys
import numpy as np
import scipy.linalg as la
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('gr_twist', os.path.join(HERE, '..', 'grip', 'gr_twist.py'))
tw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tw)                                    # reads N from the same first argument
N = tw.N
KIND = 'other way about'                                       # left-handed levels fall
LAM = np.linspace(0, 1, 21 if N == 8 else 11)


def spread(lam):
    D, G, _ = tw.matrices(KIND, lam)
    D0, G0, _ = tw.matrices(KIND, 0.)
    n = D.shape[0]
    I = np.eye(n)
    PL, PR = (I - G.toarray()) / 2, (I + G0.toarray()) / 2
    return PL @ (D @ PL) + PR @ (D0 @ PR), G, G0


def look(H, GL, GR, k=24):
    """Levels nearest the middle with the hand read by GL (quaternions on the way) and by GR (none); how many levels lie below the middle."""
    e, v = la.eigh(H, overwrite_a=True, check_finite=False)
    o = np.sort(np.argsort(abs(e))[:k])
    out, i = [], 0
    while i < k:                                               # levels that coincide are sorted by hand
        j = i + 1
        while j < k and e[o[j]] - e[o[j - 1]] < 1e-7:
            j += 1
        b = v[:, o[i:j]]
        w, u = np.linalg.eigh(b.conj().T @ (GL @ b))
        b = b @ u
        r = (b.conj() * (GR @ b)).sum(0).real
        out += [(float(e[o[i]]), float(a), float(c)) for a, c in zip(w, r)]
        i = j
    return out, int((e < 0).sum()), float(e[e < 0].sum())


if __name__ == '__main__':
    part = LAM[int(sys.argv[2]):int(sys.argv[3])] if len(sys.argv) > 3 else LAM
    res = dict(N=N, kind=KIND, states=2 * N**3, lam=part.tolist(), on_voxel=[], spread=[])
    for l in part:
        D, G, _ = tw.matrices(KIND, l)
        H, GL, GR = spread(l)
        assert abs(H - H.conj().T).max() < 1e-12
        ends = N < 12 or l in (0., 1.)                         # on 12 voxels the label on the voxel is taken at both ends only
        a, b = look(D.toarray(), G, G) if ends else ([], -1, float('nan')), look(H, GL, GR)
        res['on_voxel'].append(a)
        res['spread'].append(b)
        print(f'{l:.2f} on the voxel: {a[1]} below, sea {a[2]:.3f} | spread: {b[1]} below, sea {b[2]:.3f} |',
              ' '.join(f'{e:+.3f}({h:+.2f},{r:+.2f})' for e, h, r in sorted(b[0], key=lambda x: abs(x[0]))[:10]), flush=True)
    tag = f'_{sys.argv[2]}' if len(sys.argv) > 3 else ''
    json.dump(res, open(os.path.join(HERE, 'out', f'spread_{N}{tag}.json'), 'w'))
