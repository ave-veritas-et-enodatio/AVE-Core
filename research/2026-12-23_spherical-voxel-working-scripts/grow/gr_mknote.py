"""Fills the result note: puts in the fixed lines word for word from the test note, holds the figures of the note against the saved ones, and stops if one
does not fit.

gr_mknote.py CLOCK   writes the result note in research/"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(os.path.dirname(HERE))
PRE = "2026-12-25_can-voxels-forming-under-tension-hold-the-vacuums-level-steady-at-almost-no-energy-each-without-blurring-distant-light-definitions-and-tests_prereg.md"
OUT = ("2026-12-25_voxels-that-form-under-tension-can-hold-the-vacuums-level-steady-as-a-liquids-skin-does-if-they-swell-in-and-do-not-pop-but-a-hard-pattern-"
       "that-is-kept-can-not-take-them-in-at-our-spacing-and-the-height-is-put-in_result.md")


def saved(name, start, k=0):
    """k = 0: the figure in its column. k > 0: the k-th figure in the words after it."""
    for line in open(os.path.join(HERE, "out", name + ".txt"), encoding="utf-8"):
        if line.startswith(start):
            hit = re.search(r"\s{2,}([-+]?\d\S*)(.*)", line)
            if k == 0:
                return float(hit.group(1))
            return float(re.findall(r"[-+]?\d+\.?\d*(?:e[-+]?\d+)?", hit.group(2))[k - 1])
    raise KeyError((name, start))


S = saved
# words that stand in the note, the figure in them, the saved figure it has to fit
CHECK = [
    ("10.89 V/m, 341.7 dB", 10.89, S("level", "level read as")), ("341.7 dB", 341.7, S("level", "margin ")), ("1.323\\times10^{18}", 1.323e18, S("level", "field at which")),
    ("mean wait is 4.84", 4.84, S("level", "mean wait for a new neighbor, H0=67.4")), ("doubles in 3.35", 3.35, S("level", "time in which the number doubles, H0=67.4")),
    ("3.09 for 73.04", 3.09, S("level", "time in which the number doubles, H0=73.04")), ("6.6 per cent under", -6.6, S("level", "change of the level since z=1 at w=-1.033")),
    ("9.4 per cent over", 9.4, S("level", "change of the level since z=1 at w=-0.957")), ("6.9, 9.1, 12.6 and 18.6", 6.9, S("level", "level at z=0.45 over today, Pantheon+")),
    ("9.1, 12.6 and 18.6", 9.13, S("level", "level at z=0.45 over today, DES-Dovekie")), ("12.6 and 18.6", 12.6, S("level", "level at z=0.45 over today, DESY5")),
    ("and 18.6 per cent", 18.6, S("level", "level at z=0.45 over today, Union3")),
    ("steepness is 135 to 374", 135, S("level", "steepness n, least")), ("135 to 374, or up to 418", 374, S("level", "steepness n, most")), ("up to 418", 418, S("level", "steepness n at the Planck")),
    ("0.30 to 0.82 per cent from redshift 2", 0.82, 100 * (1 - 1 / (1 + S("level", "n=135: level at z=2 ") / 100))),
    ("0.30 to 0.82", 0.297, 100 * (1 - 1 / (1 + S("level", "n=374: level at z=2 ") / 100))),
    ("by 2.7 to 7.2 since", 7.2, 100 * (1 - 1 / (1 + S("level", "n=135: level at z=1089.8") / 100))), ("by 2.7 to 7.2", 2.66, 100 * (1 - 1 / (1 + S("level", "n=374: level at z=1089.8") / 100))),
    ("the last range is 2.8 to 7.7", 7.7, S("level", "by the barrier law itself, k=2, a whole bubble tries: fall since z=1089")), ("2.8 to 7.7", 2.77, S("level", "by the barrier law itself, k=3, one voxel tries: fall since z=1089")),
    ("0.0004 to 0.0012", 0.00117, S("level", "n=135: 1+w")), ("by 0.0004 to", 0.00042, S("level", "n=374: 1+w")),
    ("0.2 to 0.4 per cent at redshift 1", 0.43, S("level", "n=135: level at z=1 ")), ("0.2 to 0.4 per cent", 0.156, S("level", "n=374: level at z=1 ")),
    ("worse by 237", 237, S("survey", "resistor n=1")), ("by 6,781", 6781, S("survey", "stretch left over, thinned")), ("differs from steady by 0.16", 0.155, S("survey", "clamp n=135")),
    ("least steepness is 10.9", 10.9, S("survey", "least steepness, two sigma")), ("8.0 by another", 7.95, S("survey", "least steepness, chi2 four")), ("fits better by 7.9", -7.87, S("survey", "two numbers w0, wa")),
    ("w_0=-0.48\\pm0.23$ and $w_a=-1.56\\pm0.67", -0.48, S("survey", "two numbers w0, wa", 2)), ("w_a=-1.56\\pm0.67", -1.56, S("survey", "two numbers w0, wa", 4)),
    ("0.74 of today's at redshift 2, 1.20 at 1 and 1.35 at 0.5", 1.35, S("survey", "   that level at z")),
    ("chi^2=14.7", 14.73, S("survey", "steady: chi2")), ("$-0.7$ | $w=-1.031\\pm0.040$", -0.70, S("survey", "one constant w")), ("w=-1.031\\pm0.040", -1.031, S("survey", "one constant w", 1)),
    ("$+0.06$ or $+0.16$", 0.055, S("survey", "clamp n=374")), ("$+1.2$, $+2.9$, $+6.0$, $+18.7$", 1.23, S("survey", "clamp n=20")), ("$+2.9$, $+6.0$", 2.93, S("survey", "clamp n=10")),
    ("$+6.0$, $+18.7$", 6.0, S("survey", "clamp n=6")), ("$+18.7$", 18.74, S("survey", "clamp n=3:")),
    ("it is 1.26 times, and 1.21", 1.26, S("voids", "growth in a wholly empty void")), ("1.21 where a tenth", 1.21, S("voids", "growth where matter is 0.10")),
    ("higher by 0.06 to 0.17", 0.171, S("voids", "tension in an empty void above the mean, n=135")), ("0.06 to 0.17", 0.062, S("voids", "tension in an empty void above the mean, n=374")),
    ("faster by 0.08 to 0.24", 0.235, S("voids", "clamp n=135: change of the pace")), ("0.08 to 0.24", 0.085, S("voids", "clamp n=374: change of the pace")),
    ("at most 0.017", 0.0168, S("voids", "a at two sigma, since the growth")), ("share, 0.031", 0.031, S("voids", "a at two sigma, in step")), ("always been so, 0.0033", 0.00333, S("voids", "a at two sigma, since the early")),
    ("it is 3.8 to 6.1 times", 6.08, S("voids", "a=1, since the growth began to speed up: pace over plain at z=0.0")), ("3.8 to 6.1", 3.80, S("voids", "a=1, since the growth began to speed up: pace over plain at z=0.52")),
    ("or 2.3 to 4.4", 4.44, S("voids", "a=1, in step with the level's share of the whole: pace over plain at z=0.0")), ("2.3 to 4.4", 2.27, S("voids", "a=1, in step with the level's share of the whole: pace over plain at z=0.52")),
    ("3.5\\times10^{-5}$ in all", 3.46e-5, S("voids", "largest pattern of the early sky")), ("4.9\\times10^{-6}$ of the growth", 4.95e-6, S("voids", "the same as a share of the growth")),
    ("97.4 powers of ten", 97.4, S("pops", "one voxel's own beat, d=3.5e-29", 1)), ("122.8 at the Planck", 122.8, S("pops", "one voxel's own beat, d=the Planck", 1)), ("1.18 beats", 1.178, S("pops", "light's own noise on one voxel")),
    ("0.088 mm", 0.0881, 1e3 * S("pops", "patch whose own quantum")), ("12.0 or 13.8 km", 13.83, 1e-3 * S("pops", "patch in which one voxel is the whole level, d=3.5e-29")),
    ("12.0 or 13.8", 11.98, 1e-3 * S("pops", "patch in which one voxel is the whole level, d=3.5e-29", 1)),
    ("1.25\\times10^{44}$ times too slow", 1.25e44, S("pops", "one voxel at a time")), ("8.3\\times10^{-42}", 8.27e-42, S("pops", "least room of one event")), ("a ball $2.5\\times10^{-14}", 2.51e-14, S("pops", "least room of one event", 2)),
    ("0.45 to 0.52 mm", 0.446, 1e3 * S("pops", "critical bubble, a whole")), ("to 0.52 mm", 0.52, 1e3 * S("pops", "critical bubble, one")),
    ("At most 1.9 to $3.4\\times10^{-19}$", 1.87e-19, S("pops", "largest compact pop that 7 TeV light allows, cut at 1/k")), ("3.4\\times10^{-19}", 3.44e-19, S("pops", "largest compact pop that 7 TeV light allows, cut at the")),
    ("73,000 to 130,000", 7.3e4, S("pops", "least room of one event", 2) / S("pops", "largest compact pop that 7 TeV light allows, cut at the")), ("to 130,000 times", 1.34e5, S("pops", "least room of one event", 2) / S("pops", "largest compact pop that 7 TeV light allows, cut at 1/k")),
    ("1.5 to $2.8\\times10^{15}", 2.79e15, S("pops", "critical bubble, one") / S("pops", "largest compact pop that 7 TeV light allows, cut at 1/k")), ("1.5 to $2.8", 1.51e15, S("pops", "critical bubble, one") / S("pops", "largest compact pop that 7 TeV light allows, cut at the")),
    ("at least $3.9\\times10^{-9}$ m wide", 3.89e-9, 2 * S("pops", "thin pops of Q1409")), ("$4\\times10^{15}$ old", 3.7e15, 1 / S("pops", "thin pops of Q1409", 1)),
    ("shift is $1.2\\times10^{-34}", 1.24e-34, S("pops", "healed voxels: scatter of light's way, 7 TeV, d=3.5e-29")), ("times are $7.6\\times10^{-8}", 7.63e-8, S("pops", "a new voxel must be in the pattern within, d=3.5e-29")),
    ("24,000 years. Rows", 24200, S("pops", "a new voxel must be in the pattern within, d=1.62e-35", 1)), ("part by 1 cm", 0.0099, S("pops", "each row by itself: ways of two rays differ by, d=3.5e-29")), ("light goes 23 m", 22.9, S("pops", "a new voxel must be in the pattern within, d=3.5e-29", 2)),
    ("**Holds, and it is the mark against the idea.** 625 m", 624.5, S("pops", "edges at light's speed, d=3.5e-29")), ("has $5.2\\times10^{43}$ Pa", 5.21e43, 1.4e45 / S("pops", "9EF's least hardness")), ("or $1.0\\times10^{44}$ if", 1.04e44, 1.4e45 / S("pops", "9EF's least hardness", 1)), ("27 or 13 times", 26.9, S("pops", "9EF's least hardness")), ("or 13 times too soft", 13.5, S("pops", "9EF's least hardness", 1)),
    ("6 to 12 times are left", 12.2, S("pops", "the same if only the edge's near")), ("6 to 12 times", 6.09, S("pops", "the same if only the edge's near", 1)), ("meet at $1.3\\times10^{-30}", 1.27e-30, S("pops", "largest spacing at which 1.4e+45")), ("3.5\\times10^{-31}", 3.52e-31, S("pops", "largest spacing at which 5.0e+45")),
    ("some $3\\times10^{18}$ times the level", 2.8e18, S("pops", "walls between patches")), ("more than 11 degrees", 11.6, S("pops", "turn that half of all rays")),
    ("shakes loose 0.19", 0.192, S("newcomer", "four-port net, endless")), ("grows by 0.1589", 0.1589, S("newcomer", "row: growth for each factor")), ("$-3.00$ and $-7.00$", -3.0, S("newcomer", "row: power of T")), ("and $-7.00$", -7.0, S("newcomer", "net: power of T")),
    ("least time is $3.2\\times10^{-23}", 3.15e-23, S("newcomer", "least time to come in, net, d=3.5e-29")), ("asks for $4.9\\times10^{-23}", 4.85e-23, S("ledger", "least time to come in by that glow")), ("some 14 to 21 MeV", 13.6, S("ledger", "the sky's glow where", 1)), ("to 21 MeV", 20.9, 1e-6 * S("newcomer", "least time to come in, net, d=3.5e-29", 2)),
    ("$2.16\\times10^{-76}$ eV, the pull's work", 2.164e-76, S("ledger", "work of the pull for one")), ("$1.5\\times10^{-84}$ eV", 1.47e-84, S("ledger", "most that may go into light")), ("$6.6\\times10^{21}$ eV", 6.64e21, S("ledger", "the new voxel's own share")), ("$3\\times10^{97}$ times the pull's work", 3.1e97, S("ledger", "the new voxel's own share", 1)),
    ("$1.1\\times10^{21}$ eV in waves", 1.08e21, S("ledger", "shaken loose if it comes in at once")), ("$5\\times10^{96}$ times the pull's work", 5e96, S("ledger", "shaken loose if it comes in at once", 1)), ("$3.4\\times10^{-27}$ W", 3.44e-27, S("ledger", "for one cubic meter")), ("$2.3\\times10^{-35}$ W", 2.34e-35, S("ledger", "for one cubic meter", 1)),
    ("$5.25\\times10^{-10}$ N", 5.253e-10, S("ledger", "the pull that an outer edge")),
]


def main(clock):
    pre = open(os.path.join(RES, PRE), encoding="utf-8").read()
    note = open(os.path.join(HERE, "gr_note_template.txt"), encoding="utf-8").read().replace("@CLOCK@", clock)
    for q in range(1400, 1415):
        said = re.search(rf'^- Q{q}: "(.*)"$', pre, re.M).group(1)
        assert note.count(f"@Q{q}@") == 1, q
        note = note.replace(f"@Q{q}@", said)
    assert "@" not in note.replace("`main` @ `73e324b5ab`", ""), "something is left to fill in"
    bad = 0
    for words, figure, kept in CHECK:
        if words not in note:
            bad += 1; print("not in the note:", words)
        if abs(figure / kept - 1) > 0.012:
            bad += 1; print("does not fit:", words, figure, kept)
    assert not bad, f"{bad} do not fit"
    assert len(OUT) < 255
    with open(os.path.join(RES, OUT), "w", encoding="utf-8") as f:
        f.write(note)
    print(len(CHECK), "figures fit;", len(note.split()), "words;", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
