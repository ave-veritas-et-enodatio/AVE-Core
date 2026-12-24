from math import log, pi, sqrt
alpha = 1/137.035999177
me, mmu, mtau = 0.51099895069, 105.6583755, 1776.86
hbarc = 197.3269804e-15  # MeV m
for d in (5e-28, 5e-29, 1.6e-35):
    Lam = hbarc/d
    inv = 1/alpha
    out = []
    for m in (me, mmu, mtau):
        inv -= (2/(3*pi))*(log(Lam/m) - 5/6)
        out.append(inv)
    print("d =", d, "m: 1/alpha at the grain with e only, e+mu, e+mu+tau:", [round(x,2) for x in out],
          " shift per decade of d per copy:", round(2/(3*pi)*log(10),3))
    print("    per cent change of alpha:", [round(100*(137.036/x-1),1) for x in out])
# magnetic-moment field energy outside radius a, and Dirac pole at the electron's length (for the Nambu kind)
print("pole coupling 1/(4 alpha) =", 1/(4*alpha), " pole field energy outside the electron's length, in m_e:", 1/(8*alpha))
print("non-relativistic orbit coefficient 2/alpha^2 =", 2/alpha**2)
print("critical coupling pi/3 over alpha:", (pi/3)/alpha)
print("geometric mean of electron and grain (GeV):", sqrt(me*hbarc/5e-28)/1e3, " z/M =", sqrt(me/(hbarc/5e-28)))
print("Barr-Zee N for sin^2 = 0.2312:", (1/206.7682827)/(alpha/(pi*0.2312)))
