p='/home/user/audit51/out/CHECK.md'; t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
r("and the tab \"Hardware map\" as it stood at 08:23Z.","and the tab \"Hardware map\" as it stood then. At 09:03Z we compared again, and took in what you had added since (`result.md`, \"Two readings\", and two sentences on the page).")
r("**Five things should change first.**","**Four things should change first.**")
r(" In a universe that grows, the swelling around a body is the universe's own and not nought (N3). On a scale"," On a scale")
r("doesn't pick a law by itself (N5).\n","doesn't pick a law by itself (N5). What a growing universe does to a body you found yourself while we were at it, and we agree (N3).\n")
r("\"by the proof they can have it only nearly\" for road 2 alone","in `result.md` and until lately on the page, \"nearly\" is asked of road 2 alone")
i=t.index("| **N3** |"); j=t.index("| **N4** |")
n3='''| **N3** | agreed | `result.md`, added at 08:25Z: "as many out as in, plus the same few new ones at every place"; the page: "As space grows, the same few new ones come in at every place, one for each in 4.8 billion years" | **Yes. In your message you asked what breaks "stands alone", and a universe that grows does.** You had it in while we were still checking. We had got the same without knowing of your addition: three times the growth rate at every place, 2 parts in 10 billion a year, and out through the Earth's surface at 1.4 × 10⁻¹¹ m/s, so that the Earth keeps its size. One of us got your equation, factor and all, without your brackets and without any symmetry, and two readers got the part for swelling in their own ways. *Still to add:* in a saddle-shaped universe "the same everywhere" has to be asked for on top (2508.03106). *On "one price":* PRICE *Holes:* for a round hole that stands still, nothing can flow in through the inner end. For others the swelling has to stay finite there. That the pace goes to nought isn't enough by itself. A hole that forms by collapse has no inner end as long as its slices stay smooth. *3/4 of the radius* (`result.md`, G4) is for a hole that doesn't spin. At nine tenths of the top spin it's 0.79 at the equator, at 0.99 it's 0.89. *For the page,* after "4.8 billion years (by hand)", so that nobody thinks that atoms swell: "They flow out through the surface, so bodies keep their size" |
'''
t=t[:i]+n3+t[j:]
r("\"Nobody has this for parts, and by the proof they can have it only nearly\"","\"Nobody has this for parts\"")
r("*The proof* carries over to this road for parts that keep readings of their own, by a line of ours (90 percent sure). `result.md` has that condition and the page dropped it.","*The proof* carries over to this road for parts that keep readings of their own, by a line of ours (90 percent sure). `result.md` has that. The page had it without the condition, and now it has nothing on it.")
r("We read framings 4 and 65 on the page, and framing 73 only in your words about it.","We read only parts of framings 4, 65 and 73.")
open(p,'w').write(t)
