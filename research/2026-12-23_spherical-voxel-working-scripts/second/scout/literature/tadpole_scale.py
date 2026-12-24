# Scale estimate only: mean-square link angle of free light on a simple cubic net (Hamiltonian form),
# <theta^2> = (g^2/3) * I1,  I1 = int_BZ d^3k/(2pi)^3  1/|khat|,  khat_i = 2 sin(k_i/2),  g^2 = 4 pi alpha.
import numpy as np
from math import pi, sqrt, exp, tanh
alpha = 1/137.035999177
def I(power, N):
    k = (np.arange(N)+0.5)*2*pi/N - pi      # midpoint grid, avoids k=0
    s = 4*np.sin(k/2)**2
    S = s[:,None,None]+s[None,:,None]+s[None,None,:]
    return np.mean(S**(-power/2))
vals = {}
for N in (48, 96, 192):
    vals[N] = (I(1,N), I(2,N))
    print(N, "I1 =", vals[N][0], " Watson-type I2 =", vals[N][1])
# Richardson for I1 (error ~ 1/N^2 for 1/k singularity in 3D midpoint) 
I1 = vals[192][0] + (vals[192][0]-vals[96][0])/3
I2 = vals[192][1] + (vals[192][1]-vals[96][1])   # error ~1/N for 1/k^2
print("I1 extrapolated ~", I1, "  I2 extrapolated ~", I2, "(known 0.2527)")
th2 = 4*pi*alpha/3*I1
print("<theta^2> per link =", th2, " mean link u0 =", exp(-th2/2))
for n in (1,2,3):
    r = tanh(n*th2/4)
    print("n-link pattern, n =", n, ": light/heavy =", r, " heavy/light =", 1/r)
print("n*I1 needed for 206.768:", 3/(pi*alpha*206.7682827), " for 210.5:", 3/(pi*alpha*210.5))
