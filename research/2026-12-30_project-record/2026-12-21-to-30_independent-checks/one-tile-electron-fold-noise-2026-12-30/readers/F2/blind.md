# F2 blind notes. Part 1: on paper, before any program of mine and before opening the author's.

## 1. The stretch as a product
Cut the net at a fold. Across the fold there are only straight links (square to it) and closed loops made of a path in one half,
a straight link, the mirrored path, a straight link back.
Fields on one side: light's phases on links of that half, psi and psibar of that half.
Mirror rule Theta: psi_x -> psibar_x' g_t, psibar_x -> g_t psi_x', phase U on a link -> conj(U) on the mirrored link, numbers -> conj.
Hop rule under Theta: psibar_x (r - g_l) U psi_y -> psibar_y' g_t (r - g_l) g_t conj(U) psi_x' = psibar_y' (r + g_l') conj(U) psi_x'.
That is the net's own backward hop on the mirrored link. So the mirrored half carries exactly Theta(weight of the half). r, mass, link weights: any real numbers.
Straight link through the fold with the phase set to 1:
  psibar_x' w(1+g_t)/2 psi_x = Theta(psi_x) w (1+g_t)/2 psi_x          a square, sign +
  psibar_x w(1-g_t)/2 psi_x' = Theta(psibar_x) w (1-g_t)/2 psibar_x     a square, sign + (one swap)
