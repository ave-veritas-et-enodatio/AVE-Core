# Which packing gives the bulk twice the shear: the moduli of equal touching spheres on five nets

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Program step named by Grant
(§0), as the top priority. This note is committed before its tests are run. The order of
commits can show only that order; what was worked or known beforehand is declared in §5,
and it is a good deal: two of the tests are algebra worked by head. Hypothesis level.
Nothing here is a ruling. Paper only: sums over the contacts of fixed nets and the
solution of fixed linear equations, with a root search over stiffness ratios (the path a
search takes means nothing). Nothing is stepped in time and no engine code is used.

**Tags.** Kind: the elastic constants of a medium of touching spheres. Where: bulk, every
cell alike, lengths long against a grain. How fast: static, slower than any vibration of
a cell. How strong: small signal. Depends on our net: yes, by design; five nets are
compared, ours among them, and N1 holds for any evenly spread packing.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. What was asked

*Grant* (typed, 2026-12-23 15:22Z): "Play the next thing we should do is probably look at
what voice on ratio or packing fraction ratio would be required for these spheres to hit a
bulk-to-shear modulus of to subsume general relativity"

Read here as: what Poisson's ratio, or what packing fraction, would these spheres need for
their bulk modulus to be twice their shear modulus. The figure 2 is not in the typed line;
it is the corpus's (Sources) and it is in his spoken words of the same minutes, recorded
as heard: "...do we not need to solve for what packing fraction or ratio or Poisson ratio
gives us Abel? To shear modulus of 2 to subsume general relativity?"

*Grant* (typed, 15:27Z): "We should probably make that our top priority to solve that. So
we don't have a chosen lattice, we have a derived lattice from observed material
properties."

His words cover this paper step. They are not a ruling that the medium is any net below.

## 1. Assumptions, frozen

- **G1. The target, and where it comes from.** $K = 2G$, bulk modulus twice shear
  modulus, which for a medium the same in every direction is Poisson's ratio
  $\nu = (3K - 2G)/(2(3K + G)) = 2/7$ (*exact*). The corpus states it as what general
  relativity requires, and its own register lists it as imported from general relativity
  and not derived (Sources). This note takes the figure as given and asks what makes a
  medium of spheres have it. Whether general relativity does require it of a medium is
  not tested here.
- **G2. The spheres.** Equal spheres of diameter $d$, each free to shift and to turn (six
  freedoms), touching their nearest neighbours on a net.
- **G3. The contact.** The four-stiffness contact of the first derivation (Sources): push
  $k_n$ along the line of centres; slide $k_t$ across it, measured at the touching point
  so that turning counts; twist $k_w$ about the line of centres; roll $k_r$ about the two
  axes across it. $r = k_t/k_n$. Twist and roll are in units of $k_n d^2$. All
  stiffnesses are zero or more, $k_n > 0$.
- **G4. The nets.** Face-centred (12 contacts a sphere), body-centred (8), simple cubic
  (6), diamond (4), srs (3), as in the first derivation. Packing fractions 0.7405,
  0.6802, 0.5236, 0.3401, 0.1851.
- **G5. The constants.** What a uniform small strain costs once every sphere's turning,
  and in diamond and srs the shifts of the spheres within a cell, have settled. All five
  nets are cubic, so there are three: the bulk modulus $K$ and two shear moduli,
  $C_{44}$ and $C' = (C_{11} - C_{12})/2$. The net is **the same in every direction**
  when $C_{44} = C'$; then $G$ is that one figure. Otherwise the Voigt average
  $G_V = (2C' + 3C_{44})/5$ and the Reuss average $G_R = 5/(2/C' + 3/C_{44})$ are both
  given. Unit: $k_n d^2$ over the volume to a sphere.
- **G6. Observed.** Empty space is the same in every direction to high accuracy, so a
  net is a candidate only where $C_{44} = C'$.

## 2. The tests, frozen

N1 and N2 are algebra worked by head (§5) and fail only if that algebra is wrong. N3 is
partly known from the first derivation. N4 and N5 are not known to me.

