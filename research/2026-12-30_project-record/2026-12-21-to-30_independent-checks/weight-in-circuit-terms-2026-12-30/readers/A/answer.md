# Reader A: the circuit itself
Letters: T proof, B borrowed, P pick, R read through a law. Nothing here is measured on this question; all is consistency. Sums: blind_check.py, compare.py. Sure throughout.

**1. "511.0 keV, half in the coils and half in the capacitors on average". FALLS for the part the page names.** T (uniform line, Z' = j(w+m), Y' = j(w-m)). At w = m the shunt arm is zero and the series arm j2m, so current is zero, the line's ohms are infinite and all of it sits in the capacitors. The gyrator passes it between the phases (64 MW peak); it never visits a coil. At w = -m all is in the coils. The page's program says so too ("rest beat of one kind is all voltage"). At pace v the capacitors hold (1 + sqrt(1-v²))/2: 90 % at v = 0.6. The phrase fits the template's LC tank.
Instead: "511.0 keV, paid by whatever made it. With opposite reactances all of it is in the capacitors and passes from phase to phase. In the transformer form it swings between coil and capacitor. No measurement tells these apart."

**2. "The part is a reactance that never changes with frequency." BY LABEL; "the part" is too strong.** T, P. An ideal transformer of ratio 1 + d/386 fm in each cell of length d does the same job. In three directions a fixed mix of V and I turns one form into the other. It commutes with all pushes and any voltage, so hydrogen comes out the same.
Instead: "One form of the part is a constant reactance, opposite in the two arms. A small transformer in every cell is another, and hydrogen can't tell them apart."

**3. "A single wire can't carry it." STANDS ONLY IF "it" is the constant reactance.** T: ordinary parts have X(-w) = -X(w). Weight does fit on one wire (the page half concedes this lower down). Tried: a ring of cells with coil, capacitor and ideal transformer, no gyrator, no carrier. Lowest tone 0.15 as set, law held to 1e-14. So "if a far faster carrier runs" isn't needed. Charge needs the second phase: a voltage is the same offset in both arms, which one real wire can't make. Without charge, four real numbers per point suffice in three directions (built, tones right).
Instead: "One wire can carry weight. Charge needs the second phase."

**4. "One wire is enough, but it works in one direction only". FALLS.** T. A taper of coils and capacitors, 386 fm long, ends leveled, sends back 0.500 at the rest beat and 0.580 at beat 0, from left and right alike. Slanted waves without spin obey the law too.
Instead: "One wire is enough, both ways. The ohms climb without end, unless each cell has its own transformer."

**5. "The question left: what in a material could be the second phase". Rests on point 3.**
Instead: "Two questions left: what in a material turns back the same share per meter at every beat, and what is the second phase that charge needs?"

**6. Missed: the cutoff.** T. Simpler and truer: "Weight is the line's cutoff. Below 1.24 × 10²⁰ Hz, counted from the line's voltage, no wave travels; at beat zero it fades by a factor e in 386 fm." It holds for every part with the right speeds. What separates them: opposite offsets return a fixed amplitude per meter, 1/386 fm, at every beat; a plain coil returns less as the beat rises (m²/2w).

**7. "386 femtometers of it send back half". STANDS ONLY IF** the piece lies between matched 377 ohm lines at the rest beat (T). At beat 0 it's 58 %. A coil to ground gives 20 % and 100 %.
Same case in the ledger, "Nothing in the steady state": FALLS. The piece holds 0.83 of what an empty stretch holds, 70 % of it in capacitors. The source paid at switch-on.
Instead: "A steady amount; nothing more goes in."
Sharper: feed phase 1 alone, and all that returns is on phase 2.

**8. "The same, to the other phase". STANDS** for ideal gyrators (T). The capacitors' summed charge isn't steady (cos + sin), so it isn't the electron's charge.

**9. Gyrators.** T. The finished line isn't reciprocal as wired, but swapping phase 2's leads repairs reciprocity and time reversal. It's no isolator.

**10. Template tank.** 511 kV over 4,108 ohm is 124.4 A peak; 19.8 A is charge per beat (P). It matches the coil-to-ground or transformer line at rest, not the opposite reactances.

**11. Three directions.** T, B. Three spin matrices between the arms plus the arm sign: eight real numbers. "Eight numbers" STANDS for a charged particle. The arms survive; the wire between them becomes a matrix. Tested on plane waves only.

**12. The 18 checks.** Most are identities. The row-of-stages check passes for any matrix (200 random ones); "can't be told from" ends at the next tone, 0.45 of a stage's weight. The taper check tests a matrix written by hand. Ring tones, rest patterns, 8/3 and Koide could fail. Only Koide is asserted against measured numbers; 10.97 is just printed. None tests points 3 or 4; the rest-pattern check contradicts the ledger.

**Stands:** same sign as voltage, Park's angle, the other Speeds entries (T); plain coil failing hydrogen (R, B). Not checked: the patent.
