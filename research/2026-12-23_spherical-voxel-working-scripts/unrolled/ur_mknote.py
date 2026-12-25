"""Fills the result note from the frozen test note (the lines, word for word) and the verdicts below."""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(sys.argv[1])
pre = glob.glob(ROOT + '/research/2026-12-25_one-voxel-port-in-the-language-of-a-drive*_prereg.md')[0]
txt = open(pre).read()
lines = dict(re.findall(r'^- (Q22\d\d): "(.*)"$', txt, flags=re.M))
assert len(lines) == 18, len(lines)
now = subprocess.run(['date', '-u', '+%H:%MZ'], capture_output=True, text=True).stdout.strip()

V = {
 'Q2200': '**Holds** (*identity*). In 1,000 cases the scalar part is nought, while the zero part runs up to 3.0 for currents of size one.',
 'Q2201': '**Holds** (*identity*), to $10^{-15}$. Three ports have room for a sum and two directions only. With 6, 8 and 12 ports 2, 4 and 8 numbers are left over.',
 'Q2202': '**Holds** (*identity*), to $3\\times10^{-15}$ in 1,000 cases. The half-angle number is $-1$ after one turn and $+1$ after two. Turns by 40 and 109 degrees about two ports\' axes miss each other by 0.53, depending on which comes first.',
 'Q2203': '**Holds** (*identity*). Seven changes keep the strength: three turns from the left, three from the right, and one phase for all. The tie lets four of them through: the three from the left, and from the right the one about $k$.',
 'Q2204': '**Holds** (*identity*), for 500 random spins, directions and speeds up to $0.9999c$, to $4\\times10^{-15}$. The two strengths are $E+pc$ and $E-pc$, and their product is $(mc^2)^2$.',
 'Q2205': '**Holds** (*identity*). Slip and boost differ by $5\\times10^{-7}$ at a thousandth of light\'s speed, by 0.0055 at a tenth, and by 0.4 at $0.6c$. What back EMF leaves out goes with the square of the speed.',
 'Q2206': '**Holds** (*identity*).',
 'Q2207': '**Holds.** One table to $2\\times10^{-15}$, with the angle of the tie equal to twice the rotor\'s. With a saliency of 1 per cent the forward field has become a backward one after 50 cycles, all but 4 parts in $10^{11}$ of its power, by an ordinary solver. With a round rotor nothing turns.',
 'Q2208': '**Holds** (*identity*). Straight-polarized light that runs up has $V-Z_0I$ nought and equal parts in $E\\pm IcB$. Circular light has one of those two nought as well.',
 'Q2209': '**Holds** (*identity*).',
 'Q2210': '**Holds** (*identity*).',
 'Q2211': '**Holds** (*identity*), in 1,000 cases to $7\\times10^{-15}$.',
 'Q2212': '**Holds,** much closer than asked. At one radian a voxel speed and weight both come out at 0.8509 of what they were, as the rule says, to $10^{-7}$. For voxels of one size and ties of $\\pm M$ radians the factor is $M/\\sinh M$.',
 'Q2213': '**Holds,** to $10^{-15}$. Leave out the star, or put the charge\'s phase on the left, and it misses by 60 to 120 per cent.',
 'Q2214': '**Fails in one clause.** It is the voxel of section 9HA to rounding. Half the distance of its levels follows Q2213 to 0.72 per cent at a miss of 0.01 and to 0.21 at 0.003; one level by itself is up to 1.4 and 0.43 per cent off. An even potential only shifts the levels, to $10^{-15}$. On 46,656 wave numbers there is one electron and no twin; beyond $kd=0.3$ the nearest level is at $0.092/\\tau$, on the electron\'s own slope. **The share at the port fails as worded:** it is right to 0.6 per cent at $0.6c$, but 2.2 per cent off at $0.9c$ and 18 at $0.99c$, with a miss of 0.002. Waves ten times as long make that ten times smaller. I had left out that it takes long waves, the longer the faster the electron. The reason is in section 6.',
 'Q2215': '**Holds.** Long waves are right to $7\\times10^{-5}$. At 41 places on the line found by head the level is nought to $10^{-15}$. The nearest is at $kd=2.34$. *On the branch already:* section 9UB adds a tie at each contact against such waves.',
 'Q2216': '**Holds,** as far as the arithmetic can tell. Shares 0.8006 and 0.1994; power in less energy stored $5\\times10^{-15}$; in the tie 0.799 and in the motion 0.451 of a rest energy, where the slow limit says 0.8 and 0.45. The chance to lose step at 0.3, 0.5, 1 and 2 times $1.32\\times10^{18}$ V/m is $2.83\\times10^{-5}$, 0.00187, 0.0432 and 0.208, each within 0.003 per cent of the rule. At a tenth and a hundredth the chance lies under the rounding.',
 'Q2217': '**Holds** (*identity*).',
}
assert set(V) == set(lines)
body = open(ROOT + '/research/2026-12-23_spherical-voxel-working-scripts/unrolled/ur_note_template.txt').read()
frozen = '\n'.join(f'- Frozen ({q}): "{lines[q]}" {V[q]}' for q in sorted(lines))
body = body.replace('@@FROZEN@@', frozen).replace('@@TIME@@', now).replace('@@PRE@@', 'research/' + pre.split('/research/')[1])
commit = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%h', '--', pre], capture_output=True, text=True).stdout.strip()
assert commit
body = body.replace('@@COMMIT@@', commit)
pre2 = glob.glob(ROOT + '/research/2026-12-25_is-an-electrons-speed-a-power-factor*_prereg.md')[0]
commit2 = subprocess.run(['git', '-C', ROOT, 'log', '--diff-filter=A', '-1', '--format=%h', '--', pre2], capture_output=True, text=True).stdout.strip()
assert commit2
body = body.replace('@@PRE2@@', 'research/' + pre2.split('/research/')[1]).replace('@@COMMIT2@@', commit2)
assert '@@' not in body
name = '2026-12-25_one-voxel-port-holds-two-motors-unrolled-into-lines-their-saliency-is-the-electrons-weight-speed-is-an-ideal-transformer-between-out-and-in-and-clarkes-zero-part-is-the-scalar-only-with-four-ports_result.md'
open(ROOT + '/research/' + name, 'w').write(body)
print(name, len(body))
