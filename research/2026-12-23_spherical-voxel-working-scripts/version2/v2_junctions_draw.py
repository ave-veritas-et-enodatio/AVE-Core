"""One picture for the junction map (Q1974 to Q1983): where the coil sits in a plain grid of junctions and in the voxel circuit, and how far the vacuum sits
from the point where light's lines tie up, net by net. The numbers in the second part are read from out/junctions.json."""
import math
import sys
from pathlib import Path
from v2_lib import load
sys.path.insert(0, str(Path(__file__).parent.parent / 'circuit'))
from ci_draw import Sheet                                                               # noqa: E402
from v2_draw import arrow, ring                                                         # noqa: E402

R = load('junctions')
ROWS = (('Foam, by its walls', 'foam by its walls'), ('Foam, by its seams', 'foam by its seams'), ('Three-port net', 'three ports'),
        ('Four-port net', 'four ports'), ('Cubic net', 'six ports, cubic'), ('Twelve-port net', 'twelve ports'))

STYLE = '''text{font-family:Arial,"Liberation Sans",sans-serif;fill:#10151d}.t{font-size:30px;font-weight:700}.st{font-size:17px;fill:#535e6c}.th{font-size:19px;font-weight:600}
.ts{font-size:16px;fill:#535e6c;paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}.tn{font-size:16px}.tw{font-size:16px;fill:#10151d}.tk{font-size:15px;fill:#535e6c}.tb{font-size:16px;font-weight:600}
.vox{fill:#e9eef5;stroke:#535e6c;stroke-width:1.4;stroke-linejoin:round}.part{fill:none;stroke:#10151d;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}.wire{fill:none;stroke:#10151d;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.tie{fill:none;stroke:#b35c00;stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round}.ax{fill:none;stroke:#8a94a2;stroke-width:1.1}.gr{fill:none;stroke:#dfe4ea;stroke-width:1}.sep{fill:none;stroke:#cfd6de;stroke-width:1}
.dead{fill:#f6e7d8}.melt{fill:#b35c00}.we{fill:#1f6fb5}.span{fill:none;stroke:#a9b3bf;stroke-width:2}.mv{fill:none;stroke:#535e6c;stroke-width:2.2}.mvhead{fill:#535e6c}'''


def trio(s, x, y, plain):
    """three voxels meeting at a seam; capacitors across the walls; the coil across each wall (plain) or round the seam"""
    a0, share = 68, .87
    for a in (-90, 30, 150):
        c = (x + a0 * math.cos(math.radians(a)), y + a0 * math.sin(math.radians(a)))
        p = [(c[0] + share * a0 * math.cos(math.radians(t)), c[1] + share * a0 * math.sin(math.radians(t))) for t in range(30, 390, 60)]
        s.add('<path class="vox" d="M' + ' L'.join(f'{u:.1f} {v:.1f}' for u, v in p) + ' Z"/>')
    for a in (-30, 90, 210):                                                            # the walls run outward along these lines
        c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
        for r, body in ((30, '<path class="wire" d="M-20 0 H-4.5 M4.5 0 H20"/><path class="part" d="M-4.5 -9 V9 M4.5 -9 V9"/>'),
                        (57, '<path class="tie" d="M-20 0' + ''.join(' a5 6.5 0 0 1 10 0' for _ in range(4)) + '"/>')) if plain else \
                ((56, '<path class="wire" d="M-20 0 H-4.5 M4.5 0 H20"/><path class="part" d="M-4.5 -9 V9 M4.5 -9 V9"/>'),):
            s.add(f'<g transform="translate({x + r * c:.1f} {y + r * d:.1f}) rotate({a - 90})">{body}</g>')
    if not plain:
        ring(s, x, y, 33, 'tie', 4, 90)


