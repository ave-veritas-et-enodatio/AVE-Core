"""The particle circuit template, version 0.2.1 (draft, 2026-12-30). Same slots for every particle, units stated.

What goes in (settings) carries the ids of /mnt/project-files/calibrate-or-calculate/thelist.py, so a sweep can turn them.
What comes out carries its rung: consistency, compression candidate, or prediction.
Everything here is known physics in circuit words. Nothing is fitted. Nothing here is evidence for any kind of vacuum.
BORROWED LAW: known physics in circuit words, settings in, readings out. A pass says nothing about a material. Alone it can only answer
"calibrate", so don't count that against one. A material calculates a number only with a function of its own in front: parts in, setting
out, fewer parts than settings. It can be struck where it puts a shape of its own in place of one here, such as the leak's curve.
No function yet for motion, gravity, color's string, exclusion, the sun's shares. TAKEN FOR GRANTED: one top speed, every direction
alike, small signal, light without weight, charge never lost, waves that add, half units, three wires, three copies.
Energy: a tank stores the particle's whole weight, half in L and half in C on average. In = out + stored in every line below.
"""
from math import pi, sqrt, log, cos, acos, asin
C, H, E = 299792458.0, 6.62607015e-34, 1.602176634e-19       # units, exact
HB = H/2/pi; MEV = 1e6*E

# ---- 1. one tank for every particle --------------------------------------------------------------------------
def tank(weight_mev, charge=1.0, life_s=None):
    """weight in MeV, charge in whole charges (use None or 0 for no port on light's line), life in s (None = no loss seen).
    V0_V and I_coil_A are the rms volts across C and amperes in L: C V0^2 = L I_coil^2 = the whole weight, V0/I_coil = Zc.
    That takes a pick: one whole charge, rms, on C (V0 = weight/charge). Then sqrt(L/C) is hbar/charge^2 for every weight.
    I0_A is a COUNT, one charge handed on each beat (a second pick). It is NOT the current in L, which is 2 pi times that.
    One tank swings its charge from +1.4 to -1.4 of the electron's in each beat, but an electron's charge is steady. TWO such tanks a
    quarter beat apart, each with half the weight and the same L and C, hold the stored energy steady, and the charge too if it is read as the length of the
    pair (the plain sum still swings): a two-phase machine."""
    f0 = weight_mev*MEV/H                                     # Hz, rest rate
    out = dict(f0_Hz=f0, stored_J=weight_mev*MEV)
    if charge:
        q = abs(charge)*E
        zc = HB/q**2                                          # ohm, sqrt(L/C)
        out.update(V0_V=weight_mev*MEV/q, I0_A=q*f0, I_coil_A=2*pi*q*f0, V0_over_I0_ohm=H/q**2, Zc_ohm=zc, L_H=zc/(2*pi*f0), C_F=1/(2*pi*f0*zc))
        if life_s: out['R_series_ohm'] = zc/(2*pi*f0*life_s)  # only the life written a second time: use leak_ladder() to let a leak come out
    if life_s: out['Q'] = 2*pi*f0*life_s
    return out

def leak_ladder(weight_mev, corner_hz, r_ohm, charge=1.0):
    """the leak as a circuit instead of a typed resistor: parallel tank, then a series capacitor, then a coil to ground across r_ohm.
    Well below the corner the voltage on r_ohm is (rate/corner)^2 of the tank's, so Q = (r_ohm/Zc)(corner/rate)^4 and the leak goes as rate^5.
    Right to 5 % if the pair's sqrt(L/C) is at least 5 times the tank's ohms and r_ohm 10 times that (equal ohms: 25 % off at a corner of
    10 times the rate, 87 % at 3)."""
    if not charge: raise ValueError('a neutral has no ohms on light\'s line, so it has no ladder')
    t = tank(weight_mev, charge); return dict(Q=r_ohm/t['Zc_ohm']*(corner_hz/t['f0_Hz'])**4, Zc_ohm=t['Zc_ohm'], f0_Hz=t['f0_Hz'])
def tie_to_bias(weight_mev, bias_gev=246.21967/sqrt(2)):
    """weight = tie x bias. For the parts whose weight hangs on the bias directly: electron, muon, tau, quarks, W, Z, Higgs, perhaps neutrinos."""
    y = weight_mev/1e3/bias_gev; return y, 20*log(y)/log(10)

# ---- 2. the four lines a particle can have a port on ----------------------------------------------------------
def light_line_ohm(alpha): return 2*alpha*H/E**2               # 376.73 ohm. alpha is the setting, the ohms follow
def pair_step(alpha, charge, colors=1): return alpha/3*charge**2*colors   # loss step in light's line above twice the rest rate
BIAS, MW = 246.21967/sqrt(2), 80.3625                        # GeV. The two settings of the weak line: the bias (from the muon's life) and the corner (the W's weight). Pass new values as
                                                             # arguments: these are read once, as defaults. Bias alone changes the strength (g = 2 MW/(sqrt2 bias)); to keep that, move MW too
def weak_filter(f_over_fc, bias_gev=BIAS, mw_gev=MW):          # second-order high-pass, corner at the W's own rate, Q from its nine loads (38.4)
    x = f_over_fc; q = mw_gev/w_width_gev(bias_gev, mw_gev)[1]; return x*x/abs(complex(1-x*x, x/q))         # amplitude let through, against a plain line of the same coupling
def weak_strength(bias_gev, mw_gev): g = 2*mw_gev/(sqrt(2)*bias_gev); return g*g/4/pi     # bias = 174.1 GeV

