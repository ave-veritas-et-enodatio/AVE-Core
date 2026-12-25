"""The control view as drawings: version 2 as a cascade (light and the electron as the inner loops, what would have to set their parts as the outer ones),
and three neutrals next to each other. Plain SVG with the classes of the page. No numbers are worked here.
Ink: known, or it follows from the foam. Amber: put in by hand. Red, dashed: nobody has it.
HOLD is the state of section 9YD, which control-view.png shows; NOW is the page's, brought up to date with sections 9XC, 9XD and 9YG: the bias is a measured
number, the balance no longer sets the electron's weight, and full shells of charge could hold a gap."""
import math
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent.parent / 'circuit'))
from ci_draw import Sheet                                                               # noqa: E402
from v2_draw import arrow, head, patch                                                  # noqa: E402

BH = 46                                                                                 # height of a block


def block(s, x, y, w, words, kind='', h=BH):
    """a block with its middle left at x, y; kind '' known, 'put' put in by hand, 'open' unknown"""
    s.add(f'<rect class="blk {kind}" x="{x:g}" y="{y-h/2:g}" width="{w:g}" height="{h:g}" rx="5"/>')
    rows = words if isinstance(words, (list, tuple)) else [words]
    for n, r in enumerate(rows):
        s.text(x + w / 2, y + 5.5 + 17 * (n - (len(rows) - 1) / 2), r, 'bt ' + kind, 'middle')


def stack(s, x, y, w, kind=''):
    """a block that adds up over time: the integral sign, drawn"""
    s.add(f'<rect class="blk {kind}" x="{x:g}" y="{y-BH/2:g}" width="{w:g}" height="{BH}" rx="5"/>')
    c = x + w / 2
    s.add(f'<path class="sig" d="M{c+7:g} {y-14:g} q-7 -5 -7 5 v18 q0 10 -7 5"/>')


def limiter(s, x, y, w):
    s.add(f'<rect class="blk" x="{x:g}" y="{y-BH/2:g}" width="{w:g}" height="{BH}" rx="5"/>')
    c = x + w / 2
    s.add(f'<path class="axis2" d="M{c-19:g} {y:g} H{c+19:g} M{c:g} {y-16:g} V{y+16:g}"/><path class="sig" d="M{c-19:g} {y+11:g} H{c-9:g} L{c+9:g} {y-11:g} H{c+19:g}"/>')


def total(s, x, y, r=13):
    s.add(f'<circle class="blk" cx="{x:g}" cy="{y:g}" r="{r}"/><path class="axis2" d="M{x-r*.7:.1f} {y-r*.7:.1f} L{x+r*.7:.1f} {y+r*.7:.1f} M{x-r*.7:.1f} {y+r*.7:.1f} L{x+r*.7:.1f} {y-r*.7:.1f}"/>')


def run(s, *p, cls='sigw', hcls='sighead', size=9):
    """a signal along corners, with a head at its end"""
    (xa, ya), (xb, yb) = p[-2], p[-1]
    d = math.hypot(xb - xa, yb - ya)
    k = .7 * size / d
    q = list(p[:-1]) + [(xb - k * (xb - xa), yb - k * (yb - ya))]
    s.add(f'<path class="{cls}" d="M' + ' L'.join(f'{x:g} {y:g}' for x, y in q) + '"/>')
    head(s, xa, ya, xb, yb, hcls, size)


