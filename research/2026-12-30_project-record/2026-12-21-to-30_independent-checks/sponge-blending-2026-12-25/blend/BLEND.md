# Can any strength of sponge keep left and right pure enough and still do something useful?

Own calculation (`zero.py`, `zero2.py`, `uses.py`, `third.py`, `loop.py`, `kappa.py`, `arith.py`, `earlier.py`). The project's result note was opened only at step 4.
Units: hbar = v = 1 unless written. x = s M0/(hbar v), s = distance between the nearest *unlike* voxel middles (D: sqrt3/4 of the cube edge, G: sqrt3/4, C: the voxel edge).

## Answer
1. If the bias joins the half that carries the weak label to the half that does not, it gives the W its weight by its mean square, so M0 is at most 174 GeV times its coupling (1.2 TeV at the outside, 0.4 to 2.2 TeV if only the fermion loop counts): x is at most 3e-11 to 4e-10 at s = 3.5e-29 m and 9e-14 to 1e-12 at 1e-31 m.
2. There the halves are pure to 1 part in 1e20, but the sponge is idle: any pattern with the same mean does the same, and the "imbalance" 2.9e-6 (at 174 GeV) is the electron's ordinary coupling renamed.
3. Leaving the W's weight aside, the measured couplings alone allow 1-c up to about 0.002 to 0.004, so x up to 0.15 to 0.32, while the wave is held to the walls only from x of about 2 to 4 on, where 1-c is 0.34 to 0.38.
4. If both joined halves carry the label, any strength is allowed and the blend does not matter, but the weak force then grips the new right half as hard as the new left one, which is excluded outright.
5. So no: no strength does both, and the way out is to remove the unwanted halves, not to tune the strength.

## 1. The blend, the speed, the law
Inversion P with M(-r) = -M(r): P H P = -H at rest. The number of waves at zero is at least the difference between P-even and P-odd ones = 4 (the four constants). A theorem; it can not fail.

Table (N = 63^3 on the primitive cell; N = 45 where marked *). c changes from N = 45 to 63 by at most 1e-4 (D), 6e-4 (G), 1.6e-3 (C).

| x | D: c, share, speed | G: c, share, speed | C: c, share, speed |
|---|---|---|---|
| 0.01 | 0.9999941, 0.9999971, 0.999998 | 0.9999895*, 0.9999947, 0.999996 | 0.9999960, 0.9999980, 0.999999 |
| 0.1 | 0.99941, 0.99971, 0.99980 | 0.99895, 0.99947, 0.99965 | 0.99960, 0.99980, 0.99987 |
| 0.3 | 0.99471, 0.99736, 0.99824 | 0.99061*, 0.99530, 0.99687 | 0.99639, 0.99820, 0.99880 |
| 0.5 | 0.98543, 0.99271, 0.99514 | 0.97420, 0.98710, 0.99140 | 0.99004, 0.99502, 0.99668 |
| 1 | 0.9437, 0.9719, 0.9812 | 0.9025, 0.9513, 0.9675 | 0.9614, 0.9807, 0.9871 |
| 2 | 0.8028, 0.9014, 0.9339 | 0.6825, 0.8412, 0.8942 | 0.8622, 0.9311, 0.9541 |
| 3 | 0.6336, 0.8168, 0.8765 | 0.4604, 0.7302, 0.8201 | 0.7384, 0.8692, 0.9128 |
| 4 | 0.4791, 0.7396, 0.8229 | 0.2950, 0.6475, 0.7650 | 0.6195, 0.8098, 0.8732 |
| 6 | 0.2652, 0.6326, 0.7451 | 0.1234, 0.5617, 0.7078 | 0.4411, 0.7205, 0.8137 |
| 8 | 0.1534, 0.5767, 0.7003 | 0.0606, 0.5303, 0.6869 | 0.3331, 0.6665, 0.7777 |
| 12 | 0.0647, 0.5323, 0.6578 | 0.0236, 0.5118, 0.6745 | 0.2214, 0.6107, 0.7405 |

**Law at small x.** First order: psi = u - H0^-1 beta M u, admixture sum_G M_G (alpha.G/G^2) beta e^{iGr} u. gamma5 commutes with alpha and anticommutes with beta, so the admixture has the other hand. With S = sum |M_G|^2/(hbar v G)^2 = K x^2:

  1 - c = 2 K x^2,   wrong share = K x^2,   1 - speed/v = (2/3) K x^2,   uniform offset delta gives weight delta (1 - 2 K x^2).

K = 0.0295 (D), 0.0527 (G), 0.02017 (C; exact sum 0.0201685, the grid tends to it). Measured on the grid at x = 0.1: (1-c)/2x^2 = 0.0295, 0.0526, 0.0201. Holds.

