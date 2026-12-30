"""Takes a copy of what other threads keep in their own folders before a build starts, so that nothing moves under a running build.
The sums read the copies in laws/. Set EE_TEMPLATE or HARDWARE_MAP to read another folder instead."""
import os, time
HERE = os.path.dirname(os.path.abspath(__file__))
FROM = {'ee-template': ('/mnt/project-files/ee-map/template', ['circuit_law.py', 'particles.tsv', 'unit_tests.tsv', 'lines.tsv', 'slots.tsv', 'README.md']),
        'hardware-map': ('/mnt/project-files/key-framings/hardware-map', ['cells.tsv', 'local-bulk.tsv', 'graded-by-readings/marks-by-reading.tsv', 'graded-by-readings/counts.tsv', 'measured/lines-as-measured.tsv'])}          # the copies stand side by side, without their folders
def read(src, names): return {f: open(os.path.join(src, f), 'rb').read() for f in names}
def take(tries=6):
    """read twice, a second apart, until both readings agree; then write what changed. Returns what changed"""
    moved = []
    for name, (src, names) in FROM.items():
        dst = os.path.join(HERE, 'laws', name); os.makedirs(dst, exist_ok=True)
        if not all(os.path.exists(os.path.join(src, f)) for f in names): continue                            # not there today: the last copy stands
        a = read(src, names)
        for _ in range(tries):
            time.sleep(1); b = read(src, names)
            if a == b: break
            a = b
        else: raise SystemExit('%s keeps changing; try again in a minute' % src)
        for f, text in a.items():
            p = os.path.join(dst, os.path.basename(f))
            if not os.path.exists(p) or open(p, 'rb').read() != text: open(p, 'wb').write(text); moved.append(name + '/' + os.path.basename(f))
    return moved
if __name__ == '__main__': print(take() or 'nothing changed')
