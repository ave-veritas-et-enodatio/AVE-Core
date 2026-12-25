# One voxel, two filters: low-pass for light and band-pass for the electron. And in what range does each part of the vacuum's ideal circuit hold? Definitions and tests

**Date:** 2026-12-25, 18:15Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Thirteen lines, Q1900 to Q1912. **None is worked by a script at this commit;** section 7 says what is known by head or from print, and that is a good deal. Paper only: waves of fixed nets, one wave number or one beat at a time, chains of fixed parts, integrals and arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what one voxel does to light's wave and to an electron's wave, and the parts that a circuit of the vacuum needs. *Where:* one voxel, and stretches of the net. *How fast:* from rest to the voxel's own beat, that is the point. *How strong:* the two filters are **small signal.** The pair clamp is **large signal.** *Depends on our net:* Q1900 to Q1902, Q1905, Q1907 and Q1912 have numbers for four ports. The rest holds on any net.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a weight to a beat, an own length, and a flux to a turn.** Light's speed and 377 ohms. The electron's weight and charge. The spacing, $3.5\times10^{-29}$ m, the most that four ports allow (section 9Z and after). Measured limits, looked up today: section 9.
**Put in by hand:** four open ports; one top speed for light and the electron (allowed by *Grant*); how far apart the electron's two resonances sit, which is its weight.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. Only Q1904 and Q1909 need it: there filled levels run through all voxels while each voxel stays neutral.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*, *arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, 2026-12-25, 17:49Z: "How can we apply standard rules to this that we've used to make simplifications and ideal circuits? For example. if the voxels are braced on either side by a massive absolute pressure but tiny differential, then the bounds on either sounds would be stiff as heck, but things biased close to that level would behave only within the relative regime right?" And a moment later: "-3db cutoff, ect. what tools do we have?"

The project's coordinator offered "one ideal circuit on a page, with each part, its corner and the range where it holds", starting with "the same voxel worked as two filters, low-pass for light and band-pass for the electron". *Grant*, 17:53Z: "yes start that". In the same message he asks what kind of clamp the pair limit is, a level or a rate: "is it dv/dt (or the analogous version) tied here? Like the dv/dt of the body diode of a fet". The coordinator answered him in the project chat. Here the clamp is one part among the others, and Q1910 puts numbers on it.

**The rule of this lane,** as written down before (framing 8, lane C): one lossless four-port that is low-pass for light and band-pass for the electron. It fails if no such network exists. And only the electron may see the band-pass: a floor for everything would switch off light, static fields and gravity at a distance.

**Taken from other steps and not worked again:** the map and its parts (section 9JA), the electron's box (section 9AI), light's line as a count of loads (section 9TA), the coil that gives way (section 9TB), gravity as a sag (section 9WA), the steady level (section 9UA).

## 2. Words

- **Lane:** what one kind of signal uses at the ports. Light has one real number at each contact. An electron has a wave of two parts at each port.
- **Pattern:** a fixed way in which the four ports go together. **Open for a pattern:** no current goes in, whatever the voltage. **Short:** no voltage, whatever the current.
- **Resonance of a part or a pattern:** the beat at which it is open (a tank across the line) or a short (a tank in the line).
- **Beat:** frequency, in radians a second where a formula has it and in hertz where I say so.
- **Floor:** the lowest beat at which a wave of a lane runs. **Hard edge along a direction:** the beat at which, going out from long waves, the beat stops rising with the wave number. **Low-pass:** no floor. **Band-pass:** a floor above nought.
- **Section:** the piece after which a ladder repeats.
- **−3 dB point of a stretch:** the lowest beat at which half the power comes through, with the stretch held between two smooth lines of 377 ohms.
- **Fade length:** how far a wave gets below its floor before its size is down to $1/e$, which is 8.69 dB.
- **Electron's length** $\bar\lambda=\hbar/mc=3.86\times10^{-13}$ m. **Electron's beat** $\omega_0=mc^2/\hbar=7.76\times10^{20}$ a second, $1.236\times10^{20}$ Hz. **Level of the pair clamp** $E_S=m^2c^3/e\hbar=1.32\times10^{18}$ V/m.
- **Range of a part:** where its simple law is off by less than **1 per cent.** That is my mark, fixed here for all parts alike.

## 3. The two lanes and the one idea that is tested