**Two exact relations at any strength** (from psi = a + i sigma.b in the basis of i beta gamma5): the share of a uniform offset that the electron feels *is* c (the integral for beta and the one for gamma5 are the same); and speed/v = (2+c)/3 to 1e-4 on C, G (D: up to 0.03 lower at x = 12). The flow of true-left wave on the new right half is a third of its charge: (1-c)/6 against (1-c)/2.

**The earlier numbers** 0.84, 0.55, 0.22, 0.08 are for the smooth bias M0 (sin x cos y + ...), not for its sign: I get 0.839, 0.553, 0.225, 0.084. For the sharp sign: 0.830, 0.517, 0.155, 0.028. They sit at x = 1.36, 2.72, 5.44, 10.9.

## 2. What the weak force sees, and whether that is allowed
Grip on true left only, bias not asked where it comes from:
- *Charged current*, neutrino outside the sponge: new left at amplitude sqrt(Z0), Z0 = 1 - K x^2 + ...; new right **exactly zero** at long wavelengths (its constant part is purely right). A neutrino in the same sponge: new left (1+c)/2, new right (1-c)/2, so ratio r = (1-c)/(1+c), and it needs a light right-handed neutrino.
- *Neutral current*: g_L = -(1+c)/4 + s2, g_R = -(1-c)/4 + s2 (charge part). For a Z at rest (flow part) the shifts are a third as large.
- New right coupled to the W3 but to no W+-: SU(2) is not kept. The numbers make sense only below a W weight that this same bias supplies. So the blend can not be discussed apart from the W's weight.

**(A) labelled left to unlabelled right.** M = y Phi with Phi a doublet. For a sign-alternating Phi the cross term W.(Phi+ dPhi) vanishes, so the W gets g^2/2 times the mean of |Phi|^2: mean square, sign without effect.
- Own stiffness: mean |Phi|^2 at most (174.1 GeV)^2, so M0 <= 174.1 y. At y^2 = 16 pi (tree unitarity for a lepton, my number; 550 GeV for quarks in print) 1.23 TeV.
- Fermion loop only: energy at second order gives Z(G) = (1/16 pi^2)[ln(L^2/G^2)+...] (coefficient checked by direct integration to 0.05 per cent; same as the published Pagels-Stokar form v^2 = N m^2 ln/(8 pi^2)). M0 <= 2188 GeV/sqrt(log): 434 GeV at s = 3.5e-29 m with a cut at the Planck energy, 2.2 TeV if the voxel is the cut. Alternation changes only the logarithm (1/G instead of 1/M0 as lower end).
- **Naming away.** Yes: -1 is in SU(2) (and in hypercharge). psi_L -> -psi_L in minus voxels makes the bias one-signed and puts a W link of -1 on each wall, with no flux. The sign has meaning only against a W field held quiet, and the walls can unwind through SU(2) (no wall is protected: the vacua are connected). Something must hold it.
- **A loophole, looked at.** If Phi may turn in weak space, it gives way at the walls where it is zero. The space part of the W's weight then falls to kappa times the mean square: kappa about 0.5 (D), 0.65 (G), 0 (C, voxels of one sign touch only at edges). That loosens M0 by 1.2 to 1.4 for D and G. For C the cap on the space part goes away, but then nothing ties one voxel's direction to the next and there is no sponge; the time part stays at the mean square, so the weak force would differ between time and space. By reasoning, not measured here.

| M0 | x at 3.5e-29 m | x at 1e-31 m | 1-c (D) |
|---|---|---|---|
| 174 GeV | 3.1e-11 | 8.8e-14 | 6e-23, 5e-28 |
| 434 / 591 GeV (loop, Planck cut) | 7.7e-11 | 3.0e-13 | 4e-22, 7e-27 |
| 1.23 TeV | 2.2e-10 | 6.3e-13 | 3e-21, 2e-26 |
| 2.19 TeV | 3.9e-10 | 1.1e-12 | 9e-21, 7e-26 |

The other way round: x = 1 to 12 at 3.5e-29 m is M0 = 5.6e12 to 6.8e13 GeV, 3e10 to 4e11 times the whole measured bias; the W would weigh at least about 4e11 GeV even at y^2 = 16 pi.

**(B) both labelled.** The label commutes with H, so all four new waves carry it whole: W and Z grip new left and new right alike, at any c. The purity c drops out. W coupling purely vector; g_R = g_L = -0.27 where +0.2315 +- 0.0003 is measured; g_LL = g_RR = g_LR = g_RL = 1/2 in muon decay where the last three are under 0.017, 0.023, 0.105. And its imbalance is the weight of the *wrong pair*: labelled left with labelled right. It would be natural for that weight to be huge, since nothing forbids it. The electron's own weight still needs the 174 GeV bias to an unlabelled right half.

