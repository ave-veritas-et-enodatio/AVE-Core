# The hard-to-shake boundary put to the test: the two top speeds, what holds the voxels in their places, and whether voxel and gap can be alike at rest by their make. Definitions and tests

**Date:** 2026-12-25, 01:08Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Six lines, Q544 to Q549 (this lane keeps the Q500s). **None is worked by script at this commit; section 8 says what is expected by head.** Paper only: shapes of least energy, the rates of small ripples, sums of half quanta, arithmetic on published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the boundary between voxels and gaps with its shaking at rest, and the parts that keep the voxels in their places. *Where:* local, ripples from next neighbors down to a fraction of a voxel; the net's own sound is a wave of the bulk. *How fast:* the ripples' own rates; the offset asked about is steady. *How strong:* small signal, to first order in Planck's constant. *Depends on our net:* the numbers do. That a boundary with stiffness alone does not resist a slow strain holds for every net whose level film has no soft spot (*published*).
**Inputs, named as Grant's ruling asks.** **Planck's constant, which causes all the shaking.** Also light's speed, the electron's weight, and the electron's top speed set equal to light's.
**Put in by hand:** a boundary with a stiffness $\kappa$ and a mass $\sigma$ for each piece of surface; the two-part wave with spin tied to motion, exclusion's sign, a half-full sea. *New here:* links from place to place, and a lump of mass on a voxel's place. Both are assumptions about what holds or loads a voxel. Nothing else is claimed about its inside. "Voxel" and "gap" are the names of the two sides of the boundary.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

The last step (section 9DE of the living document) found a candidate for what makes voxel and gap *almost* equal. If the net holds the voxels and not the gaps, the boundary's own shaking pushes the voxels to swell a little, all the time. That leaves an average bend, and in this lane an average bend is the electron's weight:

$$\text{electron's weight}=C\,\frac{\hbar v}{R\,S},\qquad S=\frac{\sqrt{\kappa\sigma}\,R^2}{\hbar},$$

with $C$ of 0.09 to 0.27 for 10 to 40 ripples a voxel. The boundary's *stillness* $S$ would have to be some $10^{14}$ at a spacing of $5\times10^{-28}$ m.

**Grant has not chosen this step.** It was the option I recommended on a card. The project's coordinator picked it while Grant was away, on paper only, and the card was withdrawn. Grant can redirect it.

**The question:** does this stand up against the electron's list, or does it drop out? Three hurdles come first, because each can end it: the two top speeds, what holds the voxels, and likeness at rest.

## 2. First hurdle: the two top speeds

The shaking makes the electron's way along the boundary longer, and light's hardly. So the electron falls behind light. For shapes that stand still while the wave passes the lag is $D/S$, with $D$ of 0.090, 0.237, 0.393 and 0.544 for 10, 20, 30 and 40 ripples a voxel (last step). Since both go as one over $S$, the lag is 1 to 2 times the electron's own weight in units of $\hbar v/R$, whatever the stillness.

- **Measurement has become sharper.** *Published* in November: light of 3.7 PeV from Cygnus X-3 arrives. If light were faster than any electron by more than $2(m_ec^2/E)^2=3.7\times10^{-20}$ of its speed, it would fall apart into pairs on the way. The last step used $4\times10^{-19}$.
- **One setting takes up the lag** (*by head*). That the electron's top speed equals light's is put in by hand on this branch. The lag belongs to the way, not to the wave. So every wave of the electron's kind that rides the boundary has the same lag, and one setting, made with the shaking included, takes it up for all of them. What is left then grows as $(kR)^2/S$, which is about $10^{-25}$ at 3.7 PeV.
- **Or no setting is needed, if voxels lie close enough together.** The lag goes down with the spacing.
- **What the last step left out:** the ripples' own rates. A ripple does not stand still while the electron's wave passes. *By head,* on a flat sheet the lag is half the gain in surface for ripples that stand still, and all of it for ripples that are fast. So the true lag should be larger than I said, and it cannot vanish. Q548 asks how much larger.

## 3. Second hurdle: what holds the voxels?

In the last step the net simply "held" the voxels. *Grant*, spoken on 2026-12-23 at 16:02Z (machine-transcribed): "Do the spheres move? Question mark." The note written then listed three ways: the centers never move; they move freely; or they are heavy to shift. That is still open, and this candidate stands or falls with it.

- **The boundary itself holds nothing** (*by head, from a published theorem*). A level boundary with stiffness alone has no bend anywhere, so it stores nothing. Near the four-port shape there is one such bendless shape for *every* small strain of the net. So a slow strain of the net costs nothing, and the net has no speed of sound: the rate of its long waves falls as the square of the wave number. This corrects a line of my last note, that so stiff a boundary has a yield point.
- **So something else has to tie the voxels together,** and then the net carries sound: three waves without weight.
- **Sound slower than light is a brake** (*standard* for any such wave; *published* for gravity's). Whatever runs faster than a wave it can shake sheds that wave, as a boat sheds a wake. A strain of the net changes the path along the boundary, and with it the speeds of light and electron, in proportion. *By head,* light with wave number $k$ then sheds $G^2\hbar k^5/(12\pi\rho)\cdot c/c_s$ quanta of sound a second, with $\rho$ the medium's mass per space, $c_s$ the speed of sound and $G$ a number of order one.
- **So there are three ways again:**
  - *A frame:* the voxels never move. Then there is no sound, and the offset is that of voxels held fast.
  - *Links* between neighbors, stiff enough that sound is at least as fast as light.
  - *Heavy voxels* with no links. They stay put for the fast ripples, but the net has no sound speed at all, and everything fast is braked.

## 4. Third hurdle: alike at rest, by the make and not by a trim

Voxel and gap must be alike at rest to $5\times10^{-16}$, or else the unlikeness itself is the weight and has to be trimmed.

- **Weight does it by itself** (*standard*). At rest nothing knows how heavy it is: the shape of rest follows from the energy of place alone, and so it does in a warm medium without Planck's constant. If voxels and gaps have the same springs and voxels are heavier, the two sides are exactly alike at rest. The electron's weight is then nought but for Planck's constant, as the small steady dipole of hydrogen with one heavy nucleus is.
- **Links on the voxels alone do not.** They are an unlikeness that is there at rest, and only a rule that keeps them from being felt could hide it.
- **So the version that keeps the promise is this:** voxels and gaps are tied alike, each to its own neighbors, and the voxels are heavier. The four-port net allows it, because voxels and gaps form the same net. This version still needs sound no slower than light.

**Two everyday cousins** (*published*). Chains anchored to one side of a skin do nothing if they stand still, but as they jiggle they push the skin to bend away. And for graphene the question has been raised whether a regular pattern of light and heavy carbon atoms could open a gap, which is to say, give its weightless electrons a weight.

## 5. The rest of the list (*by head*)

| Behavior | What the shaking does to it at $S\approx10^{14}$ |
|---|---|
| Whole charge, exclusion | nothing: both are counts |
| Coulomb's field | nothing at a distance: ripples have weight, and sound pulls only by strain, which falls off as $1/r^3$ |
| Weight tied to inertia, spin with $g=2$ | unchanged in form: the long waves keep their two parts, with the shaken top speed in place of the still one |
| Pointlike when struck | the ripples' cloud is one voxel wide |
| Stability | the level state needs a stillness above about 3 |
| Light left free | stays without weight, because charge may not pile up; the change of its speed is part of the setting of section 2 |
| A partner | still needed, and not solved: every wave on the boundary gets the same weight, and section 9DD found that one weight for electron, up and down is out |

## 6. When it stands and when it drops out

It **drops out** if no way of holding the voxels passes all three: the two sides are alike at rest by the make; no wave of the net is slower than light; and the offset is at least a tenth of the one with voxels held fast. (With less, the lag of section 2 is more than ten times as bad.) It also drops out if the one setting of equal speeds cannot take up the lag. It **stands** if one way passes. Standing means that the medium gives the weight its form. The value of $S$ stays calibrated.

## 7. How it is calculated

- **A voxel's place** is the average outward-weighted move of its own piece of boundary, $U=\frac{3}{A}\oint n\,u\,dA$, with $A=7.68R^2$ for a voxel. If the whole boundary moves by $U$, each voxel's place moves by $U$. A gap's place is defined in the same way from the same boundary.
- **A link** ties two neighbors' places with a spring $K$ that resists every direction alike. *A link that only pushes and pulls would not do:* four to a voxel leave a net floppy (*standard counting*). **A lump** $m$ is a mass that goes with a place.
- **Ripples as fast as light** means $X=c$, with $X=\sqrt{\kappa/\sigma}/R$, the speed of a ripple with a wave number of $1/R$.
- **Sound** (*by head*): $c_s^2=2KR^2/M$ with links on the voxels alone and $4KR^2/M$ with the same links on both, where $M=2.56\sigma R^2+m$ is what moves with a voxel, counting outward moves of the boundary only.
- **The offset** is worked as in the last step: how fast the ripples' half quanta change with the voxels' share, along films of constant bend, with a count of 20 ripples a voxel without an edge, over that for voxels held fast.
- **The lag with the ripples' own rates:** second-order steps, in which the electron's wave gives a ripple to the boundary and takes it back, with the ripple's own energy in the step and the half-full sea in place. The ripples are the ones alike in every repeat, up to 40 a voxel. *The wave is taken to go along with the points of the boundary as they move outward and back.* A boundary that moves nearly as fast as the wave may add more; that is left out.
- **Strain:** the net is stretched by 2 per cent and squeezed across, at the same volume, and the film settles again. Light is taken in the reading with two free waves.

## 8. Expected by head before this note was fixed

- **Q544.** The first part is the theorem and could hardly fail. The second follows from it. The third is open: if the boundary followed the strain point by point, the speeds would part by 0.6 of the strain.
- **Q545.** A slow ripple finds a voxel hard to move when the lump is three times $2.56\sigma R^2$, a fast one when it is once that. So half the effect should come at a third to one of the boundary's own weight for a voxel.
- **Q546.** Small. Most ripples are faster than such links can answer.
- **Q547.** *This is the line that decides.* Fast ripples see the lumps and not the links, so a good part should be left. But a very heavy lump asks for such stiff links that the gaps are held as well, and then nothing is left. I expect the best to be a half or more.
- **Q548.** About 1.5.
- **Q549** is *arithmetic*, once Q544 and Q548 are in.

**So the risk lies in Q545 to Q548.**

## 9. The lines, fixed before any is worked by script

- Q544: "the boundary alone holds nothing: with the net strained by 2 per cent along a cube edge or along a body diagonal, at the same volume, the four-port boundary with stiffness alone settles again into a shape whose bend is under 1e-6 over R everywhere; with neither side held its three slowest ripples run at least 3.5 times slower at a phase of 0.05 over R than at 0.1 over R; and the strain along the cube edge parts the speeds of light's two polarizations by 0.2 to 2 times itself"
- Q545: "heavy voxels: with no links, a lump of 0.2 to 2 times the boundary's own weight for a voxel gives half the offset that voxels held fast give"
- Q546: "links between voxels alone: with links just stiff enough that the net's sound runs as fast as X, the offset is 3 to 40 per cent of what voxels held fast give"
- Q547: "alike at rest by the make: with the same links on voxels and on gaps, sound as fast as X, and a lump on every voxel, the largest offset for any lump is 0.3 to 0.9 of what voxels held fast give"
- Q548: "the lag: with the ripples' own rates counted, ripples as fast as light slow the electron by 1.15 to 1.9 times what still shapes give, for up to 40 ripples a voxel; ripples a hundred times slower by 0.95 to 1.1 times"
- Q549: "what measurement asks: at a spacing of 5e-28 m the lag of Q548 is 1e4 to 1e5 times what light of 3.7 PeV allows, for 10 to 40 ripples a voxel and voxels held fast; it needs no setting by hand only if neighbors lie closer than a length between 5e-33 and 5e-32 m; and if the net's sound ran at half of light's speed, light of 3.7 PeV would shed sound between 1e4 and 1e7 times on its way from Cygnus X-3"

**What each outcome would show.** Q544 failing in its first or second part: the boundary does hold the voxels, and heavy voxels would be enough. Failing in its third: a strain of the net does not show, and slow sound is no brake. Q545 failing high: a voxel would have to be far heavier than its boundary. Q546 failing high: links alone would do nearly as well as a frame. Q547 failing low: likeness at rest and fast sound exclude each other, and the idea drops out by section 6; failing high: they cost nothing. Q548 failing: the size of the lag in my last note was right, or worse than I think. Q549 failing: a slip in arithmetic, or a coupling of strain that is much weaker than the still shapes suggest.

**To be reported and not tested:** the same for other speeds of sound and other numbers of ripples; the electron's own level with the ripples' rates counted; what a strain does to the electron's speed; how close voxels would have to lie for slow sound to be allowed.

**What it cannot show.** What the links are, or why voxels should be heavier than gaps. What makes the boundary stiff. How many ripples it has. Who the electron's partner is.

## 10. Sources

From the branch:

- `research/2026-12-25_the-boundarys-own-shaking-loosens-the-hold-on-voxel-and-gap-but-if-the-net-holds-only-the-voxels-it-leaves-a-small-steady-offset-which-is-the-electrons-weight-if-the-boundary-is-very-hard-to-shake_result.md`:23: "If the net holds the voxels and not the gaps, the shaking pushes the voxels to swell a little, all the time."
- `research/2026-12-25_the-boundarys-own-shaking-loosens-the-hold-on-voxel-and-gap-but-if-the-net-holds-only-the-voxels-it-leaves-a-small-steady-offset-which-is-the-electrons-weight-if-the-boundary-is-very-hard-to-shake_result.md`:104: "The electron falls behind by 1 to 2 times its own weight in units of"
- `research/2026-12-25_the-boundarys-own-shaking-loosens-the-hold-on-voxel-and-gap-but-if-the-net-holds-only-the-voxels-it-leaves-a-small-steady-offset-which-is-the-electrons-weight-if-the-boundary-is-very-hard-to-shake_result.md`:107: "So stiff a boundary has a yield point."
- `research/2026-12-25_the-boundarys-own-shaking-loosens-the-hold-on-voxel-and-gap-but-if-the-net-holds-only-the-voxels-it-leaves-a-small-steady-offset-which-is-the-electrons-weight-if-the-boundary-is-very-hard-to-shake_result.md`:105: "Something has to forbid that and still let the two sides move differently."
- `research/2026-12-23_do-the-spheres-move-where-each-step-holds-the-sphere-centres-and-where-it-frees-them_note.md`:35: "Do the spheres move? Question mark."
- `research/2026-12-23_do-the-spheres-move-where-each-step-holds-the-sphere-centres-and-where-it-frees-them_note.md`:109: "A. The centres never move."
- `research/2026-12-23_do-the-spheres-move-where-each-step-holds-the-sphere-centres-and-where-it-frees-them_note.md`:118: "C. It depends on how heavy the centres are."
- `research/2026-12-24_nothing-in-the-matched-surface-ties-the-electrons-top-speed-to-lights-of-six-reasons-only-an-electron-made-of-lights-own-wave-passes-and-that-wave-brings-no-charge-half-spin-or-sharpness_result.md`:123: "light of 1.1 PeV arriving at all allows about $4\times10^{-19}$"
- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:26: "One bend is not enough."

Published, looked up before this note was fixed, through a page reader that works from stored copies:

- Light of up to 3.7 PeV from Cygnus X-3, LHAASO, submitted 2026-11-11: <https://arxiv.org/abs/2611.14028>. Its distance, 9.67 kpc: <https://arxiv.org/abs/2309.15027>
- A bendless film without a soft spot belongs to a family with one member for every small change of the net, and the four-port one, Schwarz's D, has no soft spot: Koiso, Piccione and Shoda, Theorem B and Remark 6.4, <https://arxiv.org/abs/1408.0953>
- Gravity's waves may not be slower than light by more than $2\times10^{-15}$, or cosmic rays would shed them and stop: Moore and Nelson, <https://arxiv.org/abs/hep-ph/0106220>
- Chains anchored on one side of a skin bend it by their jiggling: <https://arxiv.org/abs/1304.0651>
- Graphene of light and heavy carbon, "the possibility of band-gap opening by a periodic patterning of the carbon isotope", a talk by Koretsune and Saito, 2015: <https://meetings-archive.aps.org/mar/2015/y1/8/>

*Standard, from memory:* half a quantum for each wave at rest; second-order steps with a filled sea; that the state of rest of a medium without Planck's constant does not depend on its masses; the counting of links that make a net stiff (Maxwell); the steady dipole of hydrogen with one heavy nucleus (looked up for the last step).
