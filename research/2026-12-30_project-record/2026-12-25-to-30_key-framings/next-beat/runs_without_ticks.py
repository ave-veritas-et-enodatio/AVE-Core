"""Can "a voxel holds on to its last beat exactly as firmly as to a neighbor" run forward as a circuit?
Not in ticks (register_or_reflection.py, part C). But as an LC net that runs on smoothly, with weak ties
past the neighbors? Worked for a plain wave; light on the four-direction grid obeys the same formula,
cosh E = 1 + sum(1 - cos k). Also: do an electron's halves get the same top speed under the same rule?"""
import math, itertools
import numpy as np
N = 64
kk = 2*np.pi*np.fft.fftfreq(N)
c = 1 - np.cos(kk)
x = c[:, None, None] + c[None, :, None] + c[None, None, :]
E2 = np.arccosh(1 + x)**2
T = np.fft.ifftn(E2).real
t1 = -T[1, 0, 0]
print("ties, first neighbor = 1:")
shell = {}
for n in itertools.product(range(0, 6), repeat=3):
    if n == tuple(sorted(n, reverse=True)) and sum(n) > 0:
        shell[n] = -T[n] / t1
for n, v in sorted(shell.items(), key=lambda p: -abs(p[1]))[:9]:
    mult = len({tuple(s*a for s, a in zip(sg, p)) for p in itertools.permutations(n) for sg in itertools.product((1, -1), repeat=3)})
    print("  ", n, f"{v:+.5f}", "how many:", mult)
def freq2(k, keep):
    s = 0.0
    for n, v in shell.items():
        if max(n) <= keep:
            for m in {tuple(s_*a for s_, a in zip(sg, p)) for p in itertools.permutations(n) for sg in itertools.product((1, -1), repeat=3)}:
                s += v*t1*(1 - math.cos(np.dot(k, m)))
    return s
for keep in (1, 2, 3, 5):
    row = []
    for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
        k = 1e-2*np.array(d)/np.linalg.norm(d)
        row.append(math.sqrt(freq2(k, keep))/1e-2)
    # is every wave stable (real frequency)?
    low = min(freq2(np.array(q), keep) for q in itertools.product((0.4, 1.3, 2.2, math.pi), repeat=3))
    print(f"ties up to {keep} steps along each axis: top speed {row[0]:.4f} {row[1]:.4f} {row[2]:.4f} of light's, all waves stable: {low > 0}")
print("the same rule for an electron's two halves (weightless, Wilson's way on four equal directions):")
for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
    k = 1e-2*np.array(d)/np.linalg.norm(d)
    s2 = sum(math.sin(q)**2 for q in k); m = sum(1-math.cos(q) for q in k)
    print("  ", d, "top speed", round(math.acosh(1 + (s2+m*m)/(2*(1+m)))/1e-2, 5))