**(C) others.** General count: a bias that commutes with the label can not change (left minus right) for any label; every sponge of kind B yields unwanted partners, a mirror family.
- *Two sponges (doublet and singlet), unwanted halves joined by the 174 GeV bias:* mirror leptons at most of order 174 y GeV; excluded or nearly (section 3).
- *Unwanted halves removed by interaction without a bias (symmetric mass generation):* no contradiction known at tree level, needs an anomaly-free set; disputed.
- *Sponge on the right half only* (e_R with an unlabelled partner): the left stays pure, W untouched, any x; but it leaves one extra weightless singlet and gives no weight.
- *The label sits on the new left half itself* (as Ginsparg-Wilson fermions do): blend then irrelevant; the label is smeared over about a spacing and no voxel holds it; neutrino must be in the same sponge.
- *Sign from an unlabelled field times the doublet:* same mean square, same cap.

## 3. Measured limits (95 per cent one side unless said)
| what | value, source opened | limit on 1-c | x: D, G, C |
|---|---|---|---|
| Z axial coupling of the electron | -0.50111 +- 0.00035 (PDG 2020 Z listing); expected 0.50123, mine from the PDG 2025 fit column | 0.0042 (flow; 0.0014 if read as charge) | 0.27, 0.20, 0.32 |
| Z to right electrons | g_R = +0.23147 +- 0.0003, g_L = -0.26964 (from g_V, g_A of the same listing) | 0.013 (flow), 0.0044 (charge) | weaker |
| G_F against m_W | 80.3625 +- 0.0077 (PDG 2026), fit 80.359 +- 0.006 (PDG 2025) | 0.0024, electron and muon alike | 0.20, 0.15, 0.25 |
| muon/electron universality | 1.0002 +- 0.0011 (HFLAV end 2023) | 0.008, electron only, plain neutrino | 0.37, 0.28, 0.45 |
| muon decay, TWIST global fit | g_LR^V < 0.023, g_RL^V < 0.105, g_RR^V < 0.017, Q_RR+Q_LR < 8.2e-4 (90 %) | 0.045 (muon), 0.19 (electron), **only** if the neutrino is blended too; else none | 0.89, 0.67, 1.1 / 2.0, 1.5, 2.4 |
| electron helicity, muon decay | xi' = 1.00 +- 0.04 (PDG 2025) | 0.31, same condition | 2.7, 2.0, 3.4 |
| electron helicity, tritium | -(1.005 +- 0.026) v/c (Groningen thesis 1977) | 0.24, same condition | 2.3, 1.7, 2.9 |
| speed of electron against neutrino | about 8e-17 (Stecker 2013, IceCube and Crab), astrophysics | 2.4e-16, if the neutrino is outside the sponge | 6e-8, 5e-8, 8e-8 |
| speed of electron against light | 5e-15 (LEP synchrotron light) | 1.5e-14, if light runs at the bare v | 5e-7, 4e-7, 6e-7 |

The speed row is stronger than all the coupling rows. In (A) the neutrino and the left electron share one label and so one bare speed; a sponge on the electron alone slows it by (1-c)/3. A plain (untuned) sponge at x = 1 slows it by 1 to 3 per cent.
Partners: charged heavy lepton > 100.8 GeV (PDG 2025); vector-like electron doublet > 1220 GeV, singlet > 320 GeV (ATLAS); light neutrino count 2.9963 +- 0.0074 (PDG 2026).
**Could not open:** the coupling table of the LEP/SLD report (hep-ex/0509008, text cut off before it); TWIST's own W_R limits; the In-107 limits (no abstract); beta-decay delta and zeta limits in the review nucl-ex/0605029 (cut off).

## 4. What the sponge is for
| use | from what strength | survives? |
|---|---|---|
| weightless on the mean, weight = mean of the bias | any, for **any** pattern of mean zero | yes in (A), but this is not the sponge's doing |
| *exact* zero by inside-out order | matters once the leftover, about 0.02 x^3 beats, passes the electron's weight: x of 2e-5 (3.5e-29 m), 2e-6 (1e-31 m) | not in (A): the W's cap is 4e4 times lower or more |
| wave held to the walls | even share in the nearest fifth of space is 0.200; it is 0.21-0.23 at x = 1, 0.30 at x = 3.1 (D), 2.1 (G), 4.0 (C), half at 7, 5, 10 | no: 1-c is 0.34 to 0.38 at the first mark, 0.7 to 0.8 where that fifth holds half |
| halves kept from joining | they are not kept apart at any strength; the joining cancels in the mean. At x = 12 each half is 51 to 61 per cent itself | no |
| wider gap to the next level | never: 4.47 beats at x = 1 falling to 3.24 at 12 (D) | - |
| weight insensitive to depth | the zero yes; the weight per offset is c M0, so 0.94 (x = 1) to 0.06 (x = 12) of the offset on D | - |
| slack against a uniform offset | an offset is felt at c: 10 times weaker needs x of about 10 (D), 6.7 (G), over 12 (C) | no |