def light(s, x, y, w):
    """light's loop as a ring: voxel, wall, clamp, seam and back; x, y is the voxel's sum, w the ring's width, returns the places others hook on to"""
    y2 = y + 150
    bw = 58 if w > 380 else 46
    gap = (w - 13 - 2 * bw - 13) / 3
    a, b = x + 13 + gap, x + 13 + 2 * gap + bw                                          # the two blocks of a row
    r = x + w
    total(s, x, y); run(s, (x + 13, y), (a, y)); stack(s, a, y, bw); run(s, (a + bw, y), (b, y)); block(s, b, y, bw, '1/C')
    run(s, (b + bw, y), (r, y), (r, y + 75 - BH / 2)); limiter(s, r - 29, y + 75, 58); run(s, (r, y + 75 + BH / 2), (r, y2 - 13))
    total(s, r, y2)
    run(s, (r - 13, y2), (b + bw, y2)); stack(s, b, y2, bw); run(s, (b, y2), (a + bw, y2)); block(s, a, y2, bw, '1/L')
    run(s, (a, y2), (x, y2), (x, y + 13))
    s.text(a + bw / 2, y - 32, 'charge', 'ts', 'middle'); s.text(b + bw / 2, y - 32, 'wall', 'ts', 'middle')
    s.text(b + bw / 2, y2 - 32, 'flux', 'ts', 'middle'); s.text(a + bw / 2, y2 - 32, 'seam', 'ts', 'middle')
    s.text(x, y - 24, 'voxel', 'ts', 'middle'); s.text(r - 38, y + 71, 'pair', 'ts', 'end'); s.text(r - 38, y + 88, 'clamp', 'ts', 'end')
    s.text(x - 17, y + 31, '−', 'bt', 'middle')
    return dict(sum=(x, y), wall=(b + bw / 2, y + BH / 2), seam=(a + bw / 2, y2 + BH / 2), y2=y2, right=r, between=(a + bw + b) / 2)


def electron(s, x, y, w):
    """the electron as a ring: a half that runs right, a tie, a half that runs left, a tie"""
    y2 = y + 150
    m = x + 29
    block(s, x + 70, y, w - 140, 'half that runs right →'); block(s, x + 70, y2, w - 140, '← half that runs left')
    r = x + w - 29
    run(s, (x + w - 70, y), (r, y), (r, y + 75 - BH / 2)); block(s, r - 29, y + 75, 58, 'tie', 'put'); run(s, (r, y + 75 + BH / 2), (r, y2), (x + w - 70, y2))
    run(s, (x + 70, y2), (m, y2), (m, y + 75 + BH / 2)); block(s, m - 29, y + 75, 58, 'tie', 'put'); run(s, (m, y + 75 - BH / 2), (m, y), (x + 70, y))
    return dict(y2=y2, tie=(m - 29, y + 75))


def small(s, x, y, w, rows, kind, h=BH, step=16):
    """a block with one or two short rows in it; x its left side, y its middle"""
    s.add(f'<rect class="blk {kind}" x="{x:g}" y="{y-h/2:g}" width="{w:g}" height="{h:g}" rx="5"/>')
    for n, r in enumerate(rows):
        s.text(x + w / 2, y + 5 + step * (n - (len(rows) - 1) / 2), r, 'bs ' + kind, 'middle')


def holder(s, x, y, w, name, setp, setkind, what, words, sensor, senskind, control=None, to=None):
    """an outer loop: set point, sum, what would hold it, what is held, and a sensor back. Returns the middle of what it holds"""
    s.text(x, y - 46, name, 'th')
    sx = x + 100
    small(s, x, y, 74, setp, setkind)
    run(s, (x + 74, y), (sx - 13, y)); total(s, sx, y)
    cx = sx + 13 + 17
    run(s, (sx + 13, y), (cx, y)); small(s, cx, y, 50, *control) if control else block(s, cx, y, 50, '?', 'open')
    px = cx + 50 + 17
    pw = w - (px - x)
    run(s, (cx + 50, y), (px, y)); block(s, px, y, pw, what)
    pm = px + pw / 2
    yb = y + 62
    bx = sx + 42
    run(s, (px + pw - 18, y + BH / 2), (px + pw - 18, yb), (bx + 74, yb))
    small(s, bx, yb, 74, sensor, senskind, 38, 15)
    run(s, (bx, yb), (sx, yb), (sx, y + 13))
    s.text(sx - 9, y + 31, '−', 'bt', 'end')
    for n, r in enumerate(words):
        s.text(x, yb + 42 + 18 * n, r, 'ts')
    if to:
        run(s, (pm, y - BH / 2), (pm, y - BH / 2 - 26), cls='setw', hcls='sethead'); s.text(pm + (-9 if control else 9), y - BH / 2 - 14, to, 'ts', 'end' if control else 'start')
    return pm, y - BH / 2


