"""The slip in the first look (section 9PH, lopsided/lp_cover.py): one light electron in a net whose every step swaps the wires.

That table was put together from section 9PG's, with the steps that keep the wire left out. But its cut goes over a place in the wire of the ends.
Where every step swaps, that place lies in the other wire. Both tables at rest on Kelvin's foam: every balance, its levels, and its speed."""
import sw_common as sw


def main():
    net = sw.lp.Net("kelvin", 2)
    pl, rest, out = net.places, sw.special(net.places)["rest"], {}
    for sign in (1, -1):
        tables = {"as in the first look": pl.table(0., walk=(0., 0.), tie=(1., 1.), cut=1., minus=sign), "as the swap asks": sw.turning(pl, 0., sign, (1, 1))}
        for name, t in tables.items():
            f = net.fold(t)
            rows = []
            for p, _ in sw.balances(f.at(rest)):
                m, least, most = sw.speeds(f, rest, p)
                rows.append({"price": p, "levels": m, "speed, least and most": [least, most]})
            out["%s, minus ends with %s" % (name, "like signs" if sign == 1 else "an extra minus")] = rows
    for k, v in out.items():
        print(k)
        for r in v:
            print("    price %.4f, levels %d, speed %.3f to %.3f" % (r["price"], r["levels"], *r["speed, least and most"]))
    sw.save("slip.json", out)


if __name__ == "__main__":
    main()
