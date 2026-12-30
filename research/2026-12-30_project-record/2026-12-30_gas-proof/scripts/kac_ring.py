"""S4. Kac's ring, a textbook toy. N places in a ring, a ball on each, black or white. Marks sit between some places. At each tick every ball
moves one place on, and changes color if it passes a mark. The rule runs backwards exactly, nothing is lost. If balls and marks know nothing of
each other, the surplus of white falls as (1-2m)^t. That is a one-way law. After two rounds every ball is back in its own color."""
import numpy as np
rng = np.random.default_rng(7); N = 100000; m = 0.05; marks = np.where(rng.random(N) < m, -1, 1); b = np.ones(N, int)
def tick(b): return np.roll(b*marks, 1)
def back(b): return np.roll(b, -1)*marks
mm = np.mean(marks == -1); x = b.copy(); out = []
for t in range(61):
    if t in (0, 5, 10, 20, 30, 60): print("t %3d   surplus of white %.4f   the law (1-2m)^t %.4f" % (t, x.mean(), (1 - 2*mm)**t))
    x = tick(x)
y = b.copy()
for t in range(60): y = tick(y)
for t in range(60): y = back(y)
print("60 ticks on, 60 ticks back: surplus %.4f, every ball in its old color: %s" % (y.mean(), bool(np.all(y == b))))
n = 2000; mk = np.where(rng.random(n) < m, -1, 1); z = np.ones(n, int)
for t in range(1, 2*n + 1):
    z = np.roll(z*mk, 1)
    if t in (n//2, n, 3*n//2, 2*n - 20, 2*n): print("ring of %d, tick %5d: surplus %+.4f, the law %.1e" % (n, t, z.mean(), (1 - 2*np.mean(mk == -1))**t))
# Added after the first run (2026-12-30, 15:55 UTC), when 1612.03722 turned up: from the same tidy start, run the other way. No expectation was fixed for it before.
w = b.copy(); line = []
for t in range(1, 31):
    w = back(w)
    if t in (5, 10, 20, 30): line.append("t -%d: %.4f (law %.4f)" % (t, w.mean(), (1 - 2*mm)**t))
print("same start, run the other way: surplus " + ", ".join(line) + ". It fades on both sides of the start")
