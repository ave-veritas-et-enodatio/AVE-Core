# Voxel coordinates and wave coordinates: the map between them both ways, natural units, and one electron placed on both sides. Definitions and tests

**Date:** 2026-12-25, 15:40Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q1000 to Q1011. **None is worked by script at this commit.** Section 7 says which are known by head. Paper only: matrices of one voxel, levels of fixed nets wave number by wave number, still fields summed over the waves of a net, and arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a translation between two ways of saying where something is and what is there; one electron as the worked example. *Where:* local, at one voxel's ports, and from there out to any distance. *How fast:* waves long against a hop, and where that stops. *How strong:* small signal throughout; Q1009 names one published case of large signal. *Depends on our net:* said line by line. The four-port net is the working assumption, and three-port and six-port nets are run beside it.
**Inputs, named as Grant's ruling asks.** **Planck's constant,** wherever a weight is turned into a length or a rate, and wherever a count is a whole number of turns. Light's speed, light's 377 ohms, the electron's charge and the electron's weight. All are measured numbers put in. Nothing here explains any of them.
**Put in, not derived:** the net; four open ports (*Grant's* working assumption, not a ruling); the spacing $d$, for which $3.5\times10^{-29}$ m is the four-port ceiling, an estimate, and $5\times10^{-28}$ m was worked on the three-port net.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*, *identity*: could not fail.

---

## 1. Why this step, and by whose choice

*Grant* chose it. Typed, 15:23:31Z: "Do we need to do mapping when we go from em waves/solitons on the lattice to the voxel structure itself? We might have two different coordinate systems that need translation?" Then, 15:24:42Z: "Yes start it, think critically, use engineering fundamentals and first principles". On units, 15:21:44Z: "Why are we using decibels? What if we operated under a mathematical system where the base units were natural vacuum units? Base electron weight?", and 15:26:01Z: "Also review this concept of natural vacuum units in AVE core".

The worked example is *Grant's* too, 15:29:31Z: "The knot of the electron might be on one voxel, but when we translate it to the lattice space, would the actual region of influence from that extend beyond a single voxel, meaning that the energy is stored through some sort of bulk compression or expansion of the voxels around it?"

*In circuit words:* the voxel side is a schematic, with parts, ports and node numbers. The wave side is the line that the schematic builds, with volts per meter. Both describe one thing. Going from one to the other takes a dictionary, and a statement of where the dictionary stops.

## 2. The two sides, defined

- **Voxel side.** An address: three whole numbers for the cell and one letter, A or B, for the kind of voxel. A port $j$, 1 to 4 (1 to 3, 1 to 6). What is on it. Time in hops.
- **Wave side.** A place $\mathbf r=(x,y,z)$, a time $t$, and smooth fields.
- **Ports.** On A the four ports point along $\mathbf n_1=(1,1,1)/\sqrt3$, $\mathbf n_2=(1,-1,-1)/\sqrt3$, $\mathbf n_3=(-1,1,-1)/\sqrt3$, $\mathbf n_4=(-1,-1,1)/\sqrt3$. On B they point along $-\mathbf n_j$. The three-port and six-port nets are the ones used on this branch.
- **Common part and differences.** The common part of the four numbers at a voxel is their sum over 2. The three differences are $\frac12(+,+,-,-)$, $\frac12(+,-,+,-)$, $\frac12(+,-,-,+)$, in the order of the ports. *That split is AVE-Core's own* (`manuscript/ave-kb/vol1/operators-and-regimes/ch6-universal-operators/k4-port-irrep-decomposition.md`:12). Power is kept by it.
- **Four kinds of signal,** each with its own rule:
  1. a *count* on a voxel, $N$. Wave side: a charge density $eN/V$, with $V$ the volume per voxel;
  2. a *number with a direction* on a contact, taken from A to B: a voltage $E\!\cdot\!\mathbf n_j\,d$, a displaced charge $D\!\cdot\!\mathbf n_j\,S$, or a line sum of the vector potential. $S$ is the piece of surface that one contact serves;
  3. a *ring sum*: the flux of $B$ through the ring;
  4. a *wave's strength* on a voxel: $\sqrt V\,\psi(\mathbf r)$, with two parts for a half unit of spin.
- **Outward reading.** Every voxel counts its own port numbers as positive outward. A contact's number then reads plus at one end and minus at the other.
- **Squeeze.** The volume that a voxel and its share of the gaps take up changes. *On the voxel side:* all contacts of a voxel get longer or shorter alike, which is the common part of their stretch. **Shear.** The shape changes and the volume does not.
- **Shell.** All voxels whose distance from the electron's voxel lies between two limits.

## 3. The map, by head

1. **Place.** A voxel's address gives one place. A place gives a voxel only to half a hop. The cube axes are the crystal's, and nobody knows how they lie in the laboratory.
2. **Directions.** A smooth field reads $\mathbf F\!\cdot\!\mathbf n_j$ on contact $j$. Backwards, $\mathbf F=\frac34\sum_jF_j\mathbf n_j$, since $\sum_j\mathbf n_j\mathbf n_j^T=\frac43$. The common part is nought for a smooth field: what comes in goes out. So *the common part is the charge on the voxel,* or a squeeze, and *the three differences are the field.*
3. **One voxel cannot tell a pull from a shear.** The three differences carry a field along $x$ and a shear of the $yz$ kind in the same pattern. Read outward, a field turns its sign from A to B and a shear does not. So the flip of the B voxels is not a trap to be fixed. It is the information.
4. **Parts.** Long waves have to run at $c$ with 377 ohms. That fixes a capacitor $C=(6V/zd^2)\,\varepsilon_0$ for a contact of a net with $z$ ports, and a coil for each ring: 1, $4/\sqrt3$ and $\sqrt{32}$ in units of $\varepsilon_0d$ and $\mu_0d$ on six, four and three ports.
5. **How many waves.** Contacts less voxels is two per cell on all three nets. That is the count of light's two waves, and there is no other.
6. **Speed.** A wave that runs along the contacts and waits nowhere travels at the contact's speed times $\sum_jP_j\,\mathbf n_j\!\cdot\!\hat{\mathbf k}$, with $P_j$ the share of power at port $j$. A zigzag path cannot do better than $1/\sqrt3$ along a cube axis, $2/3$ along a contact and $\sqrt{2/3}$ along a diagonal of a cube's face.
7. **Exact or not.** For waves longer than about two voxels nothing is lost, either way (*standard:* sampling). What is approximate is the short form of the law, not the map.

## 4. One electron on both sides, by head

- **Its charge:** one whole unit on one voxel, whenever one looks. Everywhere else what comes in goes out.
- **Its wave:** at least its own length wide. Held on one voxel it would need the voxel's own energy.
- **Its field:** a share on every contact, out to the next opposite charge. The shares on any closed shell add to exactly one.
- **Is the field a squeeze?** The coordinator's quick answer: no, strain on the contacts, since a squeezed point in an ordinary solid falls off too fast and since squeeze brings a push-pull wave. *Tested here and not taken over.* Five kinds of medium:
  - **M1, an ordinary solid.** Contacts resist stretching, and pairs of contacts resist bending.
  - **M2, contacts that pass on a kept count.** Light's own layer on this branch.
  - **M3, voxels with a size of their own,** where an even swelling costs nothing and only differences between neighbors cost.
  - **M4, M2 with voxels that can take up some of the count,** and are squeezed by it.
  - **M5, ropes:** contacts that pull and do not push.

## 5. When a medium drops out as the electron's surroundings

Fixed beforehand. A medium drops out if in it a voxel that carries the electron's knot, and is swollen or squeezed for it,

- **(a)** has an energy per volume around it that does not fall as the inverse fourth power of distance, to half a power, or
- **(b)** pulls a second one of its own kind instead of pushing it, or
- **(c)** brings a third long wave beside light's two, or
- **(d)** behaves differently for plus and for minus at small signal.

*Measured:* Coulomb's law, light with two crosswise waves only, and an electron and a positron alike. **What I expect:** only M2 stays, and M3 fails on (b) and (c), with the sign that weight has and charge has not.

## 6. The lines, fixed before any is worked by script

*The map.*

- Q1000: "on the four-port net the field given back from one voxel's four contacts misses a wave of light by an amount that falls with the first power of wave number times spacing, 0.9 to 1.1, and the mean over a voxel and its neighbors of the other kind misses by the second power, 1.8 to 2.2; on the three-port net one voxel gives back two of the three directions only"
- Q1001: "light's two waves have no common part at any voxel, at any wavelength, on six, four and three ports, to 1 part in 1e10, and no other wave is there that is neither light nor charge"
- Q1002: "with the capacitors and coils of section 3 long waves run at c in every direction to 1 part in 1e5 at a hundredth of a radian a hop on all three nets; on four ports the miss is even in the wave number and between 1/60 and 1/12 of its square"
- Q1003: "waves of two crosswise parts that run along the contacts of the four-port net, with voxels that store nothing, travel at 1/2 of a contact's speed in every direction to 1 part in 1,000, as on six, eight and twelve ports, and the miss falls with the second power of the wave number"

*AVE-Core's four-port wave engine, read and not run.*

- Q1004: "the engine's written rule, S = 1/2 - delta, hops of (1,1,1) and its three partners, and a clock of dx/(c sqrt 2), makes long plain waves run at sqrt 2 times c in every direction to 1 part in 1e5; the clock that makes them run at c is dx/c; and its sharp front runs at sqrt 2, sqrt(8/3) and 2 times c along a cube axis, a contact and a diagonal of a cube's face"
- Q1005: "the three speeds on record, 1.4505, 1.6330 and 1.3608, are whole numbers of steps over the recorded distances, and the first and the third are the long wave's and the second is the front's, each to one step; and the engine's grid holds two four-port nets that never touch"

*The electron's field.*

- Q1006: "a whole unit held on one voxel of the four-port net leaves no common part on any other voxel, to 1 part in 1e10; its own four contacts hold 50 to 62 per cent of the still field's energy; from four hops on each contact's share is that of Coulomb's field to 3 per cent; and half of what lies outside a distance r lies within 2 r, to 5 per cent, from four hops on"

*Is it a squeeze?*

- Q1007: "M1: round a swollen voxel on a four-port net of springs the energy per volume falls with a power of distance between -5.5 and -6.5; the volume changes of all voxels in a shell add to nought, to a hundredth of the swelling, from the second neighbors on; less than a tenth of the energy out there is squeeze; and nine tenths of it lie within three hops"
- Q1008: "M1: two swollen voxels change each other's energy with a power of distance between -2.5 and -3.5 and with both signs, by direction, so there is no push between them that falls as Coulomb's does"
- Q1009: "M3: round a swollen voxel the size falls as one over distance and the energy per volume with a power between -3.7 and -4.3; but two alike voxels pull each other and two opposite ones push, and a third long wave runs beside light's two; and ropes, M5, by published work, carry a pull far but not a push"
- Q1010: "M4: if voxels can take up some of the count the field dies off by e over one length, light's lowest rate is c over the same length, and a push-pull wave appears, all three by one and the same part; the published limits then leave squeeze less than 1 part in 1e37 of the field's energy at the electron's own length"

*Counts.*

- Q1011: "at 3.5e-29 m an electron at rest spreads over more than 1e47 voxels; at one own length from it a contact's share of its field is under 1e-32 of a unit, where the contact's own jitter is about three; and what lies outside its own length holds 0.36 per cent of its weight"

**How they are worked.** Levels of the matrices of one cell, wave number by wave number. Still fields as sums over all waves of a periodic net of up to $64^3$ cells, with the even background that a periodic net needs taken off. Powers from fits over the stated distances. For Q1004 the engine's rule is written again in my own script from `src/ave/core/k4_tlm.py`; the engine is not run. For M1 the springs are a stretch and a bend stiffness, run at three ratios of the two, one of them alike in all directions.

## 7. What I know beforehand

- **By head:** Q1001, Q1002's factors, the $\sqrt2$, $\sqrt{8/3}$ and 2 of Q1004, the 56 per cent of Q1006 (from a published sum for this net), Q1009's signs, Q1010 and Q1011.
- **Found while reading, so no test:** AVE-Core's natural-unit table does not agree with itself. Its $e=\sqrt\alpha$ and $V_{yield}=1$ ask for $Z_0=4\pi$, and it writes $Z_0=1$. That was recorded on 2026-08-03 and is not mended (`_orchestration/docket-entries/2026-08-03-imax-mechanical.md`:87-108).
- *Published:* outside a squeezed point in an even solid the volume does not change, and the energy falls as $r^{-6}$ (section 9).
- **Can hardly fail:** Q1001, Q1004, Q1009, Q1010, Q1011, and the first clause of Q1006.
- **Could go otherwise:** Q1000 in its second clause; the range in Q1002; Q1003; the first two speeds of Q1005; the "four hops" in Q1006; Q1007 and Q1008 on a net that is not alike in all directions.

## 8. What it cannot show

- **That there are voxels.** A dictionary between two descriptions tests neither.
- **What an electron's knot is.** It is taken as one kept count on one voxel. Why there is one is not touched.
- **Which medium is right at large signal,** or inside the electron's own voxel. Energy that sits in the knot itself is not seen from outside.
- **Gravity.** Where a sign like that of weight turns up it is named as a lead.

## 9. Sources

From AVE-Core, read at `main` @ `f16a83ea3`:

- `manuscript/ave-kb/vol1/operators-and-regimes/ch6-universal-operators/k4-port-irrep-decomposition.md`:12: "The K4 4-port amplitude space decomposes under the tetrahedral group $T_d$ as $V_{\text{4-port}} = A_1 \oplus T_2$."
- `src/ave/core/k4_tlm.py`:195: "# Dispersion: wave crossing a 4-port junction is exactly c0 = dx / (dt * sqrt(2))"
- `research/_archive/L3_electron_soliton/108_lattice_fundamentals_emergence_plan.md`, section 12.2, the three speeds
- `research/2026-06-16_photon-c-isolation-result.md`:35: "**dt fixes that to √2c.**"
- `manuscript/ave-kb/common/natural-units-cheatsheet.md`:56, :57, :60

From this branch:

- `research/2026-12-25_an-electron-is-two-weightless-waves-of-opposite-hand-that-the-vacuum-turns-into-each-other-a-voxel-with-four-ports-passes-them-two-ports-each-and-a-small-miss-turns-them-but-it-has-no-place-for-the-weak-charge_result.md`:57 (Q812), :131
- `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`, section 2
- `research/2026-12-25_the-electron-in-the-vacuums-noise-one-port-shows-nothing-all-ports-together-exactly-one-line-its-own-field-is-about-an-eighth-of-its-weight-and-its-magnet-is-too-strong-by-what-long-waves-of-light-add_result.md`, sections 4 and 6

Published, looked up for this note:

- A squeezed point in an even solid: "both the bulk and the shear elastic energies vary with the distance from the origin as $r^{-6}$", and "less than 10% of the distant point defect energy is associated with volume changes", "no matter how large or small the bulk modulus is compared to the shear modulus": Dyre, *Point defect in solids: Shear dominance of the far-field energy*, <https://arxiv.org/pdf/cond-mat/0406759>
- Ropes: "Stress decay is thus significantly slower in the rope-like near-field", as $r^{-(d-1)}$ against $r^{-d}$, and "locally extensile dipoles predominantly undergo negative amplification, implying far-field contractility": Ronceray, Broedersz and Lenz, 2016, <https://ar5iv.arxiv.org/html/1507.05873>
- Light's weight, under $1\times10^{-18}$ eV: Particle Data Group, from Ryutov, 2007, <https://pdg.lbl.gov/encoder_listings/s000.pdf>

*Standard, from memory:* sampling; the return sum of the diamond net, 1.7929; Kelvin's push at a point; Eshelby's swollen ball.
