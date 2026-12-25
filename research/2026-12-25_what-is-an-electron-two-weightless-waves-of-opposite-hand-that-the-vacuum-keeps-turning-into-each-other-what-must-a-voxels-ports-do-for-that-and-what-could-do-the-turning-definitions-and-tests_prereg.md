# What is an electron? Two weightless waves of opposite hand that the vacuum keeps turning into each other: what must a voxel's ports do for that, and what could do the turning? Definitions and tests

**Date:** 2026-12-25, 02:15Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Sixteen lines, Q800 to Q815. **None is worked by script at this commit;** section 5 says what is known or expected by head, which is a good deal. Paper only: levels of fixed networks, static sums, arithmetic, comparison with published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* waves that pass from voxel to voxel through ports. *Where:* bulk, the same at every voxel. *How fast:* slow against the hop rate, at and near the electron's rest rate. *How strong:* small signal; line Q802 asks what a large-signal rule would give. *Depends on our net:* said line by line. The question itself does not.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Put in, not derived:** that a port can pass a wave of two parts (spin one-half), exclusion, and how strongly one half is turned into the other.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What is asked, and by whom

*Grant*, typed in the project chat on 2026-12-25:

- 01:48Z: "Ok, but fundamentally what’s next that we should walk. And again I don’t care about our medium as much as I care about answering “what is an electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"
- 01:51Z: "Collision across a voxel from entering two opposite ports?"
- 01:52Z: "So is mass just the constructive interference of the waves? And enters 2 ports each instead of 1, symmetrical across the voxel?"
- 01:55Z: "The size of the mismatch seems inherent to the voxel? Is it a material property? Does it come from the voxel? Can you do circuit analysis on this? Anything quarternions tell us?"

None is a ruling. The project's coordinator answered from general knowledge, by hand and unchecked, and asked for the check. Those leads are marked *coordinator* below.

## 2. The standard picture, in plain words

*Standard.*

1. An electron is one unit of charge whose wave has two halves. Each half by itself has no weight and can only run at light's speed. One has its spin along its travel (right-handed), the other against it (left-handed).
2. Something turns each half into the other, all the time and at a steady rate. Two halves with the same spin run opposite ways. Turned into each other fast enough, they stay on the whole where they are. That is an electron at rest. The rate is its weight: $mc^2/\hbar=7.8\times10^{20}$ radians a second.
3. Light's force takes hold of both halves alike. The weak force takes hold of the left half only.
4. So whatever turns left into right has to supply the weak charge by which the halves differ. In the standard theory that is the Higgs field, which fills the vacuum.

*What the branch has of this.* Points 1 and 2, in other words: two partners with a link (sections 9G and 9H of the living document), a voxel that is open to one mode and shorted to another (9AI), one hand at a depth and the other at the outer face of a coat (9AL). **Points 3 and 4 have not been looked at.**

## 3. Words, defined

- **A contact** takes the time $\tau$ to pass a wave over its length $d$. **A contact's speed** is $c_s=d/\tau$. It passes both parts of a wave unchanged.
- **A voxel's answer** $S$ says what goes out at each port for what comes in. It loses nothing, runs the same backward in time, and looks the same under every turn and mirror of its ports. Unless said otherwise it stores nothing, so $S$ is the same at every frequency.
- **A plain wave** has one voltage at each port. **A two-part wave** has two complex numbers at each port, for spin one-half.
- **Hand on a contact:** right if the spin points along the travel on that contact, left if against it.
- **Common wave:** the same spin state at every port. **Half wave:** at the port in direction $n_j$ the state $(n_j\cdot\sigma)\chi$. **Three-halves waves:** the rest. For four ports symmetry leaves one phase for each, $e^{i\delta_c}$, $e^{i\delta_h}$, $e^{i\delta_3}$ (section 9AI).
- **Matched:** the common wave finds an open ($\delta_c=0$) and the half wave a short ($\delta_h=\pi$). **The miss** $\mu$: how far each is off, $\delta_c=-\mu$, $\delta_h=\pi+\mu$.
- **To turn, or flip, a hand:** what comes in with one hand goes out with the other.
- **Rest rate:** the frequency at wave number nought. **Rest energy** is $\hbar$ times it.
- **The size of one miss:** at a spacing of $5\times10^{-28}$ m, the largest the branch still allows, the electron's rest rate is some $10^{-15}$ of a radian for each voxel passed.

## 4. The questions

1. One line of voxels: does a small bounce at each voxel give rest, inertia tied to the rest rate, and one top speed, with no speed set by hand? What does a true collision give, a flip that needs both waves at once?
2. Is weight the interference of the two waves? The *coordinator's* answer: overlap gives the standing pattern, the reflection sets the value.
3. Two ports each: does a wave pass that way, does it arrive in step at the next voxel's pair, and does it still when the wave has two parts?
4. What is the mismatch in circuit words, and is it a property of the voxel? *Coordinator:* four equal lines with a susceptance $B$ to ground reflect $-jB/(4Y_0+jB)$ of a pair in step; a coil gives $\omega^2=\omega_0^2+c^2k^2$ with $\omega_0^2=Z_0c/(2Ld)$ on a straight chain.
5. What do quaternions say, and is their minus sign the one of section 9CA, "one full twist in a line counts minus"?
6. In three dimensions: which bounce turns the hand, with which sets of ports can a voxel keep it, and do the halves have a reason to share light's speed?
7. What in a vacuum could do the turning, if the weak force acts on the left half only?

