# R1: a light electron by depth

I haven't seen the checked answers; the law in 1 is textbook (Shamir). Programs are in this folder. e2 = 4 pi/137.

**1. Rule.** N equal stages. On each stage the halves are tied with strength w; between neighbors, left ties to the next right with strength 1; both ends open.

m = (hbar c/s)(1-w^2) w^N

The small matrix agrees: ratio 1.011 at N=4, 1.0000000 at N=16 and at N=61. Dropping (1-w^2) adds 0.4 to 1.1 stages.

| | 6 dB (w=0.5) | 5 dB (0.562) | 4 dB (0.631) |
|---|---|---|---|
| electron | 61.3 | 73.7 | 91.8 |
| muon | 53.6 | 64.4 | 80.3 |
| tau | 49.6 | 59.5 | 74.1 |
| top | 43.0 | 51.6 | 64.2 |

N is whole, so w takes up the rest: N=61 needs w = 0.49813.

**2. Sensitivity.**
- d ln m/dN = ln w = -0.69. d ln m/d ln w = N - 2w^2/(1-w^2) = 60.7 (72.8 and 90.5 at 5 and 4 dB).
- To a quarter: w within +0.37% or -0.47%, all stages together. Independent errors add as sqrt(N): 3% per stage gives 23%.
- To today's 3e-10: w to 5e-12 (and s to 3e-10).
- Plain one-copy rows (Wilson): light's force adds 0.030 hbar c/s = 5.9e22 eV, cancelled to 1 part in 1.2e17. Textbook theory: only +15%, proportional to m, no trimming.
- Proton: d ln m/d ln(alpha_s) = ln(E/m), about 35. Same kind: sensitive, nothing big cancels.

Verdict: the smallness comes cheaply; the value is PUT IN (N and w), not TRIMMED BY HAND. That hangs on the bans in 3. Not BY ITSELF: nothing picks N or w.

**3. What else must be set or forbidden.**
- **End-to-end tie g:** m = (hbar c/s)(1-w^2)|g + w^N|. So g must stay below 3.5e-19 (-369 dB). The harshest demand.
- **Jumps over n stages:** the wrong-way kind adds (1-w^2) g (N-n) w^(N-n-1), so g must fall faster than about w^(n+1)/N. The right-way kind is harmless. Both checked.
- **Light's field:** the same at all stages, no swing along the depth. Separate light per stage breaks charge keeping unless depth links carry a field too; then one shared light survives (strength divided by N) plus heavy ones gripping the halves differently. With too rough depth links charge can't cross.
- **One loop (my sum, 4D net with stepped time, bare w=0.5):** w goes to about 0.539 and the leftover grows about 100-fold (N 61 to 69). At 4 dB, 0.631 goes to 0.665. It multiplies m; it doesn't add to it. Below w = 0.414 fast waves in the loop leak more than w^N.
- **Rough fields:** a part ~ rho/N, rho being the density of zero levels of the one-stage rule. It must stay below 2.6e-19. The cheapest field I found making such a level costs 32.8/e2 (4^4 net, compact light), so rho ~ e^-358: negligible. A search, not a proof. It would matter near e2 = 0.8.
- **Dial:** one wave per end needs -1 < w < 1 (dial 1-w between 0 and 2). Beyond that: 3 waves on a 3D net, 4 on a 4D one.
- **Higgs/weak force:** the left half carries the weak label, the right doesn't, so a bare w^N tie between them is FORBIDDEN. The weight must pass through the Higgs. Depth can then make only the grip, 2.9e-6: about 18 stages at 6 dB, not 61. The Higgs' own scale stays trimmed (1.6e-26 in the square).
- **Swings:** 4N per place, 244 at N=61. Empty level: -466 hbar c/s per place, -1.5e101 J/m3, growing as N. Subtracted by hand; it doesn't move m.
- **Top speed:** depth does nothing. Equal steps in time and space match it by symmetry. With flowing time, hop and line must be matched by hand (PeV light surviving asks about 5e-19 on one side); light's force shrinks a mismatch only 18% (rate from memory). A real trim.

**4. No clash.** I take the proof to be arXiv 2508.19329 (I saw only a summary). It forbids a single weightless node PROTECTED by an exact symmetry. It allows tuned ones and three. Finite N has both halves, and its weight w^N is never exactly zero except by tuning (w=0, or g=-w^N). The separate turning of the halves is broken at the middle link. N to infinity isn't a 3D net with finite swings; written as one, its handed charge is no longer counted place by place.

**5. Weak force.** A field equal at all stages grips the far end too, leaving a mirror right half with the weak label. Stopping the field partway breaks its label there; restoring it brings new light waves. Leptons alone also leak (sum of Y^3 = 3/4); with quarks it's 0. Removing mirrors by strong forces is unproven.

**6. Foam.** Conditionally. With hops weighted by shared wall area and one common spin frame, closed cells make the resting wave exact: random 2D foams gave (1-w^2)w^N to all printed digits. With unweighted random hops, or random untied frames, the loss per stage crept to 0.83 to 0.98, like a 1/N tail. It also needs N equal everywhere: Poisson depth gives e^(-N(1-w)), so 85 on average.

**Sure:** 1, 2, tie and jump formulas, 4, 5. **Likely:** loop size, rough fields. **Guess:** 3D or moving foam (untested).