def draw():
    s = Sheet(1240, 630)
    s.text(40, 52, 'The voxel circuit beside a grid of Josephson junctions', 't')
    s.text(40, 82, 'Nearly the same parts, with the coil in another place. And light is far from stopping, however the voxels are joined.', 'st')
    top = 126
    s.text(40, top, '1. Where the coil sits', 'th')
    for n, (plain, a, b, c) in enumerate(((True, 'Plain grid of junctions', 'Coil across each wall: neighbors', 'lock, and light is thrown back'), (False, 'Voxel circuit', 'Coil round each seam: neighbors', 'stay free, and light runs through'))):
        x = 152 + n * 262
        s.text(x, top + 36, a, 'tb', 'middle')
        trio(s, x, top + 188, plain)
        s.text(x, top + 312, b, 'ts', 'middle'); s.text(x, top + 333, c, 'ts', 'middle')
    y = top + 384
    s.add(f'<g transform="translate(66 {y-5})"><path class="wire" d="M-22 0 H-4.5 M4.5 0 H22"/><path class="part" d="M-4.5 -10 V10 M4.5 -10 V10"/></g>')
    s.text(98, y, 'Capacitor: the wall', 'ts')
    s.add(f'<path class="tie" d="M282 {y-3}' + ''.join(' a5 6.5 0 0 1 10 0' for _ in range(4)) + '"/>')
    s.text(332, y, 'Coil that repeats every flux unit', 'ts')
    s.text(40, y + 40, 'In a chip the coil across a wall is the junction itself. A 3D grid with', 'ts')
    s.text(40, y + 61, 'its coils round closed loops exists on paper only, as far as we found.', 'ts')
    # 2: how far
    x = 640
    s.add(f'<path class="sep" d="M{x-34} {top-18} V{y+66}"/>')
    s.text(x, top, '2. How far light is from stopping', 'th')
    s.text(x, top + 24, 'Coil energy of a ring over capacitor energy of a wall. Each step is ten times.', 'ts')
    x0, x1 = x + 152, x + 540
    X = lambda v: x0 + (x1 - x0) * (math.log10(v) + 1) / 4.
    y0, y1 = top + 84, top + 84 + 6 * 41
    for n, (_, k) in enumerate(ROWS):                                                   # each net has its own edge
        s.add(f'<rect class="dead" x="{x0}" y="{y0+n*41-20}" width="{X(R["nets"][k]["melt"])-x0:.1f}" height="39"/>')
    s.text((x0 + X(1.0)) / 2, y0 - 30, 'no light', 'tk', 'middle')
    s.text((X(1.0) + x1) / 2 + 30, y0 - 30, 'light runs', 'tk', 'middle')
    for v in (.1, 1, 10, 100, 1000):
        s.add(f'<path class="gr" d="M{X(v):.1f} {y0-22} V{y1-6}"/>')
        s.text(X(v), y1 + 14, f'{v:g}' if v < 1000 else '1,000', 'tk', 'middle')
    s.add(f'<path class="ax" d="M{x0} {y1-6} H{x1}"/>')
    for n, (name, k) in enumerate(ROWS):
        r = R['nets'][k]
        yy = y0 + n * 41
        s.text(x, yy + 5, name, 'tn')
        a, b = X(r['melt']), X(r['ours'])
        s.add(f'<path class="span" d="M{a:.1f} {yy} H{b:.1f}"/><path class="melt" d="M{a:.1f} {yy-8} L{a+8:.1f} {yy} L{a:.1f} {yy+8} L{a-8:.1f} {yy} Z"/><circle class="we" cx="{b:.1f}" cy="{yy}" r="7.5"/>')
        s.text((a + b) / 2, yy - 7, f'{r["times"]:.0f} times', 'tw', 'middle')
        s.text(a - 14, yy + 5, f'{r["melt"]:.1f}', 'tk', 'end'); s.text(b + 13, yy + 5, f'{r["ours"]:.0f}', 'tk')
    yy = y1 + 46
    s.add(f'<path class="melt" d="M{x+8} {yy-13} L{x+16} {yy-5} L{x+8} {yy+3} L{x} {yy-5} Z"/>')
    s.text(x + 26, yy, 'Field lines tie up, light stops', 'ts')
    s.add(f'<circle class="we" cx="{x+282}" cy="{yy-5}" r="7.5"/>')
    s.text(x + 298, yy, 'The vacuum’s 68 to 1 on that net', 'ts')
    yy += 40
    s.text(x, yy, 'What moves a voxel toward its edge?', 'tb')
    s.text(x, yy + 24, 'Gaps that open: twice as wide is four times nearer.', 'ts')
    s.text(x, yy + 46, 'A stretch: hardly. The level or the tide at a black hole: not at all.', 'ts')
    return s


if __name__ == '__main__':
    q = draw()
    Path(sys.argv[1]).write_text(f'<meta charset="utf-8"><body style="margin:0;background:#fff">{q.svg(STYLE, f"width={q.w} height={q.h}")}')