- N1: "N1 the cap, by head: for the face-centred, body-centred and simple cubic nets with slide stiffness k_t = r k_n and any twist and roll stiffness, the bulk modulus over the Voigt average of the shear moduli is (10/3)/(2 + 3r) to 1e-9 for r = 0, 0.25, 0.5, 2/3, 1 and 2, which is the mean-field figure for any evenly spread packing whose spheres follow the average strain; the figure contains neither the packing fraction nor the number of contacts, is at most 5/3 (Poisson's ratio 1/4), and equals 2 only at r = -1/9"
- N2: "N2 the three nets with one sphere to a cell, by head: in units of k_n d^2 over the volume to a sphere the constants are K = 2/3, C44 = (1 + r)/2, C' = (1 + 3r)/4 for the face-centred net; K = 4/9, C44 = (2/9)(2 + r), C' = (2/3) r for the body-centred; K = 1/3, C44 = r/2, C' = 1/2 for the simple cubic; to 1e-9 for the six values of r, and unchanged by twist and roll stiffness; so each is the same in every direction only at r = 1, where K/G = 2/3 and Poisson's ratio is 0"
- N3: "N3 report, the two loose nets with no grip on turning: for the diamond net and the srs net with k_w = k_r = 0, the constants K, C44 and C' for the six values of r; expected for srs from the first derivation, and tested: both shear constants are zero to 1e-9 for every r"
- N4: "N4 report, the two loose nets with grips on turning: every set of non-negative r, k_w and k_r found at which the net is the same in every direction (C44 = C' to 1e-9) and K = 2G, by a root search from 400 random starts with r between 0 and 2 and each grip between 0 and 10; the same with twist alone and with roll alone; for each of the six values of r the grips that do it, if any; and the least and greatest K/G each net reaches while the same in every direction, over the same ranges"
- N5: "N5 report, the table asked for: for the five nets, the contacts to a sphere, the packing fraction, the Poisson's ratio at which the net is the same in every direction, and whether bulk twice shear can be had there with non-negative stiffness; and, for a contact between pressed elastic spheres with k_t/k_n = 2(1 - nu)/(2 - nu), the Poisson's ratio of the sphere's own material that each r would need"
- S1: "S1 verdict: if N1 and N2 hold the verdict opens NOT BY PACKING FRACTION, meaning that wherever the spheres follow the average strain the ratio does not depend on how densely they are packed and cannot reach 2 with any non-negative stiffness; it adds REACHED ON A LOOSE NET WITH GRIPS ON TURNING, naming the nets, if N4 finds non-negative stiffnesses on the diamond or the srs net at which the net is the same in every direction with K = 2G, and NOT REACHED ON ANY OF THE FIVE NETS if it finds none"

## 3. Method

- The contact rows of the first derivation's script (push, two slides, twist, two rolls
  for each contact, as combinations of the shifts and turns of its two spheres).
- A uniform strain $\varepsilon$ shifts the far end of a contact with branch $b$ by
  $\varepsilon b$. The energy to a cell is then a fixed quadratic form in $\varepsilon$
  and in the spheres' own shifts and turns; the latter are removed by solving the linear
  equations of balance (a pseudo-inverse, so that a net with free motions is handled).
  What is left is the table of elastic constants times the cell's volume.
- $C_{11}$ from a stretch along one axis, $C_{12}$ from equal stretches along two,
  $C_{44}$ from a shear of two axes; the cubic form is checked on the other axes.
- N4. Least-squares roots of ($C_{44}/C' - 1$, $K/G - 2$) with bounds; a root is kept
  when both are below $10^{-9}$. The range of $K/G$: on a grid of $r$ and twist, the roll
  that makes the net the same in every direction, where there is one.
- Check: the long-wave speeds of the first derivation's script along [100] for the
  face-centred net against $C_{11}$ and $C_{44}$.

## 4. What would change the picture

- If N1 fails, a packing can reach 2 by density and the step's opening line is wrong.
- If N4 finds roots on srs, our own net can have the corpus's ratio, at grips the note
  will state; if only on diamond, the ratio points away from our net; if on neither, no
  regular net of touching equal spheres has it and the lattice would have to be found
  elsewhere (uneven packings, which need a relaxation of many spheres and are not
  attempted here).
- If the roots need a grip far above $k_n d^2$ or a sphere material with Poisson's ratio
  outside $-1$ to $1/2$, the note will say the requirement is not a natural one.

## 5. Declared: worked or known before this note was committed

1. **N1 by head.** Let each contact, of branch $d\,n$, see the average strain. Its push
   is $d\,n\varepsilon n$ and its slide is the rest of $d\,\varepsilon n$. With $N_c$
   contacts to a unit volume and their directions spread evenly,
   $\langle(n\varepsilon n)^2\rangle = [(\mathrm{tr}\,\varepsilon)^2 + 2\varepsilon{:}\varepsilon]/15$
   and $\langle|\varepsilon n|^2\rangle = \varepsilon{:}\varepsilon/3$, so
   $K = N_c k_n d^2/9$ and $G = N_c d^2(2k_n + 3k_t)/30$. The ratio
   $K/G = (10/3)/(2 + 3r)$ has lost $N_c$, and with it the packing fraction and the
   number of contacts. At $r = 0$ it is $5/3$, Poisson's ratio $1/4$ (the old result for
   central forces); any slide stiffness lowers it. Twice needs $r = -1/9$. For a cubic
   net with one sphere to a cell the spheres do follow the average strain and do not
   turn: the turning moment on a sphere is the sum over its contacts of
   $n \times (\varepsilon n)$, which is zero for a symmetric strain whenever the sum of
   $n\,n$ over the contacts is a multiple of the unit tensor, as it is on these three
   nets. The Voigt average is then this same sum.