def cascade(narrow=False, now=False):
    held = NOW if now else HOLD
    if narrow:
        s = Sheet(372, 1346 if now else 1326)
        s.text(8, 24, 'Inner loop: the electron', 'th'); s.text(8, 45, 'Known in form. Its weight is the tie.', 'ts')
        e = electron(s, 8, 88, 356)
        run(s, (150, e['y2'] + BH / 2), (150, 304)); s.text(160, 290, 'its charge moves', 'ts')
        run(s, (106, 304), (106, e['y2'] + BH / 2 + 2)); s.text(97, 290, 'light pushes', 'ts', 'end')
        s.text(8, 336, 'Inner loop: light', 'th'); s.text(8, 357, 'Two integrators in a ring, with no damping', 'ts')
        l = light(s, 40, 422, 284)
        s.text(l['right'], l['y2'] + 32, 'ring of', 'ts', 'middle'); s.text(l['right'], l['y2'] + 49, 'three walls', 'ts', 'middle')
        s.add('<path class="axis2" d="M8 652 H364"/>')
        s.text(8, 686, 'Outer loops: what sets the parts', 'th')
        y = 776
        for h, to in zip(held, ('to the tie', 'to both halves' if now else 'to the tie', 'to C and L')):
            holder(s, 8, y, 356, *h, to=to)
            y += 216
        return s
    s = Sheet(1166, 606)
    X = 26                                                                              # room for the line that comes up on the left
    s.text(X, 22, 'Inner loop: the electron', 'th'); s.text(X, 43, 'Known in form. Its weight is the tie.', 'ts')
    s.text(640, 22, 'Inner loop: light', 'th'); s.text(640, 43, 'Two integrators in a ring, with no damping. It rings for good.', 'ts')
    y = 106
    e = electron(s, X, y, 420)
    l = light(s, 666, y, 450)
    s.text(l['right'], l['y2'] + 32, 'ring of', 'ts', 'middle'); s.text(l['right'], l['y2'] + 49, 'three walls', 'ts', 'middle')
    # the two inner loops drive each other
    run(s, (X + 434, y), (666 - 13, y)); s.text(X + 526, y - 10, 'its charge moves', 'ts', 'middle')
    run(s, (666 - 22, y + 150), (X + 434, y + 150)); s.text(X + 526, y + 170, 'light pushes it', 'ts', 'middle')
    Y = 470
    s.text(X, 372, 'Outer loops', 'th'); s.text(X + 106, 372, 'what sets the parts', 'ts')
    (xa, ya), (xb, yb), (xc, yc) = [holder(s, x, Y, 350, *h) for x, h in zip((X, 395 + X, 790), held)]
    bus = 326
    (tx, ty), (sx, sy), (wx, wy) = e['tie'], l['seam'], l['wall']
    if now:                                                                             # the bias sets the tie, and the balance only keeps the halves free
        run(s, (xa, ya), (xa, bus), (8, bus), (8, ty), (tx, ty), cls='setw', hcls='sethead'); s.text(X, bus - 9, 'sets the tie', 'ts')
        run(s, (xb, yb), (xb, bus - 22), (X + 210, bus - 22), (X + 210, y + 150 + BH / 2), cls='setw', hcls='sethead'); s.text(X + 222, bus - 31, 'has to be exact, or no light electron is left', 'ts')
    else:
        run(s, (xb, yb), (xb, bus), (8, bus), (8, ty), (tx, ty), cls='setw', hcls='sethead')
        s.add(f'<path class="setw" d="M{xa:g} {ya:g} V{bus}"/><circle class="sethead" cx="{xa:g}" cy="{bus}" r="3.4"/>'); s.text(X, bus - 9, 'set the tie', 'ts')
    run(s, (xc, yc), (xc, bus), (sx, bus), (sx, sy), cls='setw', hcls='sethead')
    k = l['between']
    run(s, (k, bus), (k, y + 58), (wx, y + 58), (wx, wy), cls='setw', hcls='sethead')
    s.add(f'<circle class="sethead" cx="{k:g}" cy="{bus}" r="3.4"/>'); s.text(k + 12, bus - 9, 'sets C and L', 'ts')
    return s


