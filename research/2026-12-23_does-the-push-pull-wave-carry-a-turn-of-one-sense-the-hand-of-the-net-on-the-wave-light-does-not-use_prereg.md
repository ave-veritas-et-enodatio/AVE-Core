# Does the push-pull wave carry a turn of one sense: the hand of the net on the wave light does not use

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. This note is committed before
its tests are worked. The order of commits can show only that order; what was worked or
known beforehand is declared in §5. Hypothesis level. Nothing here is a ruling. Paper
only: wave vectors and frequencies of fixed matrices. Nothing is stepped in time and no
engine code is used.

**Tags.** Kind: what a small wave of the medium of touching spheres carries. Where: bulk,
every cell alike. How fast: from long waves down to wavelengths of about thirty grains.
How strong: small signal. Depends on our net: yes; the test is whether the hand of srs
shows, with four nets that have no hand as the control and the mirror net as the check.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. What was asked

*Grant*, spoken (machine-transcribed; may be misheard), 2026-12-23 16:07:07Z: "I like the
last paragraph. Go into more depth on that. Maybe it's a preferred direction of
circulation on the push-pull. Curl, so to speak."

The paragraph he means, in what he had just been answered, said that the medium's hand
might sit in the push-pull wave, which light does not use. His earlier remarks of the
same minutes are recorded and checked in
`research/2026-12-23_where-an-uneven-packing-could-come-from-forming-under-strain-spin-the-hand-and-scale_note.md`.
His words cover this paper step. They are not a ruling that the push-pull wave has
anything to do with the weak force.

## 1. Assumptions, frozen

- **J1. The medium.** Equal touching spheres with the four-stiffness contact of the first
  derivation (push $k_n$, slide $k_t = r k_n$, twist $k_w$, roll $k_r$; grips in units
  of $k_n d^2$), **centres free**: each sphere may shift and turn. Mass $m$, turning
  inertia $I = 0.1\,m d^2$ (a uniform ball) unless stated.
- **J2. The nets.** srs as stored (one hand), its mirror image (every sphere's place
  reversed through a point), and the face-centred, body-centred, simple cubic and
  diamond nets, which have no hand.
- **J3. The push-pull wave.** Among the waves whose frequency goes to zero with the wave
  number, the one whose shift, averaged over a cell, lies most nearly along the
  direction of travel $\hat k$, and which travels (speed above zero).
- **J4. The screw number.** With $U$ the shift and $\Theta$ the turn of the spheres, each
  averaged over a cell, $s = \mathrm{Re}[(\Theta\cdot\hat k)(U\cdot\hat k)^*]\,d/|U\cdot\hat k|^2$.
  It is the turn about the line of travel, in radians, for a shift of one diameter along
  it, counted positive when turn and shift go together as on a right-handed screw. The
  part a quarter cycle out of step (the imaginary part) is reported beside it.
- **J5. Loose and gripped.** Loose: $k_w = k_r = 0$. Gripped: $k_w = k_r = \kappa$ with
  $\kappa$ = 0.01, 0.1 and 1.

## 2. The tests, frozen