With a general r: need g_t(r+g_t) >= 0 and -(r-g_t)g_t >= 0, both 1 +- r g_t >= 0, so |r| <= 1.
|r| = 1: rank 2 of 4, one electron and one positron level (two spins). |r| < 1: sound, but doubled levels.
So the crossing operator is C = w^(number of electrons + positrons) times "no particle in the wrong spin half": C >= 0.
Light across the fold: product over loops of f(W conj(W')), f with all Fourier parts >= 0. exp(b cos) has parts I_n(b) (Z_q: a finite sum of those), all >= 0 for b > 0;
odd ones negative for b < 0. b = 0: light does not get across at all (rank one).
So the law over there-and-back is M = R* T1 R T0 with T0, T1 >= 0; same eigenvalues as (T1^1/2 R T0^1/2)* (T1^1/2 R T0^1/2) >= 0.
R is the sum over everything inside a half. It is ANY operator. It may be negative, complex, not invertible.

## 2. Conditions, one by one
 1. Every link through the fold straight, from a part to its own mirror image. (A slanted pair x to y' , y to x' gives a cross term, needs a matrix in (x,y) without negative eigenvalues; cos k changes sign, so it fails.)
 2. Phase on straight links = 1: allowed, because these links share no part with each other (a forest) if there are at least two layers per stretch. If not fixed, summing over them projects on Gauss's law, commutes with all, also >= 0.
 3. Loops through the fold: path times mirrored path, strength > 0. Loops of other shape must form a positive matrix.
 4. Spin factor on the crossing |r| <= 1, exactly 1 for one level per wave.
 5. Light's measure: same for link and mirrored link, product over halves (flat sum over phases is). A gauge term that couples the halves (Lorenz) breaks the plain form; then only gauge free questions are sound.
 6. The mirrored half carries the complex conjugate. Inside a half: anything.
 7. Electrons summed out: det(D[U]) does not split into halves and may be negative for one kind. Not needed that it is positive: it is trace of R[U-]* C R[U+] C, a kernel of positive type.
    It must be used as it comes: |det| or a root of det has no such form.
 8. BOTH folds must be sound: fold 0 gives chances >= 0, fold 1 gives M >= 0.
 9. Highest eigenvalue is the vacuum; that it is one state and has no charge or wave number is NOT given by M >= 0.
Verdict on paper: yes, M >= 0 with light on, exact, any strength, any L. A theorem of the Osterwalder-Seiler sort, borrowed.

## 3. What I expect to be weak
(i) The stretch itself reads the same up and down (L like layers, two like folds). Then R* = R (after the sideways half step), so X = T^1/2 R T^1/2 is hermitian and M = X^2.
    The net already repeats after ONE stretch, and the law of that one repeat is X, with eigenvalues of both signs. Taking there-and-back squares the sign away.
    Chances at the fold are fine (T >= 0), but one-stretch fades can be negative: a beat plus half a turn. sign(X) is an extra kept label.
(ii) For one free wave k, space inversion times time reversal makes the electron's R a real quaternion; hermitian on top of that makes it ONE REAL NUMBER q0(k).
    So q0(k) = 0 is one condition in three dimensions of k: whole SHEETS of waves that never get across, not lonely points.
    Where inner levels are E = a +- i w: q0 ~ exp(-aL) cos(wL + phase). Number of sheets grows like L. Depth infinite on the sheet: extra beat (1/L) ln(1/|cos|).
    Share of waves with an extra beat above d (per layer): about (2/pi) exp(-L d). So the spikes get more and thinner. A hundred waves cannot see them unless one looks for the sign of q0.
(iii) Log of M: ln|k - k0| on a sheet gives a tail 1/x in one dimension, about 1/x^2 in three, prefactor per sheet 1/L, number of sheets ~ L: tail does not go away with L. So not a short reach, for waves of the size of the link.
(iv) Light on: on a fold plane new terms of the same dimension as the hop are allowed (time hop and space hop weigh different), size alpha times a number per fold, so pace electron against light off by ~ alpha/L, NOT times (k x link)^2. With L = 1e8 that is ~1e-11 to 1e-10. The (k link)^2 price holds for free waves whose fold weight is set by hand (closure: sum of weight x direction = 0 at each part).
(b) A push in one half only: R[J]* R[0], no longer a square. A meter inside the stretch: matrix elements fine, chances not guaranteed. But the unsound inner levels sit at ~ 1/link, 1.2e11 GeV; at 10 TeV weight ~ (Q link)^2 ~ 1e-14.
    Beams do act inside a stretch in time (hbar/10 TeV = 6.6e-29 s against 5e-28 s). In principle the meter is itself electrons and light, so part of M; far folds read it off.
(c) M >= 0 has one real log. E = -ln(M)/period has no "up to h/period", the law exp(-iHt) keeps E exactly, for any t. If someone steps the net itself in time instead, only up to h/period = 3.9 TeV (there and back, L = 1e8 layers of 1.6e-27 m). With the single stretch X: a half turn, sign label.
    Waves on the sheets have E = infinity and must be dropped from the space.

# Part 2: my own numbers, still before opening the author's program
Programs: fold_light.py (operators), check_det.py (trace = determinant, 14 digits), small_sum.py, three_places.py (second method, up to 4 places and 32768 settings of light), tests.py, tests2.py (tests2 corrects tests.py: a push psibar g_t psi keeps its sign in the mirror), d4_spikes.py, d4_levels.py, d4_sheets.py, d4_tail.py. Printouts beside them.
- Folded, light on (Z2, Z3, Z4; 2 to 4 places; L = 2, 3, 4; with and without hop): lowest/highest between -3e-16 and +2e-11, no imaginary part above 2e-17: not below nought to rounding.
- Unfolded, light on: chances on a layer -0.62 to -0.66 of the highest. Fade over two layers -0.002 to -0.010, imaginary up to 0.0125.
- ONE stretch only (L odd, returns to the same places): hermitian, lowest/highest -0.0007 to -0.005, 16 of 64 levels below nought with Z2. That is also what a meter on the middle layer reads as "chance".
- Conditions broken one at a time: loops through one fold with strength below nought -0.146; mirrored half not conjugated -0.67; spin factor r = 1.2 on the crossing -0.08, r = 0 or 0.5 fine but 256 levels in place of 16; slanted pair -0.48 to -0.76. Complex and negative strengths inside with the conjugate in the mirror: fine.
- Phases on the straight links summed over in place of set to one: same levels, fewer kept.
- Electrons summed out: weight real, no need of its sign; the root of the weight breaks it (-0.011 at hop 0.6).
- Push in the way out only, 0.1 on the middle layer: law not hermitian by 0.0057, chance -3e-5 of the highest.
24 links, free waves, L up to 64:
- G_a is one real number (2e-15). 79 percent of waves have inner levels that are not real, from k link = 1.94 on. Half of all waves have G_a < 0.
- Sheets of waves that never get across: 1.1 L per 2 pi of straight line (2.5 at L=3, 8.0 at 8, 16.9 at 16, 34.8 at 32, 52.9 at 48). Nearest sheet: k link 3.08 at L=3, 2.19 at 8, 2.00 at 16, 1.93 at 48. Depth infinite at every L (logarithm). Share of waves with extra beat above d per layer about 0.5 exp(-L d).
- Reach of the log: at 22 to 31 cube edges 4e-4, 2e-4, 1e-4 for L = 4, 8, 16 against 2e-14 on the straight cubic grid. Falls like 1/distance^1 to ^2, no end.
- Slow waves: short by 0.17 to 0.19 (k link)^2 / L with fold weight 3 sqrt2 (closure) and the twin layers 2/3 layer apart.
- Fold weight off by 1 percent, mass put back: pace off by 0.0105/L for ALL waves, not times (k link)^2.
