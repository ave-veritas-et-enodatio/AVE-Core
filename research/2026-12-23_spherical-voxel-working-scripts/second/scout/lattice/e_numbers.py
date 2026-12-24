import numpy as np
alpha = 1 / 137.035999
Rmu, Rtau = 206.7682827, 3477.2
print("R_mu*alpha =", Rmu * alpha, " 1/(R_mu alpha) =", 1 / (Rmu * alpha))
print("R_tau*alpha =", Rtau * alpha, " R_tau*alpha^2 =", Rtau * alpha ** 2, " tau/mu =", Rtau / Rmu, " (tau/mu)*alpha =", Rtau / Rmu * alpha, " 1/((tau/mu) alpha) =", Rmu / Rtau / alpha)
print("dial for two copies m0 +- m1: m1/m0 =", (Rmu - 1) / (Rmu + 1), " 2/R =", 2 / Rmu, " in units of alpha:", 2 / Rmu / alpha)
g = 3 * alpha / (2 * np.pi)
print("3 alpha/(2 pi) =", g, " ln R_mu =", np.log(Rmu), " product =", g * np.log(Rmu))
print("ratio of links at the grain that gives 206.768 for the weights (leading log): first order", Rmu / (1 - g * np.log(Rmu)), " resummed R^(1+g) =", Rmu ** (1 + g))
print("same for the tau:", Rtau / (1 - g * np.log(Rtau)), Rtau ** (1 + g))
print("a law giving exactly 206.768 for the links would give for the weights:", Rmu * (1 - g * np.log(Rmu)), " i.e.", -100 * g * np.log(Rmu), "per cent")
# size of light's own correction to one link from the grain
for lam_over_m in (7.7e14, 1e17, 1e20):
    print(f"grain/electron length ratio {lam_over_m:.1e}: (3 alpha/4 pi) ln(Lambda^2/m^2) = {3*alpha/(4*np.pi)*2*np.log(lam_over_m):.4f}")
# Koide form: sqrt(m_k) = A (1 + rho cos(theta + 2 pi k/3))
m = np.array([1.0, Rmu, Rtau]); s = np.sqrt(m)
A = s.mean(); rho = np.sqrt(2 * ((s - A) ** 2).sum() / 3) / A
Q = m.sum() / s.sum() ** 2
c = (s / A - 1) / rho
th = np.arccos(np.clip(c, -1, 1))
print("Koide Q =", Q, " rho =", rho, " rho^2/2 =", rho ** 2 / 2, " angles (rad):", th, " theta(tau) =", th[2], " 2/9 =", 2 / 9)
# linear form m_k = a(1 + rho cos(...))
a = m.mean(); rl = np.sqrt(2 * ((m - a) ** 2).sum() / 3) / a
print("linear form: rho =", rl)
# relation e = c alpha (mu + tau)
print("m_e/(m_mu+m_tau)/alpha =", 1 / (Rmu + Rtau) / alpha)
print("muon to e gamma: alpha m_mu c^2/hbar =", alpha * 105.6583755 / 6.582119569e-22, "/s ; limit rate =", 1.5e-13 / 2.1969811e-6, " ratio", 1.5e-13 / 2.1969811e-6 / (alpha * 105.6583755 / 6.582119569e-22))
# zone-edge photon exchange as a decay interaction: G ~ 4 pi alpha d^2, d <= 5e-28 m
hbarc = 1.973269804e-16  # GeV m
Lam = hbarc / 5e-28
print("grain energy at the bound (GeV):", Lam, " 4 pi alpha / Lam^2 =", 4 * np.pi * alpha / Lam ** 2, "GeV^-2 against G_F = 1.166e-5; ratio", 4 * np.pi * alpha / Lam ** 2 / 1.166e-5)
