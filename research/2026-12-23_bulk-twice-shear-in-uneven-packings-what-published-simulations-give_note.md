# Bulk twice shear in uneven packings: what published simulations already give

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A reading note. It follows
`research/2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md`,
which found that no regular net of the five gives the bulk twice the shear while the same
in every direction. Nothing is computed here beyond turning a Poisson's ratio into a
bulk-to-shear ratio. Hypothesis level. Nothing here is a ruling.

This reading was begun as the recommended choice on the next-step question put to Grant,
before he had answered it. It commits him to nothing.

**Tags.** Kind: published elastic constants of uneven packings of equal spheres. Where:
bulk, averaged over many spheres. How fast: static. How strong: small signal about a
pressed state. Depends on our net: no; none of these packings is a net.

**Labels.** *Published*: retrieved 2026-12-23 through a reading tool that reports from a
stored copy; quoted words are as the tool gave them and were not checked by eye against
the papers' pages. *Exact*: arithmetic. *Mine*: my reading, unaudited.

## 1. What the papers give

1. **Agnolin and Roux, "Internal states of model isotropic granular packings. III.
   Elastic properties" (arXiv 0705.3198).** Simulated packings of equal glass beads,
   pressed elastic contacts with slide over push stiffness $(2-2\nu)/(2-\nu) \approx 0.82$
   and friction 0.3, in four states that differ in how they were put together.
   - Well braced (about 6 contacts to a sphere; solid fraction near 0.64 and 0.625):
     Poisson's ratio of the packing "ν* ≃ 0.13 at P=10 kPa to ν* ≃ 0.09 under 100 MPa".
   - Loosely braced (about 4.5 contacts to a sphere at low pressure; solid fractions near
     0.635 and 0.593): Poisson's ratio falls "from 0.3 to about 0.1" over the same range
     of pressure.
   - "elastic moduli are chiefly sensitive to the coordination number", and much less to
     the packing fraction. Two states of nearly the same density (0.64 and 0.635) differ
     in Poisson's ratio by a factor of more than two at low pressure; two states of
     different density (0.635 and 0.593) with the same number of contacts agree.
   - The bulk modulus lies within 10 to 15 per cent of what the average strain gives; the
     shear modulus does not, and the average-strain estimate overshoots it by about a
     factor of 3 in the loosely braced states at low pressure.
2. **Makse, Gland, Johnson and Schwartz (arXiv cond-mat/9911110).** Glass beads: "The
   experiments give K/μ ≈ 1.1-1.3", "Our simulations give K/μ ≈ 1.05±0.1", against 0.71
   from the average-strain formula; with the sliding force turned off "the shear modulus
   becomes negligibly small".
3. **van Hecke (arXiv 0911.1384).** Spheres with no friction: "G ∼ ∆zK", with ∆z the
   number of contacts above the least that holds the packing rigid (six).
4. **Zaccone and Scossa-Romano, "Approximate analytical description of the nonaffine
   response of amorphous solids" (arXiv 1102.0162).** A random network of unstressed
   springs between centres: shear modulus $(1/30)(N/V)\kappa R_0^2 (z - 6)$ and bulk
   modulus $(1/18)(N/V)\kappa R_0^2 (z - 6)$. Their ratio is 5/3 at every number of
   contacts: the cap of the result note again. Taking springs out of a network does not
   move the ratio; pressing spheres together, where the bulk stays and the shear goes,
   does.

## 2. The same figures as bulk over shear (*exact*)

For a medium the same in every direction, $K/G = 2(1+\nu)/(3(1-2\nu))$.

| Poisson's ratio | Bulk over shear | Where it is found above |
|---|---|---|
| 0.09 | 0.89 | every state at the highest pressure |
| 0.13 | 1.02 | well braced, low pressure |
| 2/7 | 2.00 | the corpus's figure |
| 0.30 | 2.17 | loosely braced, low pressure |

## 3. Reading (*mine*)

- **The corpus's ratio is inside the published range, at its loose end.** An uneven
  packing of rough beads with an ordinary contact has the bulk about twice the shear
  when it has about four and a half contacts to a sphere and is lightly pressed. With
  six contacts it has the bulk about equal to the shear.
- **It is the number of contacts, not the packing fraction.** That is the published
  authors' own statement, and it is what the five nets showed.
- **It sits just above the least bracing.** Contacts that resist sliding hold a packing
  rigid from four to a sphere upward (*standard* counting: three conditions a contact,
  six freedoms a sphere). Among the five nets, diamond has exactly four and srs has
  three, below the margin, which is why srs with no grip resists no shear. A ratio of 2
  in these packings marks a medium a little above that margin.
- **It is not one point.** In these packings the ratio moves with pressure (the contacts
  stiffen as they are pressed), with the number of contacts and with the sliding
  stiffness. A ratio of 2 picks a line through those, not a packing.

## 4. Limits

- The figures are for pressed elastic contacts with friction, not for the four-stiffness
  contact of the result note, and they were read from the papers' text through a tool,
  not from their graphs.
- Whether a packing of spheres with a contact whose stiffness does not change with
  pressure holds the ratio at 2, and at what number of contacts, is not in these papers
  as far as I have read. Working it would need many spheres relaxed into place, which is
  a run and is not done here.
- None of this says the vacuum is such a packing. It says where, among sphere packings
  already studied, the corpus's ratio is found.
