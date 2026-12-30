# Challenge of D1, C1, C2 (sphere-angle)
Own code: sw.c (Swendsen-Wang, exact rotor kernel in time, srs net built independently as the K4 cover; contact field left out), ar.py.
Outputs: a1-a3 (256 spheres, dt 0.1), b1-b3 (dt 0.2 and 864 spheres). Control: 8-sphere cube J/U=1/6, 0.242-0.244 against the auditor's exact diagonalisation 0.2426.
- Rest energy/U: 0.230 (J/U=.1667), 0.136 (.21), 0.073-0.079 (.23; both sizes, both time steps). The auditor's 0.067 at .23 is about 10% low; same conclusion.
- Top one-unit level (staggered correlator, J/U=.23): about 0.83-0.85 U, so span/rest is about 10. Measured, not inferred; the top level may decay, so approximate.
- Not refuted by the simulation: rest energy > f at the simulated points. 0.075U > f=0.00634 for U > ~0.085. "Above f for every J, I" is unproven beyond U/6, not shown false by Monte Carlo.
- RESULT's own first-order formula at the alternative edge W/6 it names in section 4 gives rest = 0.68-0.79 f as U->0, i.e. d about 1.67-1.93 fm. This breaks the literal wording within the note.
- Mitigation: RESULT 5 and 9 say "first order in J ... nothing beyond", 5.1 and 5.3 say "below the edge", and the edge is "about" and a "frozen estimate". Sections 0 and 1 drop these conditions. The frozen method was followed.
- S4 and S6 verdicts: no pass is shown. Field-included behaviour near the edge was not computed by either side.
