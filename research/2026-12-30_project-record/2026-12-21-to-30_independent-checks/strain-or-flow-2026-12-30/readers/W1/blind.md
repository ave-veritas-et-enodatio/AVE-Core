# Blind sums, written before the page or any circuit sheet was opened (scripts in work/)
Only the numbers quoted in the task text were known (47/26, 41/30, 15 squares).

## Lines
- Slow water between two close sticky plates: mean flow = -(h^2/12 mu) grad p, div = 0. Potential lines, off only within about one gap of rims and taps. 3x5 sheet, taps in end squares, middle third: 34.3; gap 0.05/0.2/0.5 of a square with sticky rims: 34.4/35.3/37.4.
- Slow water in a free sheet, no plates: a pure tap/drain flow is curl free and div free, so mu lap u = 0, pressure flat: SAME lines if there are no rims or straight slippery rims (34.3), DIFFERENT with sticky rims (48.1/25.9). The loss is then at the tap mouths, not along the way.
- Frictionless: same lines if started from rest, no swirl, no separated jet. Steady pressure is p0 - rho u^2/2, not the potential. A tap that jets into a pool does not do this; a drain does.
- Jelly between plates, stuck to both, almost incompressible: displacement = -(h^2/12G) grad p. Same lines, for a VOLUME put in and taken out, displacement in place of flow. Reach before squeezing eats it: h*sqrt(K/12G) = 135 to 430 gaps for G = 10 to 1 kPa.
- Free flat jelly sheet, volume put in at one spot and taken out at another: u = grad of a potential solves the elastic equation for ANY two moduli without rims (or slippery straight rims). So two moduli don't matter for injection.
- Free flat jelly sheet, literally PUSHED at one spot and PULLED at another (forces): different lines. Jelly one unit beside the tap: injection 76 degrees outward, push gives 6 to 9 degrees; halfway, 1 off axis: 0 against 90 degrees (opposed forces). Not the same drawing.
- Sheet pushed up at one spot, down at another (membrane or out of plane shear): slope lines are the same potential lines.
- A drain for jelly: a place where the same finite volume has been taken out ONCE and the hole is then held shut. Not a rate.

## Costs
| | start | keep | stored | burnt | pump stops |
|---|---|---|---|---|---|
| slow water | next to nothing | pressure x flow, for ever | next to nothing | all of it, in the whole layer | stops in h^2/(pi^2 nu), 0.1 s for 1 mm water |
| frictionless | half L Q^2 once | nothing, IF drain is led back to tap and the speed is recovered | half L Q^2, motion | nothing | goes on if the loop stays open; shutting it is water hammer |
| jelly | half V^2/C once (half as much again and more burnt if fed from a constant pressure: supply gives 2x, half burnt) | nothing if the valve is shut | half V^2/C, strain | nothing | valve shut: stays; valve open: springs back |
Pump pays at the start in all cases; for water it pays for ever.
The two lossless ones are mirror images: strain is kept by an OPEN circuit, flow by a SHORT.

## Shares
3x5 squares as nodes. Taps in columns 1 and 5: 36.8/31.6 mid, 47.4/26.3 only at first seam. Taps in columns 2 and 4: 47.37/26.32 = 9/19, 5/19 at every seam, R = 18/19. Smooth sheet with those taps: 40.6/29.7 on the middle line, but 45.8/27.1 on the seam line where the net is cut. So like for like 47.4 against 45.8.

## Forces
Same number, opposite sign. 3D: rho Q^2/(4 pi d^2) together for like drains AND like taps; q^2/(4 pi eps d^2) apart for charges. Midplane sum gives it directly: crowded side-by-side lines lower the pressure in a liquid (Bernoulli), raise it in an electric field. 1 l/s drains in water 10 cm apart: 8 mN together.
Held flow against held pressure: at the same state the force is the SAME (+dT/dd at held flow = -dT/dd at held impulse). It does not turn the sign. What turns it: store in motion against store in strain. Held unequal pressures can turn the weaker drain into a tap (head ratio under a/d), then the sign turns because the flow did.
Slow water: no Q1Q2 force; a small mouth is only dragged along with the flow: like drains together, like taps apart.
Jelly: like injected spots push apart (energy up when closer).

## Charge and magnet at rest
- Walls and seams: static charge, E only, capacitors only; static magnet, B only, coils only. Other assignment (E = bead speed, B = twist): the other way round. Source-free Maxwell is the same under the swap. True, borrowed duality.
- "Every drawing": FAILS as said. Maxwell in empty space is unchanged by turning E and cB into each other by any angle, not only 90 degrees. In the drawing turned by 45 degrees a lone charge fills walls and seams half and half, and no meter tells. Saved by asking that the drawing respects a film run backwards (strain keeps its sign, flow turns): only 0 and 90 degrees left.
- Moving: in a net gliding past at 370 km/s a charge at rest beside you has 1e-6 as much in coils as in walls. "At rest" must mean at rest in the net.
- Charge plus magnet at rest: energies just add (no cross term), but power V x I goes round for ever and there is angular momentum: 1 T ball, 1 cm, at 10 kV: 3.7e-13 J s. So both kept, and net not idle. Meter sees the momentum but it is the same in both drawings.
- An electron is always both: cB/E on its axis = 386 fm / r: equal at 386 fm, 0.4 % at 1 angstrom. "A charge alone" is an ideal.
- Electret: fills capacitors only, like a magnet fills coils only. No break.
- Dyon: E and B parallel, no power round it. If every particle had the same ratio it would be called a charge. So which is "charge" is a convention there. Supports the point.
- Net of beads: a lone charge means beads that stream for ever and never pile up; a net with ordinary springs cannot do it, needs springs that resist turning only.
