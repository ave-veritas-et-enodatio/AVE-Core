"""Findings of the independent check of section 9HC, tested again: the spread label of ../twins/tw_spread.py (a) when every voxel's quaternion is turned at random by up to a given angle, which goes round nothing,
and (b) in the full round of the weak push when the hand is read sharply (its sign) or half sharply. Levels only, nothing is stepped in time. Writes out/spread_N.json. Run as: python3 ck_spread.py N"""
import importlib.util, json, os, sys
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('gr_twist', os.path.join(HERE, '..', 'grip', 'gr_twist.py'))
tw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tw)                                    # reads N from the same first argument
N, M, S = tw.N, tw.M, tw.S
I = np.eye(2 * M)


def turned(D, G, most, rng):
    """D and G when each voxel's label is turned about a random axis by a random angle up to `most`: a turn of the voxels alone, no twist round anything."""
    n = rng.normal(size=(M, 3))
    n /= np.linalg.norm(n, axis=1)[:, None]
    a = most * rng.random(M)**(1 / 3) if most < np.pi else None
    if a is None:                                              # any turn at all, each as likely as every other
        q = rng.normal(size=(M, 4))
        q /= np.linalg.norm(q, axis=1)[:, None]
    else:
        q = np.column_stack([np.cos(a), np.sin(a)[:, None] * n])
    U = q[:, 0, None, None] * np.eye(2) + 1j * sum(q[:, 1 + c, None, None] * S[c] for c in range(3))
    W = sp.block_diag(list(U), format='csr')
    return (W @ D @ W.conj().T).toarray(), (W @ G @ W.conj().T).toarray()


def built(D, G, D0, G0):
    PL, PR = (I - G) / 2, (I + G0) / 2
    H = PL @ D @ PL + PR @ D0 @ PR
    return (H + H.conj().T) / 2


def sharp(G, soft=0.):
    e, v = la.eigh(G)
    return (v * (e / np.sqrt(e * e + soft * soft) if soft else np.sign(e))) @ v.conj().T


say = lambda e: dict(below=int((e < 0).sum()), lowest=float(abs(e).min()), within_a_quarter=int((abs(e) < .25).sum()), within_a_tenth=int((abs(e) < .1).sum()), sea=float(e[e < 0].sum()))

if __name__ == '__main__':
    D0, G0, _ = tw.matrices('other way about', 0.)
    D1, G1, _ = tw.matrices('other way about', 1.)
    d0, g0, d1, g1 = (x.toarray() for x in (D0, G0, D1, G1))
    out = dict(N=N, states=2 * M, rest=say(la.eigvalsh(built(d0, g0, d0, g0))), rough={}, round={})
    print('rest', out['rest'], flush=True)
    for most, name in ((.25, '0.25'), (.5, '0.5'), (1., '1'), (1.5, '1.5'), (np.pi, 'any')):
        rows = []
        for seed in range(3 if N < 10 else 1):
            D, G = turned(D0, G0, most, np.random.default_rng(seed))
            r = say(la.eigvalsh(built(D, G, d0, g0)))
            r['label_on_the_voxel_changes_by'] = float(abs(la.eigvalsh(D) - la.eigvalsh(d0)).max())
            rows.append(r)
        out['rough'][name] = rows
        print('rough, up to', name, rows, flush=True)
    for name, f in (('as in the note', lambda g: g), ('soft 0.1', lambda g: sharp(g, .1)), ('soft 0.05', lambda g: sharp(g, .05)), ('soft 0.03', lambda g: sharp(g, .03)), ('sharp', sharp)):
        a, b = f(g0), f(g1)
        out['round'][name] = dict(start=say(la.eigvalsh(built(d0, a, d0, a))), end=say(la.eigvalsh(built(d1, b, d0, a))))
        print('round, hand', name, out['round'][name], flush=True)
    json.dump(out, open(os.path.join(HERE, 'out', f'spread_{N}.json'), 'w'), indent=0)
