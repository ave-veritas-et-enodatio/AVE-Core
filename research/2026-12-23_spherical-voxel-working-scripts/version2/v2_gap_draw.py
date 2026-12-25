"""One picture for the gap (Q1948 to Q1959): what the rule "neighbors are opposite" does to a wall by itself, what it does together with
the vacuum's own noise, and how thick a voxel has to be for that. The numbers in the third panel are read from out/gap_rest.json."""
import math
import sys
from pathlib import Path
from v2_lib import load
sys.path.insert(0, str(Path(__file__).parent.parent / 'circuit'))
from ci_draw import Sheet                                                               # noqa: E402
from v2_draw import arrow                                                               # noqa: E402

R = load('gap_rest')
NEED = {k: R[n]['faintest_voxel_in_depths'] for k, n in (('all', 'all known matter, light, W, Z and gluons'), ('one', 'one electron and light'))}

STYLE = '''text{font-family:Arial,"Liberation Sans",sans-serif;fill:#10151d}.t{font-size:30px;font-weight:700}.st{font-size:17px;fill:#535e6c}.th{font-size:19px;font-weight:600}.ts{font-size:16px;fill:#535e6c;paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}.tk{font-size:15px;fill:#535e6c}
.tb{font-size:16px;font-weight:600;paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}.vox{fill:#e9eef5;stroke:#535e6c;stroke-width:1.4}.sg{font-size:34px;font-weight:600}.rule{fill:none;stroke:#b35c00;stroke-width:3.6}.rulehead{fill:#b35c00}.noise{fill:none;stroke:#1f6fb5;stroke-width:3.6}.noisehead{fill:#1f6fb5}
.ax{fill:none;stroke:#8a94a2;stroke-width:1.1}.gr{fill:none;stroke:#dfe4ea;stroke-width:1}.may{fill:#1f6fb5}.must{fill:#b35c00}.sep{fill:none;stroke:#cfd6de;stroke-width:1}'''


def faces(s, xm, y, gap, a, b, w=92, h=92):
    """two voxels face to face with a gap between them, their signs, and the middle of the gap at xm"""
    for x, sg in ((xm - gap / 2 - w, a), (xm + gap / 2, b)):
        s.add(f'<rect class="vox" x="{x:g}" y="{y:g}" width="{w}" height="{h}" rx="6"/>')
    s.text(xm - gap / 2 - w / 2, y + h / 2 + 12, a, 'sg', 'middle')
    s.text(xm + gap / 2 + w / 2, y + h / 2 + 12, b, 'sg', 'middle')


def push(s, xm, y, gap, way, cls, w=92, size=11, ln=40):
    """one arrow on each voxel: way +1 together, -1 apart"""
    for side in (-1, 1):
        c = xm + side * (gap / 2 + w / 2)
        d = -side * way * ln / 2
        arrow(s, c - d, y, c + d, y, cls, cls + 'head', size)


def draw():
    s = Sheet(1240, 590)
    s.text(40, 52, 'Can “neighbors are opposite” hold a wall’s gap open?', 't')
    s.text(40, 82, 'Not by itself. With the vacuum’s own noise it can, but only between voxels that no clean electron could live on.', 'st')
    top = 130
    # 1: the rule alone
    x = 40
    s.text(x, top, '1. The rule alone', 'th')
    for n, (a, b, way, w1) in enumerate((('+', '−', 1, 'Opposite: pulled shut'), ('+', '+', -1, 'Alike: pushed apart'))):
        y = top + 42 + n * 178
        g = (14, 40)[n]
        faces(s, x + 145, y, g, a, b)
        push(s, x + 145, y + 110, g, way, 'rule')
        s.text(x + 145, y + 142, w1, 'ts', 'middle')
    # 2: with the noise
    x = 400
    s.add(f'<path class="sep" d="M{x-36} {top-18} V{top+398}"/>')
    s.text(x, top, '2. The rule and the vacuum’s noise', 'th')
    for n, (a, b, way, w1, g) in enumerate((('+', '−', 1, 'Opposite: rests at a narrow gap', 20), ('+', '+', -1, 'Alike: rests at 1.7 to 5 times that gap', 56))):
        y = top + 42 + n * 178
        faces(s, x + 160, y, g, a, b)
        push(s, x + 160, y + 105, g, way, 'rule')
        push(s, x + 160, y + 119, g, -way, 'noise')
        s.text(x + 160, y + 146, w1, 'ts', 'middle')
    # 3: what it takes
    x = 800
    s.add(f'<path class="sep" d="M{x-36} {top-18} V{top+398}"/>')
    s.text(x, top, '3. How thick a voxel must be', 'th')
    s.text(x, top + 24, 'in skin depths of the electron’s wave', 'ts')
    x0, x1 = x, x + 390
    X = lambda v: x0 + (x1 - x0) * (math.log10(v) + 1) / 3.3
    ya = top + 372
    for v in (.1, 1, 10, 100):
        s.add(f'<path class="gr" d="M{X(v):.1f} {top+48} V{ya}"/>')
        s.text(X(v), ya + 21, f'{v:g}', 'tk', 'middle')
    s.add(f'<path class="ax" d="M{x0} {ya} H{x1}"/>')
    rows = [('A clean electron allows', .1, 1., 'may', None, 'up to about 1'),
            ('The gap needs, with all known waves', NEED['all']['any'], 200, 'must', NEED['all']['thin'], None),
            ('The gap needs, with the electron and light alone', NEED['one']['any'], 200, 'must', NEED['one']['thin'], None)]
    for n, (name, a, b, cls, thin, words) in enumerate(rows):
        y = top + 78 + n * 102
        s.text(x0, y, name, 'tb')
        s.add(f'<rect class="{cls}" x="{X(a):.1f}" y="{y+14}" width="{X(b)-X(a):.1f}" height="16" rx="4"/>')
        if thin:
            s.text(X(a) - 8, y + 28, f'{a:.0f} or more', 'ts', 'end')
            s.text(x0, y + 52, f'{thin:.0f} or more if the gaps are thin', 'ts')
        else:
            s.text(X(b) + 8, y + 28, words, 'ts')
    y = 566
    for xx, cls, w in ((40, 'rule', 'The rule “neighbors are opposite”'), (330, 'noise', 'The vacuum’s noise: the electron’s filled waves and light')):
        arrow(s, xx, y - 5, xx + 34, y - 5, cls, cls + 'head', 11)
        s.text(xx + 44, y, w, 'ts')
    return s


if __name__ == '__main__':
    q = draw()
    Path(sys.argv[1]).write_text(f'<meta charset="utf-8"><body style="margin:0;background:#fff">{q.svg(STYLE, f"width={q.w} height={q.h}")}')