HOLD = [('The level, 174 GeV', ('measured',), 'put', 'the level', ('Its ripple, 125 GeV, dies out by itself.', 'What picks the number is open.'), ('W and Z', 'weights'), ''),
        ('Plus against minus', ('0, if', 'just alike'), 'put', 'the balance', ('Filled electron waves and the pull of the', 'walls push the wrong way.'), ('electron’s', 'weight'), ''),
        ('Gap of every wall', ('one fixed', 'share'), 'put', 'the gap', ('Light’s own hum pushes the wrong way.',), ('?',), 'open')]
NOW = [('The bias, 174 GeV', ('measured',), 'put', 'the bias', ('A measured number now. Its ripple,', '125 GeV, dies out by itself.'), ('W and Z', 'weights'), '', (('spring',), '')),
       ('Plus against minus', ('exactly', 'zero'), 'put', 'the balance', ('A mirror in the pattern keeps it exact, with', 'nothing to sense. What holds the pattern?'), ('a light', 'electron'), '', (('mirror',), 'put')),
       ('Gap of every wall', ('one fixed', 'share'), 'put', 'the gap', ('Light’s noise pulls it shut. Full shells of charge', 'could push back. What holds those in?'), ('tails that', 'meet'), 'maybe', (('full', 'shells'), 'maybe'))]


