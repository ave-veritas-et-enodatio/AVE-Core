"""Coils that slide: do the own ties hold the two combs in line, and which pattern comes first? Lines Q2277 and Q2278.
  1 what the levels lose for each unit by which the own ties shrink, what they gain by a slide, and the hold eta at which the two are even;
  2 the contact tie that a law of distance would need, for every even step up to the largest that keeps one light electron;
  3 the whole way of a slide, up to a full notch, for a bell-shaped tie and for a plain exponential with the coils side by side;
  4 the four things that can move, by wavelength along the row: slide, whole places, and shrinking;
  5 a row of 14 and of 15 places tied up in pairs: what is left at rest.
Writes out/hold.json."""
import json

import sn_row as sn
from sn_row import np, sb

import sb_steps as st

LAWS = ("bell", "exponential")


def gain(grid, c):
    """Levels' gain for a slide or a lean x, over x^2, own ties untouched; its two parts: the arrow, and the bend of exp(x)"""
    A = sn.answers(grid, c)
    P = sn.slopes(grid, 2 * c, 0.0)[2] / 2                                    # traffic of one step in the even row
    return 2 * c * c * A, 2 * c * P, A, P


def hold(grid, c):
    arrow, bend, A, P = gain(grid, c)
    own = sn.slopes(grid, 2 * c, 0.0)[1]
    all_laws, bell = (arrow + bend) / own, (arrow + bend) / (own + 2 * bend)  # with the bend of the law itself left out, and with the bell's
    return dict(step=c, own=own, gain=arrow + bend, arrow=arrow, bend=bend, eta_any=all_laws, eta_bell=bell, contact_any=c * np.exp(1 / (4 * all_laws)),
                contact_bell=c * np.exp(1 / (4 * bell)), eta_net=1 / (4 * np.log(sn.OWN / c)))


def path(grid, c, contact, law, beside=None, points=61):
    """Energy along the slide, own ties and steps by one law of distance. x runs to a full notch"""
    L = np.log(contact / c)
    if law == "bell":                                                         # tie = contact exp(-z^2 L / h^2), in units of the notch h
        g = lambda z: np.exp(-L * z * z)                                      # noqa: E731
    else:                                                                     # exp(-(sqrt(w^2 + z^2 h^2) - w)), lengths in units of its own 1/e length
        w = beside
        h = np.sqrt((L + w)**2 - w * w)
        g = lambda z: np.exp(w - np.sqrt(w * w + (z * h)**2))                 # noqa: E731
    out = []
    for z in np.linspace(0, 1, points):
        a, b = contact * g(1 - z), contact * g(1 + z)
        out.append([float(z), float(a), float(b), float(g(z)), sn.slopes(grid, a + b, a - b, g(z))[0]])
    return out


def main():
    out = {"grids": {}}
    for L in (16, 24, 32):
        out["grids"][L] = h = hold(sb.waves(L), sn.C)
        print(f"grid {L}: even step {h['step']:.4f}: the levels lose {h['own']:.4f} beats for each unit of ln(own ties), gain {h['gain']:.4f} x^2 by a slide ({h['arrow']:.4f} arrow, "
              f"{h['bend']:.4f} bend); even at eta {h['eta_any']:.4f} (bell-shaped {h['eta_bell']:.4f}); contact tie needed {h['contact_any']:.1f} beats at least, bell-shaped {h['contact_bell']:.1f}")
    grid = sb.waves(24)
    print(f"strongest own tie in the net {sn.OWN:.3f} beats. With it as the contact tie, for even steps from weak to strong: hold over gain")
    out["steps"] = []
    for c in np.round(np.append(np.arange(0.05, 0.70, 0.05), [sn.C, sn.NEXT / 2]), 6):
        h = hold(grid, float(c))
        h["ratio"] = h["eta_net"] / h["eta_bell"]
        out["steps"].append(h)
        print(f"  c {c:.4f}: loses {h['own']:.3f}, gains {h['gain']:.4f}; eta by the net's own contact tie {h['eta_net']:.4f}, allowed {h['eta_bell']:.4f}: {h['ratio']:.2f} times too much; contact tie needed {h['contact_bell']:.3g}")
    print("the whole way of a slide with the net's own contact tie, energy over the even row")
    out["paths"] = {}
    for name, args in (("bell", dict(law="bell")), ("side by side, 1 length", dict(law="exponential", beside=1.0)), ("side by side, 3 lengths", dict(law="exponential", beside=3.0)),
                       ("side by side, 10 lengths", dict(law="exponential", beside=10.0))):
        p = path(grid, sn.C, sn.OWN, **args)
        E = np.array([y[4] for y in p]) - p[0][4]
        out["paths"][name] = p
        near = min(p, key=lambda y: abs(np.log(y[1] / y[2]) / 2 - sn.LEAN))
        print(f"  {name}: least {E.min():+.4f} at {p[int(E.argmin())][0]:.2f} of a notch, highest {E.max():+.4f} at {p[int(E.argmax())][0]:.2f}; where a over b is the trial's ({near[0]:.2f} of a notch, "
              f"own ties at {near[3]:.3f}) {near[4] - p[0][4]:+.4f}; at a full notch {E[-1]:+.4f}")
    # small changes with a wavelength along the row, and across the voxels
    st.S0 = 2 * sn.C                                                          # the answers of sb_steps.py, at the geometric mean of the trial's steps
    bend = out["grids"][24]["bend"]
    rows = []
    for p in range(0, 13):
        P = 2 * np.pi * p / 24
        r = st.answer((np.zeros(3), P, 24, 48))
        rows.append(dict(P=p / 12, slide=2 * sn.C**2 * r["arrow"] + bend, whole=2 * sn.C**2 * r["plain"] + bend, arrow=r["arrow"], plain=r["plain"]))
    out["along"] = rows
    print("stiffness along a step (energy K y^2 for a place, y the change of a step's length) under which the even row gives way, by wavelength along the row (P/pi):")
    for r in rows:
        print(f"  {r['P']:.3f}: slide or lean {r['slide']:.4f}, whole places {r['whole']:.4f}")
    k = rows[-1]["whole"]
    print(f"so pairs from {k:.4f}, a slide from {rows[0]['slide']:.4f} less the own ties' hold {out['grids'][24]['eta_net'] * (out['grids'][24]['own'] + 2 * bend):.4f}: it comes at {rows[0]['slide'] - out['grids'][24]['eta_net'] * (out['grids'][24]['own'] + 2 * bend):+.4f}; "
          f"shrinking as a whole from {rows[0]['whole']:.4f}. The slide comes before pairs only if eta is under {(rows[0]['slide'] - k) / (out['grids'][24]['own'] + 2 * bend):.4f}, a contact tie over {sn.C * np.exp((out['grids'][24]['own'] + 2 * bend) / 4 / (rows[0]['slide'] - k)):.3g} beats")
    out["pairs"] = []
    for N in (14, 15):
        y = 0.448 * np.where(np.arange(N - 1) % 2 == 0, 1, -1)
        s, left, right = sb.low(sn.C * np.exp(y), sn.C * np.exp(y))
        out["pairs"].append(dict(places=N, levels=s[:3].tolist(), left=int(abs(left[:, 0]).argmax()) + 1, right=int(abs(right[:, 0]).argmax()) + 1))
        print(f"{N} places in pairs, strong first: least levels at rest {s[0]:.2e}, {s[1]:.3f}, {s[2]:.3f}; the least one's left and right wave are strongest at places {out['pairs'][-1]['left']} and {out['pairs'][-1]['right']}")
    json.dump(out, open(sn.os.path.join(sn.HERE, "out", "hold.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
