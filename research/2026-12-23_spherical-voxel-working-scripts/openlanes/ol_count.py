"""Does a port that takes one line to a lane still force the number of strands? Counting on one voxel. Line Q935.

One round of the weak push ends one line of every strand at once (standard). On one voxel each strand then has a unit of charge to take up. A strand can do
so by a line of its own through a lane that no other line uses. If its waves have places of their own on the voxel, a wave of the same strand that is filled
or emptied there can take it up as well, and then no line is needed (Kirchhoff's law counts all places of a strand together). Here all ways are listed.
Four ports, k lanes in each, two to eight strands; a strand with places has the two that one hand has at one depth.
Writes out/count.json."""
import itertools, json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def ways(strands, lanes, places):
    """All ways for the strands to take up one unit each, no lane used twice; and the fewest lanes that such a way needs."""
    slots, n, least = [("lane", x) for x in range(4 * lanes)] + [("place", x) for x in range(places)], 0, None

    def go(s, used):
        nonlocal n, least
        if s == strands:
            n += 1
            least = len(used) if least is None else min(least, len(used))
            return
        for kind, x in slots:
            if kind == "place":                              # each strand has places of its own, so they are never in one another's way
                go(s + 1, used)
            elif x not in used:
                go(s + 1, used | {x})
    if strands <= 4 * lanes or places:
        go(0, frozenset())
    return n, least


if __name__ == "__main__":
    out = {}
    for lanes, top in ((1, 8), (2, 5), (4, 4)):              # the lists grow fast; beyond `top` only whether there is a way at all
        for s in range(2, 9):
            for places in (0, 2):
                if s <= top:
                    n, least = ways(s, lanes, places)
                    out[f"{lanes} lanes, {s} strands, {'places of their own' if places else 'line ends and nothing besides'}"] = {"ways": n, "fewest lanes used": least}
                else:                                        # one way is enough: every strand its own lane, or every strand its own place
                    out[f"{lanes} lanes, {s} strands, {'places of their own' if places else 'line ends and nothing besides'}"] = {"there is a way": bool(places) or s <= 4 * lanes, "fewest lanes used": 0 if places else s if s <= 4 * lanes else None}
    # three families: a whole round ends a line of every strand in each of them
    out["strands with three whole families, line ends and nothing besides, by lanes"] = {k: 4 * k // 3 for k in range(1, 9)}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", "count.json"), "w"), indent=1)
