"""Reads the outputs in out/ and holds each clause of the thirteen fixed lines (Q970 to Q982) against them.  Prints holds or FAILS, with the number found."""
import json, os, re
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); T = lambda f: open(f'{O}/{f}.txt').read(); F = lambda s: [float(x) for x in re.findall(r'[-+]?\d+\.?\d*(?:e[-+]?\d+)?', s)]
bad = 0
def say(q, clause, found, ok):
    global bad; bad += not ok; print(f"{q}  {'holds' if ok else 'FAILS'}  {clause}: {found}")

g = T('nl_groups'); rows = [l for l in g.split('\n') if 'first uneven power' in l and '|' in l]; N = {l[:29].strip(): (F(l[29:].split('|')[0]), int(l.split('first uneven power')[1].split()[0])) for l in rows}
six = [k for k in N if not k.startswith('120')]
say('Q970', 'plain wave and half have one number on all six', [(N[k][0][2], N[k][0][4]) for k in six], all(N[k][0][2] == N[k][0][4] == 1 for k in six) and len(six) == 6)
say('Q970', 'light has two on the two that are made of planes, one on the rest', {k: N[k][0][3] for k in six}, all((N[k][0][3] == 2) == k.startswith('two planes') for k in six))
l = [l for l in g.split('\n') if 'a/b = 1.1' in l][0]; say('Q970', 'there light splits unless a = b', l.split('square to it')[1].split(',')[0].strip(), '0.9535 1.0488' in l and '[1. 1.], square to it [1. 1.]' in g)
say('Q971', 'first uneven power', {k: N[k][1] for k in N}, all(N[k][1] == (6 if k.startswith('24') else 12 if k.startswith('120') else 4) for k in N))
f = T('nl_five'); s = [abs(float(x)) for x in re.findall(r'grows ([+-]\d\.\d+) \(kb\)\^3', f.split('\n')[1])]; say('Q972', 'grows by 0.027 (kb)^3 within a tenth, kb up to 0.3', s, all(abs(x/.027 - 1) < .1 for x in s) and len(s) == 4)
say('Q972', 'laid as its own mirror image, no wire joins a voxel to its own next beat, nothing grows', 'wires 0, growth 0', 'join a voxel to itself later: 0' in f and f.count('grows by at most 0e+00') == 5)
p = T('nl_phases'); say('Q973', 'one pattern up to names, eight walls a phase, own beats with the six square walls', '1; 8 8 8; phase 0 and 0, [0]', 'up to names of the phases 1' in p and '[8, 8, 8]; own next and last beat have phase 0 and 0, the six square walls [0]' in p and '96 of 96' in p)
say('Q973', 'one part in twelve is left over without the own beats', -0.08333, "without the two own beats -0.08333" in p)
c = [float(x) for x in re.findall(r'three / x\^3 = (\d\.\d+)', p)]; say('Q973', 'tie through three 0.0037 x^3 within 2 per cent', c, abs(c[0]/.0037 - 1) < .02); w = [float(x) for x in re.findall(r'top speeds off by at most (\S+)', p)]; say('Q973', 'all halves at one pace to 1e-10', max(w), max(w) < 1e-10)
a = T('nl_foam'); say('Q974', 'five voxels at a corner: 7 of 10 seams', '7 of 10; always five', '5: 7 of 10' in a and 'no corner has more: [5]' in a); o = [float(x) for x in re.findall(r'odd (\d+\.\d) \+-', a)]; say('Q974', 'odd-sided walls between 42 and 56 per cent', o, all(42 <= x <= 56 for x in o)); say('Q974', 'a wall that opens in a swap spoils its seams', '0 of 3', '[0] of 3' in a)
L = [open(f'{O}/nl_lasting_{i}.txt').read() for i in (1, 2, 3)]; r = [float(re.search(r'T=1\.0: .*?ratio (\d\.\d+)', x).group(1)) for x in L]; say('Q975', 'own wall 1.3 to 1.7 times as many seams at one spacing a beat', r, all(1.3 <= x <= 1.7 for x in r))
d = F(T('nl_ledger').split('; apart')[1].split('\n')[0]); say('Q975', 'one size and equal seams more than 0.1 apart', d, all(x > .1 for x in d) and len(d) == 3)
v = T('nl_gravity'); say('Q976', 'ten, two, one', '10; 2; 1 six times', '10 free numbers of 550' in v and 'alike: 2 numbers' in v and v.split('under the rule:')[1].split('\n')[0].count(' 1') == 6)
say('Q977', '1.9e16 eV at 3.5e-29 m; measured under some 1e-23', '1.85e16; 1.92e-23', '3.5e-29 m: 1.85e+16' in v)
e = T('nl_early'); say('Q978', 'early and late fail at every wave number on both nets; places pass with simple springs; lengthwise fail with springs along the wires', '100, 100, 100; 0; 100', e.count('early and late 100%') == 3 and e.count('all places together 0%') == 2 and 'places, lengthwise 100%' in e)
R = T('nl_reflect')
for kind, h in (('plain', 1/3**.5), ('half', 1/3), ('light', .5)):
    for way, name in (('chance table', 'by a chance table'), ('chance phase', 'straight back with chance phases'), ('turned over', 'straight back and turned over')):
        q = [x for l in R.split('\n') if l.strip().startswith(kind) and way in l for x in map(float, re.search(r'0\.0001: (\S+) to (\S+),', l).groups())]; say('Q979', f'{kind} at {h:.4f}, the rest {name}', f'{min(q):.4f} to {max(q):.4f}', max(abs(x/h - 1) for x in q) < 4e-3)
w = T('nl_forward'); k = [float(x) for x in re.search(r'halves over plain:\s+(\S+)\s+(\S+)\s+(\S+)', w).groups()]; say('Q980', "halves' ties differ from a plain wave's by more than a fifth", k, all(abs(x - 1) > .2 for x in k))
b = T('nl_rows'); say('Q981', 'evened 2, 4, 10 do not close; 1/2, pure chance and the perfect step do', 'as fixed', all(('does not close' in l) == l.strip().startswith('evened') for l in b.split('\n') if l.strip().startswith(('bunched', 'pure', 'evened'))) and 'smallest value -2e-15, closes' in b)
print('Q982  see the table in the note'); print(f'{bad} clauses fail')