**Light's lane** (section 9JA): a capacitor $C_0=\frac4{\sqrt3}\varepsilon_0d$ on each contact, a coil $L_0=\frac4{\sqrt3}\mu_0d$ in each ring of six.
**The electron's lane** (section 9AI): at each voxel the pattern *all four ports in step* sees a tank across the line, open at $+\omega_0$, and the *half pattern* sees a tank in the line, a short at $-\omega_0$. Beats are counted from the middle between the two, which the electron's charge allows. The third pattern answers with a constant $b$.

**The idea.** A wave runs at a beat where one partner is open and the other is a short. For light the partners are contact and ring, and both sit at rest: a contact passes no steady current and a ring holds no steady voltage. For the electron the partners are two patterns at one voxel, and they sit $2\omega_0$ apart. **So the two filters are one ladder with its two resonances set apart or not.** What keeps light's two together at rest is a law for each: charge is kept, and flux lines do not end. Nothing of the kind is known for the electron's two.

## 4. What would count as what. Fixed now

- **Lane C stands** if Q1903, Q1905 and Q1907 hold: one lossless box with one set of contacts, light with no floor, one electron with a floor, and no third slow wave.
- **It stands with a price** if the box needs neighbors that are not each other's image, or a part that is not in the list of Q1907.
- **It fails** if every box I try brings another slow wave, or if whatever gives the electron its floor gives light one too (Q1904).
- **None of this can speak for voxels.** The circuit is built so that long waves are the known ones.

## 5. The lines, fixed before any is worked

Light's filter:

- Q1900: "on the four-port net light's two waves have one and the same beat at every wave number, to 1e-9 of it, and it is omega^2 = (3/4)(c/d)^2 (3 - cos 2a cos 2b - cos 2b cos 2c - cos 2c cos 2a), with a, b, c the wave number along the three cube axes times d/sqrt3; the band ends at sqrt3 c/d, which is 2.36e36 Hz for voxels 3.5e-29 m apart"
- Q1901: "along a cube axis and along a contact the net is the textbook ladder of coils and capacitors, one section every 2d/sqrt3 and every 4d/3, with its hard edge at sqrt3 and at 3/2 c/d; in no direction does the hard edge lie lower than 3/2 c/d"
- Q1902: "a stretch of that net between two smooth lines of 377 ohms has its -3 dB point between 0.910 and 1.000 of the hard edge, whatever its number of sections; one section is the three-pole Butterworth filter with -3.01 dB exactly at the hard edge; what does not come through comes back, so nothing is lost at any beat"

What could give light a floor:

- Q1903: "two parts give light a floor: a coil from each contact to a common ground, at 1/sqrt(Lg C0), and a capacitor in series in each ring, at 1/sqrt(L0 Cr); with both in, (w^2 - wg^2)(w^2 - wr^2) = w^2 wk^2 at every wave number, wk being the plain net's beat; each also sets ringing, at the floor's own beat, two patterns that had stood still; in 200 random draws of other hidden parts, contact open and ring a short at rest, the floor stays at nought"
- Q1904: "the electron's filled levels load light's line and make no such coil: under an even flux on all contacts the two parts of their answer cancel, to 1e-7 of either, for weights of 0.3 to 1 hop of either sign"

The electron's filter:

- Q1905: "the same four ports pass exactly one electron: over the whole zone every solution under 0.5 c/d lies on w^2 = w0^2 + c^2 k^2 to 10 per cent, its lower edge is w0 to rounding, and with b = 1 or -1 the miss goes as the square of kd with a factor under 0.2"
- Q1906: "under the edge its wave fades alike in all directions, 8.69 dB for each electron's length in the middle and sqrt(1 - (w/w0)^2) times that elsewhere; the net's miss goes as the square of d over the electron's length; 4 to 5 eV under the edge it is 8.9 to 10 dB an angstrom, as tunneling microscopes measure"

One box for both, and its energy:

- Q1907: "one lossless box with four ports does both at once on one set of contacts: on contacts that pass a signal in d/3c it gives, for long waves, two waves of light from nought and one electron from w0, both with top speed c, and nothing else under 0.5 c/d; the electron's lane then needs no store inside the voxel, and light's needs a third of its own there, d/12c in each of its two patterns; the two patterns that light leaves over have to be turned into each other, which takes a gyrator"
- Q1908: "in both lanes the energy that sits in a stretch is the power that comes in times the delay, to 1 part in a million, in the band and out of it; light's is half on the contacts and half in the rings at every beat; the electron's is split (1 + w0/w)/2 and (1 - w0/w)/2 between its two tanks, so at rest one tank holds all of it, and its speed over c is twice the root of the product of the two shares; under the edge all power comes back, and nine tenths of the energy held sits within 1.15 fade lengths"

