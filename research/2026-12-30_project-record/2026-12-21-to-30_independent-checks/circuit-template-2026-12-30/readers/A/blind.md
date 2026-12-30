# Blind numbers (written before any of the template's files was opened)
Sums: w/blind_sums.py. Measured numbers: Particle Data Group 2024/2025 from memory, checked on the web for the top width, Lambda, and the D mesons (hep-ex/0604044).

G_F = 1.16638e-5 GeV^-2 (read off the muon's lifetime). Rates per second. "bare" = G_F^2 E^5/(192 pi^3).

| decay | E used | leading order | with corrections | measured | err % | LO/meas | full/meas | meas/bare |
|---|---|---|---|---|---|---|---|---|
| mu to e | 105.66 MeV (mass) | 4.572e5 | 4.552e5 | 4.552e5 | 0.0001 | 1.004 | 1.000 | 0.996 |
| tau to e | 1776.9 MeV (mass) | 6.151e11 | 6.126e11 | 6.138e11 | 0.28 | 1.002 | 0.998 | 0.998 |
| tau to mu | 1776.9 MeV | 6.151e11 | 5.958e11 | 5.990e11 | 0.29 | 1.027 | 0.995 | 0.974 |
| neutron | 1.293 MeV (mass gap) | 1.059e-3 | 1.136e-3 | 1.138e-3 | 0.06 | 0.930 | 0.998 | 9.06 |
| pi+ to pi0 | 4.594 MeV (gap) | 0.431 | 0.3987 | 0.3980 | 0.6 | 1.083 | 1.002 | 5.60 |
| Lambda to p | 177.4 MeV (gap) | 3.75e6 | 3.15e6 | 3.19e6 | 1.7 | 1.177 | 0.987 | 0.522 |
| Sigma- to n | 257.9 MeV (gap) | 8.59e6 | 6.66e6 | 6.88e6 | 3.3 | 1.249 | 0.969 | 0.174 |
| Xi- to Lambda | 206.0 MeV (gap) | 3.70e6 | 3.11e6 | 3.44e6 | 5.5 | 1.076 | 0.906 | 0.267 |
| K+ to pi0 | 358.7 MeV (gap) | 3.71e6 | 4.12e6 | 4.10e6 | 0.8 | 0.905 | 1.006 | 0.0199 (gap 5th power) |
| D0 to eX | 1.5 GeV (quark) | 2.55e11 | 1.86e11 | 1.58e11 | 1.7 | 1.61 | 1.18 | 0.60 |
| D+ to eX | 1.5 GeV | 2.55e11 | 1.86e11 | 1.56e11 | 1.9 | 1.64 | 1.20 | 0.59 |
| B0 to eX | 4.78 GeV | 7.98e10 | 6.93e10 | 6.81e10 | 2.8 | 1.17 | 1.02 | 7.9e-4 |
| B+ to eX | 4.78 GeV | 7.98e10 | 6.93e10 | 6.71e10 | 2.6 | 1.19 | 1.03 | 7.7e-4 |
| top | 172.6 GeV | 2.25e24 (1.483 GeV) | 2.04e24 (1.344 GeV) | 2.16e24 (1.42 +0.19 -0.15 GeV) | 12 | 1.04 | 0.95 | 406 |

Charm at quark weights 1.27, 1.40, 1.50, 1.67 GeV: leading order 1.10, 1.80, 2.55, 4.39 e11; with one gluon loop at alpha_s 0.35 (factor 0.73): 0.80, 1.31, 1.86, 3.21 e11. The fifth power makes the weight a choice worth a factor 4. So charm checks nothing better than a factor about 2, and at 1.5 GeV part of the miss is the gluon correction, not only the weight.

## What goes in
- mu: G_F, which is read off this very decay. Circular.
- tau to e, tau to mu: G_F from the muon; tau weight from threshold scans; nothing else. Real, 0.3 %. The two share lifetime and weight.
- neutron: V_ud from superallowed nuclear beta decays (their rates over the muon's G_F), axial strength 1.2754 from the beta asymmetry of polarized neutrons, not from the lifetime. Real, 0.1 to 0.2 %. (Circular if either is taken from the neutron's lifetime.)
- pi+: V_ud from nuclei; vector strength fixed by isospin. Real, 0.6 %.
- Lambda, Sigma-, Xi-: V_us from kaons; vector strengths by SU(3) symmetry (borrowed); axial strengths from electron correlations and polarization in the same decays, not from their rates. Real, but 2 to 10 %.
- K+ to pi0: V_us is largely read off kaon Ke3 rates themselves. Circular unless V_us comes from K to mu nu over pi to mu nu with lattice decay constants, or from unitarity; f+(0)=0.970 is a lattice sum, the slopes are measured from the shape.
- D: V_cs from unitarity (or from D decays themselves, then circular); charm quark weight is scheme dependent. One rough check. D0 and D+ use the same quark sum: one number, and the equality of the two partial widths (0.985 +- 0.032) tests isospin, not the filter.
- B: V_cb is read off the same inclusive rate. Circular. With V_cb from exclusive B to D* e nu (about 39.8e-3 against 42.2e-3) it checks at about 10 %. B0 and B+ are one sum again.
- top: V_tb about 1 by unitarity, G_F, W weight measured directly. Real, 12 %; but the average 1.42 leans on CMS 1.36 and D0 2.00, which are indirect: single-top cross section divided by the theory's own ratio of cross section to width. The direct one is ATLAS 1.76 +0.86 -0.76 GeV.

## Count and span
Real checks below the corner: tau to e, tau to mu, neutron, pi+ (four, better than 1 %); Lambda, Sigma-, Xi- (three, 2 to 10 %). Seven. Kaon only if V_us comes from elsewhere (eight). Charm: one rough one. Circular: mu, B0, B+. Top: one, and it is the only one above the corner.
Span of all: neutron 1.14e-3 to top 2.16e24 per second = 27.3 powers of ten. Without top: neutron to tau 6.1e11 = 14.7 powers.

## The bare fifth-power line
It misses by: 9.1 (neutron, carried by 1+3gA^2 and 192/30 or 192/60 of the slow-recoil three-body count, times the electron's rest energy), 5.6 (pion, 2 x 192/60 less the electron weight), 0.52, 0.17, 0.27 (hyperons, V_us^2=0.050 times 3.2 times axial and vector strength), 0.020 (kaon), 0.6 (charm), 7.8e-4 (B, V_cb^2 = 1.7e-3 times 0.5), 406 (top: 9 channels and an on-shell W). Coupling (mixing), strengths, weight of the daughter, number of channels carry the factor.

## Does anything below the corner test the corner?
Hold G_F (coupling squared over corner squared, the only combination that shows), move the corner: change of rate from the corner itself, factor 1+(3/5)(m/M_W)^2:
mu: corner at 80.4 gives +1.0e-6; at 60: +0.8e-6 more; at 200: 0.9e-6 less. tau: +2.9e-4; +2.3e-4; -2.5e-4 (tau rate is measured to 3e-3). b: +2.1e-3; +1.7e-3; -1.8e-3 (rate known to 3e-2, circular). So no: nothing in the list below the corner sees where the corner sits, by a factor of 10 or more. They see only G_F.
Top with G_F held: corner 60: 1.61 GeV, 80.4: 1.46, 100: 1.21, 150: 0.30, 200: 0.058 GeV (leading order). So the top's width rules out a corner above about 110 GeV, and can't tell 60 from 80. The corner's place comes from the W measured on its own.
Above the corner a flat high-pass would give a rate growing like E to the first power; the real top rate grows like m^3, because the longitudinal W couples with the top's weight. So "filter" in the plain sense (flat above the corner) is not what the top does; the transfer through the W must be integrated over the W's own frequency, with the full spinor sum.

Verdict, blind: one constant G_F describes the slow decays; "a second-order high-pass with the corner at the W" is the same statement below the corner (coupling^2/corner^2) and becomes a statement about the corner only at the top.
