"""Figures for the note comparing an outside report on equations of motion with the branch.

Static arithmetic only: no time stepping, no engine, no corpus driver.
Usage: report_figures.py <out json>

Part 1. The report's field ceilings, recomputed, and held against two published bounds.
Part 2. For five nonlinear laws of the two stores, the ratio in which a strong steady
        field slows the two sideways waves (the split). Units eps0 = mu0 = c = 1.
"""
import sys, json
import numpy as np
import mpmath as mp
from scipy.linalg import eig

out = {}

# ---------- Part 1: sizes ----------
e, eps0, hbar, c, me = 1.602176634e-19, 8.8541878128e-12, 1.054571817e-34, 299792458.0, 9.1093837015e-31
me_GeV = 0.51099895e-3
alpha = e**2 / (4 * np.pi * eps0 * hbar * c)
r_e = e**2 / (4 * np.pi * eps0 * me * c**2)                  # classical electron radius
E_S = me**2 * c**3 / (e * hbar)                              # Schwinger field
I_bi = float(mp.gamma(mp.mpf(1) / 4)**2 / (6 * mp.sqrt(mp.pi)))   # integral of sqrt(x^4+1) - x^2 over x >= 0
r0 = I_bi * r_e                                              # Born-Infeld point charge whose field energy is m_e c^2
b_bion = e / (4 * np.pi * eps0 * r0**2)
b_EH = float(np.sqrt(45 * me**4 * c**5 / (16 * alpha**2 * eps0 * hbar**3)))   # Born-Infeld ceiling whose first quartic term equals the loop's
GeV2 = E_S / (me_GeV**2 / np.sqrt(4 * np.pi * alpha))        # V/m per GeV^2, natural Heaviside-Lorentz units (e = sqrt(4 pi alpha))
b_collider = (100.0**2) * GeV2                               # published floor: Born-Infeld scale sqrt(b) of 100 GeV or more
b_atoms = 1.7e22                                             # published floor from heavy-atom levels (1973), V/m
d_grain = 5e-28                                              # largest grain the branch allows, m
E_grain = float(np.sqrt(hbar * c / (eps0 * d_grain**4)))     # field whose energy in one grain volume is hbar c / d
out["sizes"] = dict(alpha_inv=1 / alpha, r_e=r_e, E_S=E_S, I_bi=I_bi, r0=r0, b_bion=b_bion, b_bion_in_ES=b_bion / E_S,
                    b_EH=b_EH, b_EH_in_ES=b_EH / E_S, GeV2_in_V_per_m=GeV2, b_collider=b_collider,
                    b_collider_in_ES=b_collider / E_S, collider_over_bion=b_collider / b_bion, collider_over_EH=b_collider / b_EH,
                    scale_bion_MeV=1e3 * float(np.sqrt(b_bion / GeV2)), scale_EH_MeV=1e3 * float(np.sqrt(b_EH / GeV2)),
                    b_atoms=b_atoms, atoms_over_bion=b_atoms / b_bion, atoms_over_EH=b_atoms / b_EH,
                    quartic_at_atoms_over_loop=(b_EH / b_atoms)**2, quartic_bion_over_loop=(b_EH / b_bion)**2,
                    E_grain=E_grain, grain_over_collider=E_grain / b_collider,
                    corpus_yield_in_ES=1.13e17 / E_S,
                    pvlas_dn=12e-23, pvlas_err=17e-23, pvlas_qed=2.5e-23, pvlas_err_over_qed=17e-23 / 2.5e-23)

# ---------- Part 2: the split ----------
def laws(a):
    S = lambda E, B: 0.5 * (E @ E - B @ B)
    P = lambda E, B: E @ B
    u = lambda E, B: 0.5 * (E @ E + B @ B)
    def one_invariant(E, B):      # L = S + a S^2
        m = 1 + 2 * a * S(E, B); return m * E, m * B
    def electric_store_only(E, B):  # D = (1 + a E^2) E, the other store untouched
        return (1 + a * (E @ E)) * E, B
    def scalar_index_on_energy(E, B):   # eps = eps0 n, mu = mu0 n, n = 1 + a u
        n = 1 + a * u(E, B); return n * E, B / n
    def electron_loop(E, B):      # L = S + a (4 S^2 + 7 P^2)   (Euler-Heisenberg, first term)
        return (1 + 8 * a * S(E, B)) * E + 14 * a * P(E, B) * B, (1 + 8 * a * S(E, B)) * B - 14 * a * P(E, B) * E
    def born_infeld(E, B):        # L = (1/2a)(1 - sqrt(1 - 4 a S - 4 a^2 P^2)), i.e. S + a S^2 + a P^2 + ...
        R = np.sqrt(1 - 4 * a * S(E, B) - 4 * a * a * P(E, B)**2)
        return (E + 2 * a * P(E, B) * B) / R, (B - 2 * a * P(E, B) * E) / R
    return [("one invariant alone", one_invariant), ("electric store alone", electric_store_only),
            ("one index for both stores, set by the field energy", scalar_index_on_energy),
            ("the electron's loop (first term)", electron_loop), ("Born-Infeld", born_infeld)]

X = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)      # x-hat cross

def jac(f, E0, B0, h=1e-6):
    A = np.zeros((3, 3)); Bm = np.zeros((3, 3)); C = np.zeros((3, 3)); M = np.zeros((3, 3))
    for j in range(3):
        dv = np.zeros(3); dv[j] = h
        Dp, Hp = f(E0 + dv, B0); Dm, Hm = f(E0 - dv, B0); A[:, j] = (Dp - Dm) / (2 * h); C[:, j] = (Hp - Hm) / (2 * h)
        Dp, Hp = f(E0, B0 + dv); Dm, Hm = f(E0, B0 - dv); Bm[:, j] = (Dp - Dm) / (2 * h); M[:, j] = (Hp - Hm) / (2 * h)
    return A, Bm, C, M

def indices(f, E0, B0):
    """Wave along x on a steady background. dB = n x-hat cross dE; n x-hat cross dH = -dD."""
    A, Bm, C, M = jac(f, E0, B0)
    assert np.abs(Bm).max() < 1e-7 and np.abs(C).max() < 1e-7       # no cross terms on a pure background
    w, v = eig(A, -X @ M @ X)
    res = []
    for lam, vec in zip(w, v.T):
        if np.isfinite(lam) and abs(lam.imag) < 1e-9 and lam.real > 0:
            vec = np.real(vec / vec[np.argmax(np.abs(vec))]); pol = "y" if abs(vec[1]) > abs(vec[2]) else "z"
            res.append((pol, float(np.sqrt(lam.real))))
    return dict(res)

a = 1e-3; F0 = 0.3
rows = []
for name, f in laws(a):
    row = dict(law=name)
    for bg, E0, B0 in (("magnet", np.zeros(3), np.array([0, 0, F0])), ("electric", np.array([0, 0, F0]), np.zeros(3))):
        n = indices(f, E0, B0)
        # in a magnet along z: wave field dE along y has dB along z (its magnetic part along the background)
        # in an electric background along z: dE along z is along the background
        along = n["y"] - 1 if bg == "magnet" else n["z"] - 1
        across = n["z"] - 1 if bg == "magnet" else n["y"] - 1
        sc = a * F0**2
        row[bg] = dict(along=along / sc, across=across / sc)
    rows.append(row)
out["split"] = dict(a=a, F0=F0, note="shifts of the index above 1, in units of a F0^2; 'along' = the wave whose own field of the background's kind lies along the background", rows=rows)

json.dump(out, open(sys.argv[1], "w"), indent=1)
s = out["sizes"]
print("Born-Infeld integral %.7f ; r_e %.4e m ; r0 %.4e m" % (s["I_bi"], s["r_e"], s["r0"]))
print("ceiling, point charge weighing one electron: %.4e V/m = %.1f Schwinger fields ; scale %.2f MeV" % (s["b_bion"], s["b_bion_in_ES"], s["scale_bion_MeV"]))
print("ceiling, first term equal to the loop's:     %.4e V/m = %.1f Schwinger fields ; scale %.2f MeV" % (s["b_EH"], s["b_EH_in_ES"], s["scale_EH_MeV"]))
print("1 GeV^2 = %.4e V/m ; collider floor (100 GeV)^2 = %.3e V/m = %.2e Schwinger fields" % (s["GeV2_in_V_per_m"], s["b_collider"], s["b_collider_in_ES"]))
print("collider floor over the two ceilings: %.2e , %.2e" % (s["collider_over_bion"], s["collider_over_EH"]))
print("heavy-atom floor 1.7e22 V/m over the two ceilings: %.0f , %.0f ; its first term over the loop's: %.1e" % (s["atoms_over_bion"], s["atoms_over_EH"], s["quartic_at_atoms_over_loop"]))
print("first term at the point-charge ceiling over the loop's: %.3f" % s["quartic_bion_over_loop"])
print("field at the grain's own level (d = 5e-28 m): %.2e V/m = %.1e times the collider floor" % (s["E_grain"], s["grain_over_collider"]))
print("corpus yield field 1.13e17 V/m = %.4f Schwinger fields ; PVLAS uncertainty over the loop's prediction: %.1f" % (s["corpus_yield_in_ES"], s["pvlas_err_over_qed"]))
print()
print("%-52s %-22s %-22s" % ("law", "in a magnet (along, across)", "in an electric field (along, across)"))
for r in rows:
    print("%-52s %+.4f %+.4f        %+.4f %+.4f" % (r["law"], r["magnet"]["along"], r["magnet"]["across"], r["electric"]["along"], r["electric"]["across"]))
