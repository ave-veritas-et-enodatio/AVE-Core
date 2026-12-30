# Blind part (written before any project file besides COMMON.md and E.md was opened)
Electron (W = 510998.95 eV, q = e):
W=510998.95069 eV W=8.187106e-14 J f0=1.235590e+20 V0=510999 I0=19.7963 V0/I0=25812.8 Z=4108.24 L=5.291772e-18 C=3.135381e-25
  Vpk=722662 Vrms=510999 Vrms/V0=1.000000000 Ipk=175.906 Irms=124.384 Irms/I0=6.283185307 qpk/q=1.414213562 qrms/q=1.000000000
  tank at rms (V0,I0): C V0^2/W=1.000000  L I0^2/W=0.025330; mean|I|/I0=5.656854; charge moved per beat (|I| summed)/q=5.656854
W=105658375.5 eV W=1.692834e-11 J f0=2.554808e+22 V0=1.05658e+08 I0=4093.25 V0/I0=25812.8 Z=4108.24 L=2.559277e-20 C=1.516374e-27
  Vpk=1.49424e+08 Vrms=1.05658e+08 Vrms/V0=1.000000000 Ipk=36371.7 Irms=25718.7 Irms/I0=6.283185307 qpk/q=1.414213562 qrms/q=1.000000000
  tank at rms (V0,I0): C V0^2/W=1.000000  L I0^2/W=0.025330; mean|I|/I0=5.656854; charge moved per beat (|I| summed)/q=5.656854
  Q=3.526667e+17 Rser=Z/Q=1.164906e-14 L/tau=1.164906e-14 Rpar=1.448838e+21  loss Irms^2 R=7.705272e-06 W, W/tau=7.705272e-06 W

1. f0 = 1.23559e20 Hz, V0 = 510999 V, I0 = 19.796 A, V0/I0 = 25812.8 ohm. Tank: sqrt(L/C) = 4108.24 ohm, L = 5.292e-18 H, C = 3.135e-25 F.
Ringing with energy W: V peak 722,662 V, V rms 510,999 V (= V0 exactly, since C = q^2/W); I peak 175.90 A, I rms 124.38 A (= 2 pi times I0); peak charge on C = sqrt(2) q, rms charge = q.
So L, C, "energy W, half and half" and V0 (as an rms value) are one tank. I0 is not: the tank's rms current is 2 pi q f0. If I0 were its rms current the coil would hold only W/(2 pi)^2 /2 = 1/39.5 of its share. V0/I0 = h/q^2 is 2 pi times the tank's impedance. "Passes its charge once a beat" isn't what the tank does either: it moves 2 sqrt(2) q each way, 4 sqrt(2) q = 5.66 q of |I| summed over one beat.
I0 = q f0 is right for another picture: one charge q going around a closed ring once per beat (dc mean current).
2. Q = 2 pi f0 tau = W tau/hbar; R series = sqrt(L/C)/Q = L/tau. Muon: Q = 3.527e17, R = 1.165e-14 ohm (parallel form 1.449e21 ohm). Loss I rms^2 R = W/tau, checks. (The energy falls by e in tau = L/R for the series tank; the amplitude in 2 tau.)
3. Algebra for any W: V0/I0 = h/q^2, sqrt(L/C) = hbar/q^2, C V0^2 = W, L Irms^2 = W, V0 q = W, f0 tau 2 pi = Q, V rms = V0, q rms = q. No measurement of a weight can contradict them.
Contradictable: that the energy W and the beat f0 of one particle go together with the same h (photon threshold and annihilation line, h/m by recoil), that the decay is one exponential, that the line width and the life give the same Q, that the charge is one q. Nobody has measured L, C, V0, I0, or R at any port of a particle.
No port is given: "series or parallel" is undecided without a source and a load.
