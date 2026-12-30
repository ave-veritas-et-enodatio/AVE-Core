# G. The papers, first half

**How I read.** Stored copies through WebFetch; quotes are as that tool gave them. All sixteen opened, source 3 as abstract only (web budget ran out). "From memory": not opened.

**Count.** SAYS SO: 2, 3, 4, 5, 6, 8, 11, 13, 15, 16. SAYS LESS: 1, 7, 9, 10, 12, 14.

## Mend first

**16. Black hole echo (2610.12429): SAYS SO for "under 6 %", SAYS LESS for the ledger.**
"We obtain the 90% credible bound |R_s| < 0.06"; energy fraction "< 3.5 × 10⁻³".
- Bounded: one event (GW250114), first echo only, (2,2) mode, a reflectivity "constant across the analysis band", Kerr outside. The phase was free, so a -1 is covered. Another prior gives 0.073.
- "A tenth of GM/c²" is proper distance, only about 0.0012 GM/c² in the radius coordinate (my sum).
- Searched: about 10⁻⁴¹ to 10⁻¹ GM/c². Between 0.1 and 7 this paper tests nothing, so PLAN 478, "The conflict stands for a mirror outside the edge", is too wide.
- Ledger (PLAN 574 to 580): the bound is on the wave at the surface; the hole's barrier turns part of it back earlier. "As added weight" wasn't measured (B).
- Rests on R (Einstein's field, plunge model). STANDS ONLY IF those conditions are named. Mend PLAN 403 and T13: "In one event, for a mirror from a Planck length to a tenth of GM/c² (proper distance) outside the edge, under 6 % of the amplitude comes back (90 % credible, same at every pitch)." Ledger: "Of what reaches the edge, under 0.4 % comes back; the rest is taken to become weight."

**4. The W's doors (PDG 2026): SAYS SO for the average; "each" is wrong.**
Lepton average "10.86 ±0.09 %"; electron 10.71 ± 0.16, muon 10.63 ± 0.15, tau 11.38 ± 0.21, hadrons 67.41 ± 0.27.
- The tau's door sits 2.6 uncertainties above the circuit's 10.84 %. The plan omits that.
- The template's code gives 10.84 % for a lepton door, 11.25 % for a quark door and 67.48 % for hadrons, which agrees.
- `particles.tsv` line 16 and `build_tables.py` line 96 say "nine equal loads, 10.86 % each". That adds up to 97.7 %, so 2.3 % of the decays have no door.
- Weight (80.3625 ± 0.0077 GeV) and width (2.14 ± 0.05) match.
- Rests on M (shares), B (law). STANDS ONLY IF "door" means the average lepton door. Mend: "three lepton doors of 10.84 %, six quark doors of 11.25 %", and add the tau's reading.

**10. Electrons at a coupler (1301.7093): SAYS LESS.**
"The dip does not go to zero"; overlap "γ = 0.45 ± 0.05".
- By my sum about 72 % of pairs left by different ports, against 50 % for independent balls. Read from noise (R).
- STANDS ONLY IF read as "more often than chance". Mend PLAN 385 and T11: "electrons leave by different ports more often than chance (overlap 0.45 ± 0.05, where 1 is complete)".

**9. The -1 in one dimension (cond-mat/0507409): SAYS LESS, and it cuts against the next cell.**
The paper maps hard balls on a line onto excluders: the shared wave is zero where two meet. "Reflection of -1" isn't its wording.
- So on a line a wall on each ball does hold. PLAN 387 lists it under "Doesn't hold". In three dimensions the problem "does not allow for a direct mapping between bosons and fermions".
- Rests on T (one dimension, contact force). STANDS ONLY IF limited to that. Mend PLAN 387: "A wall on each ball, beyond one dimension."

**14. The weak grip (2502.12907): SAYS LESS.**
On the Z's pull inside molecules: "violating P but respecting T". It doesn't treat the W, kaons, B mesons or a preferred direction.
- Fair for the grip itself. For the whole weak force it is false: kaons and B mesons tell forward from backward a little (from memory). PLAN 454 has the cause, the "twist".
- That doesn't save the bulk ferrite, which needs a direction. But the hardware map needs a place for the twist.
- Rests on B. STANDS ONLY IF the twist is set apart. Mend PLAN 395: "The weak grip on left halves does neither by itself. The small forward-backward difference comes from the twist among three copies."

**1. The part below 1 TeV (Pub-77-030): SAYS LESS.**
Page 3: "Either a light scalar boson (of mass well below 1 TeV) will exist, or" the weak force above that "will exhibit attributes of a strongly-coupled theory".
- An either/or from lowest-order diagrams. The rule was unitarity of quantum scattering; "circuit rule" is a translation (L).
- STANDS ONLY IF the "or" is written. Mend PLAN 73: "the W's line either lacked a part below about 1 TeV or had to turn strongly nonlinear there."

**7. One star point (hep-lat/0401001): SAYS LESS.**
The star formula fits "with the accuracy better than 1%", "at the quenched level".
- That is a sum with quarks held still and no pairs forming, not a measurement on a proton (B). STANDS ONLY IF said so. Mend PLAN 377: "in lattice sums with three quarks held still, the strings meet in one star point."

**12. One-way edge (MIT 88469): SAYS SO for one way, NOT FOUND for the far edge.**
"Ferrite rods", 0.20 T, near 4.5 GHz, forward "approximately 50 dB greater than the backward transmission" (M).
- Rods against a wall, not a plain slab. I found nothing on the opposite edge; that's theory (T: a gapped bulk). "Hand" there is direction of travel, not spin. STANDS ONLY IF said so.
- Mend PLAN 393: "The edge of a biased lattice of ferrite rods", far edge marked as theory.

## STANDS, with a small addition

**15. Horizon (1504.00360).** "R_H = R_∞ = 377Ω", for steady jets, not falling waves. In SPICE the sheet must end the line; across a running line it sends back a third of the amplitude (my sum). Add "nothing behind it" to `lines.tsv` line 7. (B)

**13. Four directions (0802.3537).** "The fundamental time reversal invariant (TRI) insulator exists in 4 + 1 dimensions", with "chiral fermions" on its surface. "Needs no bias" translates that fairly. Add "on paper". (T: an electron band insulator)

**11. Mirror twins (quant-ph/0601011).** Always attractive, for "(non-magnetic) dielectric bodies or conductors" with vacuum between. The proof stops at magnets; it doesn't show that magnetic twins repel. (T)

**8. Color's magnets (hep-th/9809060).** "We can therefore regard the anti-screening of the Yang-Mills vacuum as paramagnetism." Write "paramagnetic core", not "ferrite": a ferrite is already ordered. (B, L)

**6. Borexino (2105.13858).** All four values and energies agree, "obtained assuming HZ-SSM flux predictions". Add "with the metal-rich solar model". (R)

**5. Hidden loads (1912.02067).** 2.9963 ± 0.0074: old LEP data, a new theory correction (before, 2.9840), read through the Standard Model's neutrino-to-lepton ratio. (R)

**2. Electron's life (1509.01223).** 6.6 × 10²⁸ years, "90% C.L.", for decay into light and a neutrino only. Add the mode to PLAN 152. (M)

**3. Proton's life (2010.16098).** 2.4 × 10³⁴ years at 90 %, for positron and pion only; muon and pion, 1.6 × 10³⁴. Add the mode to PLAN 154. (M)
