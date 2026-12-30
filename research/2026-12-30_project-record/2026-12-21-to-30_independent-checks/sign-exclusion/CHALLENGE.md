# Challenge: sign-exclusion (code chal.py, output chal.json)
D1 UPHELD as to the code. sg_algebra.py 141-152: back(ch) is the inverse of along(ch), so r31*r23*r12 =
back0 along2 back2 along1 back1 along0 = 1 for any marking. Recomputed: 256/256 and 500/500 "identity" for a one-pair-only and
a nonsense marking, while the block's own ring variables fail for 108/256 and 184/500 cells (one-pair-only).
The comment on line 154 ("check against the list") has no code under it. The note gives no caveat (Y1 line 85; 3.1 line 134; 6 line 228).
Mitigation the auditor does not state: the saved X2 (every ring variable commutes with every hop, all pairs) means moving the
start by one hop leaves the ring variable unchanged. So the hub-built loops ARE the block's ring variables, and
telescoping + X2 proves X4, in every order. Checked: hub loops equal block ring variables in 256/256 and 500/500 cells for
the rule's markings (87/256 and 199/500 for the one-pair-only marking). The gap is one of reporting; no conclusion is unsupported.
C1 UPHELD. Lines 88-93 compare Acomm with comm_sign (lines 24-27), a parity sum; no product is formed there. The loop also
skips x==y: 1,993 (L=4) and 1,996 (L=5) pairs compared. The check does compare two separate encodings, so is not empty.
Products formed here for all pairs, L=4 and 5, five markings: 0 mismatches. The rule is right; the description is wrong.
