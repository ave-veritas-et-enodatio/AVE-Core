"""Q980: the rule with 8 equal wires, run forward smoothly.  Which ties past the neighbors does it need, for a plain wave (light obeys the same formula) and for an electron's halves?
The other thread's figures: /mnt/project-files/key-framings/next-beat/runs_without_ticks.py.  Here on a finer grid, by a second formula for the plain wave, and for the halves as a table."""
import itertools
import numpy as np
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
shells = ((1, 0, 0), (1, 1, 0), (2, 0, 0), (1, 1, 1), (2, 1, 0), (3, 0, 0))

def ties(E2, scale): T = np.fft.ifftn(E2).real; return np.array([T[n]/T[1, 0, 0] for n in shells]), T

if __name__ == '__main__':
    out = {}
    for N in (48, 96):
        k = 2*np.pi*np.fft.fftfreq(N); c, s = np.cos(k), np.sin(k); C = [c[:, None, None], c[None, :, None], c[None, None, :]]; S = [s[:, None, None], s[None, :, None], s[None, None, :]]; m = sum(1 - a for a in C); s2 = sum(b*b for b in S)
        plain = np.arccosh(1 + m)**2; half = np.arccosh(1 + (s2 + m*m)/(2*(1 + m)))**2; second = (2*np.arcsinh(np.sqrt(m/2)))**2
        out[N] = [ties(q, 1)[0] for q in (plain, half, second)]
    print("ties past the neighbors, as a share of a neighbor's, for the wave's rate squared; grid of 96 (48 agrees to", f"{max(np.abs(a - b).max() for a, b in zip(out[48], out[96])):.0e})")
    print("   steps          " + "  ".join(f"{str(n):>10s}" for n in shells))
    for name, v in zip(("plain wave, light", "electron's halves", "plain, second formula"), out[96]): print(f"   {name:22s}" + "  ".join(f"{x:+10.4f}" for x in v))
    p, h = out[96][:2]; print("   halves over plain:    " + "  ".join(f"{a/b:10.2f}" for a, b in zip(h[1:4], p[1:4])), " for (1,1,0), (2,0,0), (1,1,1)")
    # the halves' own rate as a table sigma . v(k): first and second step along an axis and past it
    N = 96; k = 2*np.pi*np.fft.fftfreq(N); K = np.stack(np.meshgrid(k, k, k, indexing='ij')); s = np.sin(K); m = (1 - np.cos(K)).sum(0); s2 = (s*s).sum(0); E = np.arccosh(1 + (s2 + m*m)/(2*(1 + m)))
    # long waves: top speeds with ties cut off at a distance
    for name, q in (("plain wave", np.arccosh(1 + m)**2), ("electron's halves", E**2)):
        T = np.fft.ifftn(q).real; r = np.minimum(np.arange(N), N - np.arange(N)); R = np.maximum(np.maximum(r[:, None, None], r[None, :, None]), r[None, None, :]); x = np.where(np.arange(N) <= N//2, np.arange(N), np.arange(N) - N)[:, None, None]; row = [np.sqrt(-(T*x*x*(R <= cut)).sum()/2) for cut in (1, 2, 3, 5)]; print(f"   {name}: top speed with ties up to 1, 2, 3, 5 steps along each axis: " + ", ".join(f"{v:.4f}" for v in row))
    w = 5 + 24**.5; print(f"\nin ticks, with neighbors only: V(next) = sum of six neighbors - 4 V(now) - V(before); the shortest wave grows {w:.3f} times a tick; with 24 equal wires:")
    # 24 wires: x = cosh(E/2): 4 x^2 + 16 x cx cy cz - 2 + 2 sum cos k_i - 24 = 0 (k_i the wave number along each axis, half steps for the middle voxels)
    g = np.linspace(-np.pi, np.pi, 41); worst = 0; low = 9
    for a in itertools.product(g, repeat=3):
        cc = np.prod(np.cos(np.array(a)/2)); r = np.roots([4, 16*cc, -26 + 2*np.cos(a).sum()]); low = min(low, r.max()); worst = max(worst, np.abs(r).max())
    print(f"   one step is half a beat: largest cosh(E/2) in size {worst:.3f}, so {(worst + np.sqrt(worst**2 - 1)):.2f} times a half beat, {(worst + np.sqrt(worst**2 - 1))**2:.0f} times a beat; as a sum all levels are real, cosh(E/2) from {low:.6f} up")
