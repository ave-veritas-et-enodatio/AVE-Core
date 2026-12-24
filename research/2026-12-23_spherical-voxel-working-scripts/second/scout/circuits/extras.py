import numpy as np, itertools
alpha = 7.2973525693e-3; R_mu = 206.7682830; R_tau = 3477.23
k = 3*alpha/(2*np.pi)
def Q(rm, rt): return (1+rm+rt)/(1+np.sqrt(rm)+np.sqrt(rt))**2
b_mu = R_mu/(1-k*np.log(R_mu)); b_tau = R_tau/(1-k*np.log(R_tau))
print("Koide Q, rest rates:", Q(R_mu, R_tau), "  Q - 2/3 =", Q(R_mu, R_tau)-2/3)
print("Koide Q, links at a common level (leading log):", Q(b_mu, b_tau), "  Q - 2/3 =", Q(b_mu, b_tau)-2/3, " relative", (Q(b_mu, b_tau)-2/3)/(2/3))
# tau mass error 0.12 MeV -> Q error
print("Q with tau +/- 0.12 MeV:", Q(R_mu, (1776.86+0.12)/0.51099895), Q(R_mu, (1776.86-0.12)/0.51099895))
# pure-geometry examples on simple cubic: seats on face-diagonal pairs in one, two, three planes
print("one plane: rates 0 and 1 (computed in sc_reciprocity.py)")
print("two planes: (2+sqrt2)/(2-sqrt2) =", (2+np.sqrt(2))/(2-np.sqrt(2)), " three planes: (3+sqrt3)/(3-sqrt3) =", (3+np.sqrt(3))/(3-np.sqrt(3)))
# check those with the actual matrices
sites = list(itertools.product((0, 1), repeat=3)); idx = {s: i for i, s in enumerate(sites)}
def eta(mu, r):
    x, y, z = r; return (1, (-1)**x, (-1)**(x+y))[mu]
def nb(r, mu):
    r = list(r); r[mu] ^= 1; return tuple(r)
A = []
for mu in range(3):
    M = np.zeros((8, 8), complex)
    for r in sites: M[idx[r], idx[nb(r, mu)]] = -2*eta(mu, r)
    A.append(M)
def is_clean(M): return all(np.allclose(M@a+a@M, 0, atol=1e-9) for a in A)
k0 = np.array([np.pi/2]*3)
found = {}
for plane in range(3):
    flip = [1, 1, 1]; flip[plane] = 0
    pairs, seen = [], set()
    for r in sites:
        if r in seen: continue
        rp = tuple(a ^ f for a, f in zip(r, flip)); seen.add(r); seen.add(rp); pairs.append((r, rp))
    found[plane] = []
    for ss in itertools.product((1, -1), repeat=4):
        for sg in itertools.product((1j, -1j), repeat=4):
            M = np.zeros((8, 8), complex)
            for (r, rp), s_, g_ in zip(pairs, ss, sg):
                d = np.array(rp)-np.array(r); ph = np.exp(1j*k0@d); i, j = idx[r], idx[rp]
                M[i, i] += s_/2; M[j, j] += s_/2; M[i, j] += s_*g_*ph/2; M[j, i] += np.conj(s_*g_*ph)/2
            if is_clean(M): found[plane].append(M)
ratios2, ratios3 = set(), set()
for M0 in found[0]:
    for M1 in found[1]:
        e = np.sort(np.abs(np.linalg.eigvalsh(M0+M1))); ratios2.add(round(e[-1]/max(e[0], 1e-12), 4))
        for M2 in found[2]:
            e = np.sort(np.abs(np.linalg.eigvalsh(M0+M1+M2))); ratios3.add(round(e[-1]/max(e[0], 1e-12), 4))
print("seats in two planes, ratios of the two copies' rates found:", sorted(ratios2))
print("seats in three planes, ratios found:", sorted(ratios3))
# reach of one-whole-number forms: chance of landing inside +/-0.23 %
for f, name in ((1/alpha, "N/alpha"), (1/(2*alpha), "N/(2 alpha)"), (np.sqrt(1/(2*alpha)), "N*sqrt(1/(2 alpha))"), (1.0, "N")):
    N = round(R_mu/f) or 1
    print(f"{name}: nearest N={N}: {N*f:.3f} miss {100*(N*f/R_mu-1):+.3f}%  ; chance a random target is hit within 0.23%: {min(1, 2*0.0023*R_mu/f):.2f}")