The parts that follow from these:

- Q1909: "the corner of a load is no beat: it goes by w^2 - c^2 k^2, so a lone wave of light never meets it at any beat; for near fields the electron's load reaches half of its final slope between 2 and 2.6 electron weights, 0.38 to 0.5 of the electron's length; all known loads together shift light's line by 1 per cent at 0.25 to 0.4 GeV"
- Q1910: "the pair clamp has one curve for level and rate: with g = w m c/(e E) the exponent pi E_S/E is 5 to 15 per cent smaller at g = 1 and half as large at a g between 5 and 5.5; in one cubic micrometer over 10 femtoseconds the first pair comes at 6 to 7 per cent of E_S; and at E_S itself the line's capacitance, for a small extra field, is up by less than 1 part in 1000"
- Q1911: "what a voxel does to light shows first as a delay and never as a loss: timing of the burst GRB 221009A allows voxels 7 to 9e-28 m apart, 20 to 25 times what the electron's wave allows, and at 3.5e-29 m the highest light seen, 2.5 PeV, is at 2.5 to 3.1 ten-millionths of the hard edge"
- Q1912: "light's noise on the four-port net is 4.1 to 4.2e21 eV for each voxel at 3.5e-29 m, half a quantum for each wave and one wave for each voxel, and nothing in this circuit pays for it"

## 6. The circuit's other parts, and how their ranges are set

Each part of the page gets one row: its value, its corner, the range in which its simple law is good to 1 per cent (in beat, in strength and in size), whether its corner has been met by a measurement, and one of three marks.

- **Put in:** contact capacitor, ring coil, the electron's two tanks, the turn that a contact's flux gives the electron's step, and Planck's constant, which gives the line its noise.
- **Follows** from those: the loads across light's line, the pair clamp, the bend, the noise's size.
- **From another lane, as it stands there:** the sag, the bias and its ripple, the steady level, the voxel's own ceiling.

If a part's range is not known I say so. No range is made up.

## 7. What I know before any is worked

- **By head, Q1900.** The ring sums of the four-port net are a table of four by four that changes sign when turned over, like the table of an electric and a magnetic field. Its two triples are $\sin(b-c)$ and its like, and $\sin(b+c)$ and its like, and their product summed is nought. So two waves have beat nought (the charges) and two have one common beat, the formula. Long waves then lag by $(kd)^2/18$ to $(kd)^2/13.5$, as section 9JA has it.
- **By head, Q1901.** $\omega=\sqrt3\frac cd\sin\frac{kd}{\sqrt3}$ along a cube axis and $\frac32\frac cd\sin\frac{2kd}3$ along a contact. That is $\omega=\frac{2c}{\ell}\sin\frac{k\ell}2$ with $\ell$ the section.
- **By head, Q1902.** With $x$ the beat over the hard edge, $N$ sections pass $1/\bigl(1+\frac{x^4}{4(1-x^2)}\sin^2N\theta\bigr)$, $\cos\theta=1-2x^2$. For $N=1$ that is $1/(1+x^6)$. Half the power can not be lost before $x^4=4(1-x^2)$, $x=0.910$. *Standard* filter theory.
- **By head, Q1903 and Q1904.** Both are how a superconductor and a plasma stop light (*standard*). Q1904 is an *identity* as long as a step takes the contact's flux along: an even flux only shifts the wave number, and the filled levels cover all of them.
- **From sections 9AI and 9JA, Q1905 to Q1907.** That such a box gives one electron at speed $d/6\sqrt{\alpha\beta}$, that halves run at a third of a contact's speed and light at half, and that light's two left-over patterns need two kinds of voxel or a gyrator. *By head* from there: light's store is $d/4c$ a pattern, the contacts give $d/6c$, so $d/12c$ is left. New is whether one box does both, at all beats up to half the voxel's own.
- **By head, Q1908.** That energy held is power times delay is a theorem for lossless networks (*standard*). The shares follow from the electron's law.
- **From print, Q1909 to Q1911.** The formulas are *standard* (Uehling; Brezin and Itzykson; Euler and Heisenberg). My figures in the lines are by head from them.
- **By head, Q1912.** The mean of the root of the formula in Q1900 is near 1.48 $c/d$.