## 5. Known or expected by head before this note was fixed

- **One line.** $\cos\omega\tau=\cos\theta\cos kd$. That is Feynman's checkerboard. *Standard; Q800 could hardly fail.*
- **Collision.** A lone wave has nothing to collide with. Two waves spread over $N$ voxels meet with a share $1/N$, so the rest rate goes as $1/N$. *Arithmetic.* What can fail is the comparison with measurement.
- **Interference.** Rest energy is twice the link times the overlap. *An identity of the two-wave equation.*
- **The coordinator's junction figures are right:** a pair in step passes wholly to the other pair, a pair in antiphase is sent back wholly, a single port sends back half of its voltage with a minus. The coil's formula holds for the four-port net too, with $c_s^2/3$ in place of $c^2$ in the second term.
- **Two parts at each port.** The waves $(1\mp n_j\cdot\sigma)\chi$ should pass at $c_s/3$. On each contact they have their spin along their travel, or all against it. Shares along a cube axis: $(1\pm1/\sqrt3)/2$. I have not worked the net at finite wave length.
- **Keeping the hand.** Under the turns of three or four ports the waves with spin toward a port and away from it are not of one kind, so no symmetric answer can take all of one into the other. With straight opposite ports they are. I expect 1/3, 1/2 and 0.
- **Extra waves.** A published theorem says that a net which keeps the hand exactly has as many right as left waves of each kind (Nielsen and Ninomiya, 1981). How many come at one level here I do not know.
- **Speeds.** From a textbook identity for spin states that point along a direction, a wave whose spin $s$ points along each contact runs at $s/(s+1)$ of the contact's speed: 1/3 for the halves, 1/2 for light. Section 9AK has the two numbers on four ports.
- **Quaternions.** The three half turns about $x$, $y$ and $z$ multiply to $-1$ on spin. *Bookkeeping; the tie to a strip's twist is known from Dirac's belt, and could hardly fail.*
- **Weak field.** I expect it to be costly on four ports, some tenths of a hop, and free on six with the hand kept. *The four-port figure is a guess.*

## 6. The lines, fixed before any is worked

*One line.*

- Q800: "one line of voxels, each passing on a share cos(theta) of the wave and sending back sin(theta), nothing else put in: the two ways of travel together have a rest rate theta/tau, an inertia equal to hbar times that rate over the line's speed squared to within theta squared, and at no wave length a packet faster than the bare line, for theta = 0.3, 0.1 and 0.03"
- Q801: "the small flips have to add up in step from voxel to voxel: in a closed row of 2,000 voxels with theta = 0.05 the lowest level is 0.05/tau if every flip has the same sign, and below a fifth of that in all of 100 rows if each sign is drawn by chance"
- Q802: "a true collision, a flip that needs both waves at one voxel: a lone wave is never turned, and the rest rate of two waves spread over N voxels falls as 1/N; the electron's weight has been measured the same to one part in 10^8 or better for an electron held within 2 x 10^-11 m and for one spread over more than 10^-10 m, so its own two waves colliding is not what makes its weight"
- Q803: "on the line of Q800 at rest the two waves are equal and in step in the upper level and half a turn out of step in the lower one, the energy is twice the link times the overlap in both, and the same overlap has no energy once the link is taken away; in motion the overlap is 1/gamma and the forward wave's share is (1+v/c)/2, both to one per cent at theta = 0.03"

*Two ports each.*

- Q804: "a plain wave on the four-port net with the junction S = J/2 - 1: along each of the three cube axes it comes in by two ports and leaves by the other two with nothing sent back, and arrives in step at the next voxels at every frequency, omega tau = kd/sqrt(3); these are the only directions in which no port carries the wave both ways; a voxel with three equal ports has none, and sends back at least a ninth of the power whatever comes in by one port or by two"
- Q805: "a two-part wave on the four-port net, matched: exactly four waves without a rest rate at wave number nought, two of each hand, running at one third of a contact's speed in every direction for each of five values of delta_3; along a cube axis 78.9 per cent of a half's power comes in by the pair of ports on the side it comes from and 21.1 per cent by the other pair, the other half with the same spin does the reverse, and the two together at rest come in by all four ports alike"
- Q806: "with a miss mu the rest rate is mu/tau, first order in the miss, and half the distance between the upper and the lower pair of levels is sqrt(mu^2 + (kd/3)^2)/tau to one per cent in 200 directions for mu = 0.01 and kd up to 0.03, so the first-order, two-handed form comes out"

