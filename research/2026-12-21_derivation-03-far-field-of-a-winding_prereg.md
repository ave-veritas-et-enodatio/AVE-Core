# Derivation 3 — the far field of a winding: inverse square, Coulomb's energy, and the behaviour under time reversal — PREREG

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Vector calculus on paper and linear algebra
on matrices of at most 36 by 24. No engine code, no time-stepped simulation, no KB or
manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of derivation 3 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`, committed before it is
computed. The result goes in a separate note in a later commit.

**Status of the choice.** As for derivation 2: this is done on the provisional medium (the
single-handed srs gear model, its three failures carried as open debts), the option
recommended to Grant, while the choice after derivation 1 is with him. If he chooses
otherwise, it stays on the branch as a side result.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

As approved: "Far field of a winding. Show that a headed-arrow count gives a 1/r² field with
Coulomb's energy, and that it behaves like charge, not like spin, when time is reversed."

## 2. Model (frozen)

**M1. The medium.** The gear medium of derivation 1 with a rolling contact (reading G0 of
derivation 2, which is exactly linear). For long waves about the alternating state, with
$\varphi(x)$ the slowly varying turn:

$$L = \tfrac12\rho\,|\dot\varphi|^2 - \tfrac12\kappa\,|\nabla\times\varphi|^2 - (\text{a term of fourth order in gradients}),$$

with $\rho = I/(2\sqrt2\,d^3)$ (one sphere per $2\sqrt2\,d^3$ on srs), $\kappa = \rho c^2$ and
$c^2 = k_t d^4/16I$. The last term is the energy of the third branch of derivation 1, whose
frequency goes as $\omega^2 = \eta(\hat k)\,k^4$ with $\eta$ = 0.0078 along [100], 0.00087
along [111] (units $k_t d^6/I$; derivation 1 reported them as 0.078 and 0.0087 in its own units
with $I = 0.1$) and zero on four planes.

**M2. Fields.** The strain field $S = \nabla\times\varphi$, which stands for the electric
field (derivation 2, M4). The turning rate $\dot\varphi$.

**M3. Candidates for "a winding with a count".**

| | Object | Count |
|---|---|---|
| C1 | **Hedgehog of the turn field.** Outside a core, $\varphi = \varphi_0\,\hat r$: arrows of one length pointing outward. | the number of times the arrows wrap the sphere of directions (here 1) |
| C2 | **Centre of twist.** A point from which the strain field $S$ has the same net flux $\Phi$ through every closed surface around it. | the flux $\Phi$ |

For C1 two fields are examined: $S$, and $G = \nabla(\nabla\cdot\varphi)$, the field that the
third-branch energy is quadratic in.

**M4. No added law.** In particular a contact does not re-seat: its spring keeps its zero.
Re-seating is examined as a way out, and is labelled as one.

## 3. Method (frozen)

**(a) Paper.** The flux of $S$ through a closed surface for any smooth single-valued
$\varphi$. For C1: $S$, $G$, the energy density of each, and whether the energy is the same
for all orientations of the net (from $\eta(\hat k)$).

**(b) Paper.** For C2: the field of least energy at fixed flux; the energy outside radius
$R$; the interaction energy of two centres; what happens to $\Phi$ and $S$ under time
reversal, in a mirror, and when every turn is reversed.

**(c) Lattice, eight-sphere cubic cell of srs.** The states of self-stress of the rolling
conditions at zero wave vector: slip patterns in which every sphere is in balance although
no sphere has turned. Their number. Whether they are the uniform states of $S$, by comparing
them with the slip pattern of a long wave at $kd = 10^{-3}$ along [100], [110], [111]. The
uniform $S$ per unit volume that one re-seated contact produces, for a re-seat of the two
tangential directions of each of the 12 contacts, defined through the energy
$\tfrac12\kappa|S|^2$ per unit volume.

**(d) Paper.** What fixes the amount by which a contact can re-seat, in the rolling reading
and in the marked-point reading of derivation 2.

## 4. Pass tests (frozen)

- F1: "F1 inverse square: the strain field of the object has the same nonzero flux through every closed surface around it"
- F2: "F2 Coulomb energy: the energy density of its far field falls as the fourth power of the distance, and two such objects at distance R have an interaction energy proportional to the product of their counts over R, the same for every orientation of the net"
- F3: "F3 whole number: the count cannot change continuously, with no added law and no tuning"
- F4: "F4 time reversal: the count and its field keep their sign when every velocity is reversed"
- F5: "F5 nothing else: apart from its far field the object leaves no line or sheet that stores energy"
- Overall: "PASS if F1 to F5 all hold for C1 or for C2 in the provisional medium with no added law; WAY-OUT ONLY if they hold only when a contact is allowed to re-seat; FAIL otherwise"

## 5. What the result is held against

*Standard, from memory, not retrieved today.* Coulomb's law: the exponent of the distance is
2 to within about $10^{-16}$ (Williams, Faller and Hill, 1971). Charge comes in whole units:
the charges of the proton and the electron cancel to about one part in $10^{21}$. Charge
keeps its sign under time reversal and spin does not. These will be retrieved for the result
if a candidate passes far enough for the numbers to matter.

*This branch.* The plain arrow hedgehog in a medium that charges for every gradient has
energy growing with the size of the system, so it is not Coulomb's
(`research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` §1.2). The hardware note
said what would be needed instead: the field of a charge must be the winding density itself,
with energy quadratic in it and no other long-range term, and it noted that a medium in which
only the curl costs energy has that property
(`research/2026-12-21_vacuum-voxel-hardware-requirements_note.md`, requirement B3 and S4).
This derivation tests that remark on the one medium found so far in which only the curl
costs energy.

## 6. What is expected, written before computing (mine)

- **E1.** The flux of $S$ through any closed surface is zero for a smooth single-valued
  $\varphi$, because $S$ is a curl. For C1, $S = 0$ everywhere outside the core. C1 fails F1.
- **E2.** For C1 the other field, $G = -2\varphi_0\,\hat r/r^2$, is an inverse-square field
  and its energy density falls as $1/r^4$. But the coefficient $\eta$ depends on direction
  and vanishes on four planes, so F2 fails; and nothing fixes $\varphi_0$ in a linear medium,
  so F3 fails.
- **E3.** C2 passes F1, F2 and F4 on paper: at fixed flux the field of least energy is
  $S = \Phi\,\hat r/4\pi r^2$, the energy outside $R$ is $\kappa\Phi^2/8\pi R$, two centres
  interact as $\kappa\Phi_1\Phi_2/4\pi R$, and $S$ is built from angles, not rates.
- **E4.** C2 cannot be made from a smooth single-valued $\varphi$. It needs a line of
  re-seated contacts ending at the centre. With no re-seating (M4) it does not exist, or the
  line stores energy in proportion to its length (F5). With re-seating by any amount the
  count is not a whole number (F3). So the overall outcome is expected to be FAIL, with a
  named way out: a contact that re-seats only by whole periods.
- **E5.** Lattice: three states of self-stress at zero wave vector, the three uniform states
  of $S$, alike by the symmetry of the net.

**What the outcomes would mean, stated in advance.** If E1 to E5 hold: in this medium a
headed-arrow count of the turn field has no Coulomb field, and the object that does is a
centre of twist, whose count is the amount of slip carried in along a line. Whole-number
charge would then be a statement about the contact (it is periodic in slip), which is the
subject of derivation 10. *Standard, from memory:* this is Larmor's picture of the electron
in MacCullagh's medium, a centre of rotational strain.
