# Own verdict, written before opening any script, output or result (order step 2)

Own code: WORK/own (foam3.py, hank.py, foam_hank.py, ctrl_cont.py, ctrl_reg.py, conv.py, mirror1.py, anneal2.py, series24.py, light24.py, poles24.py, poles24b.py, neg24.py).

## Translation
- Mirror test = Osterwalder-Schrader reflection positivity (RP). "Chance" = Hankel form C(ta+tb). OK as a translation, with two cautions:
  (i) RP bundles a positive metric AND a self-adjoint transfer matrix that is the same at every beat; it is not the same as "no probability is lost". A closed system in a random real-time background has chances >= 0 adding to 1 and still no RP average.
  (ii) it is a statement about things that lie wholly beyond the cut. A cell-wise constant field "at the cut" uses a flash that may lie before the cut.
- R = K^2 S(K). OK. R non-decreasing follows from Kallen-Lehmann: d/ds [s/(s+m^2)] = m^2/(s+m^2)^2 >= 0.

## The rule (a)
Derived: S(s)=int rho(m^2)/(s+m^2)+contact, rho>=0 -> R rises; then G(0)>=R(s0) int d^DK/K^2 = infinity for D>=2, also for a purely massive spectrum of finite weight (every mass diverges by itself). Only escapes: rho=0, a constant.
So it is a true THEOREM for: one local scalar field (or a gauge-invariant one), average two-point function exactly rotation invariant (translation average in time is already enough to lose it, see control), defined at a continuum of positions, RP of the average, finite mean product of two fields at distance ->0.
It could not have failed. What it does NOT cover:
 1. non-local fields (entire form factors, string-like): S-matrix closed, exactly Lorentz invariant, finite noise; Kallen-Lehmann is not available. To be looked up.
 2. causal sets (real time): positivity by construction, spectral support is what goes.
 3. strewings in which flashes cluster. Own example: strew open Brownian paths (killing rate m^2, starts j) in 4D and flashes at rate kappa along them, one sign per path. Density n=j kappa/m^2 is finite, the mark is bounded (+-1), exactly rotation invariant, and the two-point function is n delta(x) + 2 j kappa^2/m^2 G_m(x): S = n[1+2 kappa/(K^2+m^2)] - Kallen-Lehmann positive, R rises. So "finitely many flashes, bounded mark, no direction" does NOT by itself force a chance under nought at the level of the two-point function. The noise "at a point" diverges there only because two flashes of one path sit arbitrarily close (pair density ~1/r^2). So "no other strewing can mend it" is only true for strewings with bounded pair product.
    In D=2 fully RP example: points strewn with intensity :exp(+-beta chi):, chi a massive free field (Cox process).
 4. per-foam statement: see (b).

## (b)
- A single foam of a homogeneous strewing is not its own mirror image; RP can not even be asked of it. A foam that IS its own mirror image passes exactly (own proof: only ties across the cut are i--theta i with weight >0; own numbers: least/greatest 1e-13, 4 foams of 512 sites). An average of positive foams is positive; the homogeneous average is not an average of such foams, that is where the minus comes from.
- The homogeneous average loses RP for a REGULAR net too, whose books are closed (own numbers below). So "average has a chance under nought" does not show "the vacuum loses something".

## (c) own strewing, D=3, L=12, 12 foams; D=2, L=40, 8 foams
- R (cells, piecewise constant): 0.985 at 0.64, 0.848 at 2.03, 0.558 at 3.5, 0.450 at 4.0, half at 3.77; 0.055 at 10 (0.057 on a finer grid).
- R asked at the flashes themselves (point sampling): RISES: 1.07 at 0.66, 1.69 at 2, 4.0 at 4, 23 at 10 (contact term 0.232 per flash). Its part off the contact falls like the cells (0.74 at 2, 0.34 at 4).
- CONTROLS looked at the same way: regular cubic net in cells: half at 4.25, 0.095 at 10. A perfect continuous vacuum averaged over the very same Voronoi cells: half at 1.95, 0.027 at 10.
- Least mirror value over greatest, wave 2, seen at 0 and 1/2: foam -8.8 %; regular net at rest, shifts in time averaged -8.6 %; regular net all shifts and directions -10.0 %; perfect continuum averaged in cells -6.6 %; foam at flashes off contact -7.4 %. Seen at 1/2 and 1 only: foam +0.7 % (none).
=> size and place of the effect are set by the looking (cells about one spacing wide), not by the disorder. The test as laid down can not tell flashes from a lasting net or from a perfect vacuum seen coarsely.

## Verdict per line
- Q2029: holds except its last clause: R(10)=0.055-0.058, not under 0.05. Half at 3.77. Could the fall have failed? No: any cell-wise constant field must have R->0. Place of the half point could have.
- Q2030: number holds (-8.8 %). Could not have come out >=0. Meaning claimed (flashes lose something) does not follow from the number: closed-book control gives the same.
- Q2031: holds (D=2, wave 0.3: within 0.07 % from t=2 on). Could hardly have failed (dual weights make linear fields exact).
- Q2032: holds: half at 3.86 -> 3.97 (+3 %) with det'^(-1/2), D=2, 64 sites (reweighted, effective sample 811 of 3000).
- Q2033: phase holds (standard). Electron: holds only for a mirror half-way between two beats; on a mirror through the voxels all 1728 of 1728 waves fail (-100 %), because of the partner level at k4=pi.
- Q2034: 0, 1/240, 2/405=1/202.5 for a phase; 6x for the electron (1/40, 4/135); light 0, 1/640, 1/540. All right in the posture whose slices are the closest packing (no tie along time!). In the other posture (each voxel tied to its own future) the signs flip: -1/240, -1/202.5. So "holds on to its own past as firmly as to its neighbours" and "slices are the closest packing, +1/240" are two different postures of the same net.
- Q2036: phase and light: hold (standard: site mirror, no tie or triangle crosses the cut). Electron: loses, but more than the line says: half of all waves (2080 of 4096) have a pair of COMPLEX levels, and the negative-weight level is not at 2 to 4: it starts at zero (level p/3 for a small wave p, sign (-1)^t). A figure between 2 and 4 can only come from leaving out this partner.
