# A steady push on the voxels' surface: can it supply the bend that is the electron's weight, does the shape hold, and how strong would it have to be? Definitions and tests

**Date:** 2026-12-24, 19:43Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Ten lines, Q500 to Q509 (Q208 to Q299, Q300s, Q400s and Q600s are kept for steps that run beside this one). **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: shapes of least energy, small ripples on fixed shapes, sums over levels, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the shape of one smooth surface that runs through all voxels and ports, at rest, under a steady push. *Where:* bulk, alike at every voxel; ripples of every wavelength down to next neighbors. *How fast:* at rest; and how slowly the push may change over billions of years. *How strong:* small signal for the ripples; the electron's own pull on the shape to first order. *Depends on our net:* the numbers do; three nets are tried.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight. The voxel's spacing is taken at $5\times10^{-28}$ m, the coarsest used on the branch, and beside it at $8\times10^{-32}$ m, the ceiling that fast electrons put on the matched surface.
**Put in by hand:** the two-part wave with spin tied to motion, exclusion's sign, a half-full sea, and the electron's top speed set equal to light's. **New here, and also put in by hand:** that the surface has a tension, a resistance to bending, or both; that a net holds the voxels in place; and the push.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, in the project chat at 19:13Z: "Even if it's slow, that doesn't mean it's not continuous process, right? So even if a new voxel doesn't appear right away, that pressure of another one starting to form could always be there." And at 19:14Z: "Feels like this should map pretty cleanly to cavitation. What do you think? A consistent cavitation rate?" Ideas, not rulings.

The last steps left one number open. The electron's weight is the average bend of the voxels' surface. If voxels and gaps were exactly alike it would be nought. They have to differ by about three parts in $10^{16}$ of all space at the coarsest spacing. Why almost alike, and why not quite?

## 2. The model

- **The surface** separates voxels from gaps. H is its bend at a point, counted as positive where a voxel bulges. R is the voxel radius, half the cube root of the space per voxel. *Share* is the part of space inside voxels.
- **Tension** $\gamma$: energy for each unit of surface, as in a soap film. **Stiffness** $\kappa$: energy for bending it, as in a thin plate or the skin of a living cell. **Uneven push** P: the pressure inside voxels less the pressure in gaps.

$$E=\int\big(\gamma+2\kappa H^2\big)\,dA-P\,V_{\rm voxels}.$$

- **A small ripple** u, counted outward from the voxels, changes the bend by $\tfrac12Lu$ with $L=-\Delta-|{\rm II}|^2$, where $|{\rm II}|^2$ is the sum of the squares of the two bends at a point. Round the balanced surface, which has no average bend anywhere,

$$E=\tfrac12\int\big[\gamma\,u\,Lu+\kappa\,(Lu)^2\big]dA-P\int u\,dA .$$

  A ripple *loses surface* if $\int u\,Lu<0$.
- **Two different pushes.** *Uneven:* a voxel grows at the cost of a gap. *Even:* a new voxel comes with its own gap, which makes more of everything and of the surface too. An even push cannot tell the two sides apart. In circuit words it is common mode and the electron's weight is differential mode. The surface's symmetry is the balanced bridge between them.
- **Grant's picture in these words:** a voxel that keeps trying to form *in a gap* is an uneven push. New space, voxels with their gaps, is an even one.
- **What may move.** *Open:* each side keeps its pressure. *Sealed:* each side keeps its total space, but contents run freely from voxel to voxel. *Every one sealed:* each voxel and each gap keeps its own space. *Held:* no voxel and no gap moves as a whole. A voxel's own part of the surface is what lies nearer to its center than to any other voxel's; the same for gaps.
- **Offset** $\delta$: the voxels' share less the balanced one. **The push's work** $W=P\,\delta$ for each unit of space.

## 3. How the electron tells on the push

