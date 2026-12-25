"""Fills the result note on what turns the electron's left half into its right half from the saved numbers in this folder, and stops if a
verdict does not follow from them. Usage: ti_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
V, R = {}, {}


def sci(x, n=0, up=False):
    """A number in powers of ten; up rounds away from nought, for a bound."""
    if up:
        p = math.floor(math.log10(x))
        x = math.ceil(x / 10 ** p) * 10. ** p
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "%s\\times10^{%d}" % (a, int(b))


row = lambda values, form: " | ".join(form(v) for v in values)
inside = lambda x, a, b: bool(a <= x <= b)
NOUGHT = 1e-9
alone, films, leak, paper = load("alone"), {s: load("bent_" + s) for s in (".51", ".505", ".495", ".49", ".45", ".4")}, load("leak"), load("paper")
FOUR = (".49", ".495", ".505", ".51")
ALIKE = ("on the spot", "along", "bulge")

# Q560: the bend alone
rest = [films[s]["rest rate over average bend"] for s in FOUR]
gone = {s: max(f["twins out: level of the left half on A"] + f["and of the right half on B"]) for s, f in films.items()}
assert max(abs(x - 1) for x in rest) < .03 and max(gone.values()) < NOUGHT
V["Q560"] = ("**Holds.** With all waves in place the rest rate is %.4f to %.4f times the average bend. With the twins taken out the level of either half is under $%s$. "
             "That each electron lies on one strand is *arithmetic*, since a bend never joins the strands.") % (min(rest), max(rest), sci(max(gone[s] for s in FOUR), up=True))

# Q561: the coat alone
noughts = [x for f in alone.values() for g in ALIKE for x in f["grips"][g].values()]
sides = [x for f in alone.values() for x in f["grips"]["one side"].values()]
el = alone["exact film"]["electron"]
part = lambda e, h: e[h + ", with label"] / (e[h + ", with label"] + e[h + ", without"])
assert max(noughts) < NOUGHT and all(inside(x, .7, 1.) for x in sides) and all(part(f["electron"], "left") > .98 and part(f["electron"], "right") < .02 for f in alone.values())
assert all(f["electron"]["next level"] > 5 * .05 * f["electron"]["weight over level"] for f in alone.values())
V["Q561"] = ("**Holds.** The three even grips leave at most $%s$ of the coat's level. From one side it gives %.3f of its level, for a coat a twentieth as strong as the voxel's own level and for one as strong. "
             "There is one light electron, and the next level lies ten times higher. Its left half carries the label and its right half does not, to the last digits.") % (sci(max(noughts), up=True), min(sides))
assert max(sides) - min(sides) < 1e-4 and inside(el["next level"] / (.05 * el["weight over level"]), 9.5, 11)

# Q562: random coats
rand = [r for i in range(4) for r in load("random_%d_4" % i)["rows"]]
assert len(rand) == 200 and len({r[0] for r in rand}) == 200 and max(r[1] for r in rand) < NOUGHT and sum(r[2] > .01 for r in rand) >= 190
ran = sorted(r[2] for r in rand)
V["Q562"] = "**Holds.** The part that is alike for both sides leaves at most $%s$ of its strength. The opposite part leaves more than a hundredth in %d cases of 200; the least is %.2f, the middle one %.2f." % (
    sci(max(r[1] for r in rand), up=True), sum(x > .01 for x in ran), ran[0], (ran[99] + ran[100]) / 2)

# Q563: coat and bend
share = {g: [films[s]["grips"][g][l]["share"] for s in FOUR for l in ("0.05", "1.0")] for g in ("along", "bulge")}
spot = [films[s]["grips"]["on the spot"][l]["weight over level"] for s in films for l in ("0.05", "1.0")]
every = share["along"] + share["bulge"]
assert all(inside(x, .5, 1.2) for x in every) and all(max(v) / min(v) < 1.05 for v in share.values()) and max(spot) < NOUGHT
V["Q563"] = "**Holds.** The share is %.3f to %.3f for both grips on all four films. A grip on the spot leaves at most $%s$ of its level, bend or no bend. I had expected some tens of per cent of scatter from the way the twins are taken out; see section 3." % (min(every), max(every), sci(max(spot), up=True))
R["SHAREA"] = "%.2f" % (sum(every) / len(every))

# Q564: the second net
nets = {n: load("net_%d" % n) for n in (4, 6)}
get = lambda n, g, bend, level: nets[n]["rows"]["%s | level difference %g | coat %g" % (g, bend, level)]["weight over level"]
spread = [(b, l) for b in (0., .03, .1) for l in (.05, .3, .9)]
even = [get(n, g, b, l) for n in nets for g in ("on the spot, alike", "along the links, alike") for b, l in spread]
joins = [nets[n]["a level difference between voxel and gap joins, on one strand"] for n in nets]
full, half, none = ([get(n, g, 0., .05) for n in nets] for g in ("opposite on voxel and gap", "voxel 1, gap 0.6", "voxel 1, gap 0"))
assert max(even) < NOUGHT and all(abs(x - 1) < 1e-9 for j in joins for x in j["left with right"]) and max(j["left with left, right with right"] for j in joins) < NOUGHT
assert all(abs(x - 1) < 1e-9 for x in full) and all(abs(x / .2 - 1) < .01 for x in half) and all(abs(x / .5 - 1) < .01 for x in none)
V["Q564"] = ("**Holds,** for a weak coat, as the test note's tags say. The two even grips leave at most $%s$, with a level difference as well. Opposite signs give the full level. "
             "Grips of 1 and 0.6 give %.3f where half the difference is 0.2, and grips of 1 and 0 give %.3f. For a coat nearly as strong as a hop they give less (section 3).") % (sci(max(even), up=True), half[0], none[0])
big = [x for n in nets for x in nets[n]["added after: no coat, twins out, lowest level for level differences of 0.1, 0.5 and 2"]]
assert max(big) < NOUGHT
told = [get(n, "along the links, level difference in it", .03, .05) for n in nets]
R.update(NETBEND="0.1", NETALONG="%.3f" % (told[0] / .03), WEAK="%.2f" % half[0], STRONG="%.3f" % get(4, "voxel 1, gap 0.6", 0., .9))

# Q565: arithmetic
sw = paper["the switch, by ripples a voxel"]
col = lambda k: [sw[n][k] for n in ("10", "20", "30", "40")]
S, kg, lag, over = col("stillness"), col("boundary for each voxel, micrograms"), col("electron behind light"), col("over what light of 3.7 PeV allows")
lift = paper["an uneven hiding lifts a half by, GeV, for twins at 1e11 and 1e12 GeV"]; link = paper["the bend joins each half to its hidden twin by, GeV"]
assert all(inside(x, 5e4, 1.1e6) for x in S) and all(inside(x, .4, 10) for x in kg) and all(inside(x, .9e-6, 3e-6) for x in lag) and all(inside(x, 2e13, 8e13) for x in over) and all(inside(x, 5, 100) for x in lift) and inside(link, 2.5e6, 3.5e6)
V["Q565"] = "**Holds** (*arithmetic*). The stillness is $%s$ to $%s$, the boundary %.1f to %.1f micrograms a voxel, the lag %.1f to %.1f parts in a million, $%s$ to $%s$ times too much. The bend joins a half to its hidden twin by $%s$ GeV, and an uneven hiding would lift it by %.0f to %.0f GeV." % (
    sci(min(S)), sci(max(S)), min(kg), max(kg), min(lag) * 1e6, max(lag) * 1e6, sci(min(over)), sci(max(over)), sci(link), min(lift), max(lift))
R.update(S1=row(S, lambda v: "$%s$" % sci(v, 1)), S2=row(kg, lambda v: "%.1f µg" % v), S3=row(lag, lambda v: "%.1f" % (v * 1e6)), S4=row(over, lambda v: "$%s$" % sci(v)))

# Q566: one bend for all
one = paper["one bend"]; y = one["shares, electron's set to one"]
assert max(y[k] for k in ("electron", "up", "down")) < 3 and inside(one["strange over down"], 19, 21) and inside(one["muon over electron at rest"], 206.5, 207.5) and not inside(one["muon over electron there"], 206.5, 207.5)
V["Q566"] = "**Fails in one figure** (*arithmetic*). Up asks for %.1f and down for %.1f times the electron's share, strange for %.0f times the down quark's. The muon asks for %.0f times the electron's at the voxel's scale; 207 is the ratio at rest, and I had mixed the two. One bend with shares of order one serves the first family and no other, as fixed." % (
    y["up"], y["down"], one["strange over down"], one["muon over electron there"])
about = lambda v: "%.1f" % v if v < 10 else "{:,.0f}".format(float("%.2g" % v)) if v > 1000 else "%.0f" % v
R["SHARES"] = ", ".join("%s for %s" % (about(y[k]), n) for k, n in (("up", "up"), ("down", "down"), ("strange", "strange"), ("muon", "the muon"), ("charm", "charm"), ("bottom", "bottom"), ("tau", "tau"), ("top", "top")))

# Q567: two depths
A, B = load("depth_3.99119"), load("depth_4.45"); a, b = (d["found"]["B smaller"] for d in (A, B))
low = "smaller below larger by"
key = "the nine: weight over level at the voxel's scale, smaller store below larger by"
order = ["top", "tau", "bottom", "charm", "muon", "strange", "down", "up", "electron"]
alike = [x for d in (A, B) for x in d["alike stores, for a coat as strong as"].values()]
seat = lambda d, half: d[half][0]
face = lambda place: place[0] + place[1] >= A["sheets"] - .5                  # a twin sits at the outer face if its spread reaches the last sheet
halves = [seat(A["A"], "light half, middle and spread"), a["light half of B, middle and spread"][0], seat(B["A"], "light half, middle and spread"), b["light half of B, middle and spread"][0]]
assert all(inside(x, .9, 1 + 1e-9) for x in alike) and all(inside(d[low], .20, .33) for d in (a, b)) and all(10 < x < 80 for x in halves)
for d in (a, b):
    found = [d[key][k][1] for k in order]
    assert list(d[key]) == order and found == sorted(found) and found[0] > 0 and [d[key][k][0] for k in order] == sorted((d[key][k][0] for k in order), reverse=True)
twins = {"A1": A["A"]["twin, middle and spread"], "B1": a["twin of B, middle and spread"], "A2": B["A"]["twin, middle and spread"], "B2": b["twin of B, middle and spread"]}
assert face(twins["A1"]) and not face(twins["B1"]) and twins["B1"][0] + 2 * twins["B1"][1] < 86 and face(twins["A2"]) and face(twins["B2"])
V["Q567"] = ("**Fails as first run, in one clause; every part holds on a coat that ends elsewhere** (*added after*). Alike stores give %.4f of the level. The electron's weight comes when the store of one strand is %.1f per cent below that of the other, "
             "or the other %.0f per cent above the one; I had not said which I meant. The nine weights come out in order, from %.1f to %.1f per cent. Both light halves sit inside. **But one twin does not sit at the outer face:** it is at sheet %.0f of 86.") % (
    A["alike stores, for a coat as strong as"]["0.01"], 100 * a[low], 100 * a["larger above smaller by"], 100 * a[key]["top"][1], 100 * a[key]["electron"][1], twins["B1"][0])
two = lambda f: "%s | %s" % (f(A, a), f(B, b)); at = "{:.1f}".format
R.update(ENDA="%.1f" % A["stores of A"][1], ENDB="%.2f" % B["stores of A"][1], ENDLOW="%.1f" % (A["stores of A"][1] * a["stores of B over A"]), ENDLOWB="%.2f" % (B["stores of A"][1] * b["stores of B over A"]),
         LIKE=two(lambda d, e: "%.4f" % d["alike stores, for a coat as strong as"]["0.01"]), BELOW=two(lambda d, e: "%.1f per cent" % (100 * e[low])), PLACEA=two(lambda d, e: at(d["A"]["light half, middle and spread"][0])),
         PLACEB=two(lambda d, e: at(e["light half of B, middle and spread"][0])), TWINA="%s | %s" % (at(twins["A1"][0]), at(twins["A2"][0])), TWINB="%s | %s" % (at(twins["B1"][0]), at(twins["B2"][0])), DEEP="%.0f" % (86 - twins["B1"][0]),
         NINE=", ".join("%s %.1f" % (k, 100 * b[key][k][1]) for k in order) + " per cent", RANGE="{:,.0f}".format(float("%.2g" % (b[key]["top"][0] / b[key]["electron"][0]))),
         SLOPE="%.0f" % b["a change of the stores of B changes the weight this many times as much"], PERCENT="%.1f" % b["1 per cent of store changes the weight by a factor"],
         REACHA=sci(B["A"]["of it where the twin is hidden"]), REACHB=sci(b["of it where its twin is hidden"]))
assert inside(b[key]["electron"][1] / b[key]["top"][1], 3.9, 4.5) and R["ENDA"] == "4.0" and R["ENDLOW"] == "3.0"
assert abs(a[low] / b[low] - 1) < 1e-3 and all(abs(a[key][k][1] / b[key][k][1] - 1) < 1e-3 for k in order)              # the same on both coats

# Q568: a leak to a hidden twin
fall, flat = leak["stores falling from 5.4 to 4.0"], leak["stores all 4.2"]
hidden = [v["twin taken out"] for d in (fall, flat) for v in d.values()]
assert list(fall) == ["6", "12", "24", "48"] and max(hidden) < 1e-12 and fall["12"]["twin in place"] > 1e-3
V["Q568"] = "**Holds.** At most $%s$ of a hop is left with the twin taken out, for 6 to 48 sheets. With the twin in place 12 sheets leave $%s$, on stores that fall outward; with all stores alike it would be $%s$." % (sci(max(hidden), up=True), sci(fall["12"]["twin in place"], 1), sci(flat["12"]["twin in place"], 1))
R["LEAK"] = "$%s$" % sci(fall["12"]["twin in place"], 1); assert max(hidden) < 1e-14

# sections 3 to 6
order6 = (".51", ".505", ".495", ".49", ".45", ".4")
minus = lambda v: ("%.4f" % v).replace("-", "−")
R.update(ONESIDE="%.2f" % min(sides), NONE=sci(max(noughts + spot + even + [r[1] for r in rand] + list(gone.values())), up=True), BENDS=row([films[s]["average bend"] for s in order6], minus),
         RATES=row([films[s]["rest rate with all waves in place"] for s in order6], minus), GONE=row([gone[s] for s in order6], lambda v: "under $%s$" % sci(v, up=True)),
         ALONG=row([films[s]["grips"]["along"]["0.05"]["share"] for s in order6], "{:.3f}".format), BULGE=row([films[s]["grips"]["bulge"]["0.05"]["share"] for s in order6], "{:.3f}".format))
size = {f: {(r["top"], r["hide"]): r["one side"] for r in load("sizes_" + f)["rows"]} for f in ("exact", ".495")}
R.update(HIDEA="%.2f" % size[".495"][7., .1], HIDEB="%.2f" % size["exact"][7., 1.], HIDEC="%.2f" % size["exact"][7., 2.])
assert all(abs(size["exact"][7., h] / size[".495"][7., h] - 1) < .01 for h in (.1, 1., 2.))
struck = [load("sizes_exact")["twins struck out"]["one side"]] + list(load("sizes_.495")["twins struck out"].values()); assert all(abs(x - 1) < 5e-4 for x in struck)
turn = load("check_turning"); worst = max(v for k, v in turn.items() if isinstance(v, float)); by = turn["light halves take"]
assert worst < 1e-10 and all(abs(x - by[0][0]) < 1e-9 for x in by[0]) and all(abs(x + by[0][0]) < 1e-9 for x in by[1]) and abs(abs(by[0][0]) - 1) < 1e-9
R.update(HOLDS=sci(worst, up=True), ALIKE="200", RANDA=sci(max(r[1] for r in rand), up=True), RANDB="%.2f" % ran[0], RANDC="%.2f" % ran[-1])
hide = paper["uneven hiding, from the films"]; square = [v for k, v in hide.items() if k.startswith("the bend's part")]; assert all(inside(x, .9, 1.1) for x in square)
R.update(LIFT="%.2f" % hide["without a bend, over the hold and the unevenness"], EVEN=sci(hide["unevenness allowed for one strand against the other, twins at half the voxel's own level"]))
first_gap, second_gap = abs(a["top speed of B's half over A's, less one"]), abs(b["top speed of B's half over A's, less one"])
w1, w2 = load("check_whole_3.99119"), load("check_whole_4.45")
assert abs(abs(w1["they differ by"]) / first_gap - 1) < 1.1e-4
R.update(SPEEDA="%.1f to %.1f" % (1e4 * abs(w2["they differ by"]), 1e4 * first_gap), SPEEDB="%.1f" % (1e4 * second_gap), SPEEDC="%.1f" % (1e4 * abs(w2["they differ by"])))
allowed = 3.7435944854094106e-20; assert abs(w2["they differ by"]) / allowed > 1e15 and first_gap / allowed < 2e16

# section 10
whole = max(abs(films[s]["grips"][g]["by all levels"] - films[s]["grips"][g]["0.05"]["weight over level"]) for s in FOUR for g in ("along", "bulge"))
finer = [size[f][t, .5] for f in size for t in (5., 7., 9.)]
assert abs(alone["exact film"]["grips"]["one side"]["0.05"] - alone["formula's film, one half"]["grips"]["one side"]["0.05"]) < 1e-5
assert all(max(x["lowest levels over the coat's level"]) - min(x["lowest levels over the coat's level"]) < 1e-9 and x["next level"] > .04 for w in (w1, w2) for x in w["rows"].values())
again = max(abs(x / w["rows"]["electron"]["by ti_depth.py"] - 1) for w in (w1, w2) for x in w["rows"]["electron"]["lowest levels over the coat's level"])
hand = load("check_byhand")["rows"][-1]; assert abs(hand[0] - .7504) < 1e-6
R.update(K1=sci(whole, up=True), K2="%.3f" % min(finer), K4=sci(max(abs(nets[4]["rows"][k]["weight over level"] - nets[6]["rows"][k]["weight over level"]) for k in nets[4]["rows"]), up=True), K5=sci(again, up=True), HAND=sci(hand[1], 1))
assert whole < 1e-9 and again < 2e-6

lines = []
for text in open(os.path.join(root, first), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', text)
    if m: lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 9 and sum("**Holds" in x for x in lines) == 7 and sum("**Fails" in x for x in lines) == 2


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "").replace("*", "")]; assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


label = one_note("2026-12-25_the-weak-push-takes-hold-of-a-label*_result.md"); coat = one_note("2026-12-24_one-smooth-surface-does-not-carry*_result.md")
faces = one_note("2026-12-25_one-boundary-can-have-two-slightly-different-sides*_result.md")
sources = [place(first, "The bend by itself is out as the electron's weight if Q560 holds."), place(first, "Depth, if Q567 holds, since it then reaches all nine weights with nothing small put in, and the bend serves three (Q566). The bend, if Q567 fails."),
           place(label, "It joins the left half to its own twin, and it would make both heavy."), place(label, "So a coat needs two kinds of strand, one with the label and one without, each with its twins deeper in."),
           place(label, "It has to stay below that weight, which takes more than 43 sheets"), place(label, "That a node hides the twins and leaves the left half alone in three dimensions."),
           place(faces, "The level of what does it is 174 GeV"), place(coat, "would evenly coat every single voxel and port out there, right? So it would be continuous."), place(coat, "Raise or lower every store by 2 per cent and the hand moves by three sheets"),
           place(one_note("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "The electron's weight has a plain meaning here: the mean bend of the surface."),
           place(one_note("2026-12-25_an-electrons-charge-is-a-voltage-above*_result.md"), "made by the ends among themselves it would hold all kinds alike, and an electron would weigh what a top quark weighs.")]
text = open(os.path.join(HERE, "ti_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text, text[text.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