# ---- 3. leaks through the weak filter --------------------------------------------------------------------------
def leak_rate(E_mev, bias_gev, shape=1.0, turns_ratio=1.0):
    """per second, one pair of loads. shape = 1 when all the weight can go (muon). Well below the corner; near or above it use leak_rate_full."""
    GF = 1/(2*sqrt(2)*(bias_gev*1e3)**2)                       # MeV^-2, G_F = 1/(2 sqrt2 bias^2)
    return GF**2*E_mev**5/(192*pi**3)*shape*turns_ratio**2/(HB/MEV)
def corner_factor(m_mev, bias_gev=BIAS, mw_gev=MW, n=20001):
    """what the filter's corner does to the plain fifth-power law: 1 far below it. The leak is spread over all pair weights
    from 0 to m, and above the corner most of it goes through the filter's own peak (then the rate climbs as the cube)."""
    r, g = (m_mev/1e3/mw_gev)**2, w_width_gev(bias_gev, mw_gev)[1]/mw_gev; h = 1/(n-1); tot = 0.0
    for i in range(n):                                          # Simpson
        s = i*h; tot += (1 if i in (0, n-1) else 4 if i % 2 else 2)*(1-s)**2*(1+2*s)/((1-s*r)**2+g*g)
    return 2*tot*h/3
def leak_rate_full(m_mev, bias_gev, turns_ratio=1.0, mw_gev=MW): return leak_rate(m_mev, bias_gev, corner_factor(m_mev, bias_gev, mw_gev), turns_ratio)
def corner_from_muon_and_w_door(one_door_gev, bias_gev=BIAS):   # the muon's constant and the W's own door say where the corner has to be
    GF = 1/(2*sqrt(2)*bias_gev**2); return (6*sqrt(2)*pi*one_door_gev/GF)**(1/3)
def muon_shape(me, mm, alpha):
    x = (me/mm)**2; return (1-8*x+8*x**3-x**4-12*x*x*log(x))*(1+alpha/2/pi*(25/4-pi**2))
def w_width_gev(bias_gev, mw_gev, alphas=0.118):               # nine equal loads in parallel, the six quark ones a little stronger
    GF = 1/(2*sqrt(2)*bias_gev**2); one = GF*mw_gev**3/(6*sqrt(2)*pi); return one, one*(3+6*(1+alphas/pi))

# ---- 4. neutrals: three coupled lines --------------------------------------------------------------------------
def beat_length_km(E_gev, dm2_ev2): return 2.479684*E_gev/dm2_ev2
def load_of_matter_ev2(E_gev, electrons_per_cm3_in_NA, bias_gev=BIAS):   # on the electron line only, 1.527e-4 at today's bias. No setting of its own
    ne = electrons_per_cm3_in_NA*6.02214076e29*(HB*C/(1e9*E))**3           # GeV^3
    return ne*E_gev/bias_gev**2*1e18

# ---- 5. compression candidates (published relations, no reason known). NOT to be used as law -------------------
def ring_of_three(m1, m2, m3):
    """three alike coils in a ring: sqrt(weight) = A + 2 B cos(d + 120 k). Koide 1981 says B/A = 1/sqrt2 (3.01 dB)."""
    s = [sqrt(x) for x in (m1, m2, m3)]; A = sum(s)/3; B = sqrt((sum(x*x for x in s)-3*A*A)/6)
    return dict(A=A, B=B, B_over_A=B/A, d=acos((max(s)/A-1)*A/2/B))

if __name__ == '__main__':
    t = tank(0.51099895069); assert abs(t['f0_Hz']/1.23558996e20-1) < 1e-7 and abs(t['Zc_ohm']-4108.235902) < 1e-5
    assert abs(light_line_ohm(1/137.035999177)-376.730313) < 1e-5
    assert abs(t['C_F']*t['V0_V']**2/t['stored_J']-1) < 1e-12 and abs(t['L_H']*t['I_coil_A']**2/t['stored_J']-1) < 1e-12 and abs(t['I_coil_A']-124.38403) < 1e-4
    # the ladder, solved as a circuit: ringing of a tank (Zc = 1, rate = 1) with series C2, then L2 across R. sqrt(L2/C2) = 5, R = 50.
    for k in (10., 30.):
        L2, C2, R, w = 5/k, 1/(5*k), 50., 1+0j
        F = lambda w: 1/(1j*w)+1j*w+1/(1/(1j*w*C2)+1/(1/(1j*w*L2)+1/R))
        for _ in range(60): w -= F(w)*2e-6/(F(w+1e-6)-F(w-1e-6))    # Newton
        Q = w.real/(2*w.imag); assert abs(Q/(R*(k/w.real)**4)-1) < 0.05, (k, Q, R*(k/w.real)**4)
    r = leak_rate(105.6583755, 246.21967/sqrt(2), muon_shape(0.51099895069, 105.6583755, 1/137.036)); assert abs(1/r/2.1969811e-6-1) < 2e-5
    top = leak_rate_full(172600., BIAS)*HB/MEV*(3+6*(1+.118/pi)); assert abs(top-1461) < 3, top        # MeV, all nine loads, lowest order; 1,324 with color; measured 1420
    assert abs(corner_from_muon_and_w_door(2.137*.1086)-80.95) < .05 and abs(load_of_matter_ev2(1, 1)/1.52659e-4-1) < 1e-3
    one, all9 = w_width_gev(246.21967/sqrt(2), 80.3625); print('W loads GeV', one, all9, 'share', one/all9)
    print('weak strength 1/%.2f' % (1/weak_strength(246.21967/sqrt(2), 80.3625)), ' filter at the muon %.3e' % weak_filter(0.1056583755/80.3625))
    print(t); print(tank(105.6583755, 1, 2.1969811e-6)); print(ring_of_three(0.51099895069, 105.6583755, 1776.93)); print('ok')