An electron weighs less where the surface is less bent. So it pulls the surface flat round itself, a little. Two electrons then feel each other through the surface, and one electron feels itself. *By head,* the strength of both depends on W alone, whatever the stiffness, the spacing or the push are one by one: in natural units the pull is $m_e^2/W$. Its two traces are a shift of the electron's magnet and a change in how electrons and positrons scatter.

## 4. What would count

Four things have to come out together. The push has to give a bend in proportion to itself, so that the weight's *form* comes from the medium and only its size is set. The shape has to stand against every ripple. The strength needed must not be seen in the electron's magnet or in collisions. And nothing measured may rule out a push that is always there: the electron's weight is the same to high precision over billions of years, light is not scattered, and the oldest light is smooth.

## 5. Expected by head before this note was fixed

- **Tension alone gives the form.** *Standard:* on a soap film $P=2\gamma H$, with one bend everywhere. In cavitation words the bend is one over the radius of the critical bubble, the size above which a bubble grows by itself. For the electron that radius is $5.8\times10^{-13}$ m, one and a half times its own length.
- **Tension alone does not hold.** *Standard:* two soap bubbles joined by a straw do not stay equal; the smaller empties into the larger. The balanced film has the most surface of its family, so it sits on a hilltop. *By head* the loss is there for ripples of every wavelength, so sealing the two sides does not help. So Q500 and Q502 can hardly fail, nor Q501 on the four-port net, where stored films already show it.
- **Stiffness should hold it.** Bending always costs energy. The steady push then gives a steady average bend, $0.147\,PR^2/\kappa$, and the pushed side grows. That much follows from the stored films. *Not known:* how much tension of either sign it can stand, and how unevenly the bend is spread over the surface.
- **Every voxel and gap sealed:** not known. If tension alone holds then, the weight is a matter of trimmed spaces, and a push is only a reaction to them.
- **A reason for the balance.** A surface that gains by being larger, and is stiff enough not to wrinkle, picks the balanced shape, since that has the most surface. The electron's own sea could supply it if its shortest wave is fixed; if the number of its waves is fixed I expect the opposite. Not worked by script.
- **How strong.** W has to be at least $10^{35}$ to $10^{36}$ J/m³. The push that goes with the measured expansion, some $5\times10^{-10}$ Pa, does about $10^{-25}$. So it falls short by some 61 powers of ten.
- **Not a rate.** The expansion was some 23,000 times as fast when the oldest light set out, and the electron weighed the same.
- **Flaws left over** from forming would scatter light at the coarsest spacing, and would not at the finest.
- **The largest mark against, already:** something has to tell a voxel from a gap, or there is no uneven push. The medium as defined has nothing that does.

The figures for measured limits are from memory at this commit. They are to be looked up after it.

## 6. The lines, fixed before any is worked by script

- Q500: "method: on the four-, three- and eight-port nets the surface of a film changes with the space inside by twice its bend, worked from films 0.02 of share to either side of one made 0.05 above the balanced share, to 2 per cent"
- Q501: "hilltop: on the same three nets the film with no bend has more surface than the films made 0.05 and 0.10 of share to either side, and the bend falls as the share rises, by between 1.2 and 3.5 over the voxel radius for each whole unit of share"
- Q502: "tension alone, sides sealed: on the film with no bend of each of the three nets some ripple loses surface at every place of a grid of six by six by six wave vectors set off from the middle"
- Q503: "tension alone, every voxel and gap sealed and held: on the four-port film with no bend no ripple loses surface, at the middle or at any place of that grid"
- Q504: "a surface that resists bending, held, with its sides open: the film with no bend of each of the three nets stands at the middle and at every place of that grid for any tension from -a to +b times the stiffness over the radius squared, with a and b both between 0.3 and 5"
- Q505: "the weight's form: on the balanced four-port film with stiffness and no tension a steady uneven push P gives an average bend of 0.147 P R^2 over the stiffness to 3 per cent, the pushed side grows, the most bent place is bent less than three times as much as the least bent one, and on the film pushed to a share 0.02 off the electron's level is the average bend to 5 per cent"
- Q506: "the sea holds the balance if its shortest wave is fixed: with each rate weighed by exp(-(t rate)^2), t being 0.35 and 0.5 of the radius over the surface speed, the half-full sea has less energy on the balanced film than on the films made for shares of 0.45 and 0.40, on the four-port and on the three-port net; with thirty waves a voxel filled instead it has more"
- Q507: "how strong: the push's work has to be at least 1e35 J/m^3 for the electron's magnet and at least 1e36 J/m^3 for collisions of electrons with positrons, while the push that goes with the measured expansion does less than 1e-24 J/m^3, short by more than 1e58 times at both spacings"
- Q508: "not a rate: an electron whose weight followed the rate of expansion would change at least 1e5 times faster than clocks allow; one whose weight followed the push of a cavitating medium with that rate, which is through a logarithm, would still change at least 100 times faster than clocks allow, and since redshift 0.89 at least 1000 times more than the methanol lines seen there allow"
- Q509: "leftover flaws: if the offset were a few gaps in which a voxel had really formed, the most energetic light seen would allow a share of them below 1e-25 at a spacing of 5e-28 m, where 2.8e-16 is needed, and above 1e-17 at 8e-32 m, where 4.5e-20 is needed"