**So Q1900 to Q1904 and Q1908 could hardly fail if I have reckoned rightly.** Q1905 to Q1907, the numbers of Q1909 to Q1912, and the ranges are where I can be wrong.

## 8. The energy ledger, as *Grant*'s standing rule asks

For each of the two lanes, in the band and out of it, for each part that takes or gives energy, and for the noise, the result note will state energy in, energy stored, energy out, and what pays for a gap. Known before: a lossless filter has no gap at any beat; the line's own noise has one that nothing here pays.

## 9. Measured limits, looked up today

- A floor of light, if any, lies under $10^{-18}$ eV, $2.4\times10^{-4}$ Hz (Particle Data Group 2026, from the solar wind out to Pluto; fast radio bursts give $2.7\times10^{-15}$ eV, arXiv:2511.14163).
- GRB 221009A: for a lag that goes as the square, $E_{QG,2}>6\times10^{-8}$ Planck energies, with $v=c\,[1-\frac32(E/E_{QG,2})^2]$ (LHAASO, arXiv:2402.06009).
- Highest light seen: $2.48\pm0.37$ PeV (LHAASO, arXiv:2310.10100).
- Tunneling current over copper falls as $e^{-2\kappa z}$ with $\kappa$ of 1.0 to 1.2 an ångström (Phys. Rev. B 92, 235443).
- An electron lives longer than $6.6\times10^{28}$ years against decay into a neutrino and light (Borexino, arXiv:1509.01223).
- Strongest focused light: about $10^{23}$ W/cm² (2021, and Nature 652, 1153, 2026).

## 10. Not asked here

Why the electron's two resonances sit where they do. Why 1/137. How the coil gives way at the voxel (section 9TB) and whether the capacitor fills (question 201). Black holes. Whether there are voxels.

---

## 11. Added at 18:21Z, on *Grant*'s question about the electron's tank

*Grant*, 2026-12-25, 18:16Z, in the project chat: "ok, can we draw an equivalent circuit with these standard components (but things like 0 ESR) to model an electron tank?" The coordinator drew a first sketch: a line of coils $L$ and capacitors $C$ with one more coil from each node to a shared ground, and asked me to check it and to draw the version it leaves out, two one-way lines with a weak lossless tie between them. Which behaviors has each version, and can a capacitor be the tie?

**What was worked before this was written:** Q1900 to Q1903 and Q1912 (`out/light.json`). **For what follows here I have done the sums by head and no script.**

**Words.** *One-way line:* a line on which a signal runs in one direction only. *Tie:* the part between the two lines, or from a line to ground, the same in every section. *Gyrator:* the ideal lossless part whose current on each side goes by the voltage on the other side, with one sign turned. It stores nothing. *Lean:* the share of a moving wave that sits on each of the two lines. *Carrier:* a middle beat $\omega_m$, high above $\omega_0$, from which the electron's own beat is counted. Its charge allows that, and light has none.

**Lines, fixed now:**

- Q1913: "one line with a coil to ground, and two one-way lines with a coil between them, are one and the same circuit, and both give w^2 = w0^2 + c^2 k^2; a capacitor in the coil's place gives no floor in either, it only slows the line"
- Q1914: "the lean tells the ties apart: with a coil a wave of speed v has (1 + v/c)^2/4 and (1 - v/c)^2/4 of its energy on the two lines and the rest in the coil, with a gyrator (1 + v/c)/2 and (1 - v/c)/2 and nothing in the tie; the electrons of beta decay show a polarization of v/c, measured to a few per cent, which fits the gyrator, and the coil would give twice that for slow ones"
- Q1915: "on a carrier any lossless tie will do: a capacitor or a coil between the lines, or one line with a tank in series and a tank to ground tuned 2 w0 apart, gives the electron's law and the gyrator's lean, with a miss of the order of w0 over the carrier"
- Q1916: "a tank at 377 ohms that holds one electron's energy sloshes 4.7 electron charges, and one at h/2e^2 = 12,906 ohms 0.8; for each voxel at 3.5e-29 m the coil to ground is 0.18 henry beside a line coil of 1.5e-33 henry, and the two-line tie passes -321 dB a voxel"

**Known before:** the two one-way lines with a gyrator are the electron's equation in one dimension (*standard*, Dirac), and one line with a coil to ground is a waveguide (*standard*). None of the four can speak for voxels.
