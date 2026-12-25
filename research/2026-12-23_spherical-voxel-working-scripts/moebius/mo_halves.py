"""A seam's two hands beside the electron's two halves (Q2111, Q2112).

Half of an electron here is a pointer of two complex numbers on every voxel. Crossing a wall it is turned by half a turn
about the wall's own line: U = exp(-+ i pi/2 sigma.n) = -+ i sigma.n, one sign for one half and the other for the other
(the plain hop of section 9UB, weight area over room). Mirror: every place x goes to -x, what sits on a voxel stays on it.
Time backward: phases change sign; a two-number pointer goes to i sigma_y times its conjugate.
"""
import numpy as np
import mo_lib as m
import mo_foam_ids as ids

SX = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
SY = SX[1]
rng = np.random.default_rng(5)
res = {}


def hop(f, sense):
    """The table of hops for one half: H = sum over walls of (area/2) i sense sigma.n between its two voxels."""
    H = np.zeros((2 * f.N, 2 * f.N), complex)
    for i, j, n, A in zip(f.wi, f.wj, f.n, f.area):
        U = sense * 1j * np.einsum('a,axy->xy', n, SX) * A / 2
        H[2 * i:2 * i + 2, 2 * j:2 * j + 2] += U.conj().T
        H[2 * j:2 * j + 2, 2 * i:2 * i + 2] += U
    return H


print('--- mirror and time backward, on foams without order')
rows = []
for kind, s in (('as thrown', 1), ('evened', 11)):
    f = ids.foam(f'without order {s}, {kind}', 100)
    g = m.Foam((-f.x) % f.cell[0, 0], f.cell, 'mirrored')          # the box repeats, so back into it
    th = rng.uniform(0, 2 * np.pi, f.N)

    def arrows(F, t):
        """Each seam's hand as an arrow along the seam, listed by the voxels it lies between."""
        h, d, size = m.hands(F, t)
        out = {}
        for v, hh, a in zip(F.seam_v, h, F.seam_a):
            out.setdefault(tuple(sorted(v)), []).append(hh * a / np.linalg.norm(a))
        return out
    A, B, T = arrows(f, th), arrows(g, th), arrows(f, -th)

    def off(P, R, sg):
        """Largest difference between arrows of the same seam, R taken with sign sg."""
        w = 0.0
        for k in P:
            assert len(P[k]) == len(R[k])
            for p in P[k]:
                w = max(w, min(np.linalg.norm(p - sg * r) for r in R[k]))
        return w
    n_hand = sum(np.linalg.norm(x) > 0.5 for v in A.values() for x in v)
    HR, HL = hop(f, 1), hop(f, -1)
    HRm = hop(g, 1)
    rev = np.kron(np.eye(f.N), 1j * SY)
    back = rev @ HR.conj() @ rev.conj().T
    rows.append(dict(foam=f.name, seams_with_hand=int(n_hand), mirror_keeps_hand=off(A, B, 1), time_turns_hand=off(A, T, -1),
                     mirror_swaps_halves=float(abs(HRm - HL).max()), mirror_keeps_half=float(abs(HRm - HR).max()), time_keeps_half=float(abs(back - HR).max()),
                     time_swaps_half=float(abs(back - HL).max())))
    print('  %s: %d hands; same after the mirror to %.0e, turned over in backward time to %.0e; halves: change places in the mirror to %.0e, stay in backward time to %.0e (else %.2g)' % (
        f.name, n_hand, rows[-1]['mirror_keeps_hand'], rows[-1]['time_turns_hand'], rows[-1]['mirror_swaps_halves'], rows[-1]['time_keeps_half'], rows[-1]['time_swaps_half']))
res['mirror'] = rows

print('--- what three walls round a seam leave of a half')
rows = []
foams = [m.kelvin(), m.weaire_phelan()] + [ids.foam(f'without order {s}, as thrown', 200) for s in (1, 2, 3, 4, 5)] + \
        [ids.foam(f'without order {s}, evened', 200) for s in (11, 12, 13, 14, 15)]