2. **N2 by head.** The same sums over the 6, 4 and 3 contacts to a sphere of the three
   nets, for a stretch along an axis, a dilation and a shear. For the face-centred net
   they agree with the speeds of the first derivation (Sources). Twist and roll see only
   a difference of turning between neighbours, and here there is none.
3. **What he was told aloud, checked.** "A bulk-to-shear ratio of 2 pins Poisson's ratio
   at exactly 2/7": *exact*. "Plain central forces between spheres only give 1/4, so the
   packing has to supply something extra": the 1/4 is right for an evenly spread packing
   (item 1), with a precision that matters. A ratio of 2 is *softer* in shear than
   central forces give, not stiffer: $5/3$ must go up to 2. Every grip against sliding
   moves it the other way. So the something extra cannot be one more stiffness of the
   same kind; it has to be a way for the spheres to give to a shear, which only a net
   with spare freedom has.
4. **Known from the first derivation** (Sources): on srs with no grip on turning there
   is no sideways wave at any $r$, so both shear constants should be zero there and
   $K/G$ without limit; with grips the sideways waves appear, at speeds the grips set.
   So on srs the ratio should run down from infinity as the grips grow and pass 2
   somewhere. Whether it is then the same in every direction I do not know.
5. **Counting** (*standard*, Maxwell). Push and slide give three conditions a contact,
   against six freedoms a sphere: srs has 4.5 a sphere and must be loose, diamond has
   exactly 6, the simple cubic net 9. Diamond is the marginal case and I do not know its
   constants.
6. **The corpus's own figure for a different model** (Sources): on srs with two kinds of
   spring, bulk twice shear at a stiffness ratio near 9.77. That model has no spheres
   and no turning; it is noted for comparison and not used.
7. Nothing was computed for this note before it was committed. The figures of N3 for
   diamond, of N4 and of N5 are not known to me. No published result was looked up for
   it; the contact formula in N5 is from memory.

## 6. Expected

N1 and N2 hold. N3: srs shear constants zero; diamond not known. N4: roots on srs
(a guess from item 4); diamond not known. Verdict expected: NOT BY PACKING FRACTION, and
I cannot say which ending.

## 7. Not attempted here

Whether general relativity requires this ratio of a medium, and gravity itself (item 9
of the program). Uneven packings, whose constants need a relaxation of many spheres.
Spheres of unequal size. Large strains. Waves, and what the ratio does to their speeds:
at $K = 2G$ a push-pull wave would travel $\sqrt{10/3}$ times faster than a sideways
one, which is its own difficulty and is only noted. No figure is aimed at, and the muon's
ratio is not tested here.

## Sources

- `manuscript/ave-kb/common/q-g47-substrate-scale-cosserat-closure.md`:28: "This is the **trace-reversal identity** required by General Relativity for transverse-traceless gravitational-wave propagation."
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:87: "| **K = 2G** (ν_vac = 2/7) | **GR-IMPORTED** (echo for the value) |"
- `manuscript/ave-kb/common/axiom-register.md`:192: "**K=0 at $\rho=2$ and K=2G at $\rho\approx9.7734$**"
- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:91: "all digits printed: along [100], $v_L^2 = (k_n + k_t)d^2/m$ and $v_T^2 = (k_n + k_t)d^2/2m$;"
- same file :97: "$v_L^2 = \tfrac{17}{92}\,k_n d^2/m$ for every $k_t > 0$ and the same in all directions. With a"
- same file :132: "*Standard (from memory).* A pressed elastic contact has $k_t/k_n = 2(1-\nu)/(2-\nu)$, which"
