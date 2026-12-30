# Skeptic S3: D6, D7, D8, D9, D12

(F) from a file, (S) my own sum, (M) from memory. Programs: `steep.py`, `count.py`, `onepart.py`.

| Claim | Verdict | How sure |
|---|---|---|
| D6 | HOLDS WITH A CHANGE. All six counts right | 99 percent |
| D7 | HOLDS WITH A CHANGE. The sweep's own box says "calibrate" already | 95 |
| D8 | HOLDS WITH A CHANGE. The page's panel says it, too | 95 |
| D9a | HOLDS WITH A CHANGE for rows. WRONG for our voxels. The place of the sign change is badly put | 85 |
| D9b | HOLDS WITH A CHANGE. No breach of the rule | 85 |
| D9c | HOLDS WITH A CHANGE. The share is missing, "one design too many" is wrong | 80 |
| D12 | WRONG. The limit is a ceiling, not a floor | 90 |

## D9a, the clamp
Steepness is the strength of the Higgs curve's fourth-power term. Carried up by my own program (S):

| | 1e-25 m | 3.5e-29 m | 1e-31 m | Changes sign at |
|---|---|---|---|---|
| Sweep's own law | +0.0040 | -0.0090 | -0.0127 | between 1e-25 and 1e-26 m |
| Mine, two loops, sweep's start | +0.0040 | -0.0089 | -0.0126 | 1.7e-26 m |
| Mine, two loops, published start (M) | +0.0054 | -0.0073 | -0.0109 | 0.8e-26 m |
| Mine, one loop only | -0.0078 | -0.0240 | -0.0289 | 1e-24 m |

**Place.** The draft's two values are right. "Before 1e-25 m" isn't: there the steepness is still above nought.

**How sure the sign is.** At 1e-31 m one error bar of the top's weight moves the steepness by 0.0018, one of color's strength by 0.0023, the Higgs' by 0.0004. What the top's quoted weight means adds some 0.003 (M). In all about 0.005, so it's below nought by some two errors. The draft names only the top. Color's strength counts as much.

**No lowest state?** Right (S). For one part with -0.0127 and no clamp, the lowest level falls from 0.5 to -1,776 as I let it swing wider. With a small sixth-power term it stays at 0.49.

**Is a setting needed?** Yes, if the measured Higgs weight has to be reached. Without one, rows would be held to a steepness of nought or more, and `claims.py` lists what that gives as a miss by about 2 errors. A new particle or a hard stop would do as well, but each brings a setting, too.

**Does anything read it?** No. At our energies its effect is down by about 1.6e-26 (S), and the steepness takes up the rest. By the rule that's a NEW NUMBER.

**Same thing in smooth space's books and on one part?** No, they're two numbers. For parts on cubes, to one round of corrections, the gap is +0.0004 to +0.0027 (S). A flip needs 0.011 to 0.013. So the gap alone doesn't flip the sign. Gap and errors together could. Not in my sum: the stack's heavy layers, unwanted partners, a crooked foam. The page prints smooth space's -0.0127 as a part's own.

**"Very likely new"?** The last paragraph of `criterion.md` asks for an OPEN line that closes the way its best candidate says.
- Rows: line 11 is open (F), so it can qualify. But the map's best recipe comes "without the Higgs" (F). The clamp follows only if the Higgs then goes in as a smooth value on each part.
- Our voxels: line 11 FAILS (F). The rule says "no place" there, and the sweep's table marks the steepness so. The clamp goes in the same drawer.
- Missed: gravity's "very likely 1" on smooth space doesn't meet those words either. Smooth space has no open line on the map (F).
- Missed: the page prints -0.012666 on rows and on ours without saying what a number below nought means.

True sentence: "On neat rows a clamp is very likely one more new number, if line 11 closes with the Higgs on each part. On our voxels it has no place while line 11 fails, and would be needed if it ran. The sign changes at about 1e-26 m. It's likely, by some two errors, and hangs on the top's weight, color's strength and nothing new in between."

## D9b, rows that never move
The rule defines "equally deep" as "how stiff the parts are if they can move". Rows are drawn standing still, and the file says so. So 2 against 3 is by the rule. The fair complaint is about the rule: standing still is a pick, and isn't listed among rows' picks. True sentence: "2, because rows are told to stand still. Let them move and a cube crystal has three stiffnesses more."

## D9c, our stages
Stages plus a separate small weight is a normal design in computer sums of this kind (M, sure). So it's not "one design too many". What's missing is the share kept at each stage. Nothing reads it, there's only a limit, so by the rule it's new. True sentence: "Ours needs a share for its 45 stages. That makes 4 at equal depth, or 3 again if the stages make the weights, as on rows."

## D12, the footprint
The datasheet says: "the electron's own flicker bears 49,000 to 245,000 J at least" (F). That's how dear it may be, so both hold. The sweep dropped the word "bears", and then it reads like a floor. True sentence: "Write: may cost up to 49,000 to 245,000 J, perhaps more."

## D6, the count
Own rank sum (S):

| | Settings | Only rename | Left |
|---|---|---|---|
| 1, 2, 4 copies | 14, 38, 134 | 4, 22, 94 | 10, 16, 40 |
| 3 copies | 78 | 52 | 26 |
| with color's angle | 79 | 52 | 27 |
| own twins | 72 | 44 | 28 |
| three heavy partners | 90 | 53 | 37 |

Each is counted from 26 alone. With color's angle as well the last two are 29 and 38. Two fairness points. The page already names the twins and color's angle as extra. And a well-known published list of 26, John Baez's, has dark energy in and color's angle out, like the sweep's (M, fairly sure).

## D7, color's angle
Right that the heading "Exact in known physics" is wrong for it. But the sweep's box on smooth space already reads "calibrate, angle" (F), and the page says twice that nobody knows why it's nought. Wrong are the heading and its class "a nought to keep", which the rule keeps for what known physics gets free.

## D8, the lightest neutrino
True, but the panel says "only a limit" and "We quote 0.001 eV". The fault is that the headline counts it as a number to calibrate from a reading. Missed: the neutrino twist is hardly measured either, 3.8 give or take 0.6 (F).