def neutrals():
    """three points that are easy to take for one another: a voxel among its neighbours, the point where a proton's three lines meet, and the way back of a charge that hops"""
    out = []
    # 1. a floating node held by the capacitors of its walls
    s = Sheet(340, 250)
    cx, cy, R = 170, 125, 98
    for n in range(6):
        t = math.radians(60 * n - 90)
        u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
        P = lambda r, k=0: (cx + r * u[0] + k * v[0], cy + r * u[1] + k * v[1])
        s.wire(P(17), P(52)); s.wire(P(61), P(R - 5))
        for r in (52, 61):
            half = 17 if n % 2 == 0 else 10
            (xa, ya), (xb, yb) = P(r, -half), P(r, half)
            s.add(f'<path class="across heavy" d="M{xa:.1f} {ya:.1f} L{xb:.1f} {yb:.1f}"/>')
        x, y = P(R)
        s.add(f'<circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="5"/>')
    s.add(f'<circle class="blk" cx="{cx}" cy="{cy}" r="17"/>'); s.text(cx, cy + 6, 'V', 'bt', 'middle')
    s.text(cx + 14, cy - R + 5, 'neighbor', 'ts'); s.text(cx + 28, cy - 51, 'wall', 'ts')
    out.append(s)
    # 2. three windings to one point, no wire away from it
    s = Sheet(340, 250)
    cx, cy, R = 170, 134, 112
    for n, col in enumerate(('red', 'green', 'blue')):
        t = 120 * n - 90
        s.add(f'<g transform="translate({cx} {cy}) rotate({t})">')
        s.wire((10, 0), (28, 0)); s.coil_h(28, 84, 0, 'turncoil'); s.wire((84, 0), (R, 0)); s.arrow(18, 0, False, 6, 'dot')
        s.add('</g>')
        x, y = cx + R * math.cos(math.radians(t)), cy + R * math.sin(math.radians(t))
        s.add(f'<circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="5"/>')
        s.text(*{0: (x + 12, y + 5), 1: (x + 2, y + 24), 2: (x - 2, y + 24)}[n], col, 'ts', {0: 'start', 1: 'middle', 2: 'middle'}[n])
    s.add(f'<circle class="blk float" cx="{cx}" cy="{cy}" r="10"/>')
    s.text(cx, cy + 62, 'adds up to 0,', 'ts', 'middle'); s.text(cx, cy + 79, 'no wire out', 'ts', 'middle')
    out.append(s)
    # 3. a charge hops through one wall and light's field closes the current through the walls around
    s = Sheet(340, 250)
    pts, cells, walls, seams = patch(340, 250, 104, 90, (14, 35), 5, 3)
    s.add('<clipPath id="n3"><rect width="340" height="250" rx="8"/></clipPath><g clip-path="url(#n3)">')
    for n, P in cells.items():
        s.add('<path class="cell" d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in P) + ' Z"/>')
    near = lambda q: int(np.argmin([np.hypot(*(p - q)) for p in pts]))
    A, B = pts[near((118, 125))], pts[near((222, 125))]
    s.add('</g>')
    d = B - A
    u = d / np.hypot(*d)
    v = np.array([-u[1], u[0]])
    f = lambda t, k: A + t * d + k * v
    for k in (-1, 1):
        for reach, w_, i, o in ((60, .22, .95, 15), (108, .42, 1.1, 24)):
            p, q, r_, e = f(i, k * o), f(1 + w_, k * reach), f(-w_, k * reach), f(1 - i, k * o)
            z = e + (r_ - e) * .04
            s.add(f'<path class="across" d="M{p[0]:.1f} {p[1]:.1f} C{q[0]:.1f} {q[1]:.1f} {r_[0]:.1f} {r_[1]:.1f} {z[0]:.1f} {z[1]:.1f}"/>')
            head(s, *(e + (r_ - e) * .16), *e, 'acrosshead', 9)
    a, b = f(.8, 9), f(.2, 9)
    arrow(s, *a, *b, 'across', 'acrosshead', 9)
    a, b = f(.0, -3), f(1., -3)
    arrow(s, *a, *b, 'hop', 'hophead', 13)
    out.append(s)
    return out


STYLE = '''text{font-family:Arial;fill:#10151d}.blk{fill:#fff;stroke:#10151d;stroke-width:1.7}.blk.put{stroke:#b35c00;stroke-width:2.2}.blk.open{stroke:#c1121f;stroke-width:2.2;stroke-dasharray:5 4}
.bt{font-size:16px;font-weight:500}.bs{font-size:14px}.bt.open,.bs.open{fill:#c1121f;font-weight:700;font-size:19px}.blk.maybe{stroke:#c1121f;stroke-width:2.2;stroke-dasharray:5 4}.bs.maybe{fill:#c1121f}.ts{font-size:14.5px;fill:#535e6c}.th{font-size:18px;font-weight:600}
.sig{fill:none;stroke:#10151d;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}.sigw{fill:none;stroke:#10151d;stroke-width:1.5}.sighead{fill:#10151d}.blk.float{stroke-dasharray:3 3}.setw{fill:none;stroke:#b35c00;stroke-width:2.2}.sethead{fill:#b35c00}.wire{fill:none;stroke:#535e6c;stroke-width:1.7}.dot{fill:#535e6c}.across{fill:none;stroke:#1f6fb5;stroke-width:2.2;stroke-linecap:round}.heavy{stroke-width:3.4}.acrosshead{fill:#1f6fb5}
.turncoil{fill:none;stroke:#b35c00;stroke-width:2.2}.cell{fill:#f1f5fa;stroke:#535e6c;stroke-width:1.1}.hop{fill:none;stroke:#c1121f;stroke-width:4}.hophead{fill:#c1121f}.axis2{fill:none;stroke:#8a94a2;stroke-width:1.1}'''

if __name__ == '__main__':
    out = Path(sys.argv[1])
    (out / 'neutrals.html').write_text('<body style="margin:10px;background:#fff">' + ''.join(q.svg(STYLE, f'width={q.w} height={q.h} style="margin-right:20px"') for q in neutrals()))
    for nm, nar, now in (('ctl_big', False, False), ('ctl_small', True, False), ('ctl_big_now', False, True), ('ctl_small_now', True, True)):
        s = cascade(nar, now)
        (out / f'{nm}.html').write_text(f'<body style="margin:10px;background:#fff">{s.svg(STYLE, f"width={s.w} height={s.h}")}')
