"""How well does the electron's row of waves have to be tuned, and which numbers of waves serve?
Own method, unlike the check's: the levels are counted (how many lie under a trial level, by Sylvester's law of
inertia on a chain of 2 x 2 blocks, 70 digits) and the trial level is halved in, so no table is ever inverted.

A piece has n waves. Each wave has a right and a left half; m ties the two halves of one wave (nought in the row
that was put in). From wave to wave the steps are A = 0.6327 and B = 0.2582 beats. The two pieces meet at a joint
where both steps are 174.1 GeV. One beat is hbar c / d with d = 3.5e-29 m."""
from decimal import Decimal as D, getcontext
getcontext().prec = 70
BEAT = D('1.973269804e-16') / D('3.5e-29')                # GeV
A, B, J = D('0.6327'), D('0.2582'), D('174.1') / BEAT

def under(E, n1, n2, m, ja, jb):
    """how many levels lie under E, less the N that lie under nought"""
    N, neg = n1 + n2, 0
    p = q = -E; r = m                                     # block [[p, r], [r, q]] of wave 1
    for i in range(N):
        det = p * q - r * r
        neg += 1 if det < 0 else (2 if p < 0 else 0)
        if i == N - 1: break
        a, b = (ja, jb) if i == n1 - 1 else (A, B)        # R_i to L_i+1: a;  L_i to R_i+1: b
        ip, iq, ir = q / det, p / det, -r / det           # inverse of the block
        # what is left of the next block once wave i is taken out: C^T D^-1 C, C = [[0, a], [b, 0]] on (R_i, L_i) x (R_i+1, L_i+1)
        p, q, r = -E - b * b * iq, -E - a * a * ip, m - a * b * ir
    return neg - N

def level(k, n1, n2, m, ja=None, jb=None):
    ja, jb = ja or J, jb or J
    lo, hi = D(-45), D(1)                                 # powers of ten of a beat
    for _ in range(44):
        mid = (lo + hi) / 2
        if under(D(10) ** mid, n1, n2, m, ja, jb) >= k: hi = mid
        else: lo = mid
    return D(10) ** hi * BEAT

TINY = D('1e-60')
def show(n1, n2, m):
    e, p = level(1, n1, n2, D(m) + TINY), level(2, n1, n2, D(m) + TINY)
    print(f"{n1:3d} + {n2:<3d} own tie {float(m):8.1e} beats: electron {float(e)*1e3:10.4g} MeV, next {float(p):10.4g} GeV", flush=True)

if __name__ == "__main__":
    for pair in ((15, 15), (13, 15), (13, 13), (14, 14), (15, 17)): show(*pair, '0')
    print()
    for m in ('1e-12', '3e-12', '4e-12', '1e-11', '1e-6', '0.04'): show(15, 15, m)
    print()
    for n in (60, 64, 66, 68):
        for m in ('0', '0.01', '0.04'): show(n, n, m)
    print()
    print("steps twice as far apart (B = 0.1291), so that a wave isolates by 6.9 dB and not by 3.9:")
    B = D('0.1291')
    for n in (9, 30, 34, 37, 38):
        for m in ('0', '0.04'): show(n, n, m)

def under_without(E, n1, n2, m, ja, jb):
    """the same count with the two partners taken out: the right half of the last wave before the cut, and the left half of the first one after it
    (each is held to its own piece only by the weak step, so that is where a wave of level nought sits)"""
    N, neg = n1 + n2, 0
    far = D(5)                                            # a half that is taken out sits alone at 5 beats, over every level asked for
    on = lambda i: (D(0) if i == n1 - 1 else D(1), D(0) if i == n1 else D(1))      # (right, left) of wave i still there?
    r0, l0 = on(0)
    p = (-E if r0 else far); q = (-E if l0 else far); r = m * r0 * l0
    for i in range(N):
        det = p * q - r * r
        neg += 1 if det < 0 else (2 if p < 0 else 0)
        if i == N - 1: break
        (r1, l1), (r2, l2) = on(i), on(i + 1)
        a, b = (ja, jb) if i == n1 - 1 else (A, B)
        a, b = a * r1 * l2, b * l1 * r2                   # R_i to L_i+1: a;  L_i to R_i+1: b
        ip, iq, ir = q / det, p / det, -r / det
        p, q, r = (-E if r2 else far) - b * b * iq, (-E if l2 else far) - a * a * ip, m * r2 * l2 - a * b * ir
    return neg - (N - 1)

def without(n1, n2, m):
    lo, hi = D(-45), D(1)
    for _ in range(44):
        mid = (lo + hi) / 2
        if under_without(D(10) ** mid, n1, n2, D(m) + TINY, J, J) >= 1: hi = mid
        else: lo = mid
    return float(D(10) ** hi * BEAT) * 1e3

if __name__ == "__main__":
    B = D('0.2582')
    print("\nthe two partners taken out, electron in MeV at own ties of 0, 0.01, 0.04, 0.1 beats:")
    for pair in ((13, 13), (13, 15), (14, 14), (15, 15), (16, 16)):
        print(f"{pair[0]:3d} + {pair[1]:<3d}", "  ".join(f"{without(*pair, m):10.4g}" for m in ('0', '0.01', '0.04', '0.1')), flush=True)