**Is "weight = imbalance" more than "the mean is small"?** At weak strength, no. weight = <M>(1 - 2Kx^2) - <M |grad phi|^2>/(hbar v)^2 with lap phi = M; first term is the mean, second is third order. Checked on a pattern without inside-out symmetry (cos x cos y + ...): 0.1874 M0^3 against 0.1875. With M0 = 174 GeV at 3.5e-29 m that leftover is about 3e-21 GeV. So checkerboard, gyroid, stripes or noise do the same.

## 5. Ways out
| way | cost | in print? |
|---|---|---|
| no sponge for the weight: one-signed 174 GeV bias times 2.9e-6 | leaves the small number unexplained, as now | standard |
| wall in a fifth direction, halves on far faces | a direction outside our three; purity then grows exponentially with depth; the weak field must see one face only | Kaplan; single-boundary version 2023/24 says itself that questions remain; Golterman and Shamir object |
| label on the new left half (Ginsparg-Wilson) | the label is not held by any voxel; neutrino in the same sponge; anomaly-free set | proved for U(1) (Luescher 1998); SU(2)xU(1) partly (hep-lat/0111036) |
| kind B sponge plus symmetric mass generation for the unwanted halves | strong many-body interaction, whole families at once; the twins return as ghosts or bound partners according to critics | proposed (review 2204.14271), disputed (2311.12790, 2505.20436) |
| kind B plus mirror partners at 174 GeV y | light charged partners not seen | tried, nearly excluded |

In every one of these the strength of the sponge is free and c is no obstacle. What decides is the unwanted halves.

## 6. Faults in results/sponge.md (sections 3, 9, 10)
- **BL-1, high.** Missing: the strength is capped if the halves differ in label. All its numbers are at 1 to 12 depths, M0 = 5.6e12 to 6.8e13 GeV at 3.5e-29 m; the W allows 174 GeV to 2 TeV, x under 4e-10.
- **BL-2, high.** Title and section 1: "keeps exactly one weightless electron", "weight is imbalance". With both halves labelled alike, as sections 3 and 10 say, the new right half feels W and Z in full, and the imbalance is the weight of labelled-left with labelled-right. That is not the electron's. Section 1 does not say so; section 10 lists it as one mark among six.
- **BL-3, medium.** Section 10, "In numbers: ... 95 to 98 per cent true left". Right as arithmetic (I get 95.1 to 97.7 on their four sponges), wrong as the measure of that mark: with like labels c does not enter. With unlike labels 1 depth already misses by 10 to 40 times: 1-c is 0.046 to 0.097 there against 0.002 to 0.004.
- **BL-4, medium.** Sections 8 and 11: weight from unequal strength was run on three of the four sponges. Run on the three-port one (their script, my copy): mu = 1.38, 0.81, 0.37 at 2, 6, 12 depths. So Q1631's "0.5 to 2.5 on all four" fails below too, and the electron feels 0.69 of the offset at 2 depths and 0.03 at 12, not 0.8 and 0.05 to 0.10.
- **BL-5, medium.** Section 10 on speed names light but not the neutrino. The left electron shares its label, hence its bare speed, with the neutrino: 1.5 to 3 per cent apart at 1 depth against 1e-16 allowed, unless the neutrino sits in the same sponge.
- **BL-6, low.** "Both halves sit on the same walls" for 1 to 12 depths: at 1 depth the fifth of space nearest the walls holds 21 to 23 per cent of the wave. The equal densities are right.
- **BL-7, low.** Section 9, "If this bias joins a left half that has the weak label to a right half that has it too": in this note it does (sections 3 and 10), so this is a statement about the sponge itself, not a side remark for another thread.
- **Right:** four waves at zero; speeds; c at 1, 3, 6, 12 depths (reproduced by own code: D 0.944, 0.634, 0.265, 0.065; G 0.903, 0.460, 0.123, 0.024); section 3's "a label forbids the weight ... on a sponge both halves carry the same label, so nothing forbids it"; "no wall and no distance parts them"; "this bias is not the 174 GeV one"; "an electron feels the mean"; "no support for voxels".

**Could the lines have failed?** Q1627: the count no (theorem), the gap and the zone yes. Q1628: yes. Q1629: equal density no (symmetry), load per wall yes. Q1630: the zero no (theorem), "thicker is faster" yes in principle, but it follows from the smaller K. Q1631: that weight goes in step with a small imbalance no (first order), the range of mu yes, and on the three-port sponge it does fail. The blend is in no line at all.

## Not checked
Sections 4 to 7 of the note; misfits; W loops above tree level on the sponge; whether the time/space split of the weak force (kappa) is measured well enough to exclude the loophole; Majorana-type biases.
