// Runs the numbers part of moving_picture.html against sums worked by mp_moving_check.py, which calls this.
// All fields in thousandths of one charge. Light and the electron as the page draws them.
const fs = require('fs'), path = require('path');
const page = fs.readFileSync(path.join(__dirname, 'moving_picture.html'), 'utf8');
const Core = new Function(page.match(/<script id="core">([\s\S]*?)<\/script>/)[1] + '; return Core;')();
const truth = JSON.parse(fs.readFileSync(0, 'utf8')), U = Core.U;
const top = a => Math.max(...a.map(Math.abs));
let seed = 7; const rand = () => (seed = seed * 48271 % 2147483647) / 2147483647;   // the same numbers every time

console.log('ELECTRON, RUNNING');
console.log(`  net, page against direct sum: ${top(truth.net.map(([j, x, Y, Z, q]) => 1e3 * (Core.cloud(j, x, Y, Z) - q))).toFixed(4)} at most, largest value ${top(truth.net.map(r => 1e3 * r[4])).toFixed(1)}`);
console.log(`  smooth, page against direct sum: ${top(truth.smooth.flatMap(([x, y, z, ...e]) => Core.smoothCloud(x, y, z).map((v, i) => 1e3 * (v - e[i])))).toExponential(1)} at most`);

console.log("LIGHT: does the net's side keep the net's law f'' = 3/4 (f(x+2U) - 2 f(x) + f(x-2U))?");
for (const hops of [5, 6, 8, 16, 24]) {
  const L = Core.light(hops, 11), e = 1e-3; let law = 0, edge = 0;
  for (let i = 0; i < 400; i++) {
    const x = rand() * 22 - 11, t = rand() * 30 - 5, f = (dx, dt) => L.net(x + dx, t + dt);
    law = Math.max(law, Math.abs((f(0, e) - 2 * f(0, 0) + f(0, -e)) / e / e - .75 * (f(2 * U, 0) - 2 * f(0, 0) + f(-2 * U, 0))));
    edge = Math.max(edge, Math.abs(L.net(x, 0) - L.smooth(x, 0)));
  }
  console.log(`  ${hops} hops to a wave: kept to ${law.toExponential(0)} | the two sides at the left edge differ by ${(100 * edge).toFixed(1)} per cent of the peak at most | on the net the pulse is ${(100 * L.lag).toFixed(2)} per cent slow and the crest ${(100 * L.crest).toFixed(2)}`);
}

console.log('ONE VOXEL READ, light of 16 hops and the electron together');
const beam = Core.light(16, 11), st = { light: true, electron: true, look: null, xe: -.7, f: Xm => beam.net(Xm * U, 9) };
const voxels = []; for (let X = -19; X <= 19; X++) for (let Y = -9; Y <= 9; Y++) if ((X & 1) === (Y & 1)) voxels.push({ X, Y, ...Core.site(X, Y) });
let charge = 0, own = 0, both = 0, peak = 0;
for (const v of voxels) if (Math.abs(v.X) <= 14 && Math.abs(v.Y - 1) <= 8) {
  const r = Core.read(v.X, v.Y, st), p = [v.X * U + .7, (v.Y - Core.YC) * U, v.Z * U], e = Core.smoothCloud(...p); e[1] += Core.LIGHT * beam.net(v.X * U, 9);
  charge = Math.max(charge, Math.abs(r.charge + Core.chance(...p))); peak = Math.max(peak, Math.hypot(...e));
  own = Math.max(own, Math.hypot(...r.own.map((a, i) => a - e[i]))); both = Math.max(both, Math.hypot(...r.both.map((a, i) => a - e[i])));
}
console.log(`  charge from four ports against the odds: ${(1e3 * charge).toFixed(4)} at most | field off by ${(100 * own / peak).toFixed(1)} per cent of the peak at most from its own four ports, ${(100 * both / peak).toFixed(1)} with its neighbors`);

console.log('A LOOK: one whole charge on one voxel');
for (const [X, Y] of [[1, 1], [2, 0], [4, 2], [-3, 1]]) {
  const look = { X, Y, kind: Core.site(X, Y).kind }, s = { ...st, light: false, look }, r = Core.read(X, Y, s);
  const rest = top(voxels.filter(v => Math.abs(v.X) <= 9 && Math.abs(v.Y) <= 7 && !(v.X === X && v.Y === Y)).map(v => 1e3 * Core.read(v.X, v.Y, s).charge));
  console.log(`  voxel ${look.kind} at ${X}, ${Y}: ports ${r.out.map(a => (1e3 * a).toFixed(1)).join(' ')} | charge ${(1e3 * r.charge).toFixed(2)} | any other voxel ${rest.toFixed(3)} at most`);
}

const odds = Core.odds(voxels, -.7, 10), all = odds.reduce((a, b) => a + b, 0), N = 200000, tries = new Array(voxels.length).fill(0);
for (let i = 0; i < N; i++) tries[Core.find(odds, rand())]++;
let chi = 0, n = 0; odds.forEach((o, i) => { const want = N * o / all; if (want > 5) { chi += (tries[i] - want) ** 2 / want; n++; } });
let bars = 0; const high = U / (Core.SIGMA * Math.sqrt(2 * Math.PI));
for (let X = -12; X <= 10; X++) {
  const got = voxels.reduce((s, v, i) => s + (v.X === X ? odds[i] : 0), 0) / all, want = high * Math.exp(-((X * U + .7) ** 2) / (2 * Core.SIGMA ** 2));
  bars = Math.max(bars, Math.abs(got - want) / high);
}
console.log(`MANY LOOKS: ${N} tries on ${n} voxels, chi-square ${(chi / (n - 1)).toFixed(2)} for each degree of freedom | the bars they pile up to stay within ${(100 * bars).toFixed(1)} per cent of the peak of the smooth curve`);