for f in foams:
    n = f.n[f.seam_w] * f.seam_s[:, :, None]                       # arrows run round the seam
    worst = dict(half=0, right=0, two=0, four=0)
    for sense in (1, -1):
        U = -1j * sense * np.einsum('ska,axy->skxy', n, SX)
        P = U[:, 2] @ U[:, 1] @ U[:, 0]
        P2 = P @ P
        # half a turn: no trace, so P = -+ i sigma.v with v a line of length one
        v = np.real(1j * sense * np.einsum('sxy,ayx->sa', P, SX) / 2)
        along = np.cross(n[:, 0], n[:, 1])
        along /= np.linalg.norm(along, axis=1)[:, None]
        worst['half'] = max(worst['half'], abs(np.trace(P, axis1=1, axis2=2)).max(), abs(np.linalg.norm(v, axis=1) - 1).max())
        worst['right'] = max(worst['right'], abs((v * along).sum(1)).max())
        worst['two'] = max(worst['two'], abs(P2 + np.eye(2)).max())
        worst['four'] = max(worst['four'], abs(P2 @ P2 - np.eye(2)).max())
    rows.append(dict(foam=f.name, seams=len(f.seams), **{k: float(x) for k, x in worst.items()}))
print('  %d seams of %d foams, both senses: half a turn to %.0e, its line at right angles to the seam to %.0e, two rounds -1 to %.0e, four rounds 1 to %.0e' % (
    sum(r['seams'] for r in rows), len(rows), *[max(r[k] for r in rows) for k in ('half', 'right', 'two', 'four')]))
res['rounds'] = rows

print('--- long waves on Kelvin\'s foam')
f = m.kelvin()


def bloch(k, sense):
    """The same hops for a wave with wave arrow k; one voxel to the box."""
    b = (f.area[:, None] * f.n * np.sin(f.r @ k)[:, None]).sum(0)
    return -sense * np.einsum('a,axy->xy', b, SX)


way = rng.normal(size=(400, 3))
way /= np.linalg.norm(way, axis=1)[:, None]
for size in (0.01, 0.1):
    sp, along = {1: [], -1: []}, {1: [], -1: []}
    for u in way:
        for sense in (1, -1):
            w, v = np.linalg.eigh(bloch(size * u, sense))
            sp[sense].append(w[1] / size)
            along[sense].append(np.real(np.einsum('x,axy,y->a', v[:, 1].conj(), SX, v[:, 1])) @ u)
    res[f'waves_{size}'] = {('one' if s == 1 else 'other'): dict(pace=[min(sp[s]), max(sp[s])], spin_along=[min(along[s]), max(along[s])]) for s in (1, -1)}
    print('  wave number %.2f: one sense runs at %.7f to %.7f with its spin %.6f to %.6f along its way; the other at %.7f to %.7f, %.6f to %.6f' % (
        size, min(sp[1]), max(sp[1]), min(along[1]), max(along[1]), min(sp[-1]), max(sp[-1]), min(along[-1]), max(along[-1])))

print('--- all places in the band where such a wave stands still at level nought, one sense')
B = 2 * np.pi * np.linalg.inv(f.cell).T
found = []
for k0 in rng.random((4000, 3)) @ B:
    k = k0.copy()
    for _ in range(60):
        s, c = np.sin(f.r @ k), np.cos(f.r @ k)
        b = (f.area[:, None] * f.n * s[:, None]).sum(0)
        M = np.einsum('w,wa,wb->ab', f.area * c, f.n, f.r)
        if abs(np.linalg.det(M)) < 1e-12:
            break
        step = np.linalg.solve(M, b)
        k -= step * min(1, 1.0 / (np.linalg.norm(step) + 1e-30))
        if np.linalg.norm(b) < 1e-13:
            break
    else:
        continue
    if np.linalg.norm(b) > 1e-11:
        continue
    fr = (k @ np.linalg.inv(B)) % 1
    if not any(np.linalg.norm((fr - g + 0.5) % 1 - 0.5) < 1e-5 for g, _ in found):
        found.append((fr, int(np.sign(np.linalg.det(np.einsum('w,wa,wb->ab', f.area * np.cos(f.r @ k), f.n, f.r))))))
plus = sum(1 for _, s in found if s > 0)
res['places'] = dict(all=len(found), one=plus, other=len(found) - plus)
print('  %d places, %d with one hand and %d with the other: known, a half never comes alone on a net; section 9UB pays for that with its second tie' % (len(found), plus, len(found) - plus))

print('--- turning a seam itself by one whole turn, end over end or about its own line')
print('  its three phases are numbers without a facing, so they come back as they were: nothing turns over (by head)')
m.save('halves', res)