*Circuit.*

- Q807: "a coil L to ground at every voxel of the four-port net, one voltage to a port: cos(omega tau) + (Z0/(4 omega L)) sin(omega tau) = |gamma(k)| exactly, so for long waves omega^2 = Z0/(2 L tau) + (c_s^2/3) k^2; a capacitor in its place only slows the wave; there is one wave, with no hand, and the rest rate is second order in the mismatch"
- Q808: "for the two-part wave let the common wave see a parallel tank to ground and the half wave a series tank, with one storage time T and resonances a little apart: the rest rate is half the distance between the resonances times T/(T + tau), to one per cent for a distance of 0.01/tau and T from 0.2 tau to 5 tau; and moving the border between voxel and contact changes no level"

*Three dimensions.*

- Q809: "a bounce straight back that keeps the spin turns the hand; and a voxel that looks the same under every turn of its ports sends a wave that came in by one port out in the other hand with a chance of at least 1/3 for three ports, at least 1/2 for four ports, and nought at best for six, eight and twelve ports, which come in straight opposite pairs"
- Q810: "six ports with the hand kept exactly: the wave at wave number nought has no rest rate whatever else the voxel does, but it is not alone; for the choice that treats plus and minus alike there is at least one more two-part wave at the electron's own level for each hand, and counted with their hand all those at that level add to nought"
- Q811: "four ports, matched: for nine values of delta_3 from 0.1 pi to 0.9 pi no wave with kd above 0.3 comes nearer to the electron's level than 0.02/tau, so there is one electron and no more"
- Q812: "with voxels that store nothing the halves run at 1/3 of a contact's speed on four, six, eight and twelve ports, and a wave of two crosswise parts, as light is, at 1/2 on six, eight and twelve, in every direction to one per cent; so on the same contacts the halves do not share light's speed, unless light waits in every voxel for half of a contact's delay"

*Quaternions, and what does the turning.*

- Q813: "the three half turns that swap a four-port voxel's ports in pairs, one after the other, bring every port back and turn a two-part wave upside down; a strip from the voxel to its neighbor then holds an odd number of full twists, and an even number after two rounds; a half turn and the same half turn back give neither"
- Q814: "on the four-port net with one electron a steady even field that pushes the two hands opposite ways costs energy at second order, between 0.01 and 1 times hbar/tau a voxel for a push of one radian a contact, for delta_3 from 0.25 pi to 0.75 pi; that would let the field reach less than 100 grains, where the weak force reaches 2.5 x 10^-18 m, which is 5 x 10^9 grains of 5 x 10^-28 m; on six ports with the hand kept it costs nothing"
- Q815: "published measurements: electrons from beta decay are left-handed with the share (1+v/c)/2, to a few per cent or better; the pion decays to an electron more rarely than to a muon by the factor this picture gives, to one per cent; the links of the top, the bottom and the tau to the Higgs field are measured in proportion to their weights to 30 per cent or better, the muon's is seen, and the electron's is not measured: the published limit is more than 100 times the expected link"

**What each outcome would show.** Q801 failing: the weight does not need its flips in step, and interference has no part in it. Q802 failing in its last part: collision is back. Q804 or Q805 failing: two ports each is no way through for a weightless wave. Q806 failing: a mismatch at the ports is not a weight of the electron's kind. Q809 failing on the low side for four ports: such a voxel can keep the hand, and the weak force could have a home at the ports. Q810 failing: most likely my error, since it stands against a theorem. Q811 failing: this form brings twins on four ports. Q812 failing: the halves could share light's speed for nothing. Q814 failing on the small side: a net that does not keep the hand could still bear a weak force. Q815 failing in its last part: the electron's own link is known, and the picture is firmer than I say.

## 7. What it cannot show

Why a port passes a wave of two parts, why waves exclude each other, or how large the turning is. The charge's own field is left out. The weak field of Q814 is laid on by hand; nothing here makes one. A voxel's answer is taken at small signal.

## 8. Sources

From the branch and from the older work:

- `src/ave/core/k4_tlm.py`:70: "S_ij = 0.5 - delta_ij"
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:31: "light runs at one half and the electron at one third of the speed of a plain line along a contact"
- `research/2026-12-24_the-voxel-as-a-black-box-open-to-one-mode-and-shorted-to-another-at-one-frequency-gives-exactly-one-electron-whatever-is-inside-and-nothing-at-small-signal-holds-the-balance_result.md`:28: "common open with half shorted and common shorted with half open"
- `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/higgs-mechanism.md`:13: "In the AVE framework, mass generation does not require a separate scalar field."
- `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/spontaneous-symmetry-breaking.md`:69: "\approx 2.46 \times 10^{-18} \text{ m}"

From outside, from memory, to be looked up for the result: Feynman's checkerboard; Nielsen and Ninomiya on doubling; Jacobson on a path sum for spin one-half with steps at three times light's speed; the measurements of Q802 and Q815.