**What each outcome would show.** Q500 failing: the method is wrong. Q501 failing on a net: there the balanced film is not a hilltop, and tension could hold it. Q502 failing: tension alone holds some ripples. Q503 *holding:* a net of sealed cells is a second way to keep the balance, without a push. Q504 failing: stiffness does not save the picture. Q505 failing: a steady push does not give the weight its form. Q506 *holding:* the model has a reason of its own for voxel and gap to be alike; *failing:* the reason has to be put in. Q507 failing: the expansion's own push might do. Q508 failing: the weight could be tied to a rate, as Grant asked. Q509 is arithmetic and says where flaws are still open.

**To be reported and not tested:** the range of push and stiffness that is left; how near the medium then sits to giving way; the critical bubble in voxels; the energy that such a push stores, against the Higgs field's in standard theory; how smooth the formation of new voxels is.

**What it cannot show.** What a voxel's surface is made of, or why it would be stiff. What tells a voxel from a gap. Why the push has the size it has. Where the wave, exclusion and the sea come from. Nothing here follows a shape in time; that would be a run and needs Grant's word.

## 7. Sources

From the branch and the corpus:

- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:45: "On a soap film the bend is the pressure difference between the two sides over twice the tension."
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:74: "So equal pressure alone would not do."
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:83: "Why the sides are almost alike and not quite is open."
- `research/2026-12-24_nothing-in-the-matched-surface-ties-the-electrons-top-speed-to-lights-of-six-reasons-only-an-electron-made-of-lights-own-wave-passes-and-that-wave-brings-no-charge-half-spin-or-sharpness_result.md`:78: "the same rule asks for voxels closer than $8\times10^{-32}$ m"
- `research/2026-12-24_nothing-in-the-medium-sets-the-voxels-size-the-old-figure-is-a-right-ceiling-air-showers-lower-it-energy-is-the-better-handle-and-the-four-port-electron-needs-one-more-hop_result.md`:63: "a long wave is scattered out of its line at sigma^2 k^4/(2 pi n) in each unit of length"
- `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`:1: "growth has to be new spheres"
- `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`:167: "the change would be 3.26e-11 or 3.53e-11 a year"
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:285: "dark energy = a real DC offset (the latent heat of substrate crystallization; a genuine medium pressure)"
- `manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/lattice-genesis-hubble-tension.md`:10: "metric expansion is modelled as the discrete, real-time crystallisation of new"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/hollow-vortex-binding.md`:42: "closed by the surface tension of the void↔vacuum boundary."

*Standard, from memory:* the law of Young and Laplace; the bending energy of thin skins (Helfrich 1973, Canham 1970); the second variation of area; the stability of the diamond, primitive and gyroid films inside one repeat (Ross 1992); the critical bubble of cavitation theory.
