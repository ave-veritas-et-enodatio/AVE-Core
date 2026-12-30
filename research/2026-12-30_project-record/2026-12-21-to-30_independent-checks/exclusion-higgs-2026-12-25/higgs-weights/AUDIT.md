# Independent check of the step "ripple" (Q843 to Q849, living document section 9HE)

Order kept: test note, own work (own_verdict.md), saved scripts and outputs, result note, section 9HE.
One leak: a file listing and the INDEX row (read after own_verdict.md was written) carry the result's title.

## What I ran (all in own/)
- q843b.py on lib843.py (begun by the earlier checker, finished by me; nothing imported from the lane): both strands, 86 sheets, eight numbers a sheet, twins' partners. Slopes by the expectation of the change in the light states. electron, muon, tau; five kinds of coat (joins, stores, port step, crossing step, both steps).
- q844.py: the three pictures from the recursion (M-4) f(l) = 0.9 f(l+1) - 0.1 f(l-1); several costs of the layer, two outermost stores, two inner ends.
- arith.py: windows for q at 1 to 5 uncertainties, with the averages and with ATLAS 2026 gains; rate W; gluon road; W and top loops.
- No saved script was rerun by me (a helper did that). I read all of them.

## Standard translation
gain = kappa_f = d ln m_f / d ln v. Pull = <+E| dH |-E> = (p/E) v0 d(m/v0). This is right. The nepers are ln(v/m). "The coat also holds the halves apart" = the overlap depends on v; kappa = 1 + a ln(v/m).

## Line by line
| line | own result | could it have failed? |
|---|---|---|
| Q843 | off by at most 4.1e-4 at 0.032 hop, 3.6 % at 0.319 (port step; 2.7 % for the lane's three kinds). Goes as the ripple squared | the small-ripple half no (first-order perturbation theory); the 5 % at 0.3 hop yes |
| Q844 | e/mu/tau: layer -12.2/-7.05/-4.31 (cost 0.01), depths -25.7/-14.4/-8.48, sides 13.95/8.82/6.10 | the sign and leading size no (an exponential); the front factors yes |
| Q845 | formula derived; 783 GeV = 125.13 sqrt(1 + 4.585/0.12) | no |
| Q846 | 95 in 100: -0.032..0.036, one window. Five uncertainties: see F2 | yes, and it depends on the level chosen |
| Q847 | 8.7 / 8.6 / 3.4 for a gain of 2 | no |
| Q848 | 8.68 (six), 2.90 (one); second solution near -2 found before the note was opened | last clause yes, and it failed |
| Q849 | 75.4 ppm at the ripple; 61 for a slow change by W and top | last clause yes, and it failed on the other sign |

In smooth depth the rule is exact at any ripple: with H = kG + M, G M = -M G, G dM = -dM G, the element between +E and -E is (k/E) dm. Derived; agrees with the saved check. It holds because the change of the barrier is put in as instant. So Q843 tests the wave's side of the theorem only; the barrier's own delay is Q845.

## The published figures
Opened: PDG listing 2026 (all averages as quoted); ATLAS slides 2025 (5-12 %, about 25 %); CMS HIG-21-018 page (6 to 12 %, muon 20 %); H to ee under 3.0e-4; Im kappa_e under 1.7e-2 at 8.7e-29.
Not used by the note: ATLAS, arXiv 2608.07332 (August 2026), direct gains with all links free: tau 0.95 (+0.07 -0.06), b 0.93 +- 0.10, mu 1.07 (+0.25 -0.31), t 0.86 +- 0.08; with the charm link free tau 0.96 (+0.10 -0.08), b 0.95 (+0.13 -0.12), mu 1.08 (+0.28 -0.32), t 0.87 (+0.11 -0.09). "Sensitive only to absolute values" for b, tau, mu. CMS: -1.11 < kappa_b < -0.89 is also inside the 68 % range.
The note's gains are roots of rates. That leaves out the total width (58 % of it goes by the b's gain) and production. Putting the b's width back: tau 0.92, b 0.93, mu 1.10. Harmless.
Could not open: the CMS table of kappas; the kappa correlation matrices of either experiment. The windows for q use no correlations, neither in the note nor in mine.

## Faults
- F1 (medium) Title and headline "something else holds the two apart", "the coat cannot do both jobs". Shown: the share does not answer the coat, for tau, b (12 %) and mu (25 %). That holds for any picture, not only three. Not shown: that anything holds two halves apart at all (a bare constant passes, as the note says in its last headline), nor that one coat cannot do both when its effects balance: a layer made at the voxel's scale is far quicker than 783 GeV, so for it only the balance is needed. Section 6 says so, the title and the bold line do not. Section 12 "The measurements say that they are two things" has no condition either.
- F2 (medium) Q846 "holds" at 95 in 100, a level chosen in the script. The only rule fixed beforehand (section 4) is five uncertainties. At five, each particle alone: -0.12..0.14 and a second window 0.37..0.46. In a common fit at 25 units: -0.085..0.089, and with the b at 2.8 GeV a second window 0.36..0.45 (18.4 units). The electron's range is then -0.1..2.1 (common fit) and not 0.54..1.41. The line on Q846 and the headline 0.59..1.37 give no level. That last range also covers only the layer's shared thickness; in this lane each kind has a loss of its own.
- F3 (medium) The electron. "Whatever makes the electron's share so small is not fed from that rail" (section 1) and "a pure number that does not know the coat's level. So it is made where the coat's level counts for nothing" (section 9) are said as facts. The direct limit of 240 leaves -12, -26 and 14 all open. The condition stands in nearby sentences, not in these.
- F4 (medium) "One per cent more coat makes the tau heavier by 0.95 ..." : the sign is not measured for tau, mu and b. The note says so in section 3, and gives up two lines over just this, but the headline and 9HE state the sign. A share that falls as the square of the level, alike for all three, would give -1 and pass; Q846 does not try it, as it ties the share to the nepers.
- F5 (low) 783 GeV is one uncertainty counted from exactly 1. From the measured 0.95: 994 (one), 629 (95 in 100), 381 (five). Headlines give 783 as a bound with no level.
- F6 (low) A gain of 2 for the muon is 3.4 off, short of the fixed five; the headline "one bite" and 9HE say "out" for the muon without that. Sections 2 and 9 of the note do give 3.4.
- F7 (low) "One per cent more coat changes 1/137 by 75 parts in a million": true at the ripple. A slow change gives 61 from W and top (in the saved output, not in the note), and with all charged weights following about 43 the other way. "Less than a hundredth of a per cent" stands.
- F8 (low) Two flashes "1.3 times at the least" for a sum of -2: only if no twin has a gain of the other sign. Up +2/3 with down -8/3 gives 1.0.
- F9 (low) -4.3 for the layer's tau hangs on the cost taken (0.009): -2.9 at 0.0001, -3.9 at 0.001. No verdict turns on it.
- F10 (low) "The larger ends" of the uncertainties: ATLAS 2026 has 0.31 to 0.32 downward for the muon, not 0.25.

## Directly verified / only inferred
Directly: every number of Q843 to Q849 that a headline uses; the listed published figures. Inferred: that correlations change little; 9.1 TeV and the plain wall's 0.87 (textbook memory for the second, first not opened). Not checked: the picture file, the dials "all stores alike" and "port step", quotes from other notes, sections 9CG, 9CH, 9CI (not part of this step).