- H1: "H1 the control, by symmetry: on the face-centred, body-centred, simple cubic and diamond nets at r = 1, loose and with grips 0.3 and 0.7, the push-pull wave along [100], [110] and [111] has a screw number below 1e-9 in size, in the long-wave limit and at q d = 0.2"
- H2: "H2 the loose srs net: for r = 1/4, 1/2, 2/3, 1 and 2, the one travelling wave has a screw number above 1e-6 in size along [100], [110], [111] and twenty random directions, and of the same sign in every one of them"
- H3: "H3 the mirror (bookkeeping): on the mirror image of srs every screw number of H2 has the same size to 1e-9 and the opposite sign"
- H4: "H4 gripped srs: at r = 1 with equal grips 0.01, 0.1 and 1, along [100], [110] and [111], the screw number of the push-pull wave at q d = 0.2, 0.1, 0.05 and 0.025 from the exact wave vectors; it fades with wavelength, meaning its size at q d = 0.025 is less than a third of its size at q d = 0.2 wherever the latter is above 1e-9; the power of q it follows between the two longest waves is reported"
- H5: "H5 report, the sideways waves on gripped srs with centres free: along [100] and [111] at q d = 0.1 and 0.05 with r = 1 and equal grips 0.1, the difference of the two sideways frequencies over their mean and over q d"
- H6: "H6 report, the loose srs net at r = 1: the screw number for turning inertia 0.01, 0.1 and 1; the share of the travelling wave's energy of motion that is turning; the number of motions from rest that do not travel; and the share of a plain push along the line of travel (every sphere shifted alike) that the travelling wave takes up"
- S1: "S1 verdict: if H1, H2 and H3 hold the verdict opens THE PUSH-PULL WAVE CARRIES A TURN OF ONE SENSE ON THE LOOSE NET, adding AND IT FADES WITH WAVELENGTH ONCE THE NET IS GRIPPED if H4 holds or AND IT DOES NOT FADE ONCE GRIPPED if H4 fails; if H1 holds and H2 fails the verdict is NO TURN OF ONE SENSE ON THE PUSH-PULL WAVE; if H1 fails the method is wrong and no verdict is given"

## 3. Method

- The contact rows and wave matrices of the first derivation's script, unchanged. The
  long-wave limit by its exact leading-order routine (which keeps every motion that
  costs nothing at rest); finite wavelengths by the full wave matrix at $k = q\hat k$.
- The amplitudes are taken with each sphere's own plane-wave phase removed, then averaged
  over the cell.
- The mirror net: the same lattice with every sphere's place in the cell reversed.
- Twenty random directions from a fixed seed.

## 4. What would change the picture

- If H2 holds, the one wave that travels on the loose net is a screw of one sense: a
  squeeze that always turns the same way. Its opposite does not travel. That would be a
  handedness that is total and not small, in a wave that light does not use, which is
  the shape of what he asked after. It would still be far from the weak force: nothing
  on the branch feels this wave, and it has no rest frequency.
- If H2 fails, the loose motions that join the push-pull wave carry no net turn, and the
  hand of the net does not show in it at long wavelength.
- If H4 holds, a grip turns the effect into a small one that fades for long waves, as
  ordinary elasticity requires.

## 5. Declared: worked or known before this note was committed

1. **By head, symmetry** (*mine*). To first order in the gradient of the shift, the only
   turning a net of cubic symmetry allows is half the curl, hand or no hand (the product
   of a vector with a vector holds the turning's kind exactly once). A push-pull wave
   has no curl. So on a net with no loose motions the screw number can only come in at
   the next order: it should go as $(q d)^2$. That is the expectation behind H4.
2. **By head, the control.** On a net with mirror planes through the line of travel, a
   shift along the line is unchanged by the mirror and a turn about it is reversed, so
   they cannot go together. That is H1.
3. **From the earlier notes** (Sources). On loose srs one wave travels, at
   $v^2 = 17/92$, faster than the static bulk constant of 1/6 gives, so motions that
   cost nothing join it. I have not looked at which motions, nor at whether they carry
   a net turn. H2 could go either way.
4. **Published, from memory, not looked up for this note.** A squeeze that twists in
   handed lattices (Frenzel, Kadic and Wegener, 2017) and in handed solids whose parts
   can turn (Lakes and Benedict, 1982). In a bar the bar's axis gives the twist its
   direction; in the bulk the direction of travel has to.
5. Nothing was computed for this note before it was committed.

## 6. Expected

H1 and H3 hold. H4 holds with a power near 2. H2: not known.

## 7. Not attempted here

Anything on the weak force itself: a carrier with a rest frequency, what would feel the
wave, the size of the effect. Uneven packings. The contact-pattern medium, in which the
spheres' places do not enter. Large amplitudes.

## Sources

- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:97: "$v_L^2 = \tfrac{17}{92}\,k_n d^2/m$ for every $k_t > 0$ and the same in all directions. With a"
- `research/2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md`:324: "wave. A net with motions that cost nothing is not an ordinary elastic solid: its static"
- `manuscript/ave-kb/common/divergence-test-substrate-map.md`:216: "A stable right-handed sterile neutrino would falsify the chiral LC bandgap that derives weak-force parity violation."
