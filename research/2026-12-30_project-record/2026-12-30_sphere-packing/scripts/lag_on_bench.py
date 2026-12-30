"""Light's lag on the sweep's own Kelvin foam (my copy of its bench), against the exact fractions of light_exact.py. Then the same with faults."""
import sys, numpy as np, copy
sys.path.insert(0, 'bench'); import nets_copy as nets
def lags(net, step, d, h=.12):
    u = np.array(d, float); u /= np.linalg.norm(u); x = np.array([1, 2, 4, 8])*h*h; f = []
    for q in x:
        w = nets.modes(net, np.sqrt(q)/step*u)**2; w = np.sort(w)[net.n-1+0:]; w = w[w > 1e-6][:2]; f.append(w*step**2/q)
    f = np.array(f); p = [np.polyfit(x, f[:, j], 3) for j in (0, 1)]; return [p[j][3]/step**2 for j in (0, 1)], [-p[j][2]/p[j][3] for j in (0, 1)]
net = nets.kelvin(); step = (net.volume)**(1/3)/2                      # box of 2 steps
six = np.isclose(np.linalg.norm(net.vec, axis=1), step*3**.5/2, atol=1e-4)
print('links through six-sided walls', six.sum(), 'through squares', (~six).sum(), ' strength ratio on the bench', net.C[six].mean()/net.C[~six].mean())
ex = {'3:1': {(1, 0, 0): (5/384, 5/384), (1, 1, 0): (5/384, 7/384), (1, 1, 1): (19/1152, 19/1152)}, '2:1': {k: (1/72, 1/72) for k in ((1, 0, 0), (1, 1, 0), (1, 1, 1))}}
two = copy.deepcopy(net); two.C = np.where(six, 2., 1.)*net.C[~six].mean()
for name, n in (('3:1', net), ('2:1', two)):
    for d, e in ex[name].items():
        c2, l = lags(n, step, d); print(name, d, 'pace', [f'{q**.5:.6f}' for q in c2], 'lag', [f'{q:.6f}' for q in l], 'exact', [f'{q:.6f}' for q in e])
# faults
def show(name, n):
    worst = 0
    for d, e in ex['3:1'].items(): c2, l = lags(n, step, d); worst = max(worst, *[abs(a/b-1) for a, b in zip(sorted(l), sorted(e))])
    r = nets.light(n); print(f'fault: {name}: worst lag off by {100*worst:.1f} percent;  T9 light: pace {r["pace"]:.6f}, spread {r["spread"]:.1e}, idle {r["idle"]:.1e}')
show('none', net)
b = copy.deepcopy(net); b.C = b.C.copy(); b.C[0] *= 2; show('one capacitor of 112 doubled', b)
b = copy.deepcopy(net); b.L = b.L.copy(); b.L[0] *= 2; show('one coil of 192 doubled', b)
b = copy.deepcopy(net); b.C = np.where(six, net.C[six].mean()*1.5/3*2, net.C[~six].mean()); s = np.trace(nets.field_strength(b))/3; b.C /= s; show('hexagon and square links in the wrong ratio (3 becomes 3 again if right): ratio %.2f, light at the right pace' % (b.C[six].mean()/b.C[~six].mean()), b)
b = copy.deepcopy(net); w = np.where(six, 2., 1.)*net.C[~six].mean(); b.C = w; b.C = b.C/(np.trace(nets.field_strength(b))/3); show('ratio 2 in place of 3, strength per meter kept at 1', b)
