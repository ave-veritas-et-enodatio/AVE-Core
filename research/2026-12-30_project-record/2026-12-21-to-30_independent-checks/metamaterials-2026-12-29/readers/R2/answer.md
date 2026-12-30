# R2, answer
Setup: a = 4s/sqrt3, T = mean first hop, lambda = Fu-Kane-Mele second hop, m = weight as energy, K = s/(sqrt3 hbar c). tau = the two places, s = spin. Own algebra, checked by exact 4x4 and 12x12 matrices (programs a1 to a4). I knew the model beforehand.

**1. Sure.** Light waves sit at X = (2pi/a)(1,0,0), Y, Z: three four-level points, three left plus three right halves. At X, to first order in q:
H = -aT q_x tau_x + 4 lambda a (q_y s_y - q_z s_z) tau_z - m_x tau_y.
- m_x = t1+t2-t3-t4, m_y = t1+t3-t2-t4, m_z = t1+t4-t2-t3 (size is the weight).
- At 4 lambda = T nothing else is light (line X-W reaches 8 lambda; L 2T; Gamma 4T). With weights, m_x m_y m_z of either sign gives a topological insulator, so outer faces carry extra light waves.
- Protection: time reversal, inversion and the diamond screws/glides together.

**2. Sure.** The weights turn into each other like (yz, zx, xy). Each is odd under half-turn screws about the two other axes; there they act like gamma5. So the full net forbids all three.
- One odd port gives three EQUAL weights and keeps the threefold turn, but singles out one body diagonal. Four unlike ports (needed for three unlike weights) leave only inversion.

Gradient-free terms at X that time reversal allows (six):

| term | does | forbidden by |
|---|---|---|
| 1 | shifts energy | nothing |
| tau_y | the only weight | screws, glides |
| tau_x s_x (gamma5) | moves left against right in energy | inversion, mirrors |
| tau_z (A unlike B) | splits into 4 Weyl points per copy, 12 in all | inversion |
| tau_x s_y, tau_x s_z | same splitting type | inversion, turns |

The second weight, tau_z s_x, is forbidden by time reversal and, separately, by inversion.
- So without mixing, weight needs port-type unevenness; uneven third neighbors do it too. Uneven second neighbors alone don't (free waves).
- With mixing: 66 terms, 9 of them weights (a real 3x3 left-right matrix). At most one weight keeps x, y, z alike (point groups 23 or -43m). It ties left of one copy to right of the next, and gives three EQUAL weights. It must break inversion, because the glides squared are the lost half-steps, and splitting terms are then allowed too. Three unlike weights always break the likeness.
- Outside field: one unchanged by the net's turns can't give weight. It must be a triplet like (yz, zx, xy), or multiply uneven ports. A true weak Higgs doesn't fit: both halves share the same swings, so they can't carry different weak charges.

**3. Sure for the plain rule, 4 lambda = T, equal lambdas, first order.** dc/c in direction n:
- X: K( m_z xy + m_y xz - m_x yz)
- Y: K( m_z xy - m_y xz + m_x yz)
- Z: K(-m_z xy + m_y xz + m_x yz)

K = 2.93e-19 per MeV. K m = 1.5e-19 (e), 3.1e-17 (mu), 5.2e-16 (tau). All three copies, the electron too, carry the tau-sized skew: +-2.6e-16 at the extremes.
- Symmetry: at first order only yz, zx, xy skews, with two free numbers: A (own weight) and B (others' weights). Straight-axis skews are second order (1e-30 to 1e-29). Nothing forbids A or B, and nothing forces them: "must" means "not forbidden, so expected". Example: lambda_ij proportional to t_i t_j gives B doubled, A sign flipped.
- Both can be trimmed: equal third hops 3T/7 plus uneven second hops give A = B = 0 (checked). To reach 1e-21 at 1e-31 m: B to 6 digits, A to 2 or 3.

**4. Sure.** No. Along: aT/hbar. Across: 4 lambda a/hbar. Equal only if lambda = T/4. X has one special axis, so the net can't force it; only a point with cubic symmetry (Gamma) could. It's trimmed by hand to 20 or 21 digits, at any part size, and light must match.

**5.** Paper (read): two Yb+ clocks, same line, fields in unlike directions, watched as Earth turns: it compares the electron's motion with light, i.e. the electric pull; the spin-1/2 nucleus drops out. Fitted: c_X-Y, c_XY, c_XZ, c_YZ with errors 0.8 to 1.6e-20. So "1e-21" is the order claimed, not each component. XX+YY-2ZZ (Earth's axis) isn't among them.
- Light with the common skew K(m_x yz + m_y zx + m_z xy) leaves -2K m_own: electron 3.0e-19 yz.
- Light skewed exactly like the electron copy: electron zero, muon up to 3e-17, tau 5e-16. A skew shared by everything (nucleons too) is only a change of coordinates. The three copies can't all share it in the plain rule.
- Muon, tau limits: about 1e-11 and 1e-8, one-sided (hep-ph/0610324, read). My threshold 2m^2/E^2 with 1.4 PeV photons (from memory): 1e-14, 3e-12. The skews pass.
- Likely: tau loops pass about 5 percent of the tau's skew to light, 5e-17, spoiling the hiding.

**6.** Untrimmed pace ratio: NO size passes. With lambda = T/4 set by hand (peak-to-peak dc/c < 1e-21):
- plain: s < 1.9e-37 m (c_jk convention 3.8e-37), 80 times below the Planck length 1.6e-35 m; 1e-20 allows ten times more.
- light sharing the common skew: 3.3e-34 m (about 2e-36 with loops, likely).
- A and B trimmed too: 1e-31 m passes.
