"""Static sums on simple cubic: zero-point spread of one contact's angle and the correlation of the two
contacts of an L-shaped path (light's transverse zero-point motion only; mean-contact estimate)."""
import numpy as np
alpha = 7.2973525693e-3
for n in (120, 240, 360):
    q = (np.arange(n)+0.5)/n*2*np.pi - np.pi
    s2 = np.sin(q/2)**2
    W = 0.0; C = 0.0; S = 0.0
    for a in s2:                       # a: x-direction
        w2 = 4*(a + s2[:, None] + s2[None, :])
        w = np.sqrt(w2)
        W += np.sum(1/w)
        C += np.sum(2*s2[:, None]*s2[None, :]/w**3)             # <theta_y theta_z>/g^2 for the corner
        S += np.sum((1-4*s2[:, None]/w2)/(2*w))                 # <theta_y^2>/g^2 directly
    W /= n**3; C /= n**3; S /= n**3
    print(f"n={n}: W={W:.5f}  <theta^2>/g^2 = {S:.5f} (W/3 = {W/3:.5f})  corner correlation/g^2 = {C:.5f}  ratio corner/self = {C/S:.4f}")
g2 = 4*np.pi*alpha
var1 = 2*S*g2; var2 = (2*S+2*C)*g2
print("two-contact path, contacts taken independent: hop reduced by", var1/2, " -> bare ratio heavy/light =", 2/(var1/2), " dressed x(1-0.0186):", 2/(var1/2)*(1-0.0186))
print("two-contact path, with the corner correlation: hop reduced by", var2/2, " -> bare ratio heavy/light =", 2/(var2/2), " dressed:", 2/(var2/2)*(1-0.0186))
print("needed reduction for bare 210.68:", 2/210.68, " in units of alpha:", 2/210.68/alpha)
