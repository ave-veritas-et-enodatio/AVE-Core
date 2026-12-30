# Challenge of the backreact findings
Method: chal.py / chal.log. The ring matrix comes from the researcher's own build() (copied br_dress.py), turned into Bloch form;
the sent-and-back term uses an explicit first-order-in-K current. None of the auditor's code is used. Jitter weight assumes the contacts are equivalent.
- D1/C3 upheld. L=6/8/10 1/L^2 fit gives 1.493/1.440/1.324. L=24 already gives 1.520/1.463/1.344, L=40 1.540/1.480/1.360.
  Error times L is nearly constant (1.23 to 1.12), local exponent 1.03-1.07. A half-shifted grid also passes the quoted limits
  (1.549/1.487/1.367 at L=32). Limit 1.568/1.503/1.382. The jitter part alone does go as 1/L^2 (exponent 2.00), so its 0.0014979 limit is right.
- C2 upheld. Direction: the RESULT is too low, not too high. Like for like at L=10 (still 0.8044 alpha, saved JSON): 1.79 to 1.59;
  in the limit 1.80 to 1.59. B6 unaffected.
- D2/C4 partly. Two powers confirmed, tail numbers reproduced. RESULT 2.7 itself derives the formula for jitter only and gives
  the other term as roughly d/w, so the fault is in section 0 and in the "no bend / pure power" inference, not in 2.7's derivation.
  Cumulative crossing: 7-8 d (t=1/12; auditor said 8-10), about 26 d, about 125 d. Part of the 20 d excess in the RESULT's table is
  block graininess (infinite net 2.9/3.9/5.6 against 3.7/4.4/5.4). No sign of an envelope; that conclusion survives on another argument.
- D3/C1 partly. Arithmetic confirmed (U = 4.89, 6.92, 9.79). But B3 as frozen names U=1 and 0.25 and holds; the RESULT says "every
  pair the frozen range admits". The branch's earlier one-angle RESULT 5.2 already tabulates ratio 1 "by choice" at U=6.92 and
  0.025 at U=100. So it is known on the branch, but not said or cited here. U=9.79 at the edge has t=0.816, above the 0.612 where that note
  says the unit outruns light; U=4.89 and 6.92 are below it.
