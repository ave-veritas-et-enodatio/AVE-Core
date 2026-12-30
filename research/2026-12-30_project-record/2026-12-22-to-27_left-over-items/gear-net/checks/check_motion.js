// The page's engine against the second program, check_motion.py: same net, same four actions, energies side by side.
const { execFileSync } = require('child_process'), path = require('path'), { strip, hands } = require('../page/gears.js');
const LONG = { 6: 7.5, 8: 9, 10: 11, 12: 12 }, INSET = { 6: 1, 8: 2, 10: 2, 12: 3 };
const truth = JSON.parse(execFileSync('python3', [path.join(__dirname, 'check_motion.py')], { encoding: 'utf8' }));
let worst = 0;
for (const t of truth) {
  const n = strip(5, t.cols), c = t.cols / 2, row = []; for (let k = INSET[t.cols]; k < t.cols - INSET[t.cols]; k++) row.push(n.voxel(2, k));
  if (t.action === 'wobble') hands.wobble(n, 1.2, LONG[t.cols]); else if (t.action === 'pair') hands.charge(n, row, 2, 24); else hands.turn(n, n.wall(n.voxel(2, c - 1), n.voxel(2, c)), t.action === 'fast' ? 3 : 30, 1e9);
  for (let k = 0; k < Math.round(t.until / .01); k++) n.step(.01);
  const b = n.books(), off = ['put', 'back', 'out', 'turning', 'strain'].map(k => Math.abs(b[k] - t[k])); worst = Math.max(worst, ...off);
  console.log(`${String(t.cols).padStart(2)} columns, ${t.action.padEnd(6)} at time ${String(t.until).padEnd(4)}`, ['put', 'back', 'out', 'turning', 'strain'].map(k => `${k} ${b[k].toFixed(4)} | ${t[k].toFixed(4)}`).join('   '), `  slips ${n.slips.length} | ${t.slips}`, t.plus === undefined ? '' : `  charge ${n.charge(row[0]).toFixed(4)} | ${t.plus.toFixed(4)}`, `  gap ${b.gap.toExponential(0)} | ${t.gap.toExponential(0)}`);
}
console.log('page | second program. Largest difference in any energy:', worst.toFixed(5));
