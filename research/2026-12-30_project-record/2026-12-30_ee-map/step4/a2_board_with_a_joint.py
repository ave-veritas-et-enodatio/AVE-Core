"""AFTER THE FREEZE (2026-12-30): one hand only, the simplest board of parts. Two slabs in the depth: the W's line runs in the near one, not in the far one, and one link on the bias joins them.
Each slab is made of whole pairs (nobody types in a half that's left over), so each slab brings a half at BOTH of its ends. What does the joint do to the electron and to the Higgs's double flash?"""
import numpy as np, math
def slab(n, r, M=1.):     # n left halves, n right halves; R_i - L_i tied by r M, R_i - L_{i+1} by M : one left half stays at the start, one right half at the end
    m = np.zeros((n, n))
    for i in range(n):
        m[i, i] = r*M                      # rows R_i, columns L_i
        if i+1 < n: m[i, i+1] = M
    return m
def board(n, r, B): m = np.zeros((2*n, 2*n)); m[:n, :n] = slab(n, r); m[n:, n:] = slab(n, r); m[n-1, n] = B; return m   # the joint: near slab's last right half with far slab's first left half
def pulls(f, *a):
    n, r, B = a; s = np.linalg.svd(f(n, r, B), compute_uv=False); t = np.linalg.svd(f(n, r, B*1.0001), compute_uv=False); return s, np.log(t/s)/math.log(1.0001)
W, top = -8.332, 1.835
print('stages a slab, dB a stage, bias link | light weight, its pull | the joint\'s pair: weight, its pull | sum of the heavy pulls | the double flash')
for n, r, B in ((8, .5623, .05), (8, .5623, .01), (12, .5623, .01), (8, .4, .01)):
    s, p = pulls(board, n, r, B); x = p[:-1].sum(); fl = ((W+top+4/3*x)/(W+top))**2; print('   %2d, %.1f, %.2f | %.3e, %+.4f | %.4f (%.2f of the bias link), %+.4f | %+.4f | %.3f of its rate' % (n, 20*math.log10(r), B, s[-1], p[-1], s[-2], s[-2]/B, p[-2], x, fl))
print('   read: 1.10 +- 0.06, so this board is %.1f uncertainties off. And the joint\'s pair, charged and gripped by the W, would weigh at most a few times 174 GeV' % ((1.10-((W+top+4/3)/(W+top))**2)/.06))
print('   the light one\'s pull is -1: its weight would FALL when the bias rises. Rates give only the size of a pull, so that alone wouldn\'t strike it; the flash does')
