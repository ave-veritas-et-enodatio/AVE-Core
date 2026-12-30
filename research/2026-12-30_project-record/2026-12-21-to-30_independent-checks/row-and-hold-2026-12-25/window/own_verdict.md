# Own verdict, written before opening the saved scripts, the framing or the living document
Own code: own_ramp.py, own_need.py, own_tail.py, own_swap.py, own_band.py, own_table.py (outputs *.out beside them).

## Lower end
Row at rest, 14 places, 28 levels, steps 0.633/0.258. Next level over the light pair: 0.40 beat at zero 0, 0.41 at 0.09, 0.126 at 0.8 (endless row: 0.375, 0.373, 0.091). 0.8 lies close to the edge 0.891.
Sudden: 3.3 % leaves for 0.09, 95 % for 0.8.
Beats N (whole ramp) until less than 1e-4 leaves:
  0.09: linear 63, sin2 29, cubic 33, quintic 29, septic 33, endlessly smooth bump 49, erf(+-6 sigma) 72. -> 30 to 70
  0.8 : linear about 4000, sin2 422, cubic 422, quintic 289, septic 328, bump 422, erf 544. -> 300 to 550, or 4000
So 100 beats is right for neither. For 0.09 it is generous, for 0.8 it is too short: at N=100 5 to 33 % is lost (linear 10 %).
Fall with N: linear N^-2, first-derivative-smooth N^-4, etc: that power is the kink of the ramp and not physics. Physics is only the gap: loss is negligible once ramp >> 1/gap.
The lower end is a time for the RAMP (how long a swap takes), the note's N is the HOLD (how long between swaps). They are equal only if the swap fills the whole hold. The note does not say so.

## One voxel, not the whole electron
Electron over M = 1.3e48 voxels (3.5e-29 m). A swap at one voxel acts with weight 1/M. M/N swaps a beat. Rate of loss P1/N per beat: M drops out.
Life 6.6e28 yr = 1.8e73 beats: P1 < 5.6e-74 N, not 1e-4. That asks (0.09): gaussian-smooth ramp 80 (10-90 %) to 370 beats (whole), tanh about 290 (10-90 %), bump about 8000; linear 2e24, sin2 1e15.
But that counts only loss to the heavy levels. Within the light band no gap protects: a swap is a source at one voxel with frequencies up to 1/N beat. I find by T-matrix on a cubic net that the zero moved at one voxel moves a charge c = 0.0015 (0.09) or 0.08 to 0.21 (0.8) into or out of the light band there, independent of number of places. If the swaps are events: rate c^2/(24 pi^2 N^4) a beat, order of magnitude. At N = 100 and 3.5e-29 m: 1e21 to 1e25 kicks a second, each up to 5.6e19 eV. A life of 6.6e28 yr then needs N of 1e16 to 1e18 or more, i.e. swaps slower than the electron's own weight (beat/mc2 = 1.1e16). Far over every upper end. So with real events no window at any size.
If the swaps belong to the lowest state of the vacuum: nothing can be given to an electron at rest (energy conservation), no ramp, no loss, no lower end from this argument. Toy: one row with filled levels joined to one two-state swap, exact, 5 to 7 places: light level stays for every N; the leak keeps falling with the number of places. FAST swaps are harmless (weight of the bare light wave 0.99 at N = 0.1) and work even between two patterns that are each out of reach (+-1.2) as long as the average is within reach; slow ones need each pattern within reach. So the direction is the other way round. What replaces the lower end: a condition on the average zero (fast) or each zero (slow), the spectral weight, and that no swap excitation with gap under the electron's energy couples.

## Upper end (b)
Gravity's kinetic term for sliding: (c^2/16 pi G) D_ij D_ij. Swaps: C hbar/(c s^2) D_ij D_ij. Ratio 16 pi C (l_P/s)^2. Holds. C = N/2: a hop -J cos(k s), J = hbar c/(s N), L = hbar^2 v^2/(2 J s^2) => N/2 (with -2J cos: N/4). C = g N^2: stiffness times hold squared. Both to within a factor 2 to 4 of convention; the two laws differ by 2 g N.
"Under one" = swaps' share is less than all of measured 1/G. That is no measurement: with a perfect match only the sum is seen. What is measured is the DIFFERENCE between sliding and bending, 6e-15.
No match: largest N at 3.5e-29 m 1e-3 to 2e-2, less at smaller sizes: under one beat at all listed sizes. So without a match no upper end but plain exclusion. Match needed at N = 100: see own_table.out (3.5e-29: 1.1e-5 hops, 5.6e-8 g=1, 1.1e-9 g=50; 1e-32: 9e-13, 5e-15, 9e-17).
Lossy slip: viscosity g N hbar/s^3, damping rate 16 pi G eta/c^2 = 9e25 g N per second at 3.5e-29 m; gravity's waves from 1.3e9 light years allow a lossy fraction of 3e-45 at N = 100, g = 1. So slip must be lossless.

## Upper end (a)
Cost > 3.7 PeV and N < beat/3.7 PeV = 1.5e6 are the same only for a two-state swap standing alone, whose splitting is one or two times hbar/hold. In a joined foam that slides the swap waves have no gap (it must yield to an arbitrarily small push); in a barrier picture the cost is the barrier, not hbar/hold. Also: the fastest charged things are not electrons: 3.2e20 eV cosmic rays, as iron 5.7e18 per nucleon: N < 990 at 3.5e-29 m.

## Table (N allowed with share < 1): hops / g=1 / g=50 / (a)
3.5e-29: 1.9e11 / 3.1e5 / 4.3e4 / 1.5e6
1e-30: 1.5e8 / 8.7e3 / 1.2e3 / 5.3e7
1e-31: 1.5e6 / 870 / 123 / 5e8
9e-32: 1.2e6 / 785 / 111
2e-32: 6.1e4 / 175 / 25 / 2.7e9
1e-32: 1.5e4 / 87 / 12
1e-33: 152 / 8.7 / 1.2
3 l_P: 0.36 / 0.42 / 0.06 ; l_P: 0.04 / 0.14 / 0.02
Room over 100 beats: g=1 down to 1.15e-32 m, g=50 down to 8.1e-32 m, hops down to 8e-34 m. At 0.2 to 3 l_P no N of one or more.
The sentence "over about 100 beats and under 40,000 to a million for gravity": holds only at 3.5e-29 m; 43,000 is g=50, 305,000 g=1; "a million" (1.5e6) is the fastest electrons, not gravity; with hops gravity's is 1.9e11. At the size the Crab allows (2e-32, rest state) it is 25 to 175.
The two ends are not measured limits: lower is a choice of 1e-4 and of a ramp; upper is a wish "under one".

## Could they have failed?
Lower end: the number could; that slow is lossless is textbook. (a): arithmetic. (b): arithmetic once C is chosen; the choice of C could be wrong. (c) nucleus: not worked.

## Which calculation decides
The lowest state of one swap with light's noise and the filled levels round it: its amplitude, gap, and its answer to sliding AND to bending. If the two answers do not agree to 1e-5 or better there is no window; if they do, there is no lower end from ramps either.
