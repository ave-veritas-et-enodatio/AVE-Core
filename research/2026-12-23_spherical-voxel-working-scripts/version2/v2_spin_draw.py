"""One picture for exclusion as what holds a wall's gap (Q1960 to Q1973): what pushes, how many trapped charges it takes, and how many unlike states the known
filled waves would need. The numbers in the second and third part are read from out/spin_cube.json and out/spin_angles.json."""
import math
import sys
from pathlib import Path
from v2_lib import load
sys.path.insert(0, str(Path(__file__).parent.parent / 'circuit'))
from ci_draw import Sheet                                                               # noqa: E402
from v2_draw import arrow                                                               # noqa: E402

CUBE, ANG = load('spin_cube'), load('spin_angles')

STYLE = '''text{font-family:Arial,"Liberation Sans",sans-serif;fill:#10151d}.t{font-size:30px;font-weight:700}.st{font-size:17px;fill:#535e6c}.th{font-size:19px;font-weight:600}
.ts{font-size:16px;fill:#535e6c;paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}.tk{font-size:15px;fill:#535e6c}.tb{font-size:16px;font-weight:600;paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}
.vox{fill:#e9eef5;stroke:#535e6c;stroke-width:1.4}.lev{fill:none;stroke:#8a94a2;stroke-width:1.4}.up{fill:#b35c00}.tail{fill:none;stroke:#b35c00;stroke-width:2.6}.tailf{fill:#b35c00;fill-opacity:.16}
.rule{fill:none;stroke:#b35c00;stroke-width:3.6}.rulehead{fill:#b35c00}.noise{fill:none;stroke:#1f6fb5;stroke-width:3.6}.noisehead{fill:#1f6fb5}.ax{fill:none;stroke:#8a94a2;stroke-width:1.1}.gr{fill:none;stroke:#dfe4ea;stroke-width:1}
.need{fill:none;stroke:#b35c00;stroke-width:2.6}.dot{fill:#b35c00;stroke:#fff;stroke-width:2}.hair{fill:#fff;stroke:#b35c00;stroke-width:2.2}.pot{fill:none;stroke:#535e6c;stroke-width:2;stroke-dasharray:7 5}.k{fill:#1f6fb5}.f{fill:#a9b3bf}.sep{fill:none;stroke:#cfd6de;stroke-width:1}'''


