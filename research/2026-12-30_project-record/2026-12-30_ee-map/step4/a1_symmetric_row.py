"""AFTER THE FREEZE (2026-12-30): a row that is the same from both ends, with its one link on the bias in the middle. Which root does it give, and how does it answer the bias? Also: how even does the W's grip have to be?"""
import numpy as np, math
def row(n, r, B, M=1.):      # left halves L0..Ln, R1..Rn on the near side, mirrored on the far side; one link B between Ln (near, last) and the far side's last
    N = 2*n+1                # lefts: L0..Ln, l1..ln ; rights: R1..Rn, r0..rn
    m = np.zeros((N, N)); L = lambda i: i; l = lambda i: n+i; R = lambda i: i-1; rr = lambda i: n+i
    for i in range(1, n+1): m[L(i-1), R(i)] = r*M; m[L(i), R(i)] = M; m[l(i), rr(i-1)] = r*M; m[l(i), rr(i)] = M
    m[L(n), rr(n)] = B; return m
print('stages a side, tie per stage | lightest weight, B x (r^n)^2 | share at the middle / r^n | per cent for 1 % of bias | sum of all pulls')
for n, r, B in ((3, .3, .01), (5, .5623, .01), (5, .5623, .1), (8, .4, .01)):
    m = row(n, r, B); U, s, V = np.linalg.svd(m); s1 = np.linalg.svd(row(n, r, B*1.0001), compute_uv=False); p = np.log(s1/s)/math.log(1.0001); mid = abs(U[n, -1])
    print('   %d a side, %.1f dB: %.4e, %.4e; with the norm of the halves %.4e | %.4f | %.5f | %.5f' % (n, 20*math.log10(r), s[-1], B*r**(2*n), B*r**(2*n)*(1-r*r)/(1-r**(2*n+2)), mid/r**n, p[-1], p.sum()))
v = 174104.; print('half barriers, dB on each side of the bias link (link 1): ' + ', '.join('%s %.2f' % (k, 10*math.log10(v/m)) for k, m in (('electron', .51099895), ('muon', 105.6583755), ('tau', 1776.93))))
a = np.sqrt(np.array([.51099895, 105.6583755, 1776.93])/v); print('   the ring in these words: the three half barriers let through %s; common part over ripple %.5f' % (np.round(a, 5), a.sum()**2/3/((a**2).sum()-a.sum()**2/3)))
print('THE W\'S EVEN GRIP. If its line touches only the first d stages of a 5 dB row it holds this share of the left half: ' + ', '.join('%d: %.4f' % (d, 1-10**(-.5*d)) for d in range(1, 9)))
print('   so for a grip that is even to 1 part in 1,000 its line has to reach %d stages deep, or the first stages of all rows are alike to %.3f dB' % (math.ceil(math.log10(1000)/.5), 20*math.log10(1+.001*(1-10**-.5)/2/10**-.5)))
