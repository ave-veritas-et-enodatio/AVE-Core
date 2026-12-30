"""Which test sees which fault on Kelvin's foam: T9's light half, the held-unit voltage, and light's lag (new)."""
import sys, numpy as np, copy, io, contextlib
sys.path.insert(0, 'bench'); import nets_copy as nets
with contextlib.redirect_stdout(io.StringIO()):
    from bench_try import broken, held
    from lag_on_bench import lags, ex, step, six
net = nets.kelvin(); base = held(net, (4, 8, 16))[0]
def wrong(r):
    n = copy.deepcopy(net); n.C = np.where(six, r, 1.); n.C = n.C/(np.trace(nets.field_strength(n))/3); return n
cases = [('nothing', net)]+[(w, broken(net, w)) for w in ('one capacitor doubled', 'capacitor as area, not area over gap', 'a link wired to the wrong part')]+[('links 2 to 1 in place of 3 to 1, right strength per meter', wrong(2.)), ('all links alike, right strength per meter', wrong(1.))]
b = copy.deepcopy(net); b.L = b.L.copy(); b.L[0] *= 2; cases.append(('one coil of 192 doubled', b))
print(f'{"fault":58s} T9 light: pace, spread      held voltage   light\'s lag, worst of three directions')
for name, n in cases:
    l = nets.light(n); w = []
    for d, e in ex['3:1'].items(): c2, a = lags(n, step, d); w += [p/q-1 for p, q in zip(sorted(a), sorted(e))]
    print(f'{name:58s} {l["pace"]:.6f}, {l["spread"]:.1e}         {held(n, (4, 8, 16))[0]/base-1:+.2e}      {100*max(w, key=abs):+.2f} percent')