def draw():
    s = Sheet(1240, 600)
    s.text(40, 52, 'Can exclusion hold a wall’s gap open?', 't')
    s.text(40, 82, 'On paper yes, and blind to plus and minus. But each voxel then needs charges of its own, and something unnamed that holds them in.', 'st')
    top = 128
    # 1: what pushes
    x, w, h, gap = 40, 118, 150, 62
    s.text(x, top, '1. What pushes', 'th')
    y = top + 36
    xm = x + w + gap / 2
    for side in (-1, 1):
        x0 = xm + side * gap / 2 - (w if side < 0 else 0)
        s.add(f'<rect class="vox" x="{x0:g}" y="{y}" width="{w}" height="{h}" rx="6"/>')
        for n in range(3):
            yy = y + h - 30 - n * 42
            s.add(f'<path class="lev" d="M{x0+14:g} {yy} H{x0+w-14:g}"/>')
            for q in range(2):
                xx = x0 + w / 2 - 16 + 32 * q
                arrow(s, xx, yy + (12 if q == 0 else -12), xx, yy + (-12 if q == 0 else 12), 'tail', 'up', 9)
    base = y + h
    for side in (-1, 1):                                                                # tails into the gap, from each voxel's face
        e = xm + side * gap / 2
        pts = [(e - side * gap * f, base - 118 * math.exp(-3.1 * f)) for f in [i / 40 for i in range(41)]]
        d = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)
        s.add(f'<path class="tailf" d="{d} L{pts[-1][0]:.1f} {base} L{e:.1f} {base} Z"/><path class="tail" d="{d}"/>')
    ya = y + h + 26
    for side in (-1, 1):
        c = xm + side * (gap / 2 + w / 2)
        arrow(s, c - side * 24, ya, c + side * 24, ya, 'rule', 'rulehead', 11)
        arrow(s, c + side * 24, ya + 16, c - side * 24, ya + 16, 'noise', 'noisehead', 11)
    yb = ya + 52
    for xx, cls, wd in ((x, 'rule', 'Exclusion’s push'), (x + 178, 'noise', 'Light’s pull')):
        arrow(s, xx, yb - 5, xx + 34, yb - 5, cls, cls + 'head', 11)
        s.text(xx + 44, yb, wd, 'ts')
    ty = yb + 36
    for n, line in enumerate(('All states full, two spins in each, as in neon.', 'Where their tails meet in the wall, exclusion', 'pushes. It keeps the atoms of solid neon apart',
                              'while light’s noise pulls them together.', '', 'There a nucleus holds the electrons in. What', 'would do that in a voxel is not known.')):
        s.text(x, ty + n * 21, line, 'ts')
    # 2: how many
    x = 430
    s.add(f'<path class="sep" d="M{x-32} {top-18} V{top+410}"/>')
    s.text(x, top, '2. How many charges it takes', 'th')
    s.text(x, top + 24, 'inside one voxel, at the very least', 'ts')
    x0, x1, y0, y1 = x + 58, x + 360, top + 52, top + 322
    X = lambda g: x0 + (x1 - x0) * (g / .5)
    Y = lambda v: y1 - (y1 - y0) * (math.log10(v) / 5.45)
    for p in range(6):
        s.add(f'<path class="gr" d="M{x0} {Y(10**p):.1f} H{x1}"/>')
        s.text(x0 - 9, Y(10 ** p) + 5, f'{10**p:,}', 'tk', 'end')
    for g in (.1, .2, .3, .4, .5):
        s.text(X(g), y1 + 20, f'{100*g:.0f} %', 'tk', 'middle')
    s.add(f'<path class="ax" d="M{x0} {y1} H{x1}"/>')
    s.text((x0 + x1) / 2, y1 + 43, 'gap, as a share of the spacing', 'ts', 'middle')
    pts = [(1 / 3 if g == '0.333' else float(g), v['fewest_charges']['charges'], v['wide_sill'] is not None) for g, v in CUBE['two halves'].items()]
    pot = [(float(g), min(2 * int(n) * k for n, k in v.items())) for g, v in CUBE['kinds_for_one_potential'].items()]
    s.add('<path class="pot" d="M' + ' L'.join(f'{X(g):.1f} {Y(c):.1f}' for g, c in pot) + '"/>')
    s.add('<path class="need" d="M' + ' L'.join(f'{X(g):.1f} {Y(c):.1f}' for g, c, _ in pts) + '"/>')
    for g, c, wide in pts:
        s.add(f'<circle class="{"dot" if wide else "hair"}" cx="{X(g):.1f}" cy="{Y(c):.1f}" r="5.5"/>')
    s.text(X(1 / 3) + 9, Y(pot[-1][1]) + 1, 'to keep one', 'ts'); s.text(X(1 / 3) + 9, Y(pot[-1][1]) + 21, 'potential inside', 'ts')
    s.text(X(.25) + 3, Y(pts[4][1]) - 41, 'to hold the gap', 'ts'); s.text(X(.25) + 3, Y(pts[4][1]) - 21, 'against light’s pull', 'ts')
    for n, line in enumerate(('Hollow: the shells are full only by a hair, so', 'all voxels must be alike. If W, Z and gluons', 'pull as light does, twelve times as many.')):
        s.text(x, y1 + 74 + n * 21, line, 'ts')
    # 3: the sea
    x = 846
    s.add(f'<path class="sep" d="M{x-26} {top-18} V{top+410}"/>')
    s.text(x, top, '3. The waves that are there anyway', 'th')
    s.text(x, top + 24, 'They push only between unlike voxels.', 'ts')
    s.text(x, top + 45, 'Walls that stay pulled shut at best:', 'ts')
    foams = ANG['foams']
    no = [v for k, v in foams.items() if 'they fell' in k or 'evened' in k]
    rows = [('2 states: plus or minus', '2'), ('3 states: three phases', '3'), ('4 states: spin up or down, plus or minus', '4'), ('5 states', '5')]
    bx, bw = x, 250
    for n, (name, k) in enumerate(rows):
        yy = top + 78 + n * 62
        s.text(bx, yy, name, 'tb')
        a = foams['kelvin, 16'][k]['pulled']
        b = sum(v[k]['pulled'] for v in no) / len(no)
        for m, (v, cls) in enumerate(((a, 'k'), (b, 'f'))):
            L = bw * v / .4
            ry = yy + 8 + m * 17
            if L > 0:
                s.add(f'<rect class="{cls}" x="{bx}" y="{ry}" width="{L:.1f}" height="13" rx="3"/>')
            s.text(bx + (L + 8 if L > 0 else 0), ry + 12, f'{100*v:.0f} %' if v else 'none', 'tk')
    yy = top + 78 + 4 * 62 + 4
    s.add(f'<rect class="k" x="{bx}" y="{yy-11}" width="13" height="13" rx="3"/>'); s.text(bx + 20, yy, 'Kelvin’s foam, in order', 'ts')
    s.add(f'<rect class="f" x="{bx+196}" y="{yy-11}" width="13" height="13" rx="3"/>'); s.text(bx + 216, yy, 'without order', 'ts')
    for n, line in enumerate(('It also takes voxels 2 to 3 depths of the', 'electron’s wave thick, where a clean electron', 'allows about 1. And that a spin turns a wave', 'back, as a sign does, is not shown.')):
        s.text(x, yy + 32 + n * 21, line, 'ts')
    return s


if __name__ == '__main__':
    q = draw()
    Path(sys.argv[1]).write_text(f'<meta charset="utf-8"><body style="margin:0;background:#fff">{q.svg(STYLE, f"width={q.w} height={q.h}")}')
