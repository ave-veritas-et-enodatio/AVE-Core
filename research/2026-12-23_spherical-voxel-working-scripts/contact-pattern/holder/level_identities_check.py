import mpmath as mp
mp.mp.dps = 30
# CODATA 2022
c   = mp.mpf('299792458')
h   = mp.mpf('6.62607015e-34'); hbar = h/(2*mp.pi)
e   = mp.mpf('1.602176634e-19')
ainv= mp.mpf('137.035999177'); a = 1/ainv
mec2_eV = mp.mpf('510998.95069')
mec2 = mec2_eV*e
l   = mp.mpf('3.8615926744e-13')
eps0= e**2/(4*mp.pi*a*hbar*c)
mu0 = 1/(eps0*c**2)
Z0  = mu0*c
Vs  = mec2/e
Vy  = mp.sqrt(a)*Vs
qP  = mp.sqrt(4*mp.pi*eps0*hbar*c)
print('V_snap kV', Vs/1e3)
print('V_yield V', Vy)
print('m c^2/q_P V', mec2/qP, ' ratio', (mec2/qP)/Vy)
print('q_P/e', qP/e, ' 1/sqrt(a)', 1/mp.sqrt(a))
print('Coulomb potential of e at l (kV)', e/(4*mp.pi*eps0*l)/1e3, ' = a*V_snap', a*Vs/1e3)
print('geometric mean check', mp.sqrt(Vs*e/(4*mp.pi*eps0*l))/Vy)
ES = Vs/l; print('E_S', ES, ' E_yield', Vy/l)
C = eps0*l; L = mu0*l
Imax = e*c/l
print('I_max A', Imax)
print('V_snap/I_max ohm', Vs/Imax, ' hbar/e^2', hbar/e**2, ' Z0/(4 pi a)', Z0/(4*mp.pi*a), ' Z0', Z0)
UCy = C*Vy**2/2/mec2; UCs = C*Vs**2/2/mec2; ULm = L*Imax**2/2/mec2
print('half C V_yield^2 / mc2', UCy, ' 1/(8 pi)', 1/(8*mp.pi))
print('half C V_snap^2 / mc2', UCs, ' 1/(8 pi a)', 1/(8*mp.pi*a))
print('half L I_max^2 / mc2', ULm, ' 2 pi a', 2*mp.pi*a)
print('ratio UCs/ULm', UCs/ULm, ' (1/(4 pi a))^2', (1/(4*mp.pi*a))**2)
print('e/C_cell kV', e/C/1e3, ' 4 pi a V_snap', 4*mp.pi*a*Vs/1e3, ' Z0*I_max', Z0*Imax/1e3)
print('(e/C)/V_yield', (e/C)/Vy, ' 4 pi sqrt(a)', 4*mp.pi*mp.sqrt(a), ' equal at 1/a =', 16*mp.pi**2)
print('UCy/ULm', UCy/ULm, ' 1/(16 pi^2 a)', 1/(16*mp.pi**2*a))
# one linear cell holding m c^2 in equal shares
V1 = mp.sqrt(mec2/C); print('V for half+half = mc2 (kV)', V1/1e3, ' /V_snap', V1/Vs, ' sqrt(4 pi a)', mp.sqrt(4*mp.pi*a), ' I A', V1/Z0, ' /I_max', V1/Z0/Imax)
# point charge under the two data-sheet laws
N1 = mp.gamma(mp.mpf(1)/4)**2/(6*mp.sqrt(mp.pi))
print('N1', N1)
print('A1 chord at E_S: r0/l', mp.sqrt(a), ' W/mc2', N1*mp.sqrt(a), ' keV', N1*mp.sqrt(a)*mec2_eV/1e3)
print('level for W = mc2, in E_S', 1/(N1**2*a), ' V per l (MV)', Vs/(N1**2*a)/1e6)
print('T2 chord at E_yield: flux bound eps0 E_y/2 reached at r/l', mp.sqrt(2)*a**mp.mpf('0.25'))
print('Coulomb field of e at l over E_S', a, '; reaches E_yield at r/l', a**mp.mpf('0.25'), '; reaches E_S at r/l', mp.sqrt(a))
