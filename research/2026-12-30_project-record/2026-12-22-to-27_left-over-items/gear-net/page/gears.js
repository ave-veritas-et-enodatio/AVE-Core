'use strict';
/* The coupled-rotor equations behind the page. Nothing in this file draws.

   A ROTOR is a wall between two voxels. Its speed stands for the wall's voltage, its inertia J for the wall's capacitance.
   A SEAM is where three walls meet. It is a differential with three shafts: it holds the SUM of the three angles.
     energy  = T (1 - cos sum)        torque on each of the three shafts = -T sin(sum)
   Equation of motion of a wall:  J angle'' = -T sin(sum at one end) - T sin(sum at the other end) - load * angle' + hand

   Units: T = 1 (pull-out torque of a seam) and J = 1, so time runs in units of sqrt(J/T) and energy in units of T times one radian.

   TO SWAP THE ROTOR: write another object with the members of `dial` below and hand it to `new Net(type, ...)`.
   A ball, for instance, would keep a unit quaternion as its state and a 3-vector as its spin, and its seam() would hold the
   ordered PRODUCT of the three turns in place of the sum. The net, the loads and the ledger stay as they are. The hands at the
   end of this file and rotor() in app.js, which draws one, work in plain angles and would need a version for the new state. */

const dial = {
  name: 'dial',
  rest: () => 0,                         // state of a rotor that has not turned
  none: () => 0,                         // no spin, no torque
  turned: (a, w, dt) => a + w * dt,      // state after spinning at w for dt
  between: (a0, a1) => a1 - a0,          // the turn that leads from a0 to a1
  plus: (w, q, s) => w + q * s,          // spin w plus s times q
  dot: (q, w) => q * w,                  // torque times turn = work
  // what a seam does to its three rotors: energy, torque on each (all three the same), and how far the sum is off
  seam: (a, b, c) => { const s = a + b + c, q = -Math.sin(s); return { energy: 1 - Math.cos(s), qa: q, qb: q, qc: q, sum: s } }
};

class Net {
  constructor(type, rotors, seams) {
    this.type = type; this.rotors = rotors; this.seams = seams; this.time = 0; this.hands = []; this.slips = [];
    for (const r of rotors) Object.assign(r, { a: type.rest(), w: type.none(), q: type.none(), J: r.J ?? 1, load: r.load ?? 0, held: !!r.held, hand: null, push: null });
    for (const s of seams) Object.assign(s, { sum: 0, energy: 0, count: 0 });
    this.clearLedger(); this.pull();
  }
  clearLedger() { const e = this.energy(); this.ledger = { put: 0, back: 0, out: 0, start: e.turning + e.strain } }
  pull() {                               // torque of every seam on its three walls
    const t = this.type, R = this.rotors;
    for (const r of R) r.q = t.none();
    for (const s of this.seams) {
      const [i, j, k] = s.of, f = t.seam(R[i].a, R[j].a, R[k].a);
      R[i].q = t.plus(R[i].q, f.qa, 1); R[j].q = t.plus(R[j].q, f.qb, 1); R[k].q = t.plus(R[k].q, f.qc, 1);
      s.sum = f.sum; s.energy = f.energy;
      const n = Math.round(f.sum / (2 * Math.PI));
      if (n !== s.count) { this.slips.push({ seam: s, by: n - s.count, time: this.time }); s.count = n }
    }
  }
  energy() {
    let turning = 0, strain = 0;
    for (const r of this.rotors) if (!r.held || r.hand) turning += r.J * this.type.dot(r.w, r.w) / 2;
    for (const s of this.seams) strain += s.energy;
    return { turning, strain };
  }
  /* A hand is { of:[rotor numbers], until:time, move(n,t) -> state } when it sets the angle,
     or { of, until, push(n,t) -> torque } when it sets the torque. n counts along `of`.
     A hand that sets the angle can turn a clamped rotor too; the clamp takes over again when the hand is gone. */
  addHand(h) { h.from = this.time; this.hands.push(h); return h }
  drop(r) {                              // a load takes speed off a rotor for half a step; what it takes is counted as out
    if (!r.load || r.held || r.hand) return;
    const e0 = this.type.dot(r.w, r.w), f = Math.exp(-r.load * this.dt / (2 * r.J));
    r.w = this.type.plus(this.type.none(), r.w, f); this.ledger.out += r.J * (e0 - this.type.dot(r.w, r.w)) / 2;
  }
  step(dt) {
    const t = this.type, R = this.rotors, L = this.ledger, t0 = this.time, t1 = t0 + dt; this.dt = dt; let work = 0;
    for (const r of R) { r.hand = null; r.push = null }
    this.hands = this.hands.filter(h => t0 < h.from + h.until - 1e-9);
    for (const h of this.hands) h.of.forEach((i, n) => { if (h.move) { R[i].hand = h; R[i].n = n } else R[i].push = h.push(n, t0 + dt / 2 - h.from) });
    for (const r of R) this.drop(r);
    for (const r of R) {
      if (r.held && !r.hand) { r.w = t.none(); continue }
      if (r.hand) {
        const s = t1 - r.hand.from, a = r.hand.move(r.n, s); r.d = t.between(r.a, a); r.q0 = r.q; r.w0 = r.w; r.a = a;
        r.w = t.plus(t.none(), t.between(r.hand.move(r.n, s - dt / 2), r.hand.move(r.n, s + dt / 2)), 1 / dt);
      } else {
        r.w = t.plus(r.w, r.q, dt / (2 * r.J)); if (r.push !== null) r.w = t.plus(r.w, r.push, dt / (2 * r.J));
        if (r.push !== null) work += t.dot(r.push, r.w) * dt;
        r.a = t.turned(r.a, r.w, dt);
      }
    }
    this.time = t1; this.pull();
    for (const r of R) {
      if (r.held && !r.hand) continue;
      if (r.hand) work += r.J * (t.dot(r.w, r.w) - t.dot(r.w0, r.w0)) / 2 - (t.dot(r.q0, r.d) + t.dot(r.q, r.d)) / 2;
      else { r.w = t.plus(r.w, r.q, dt / (2 * r.J)); if (r.push !== null) r.w = t.plus(r.w, r.push, dt / (2 * r.J)); this.drop(r) }
    }
    if (work > 0) L.put += work; else L.back -= work;
  }
  books() {                              // in = stored + given back + out + gap
    const e = this.energy(), L = this.ledger;
    return { put: L.put + L.start, turning: e.turning, strain: e.strain, back: L.back, out: L.out, gap: L.put + L.start - e.turning - e.strain - L.back - L.out };
  }
}

/* A flat cut through foam: rows of six-sided voxels. Every wall between two voxels gets a rotor, every place where three voxels
   meet gets a seam. Lengths are in voxels. Each wall is counted from one voxel to the other in the direction that makes every
   seam a plain sum; `out` says whether the leftover angle of a seam is flux toward the reader (+1) or away (-1). */
function flatFoam(rows, cols) {
  const H = Math.sqrt(3) / 2, voxels = [], at = {}, rotors = [], seams = [], wall = {};
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols - r % 2; c++) { at[r + ',' + c] = voxels.length; voxels.push({ x: c + (r % 2) / 2, y: r * H, r, c }) }
  const v = (r, c) => at[r + ',' + c], link = (i, j, kind) => {
    const A = voxels[i], B = voxels[j]; wall[Math.min(i, j) + '-' + Math.max(i, j)] = rotors.length;
    rotors.push({ from: i, to: j, kind, x: (A.x + B.x) / 2, y: (A.y + B.y) / 2, tilt: Math.atan2(B.y - A.y, B.x - A.x) });
  };
  for (const [n, A] of voxels.entries()) {
    const right = v(A.r, A.c + 1), dl = v(A.r + 1, A.c - 1 + A.r % 2), dr = v(A.r + 1, A.c + A.r % 2);
    if (right !== undefined) link(n, right, 'level');
    if (dl !== undefined) link(n, dl, 'left');
    if (dr !== undefined) link(dr, n, 'right');
  }
  const of = (i, j) => wall[Math.min(i, j) + '-' + Math.max(i, j)];
  for (const [n, A] of voxels.entries()) {
    const right = v(A.r, A.c + 1); if (right === undefined) continue;
    for (const [apex, out] of [[v(A.r + 1, A.c + A.r % 2), -1], [v(A.r - 1, A.c + A.r % 2), 1]]) if (apex !== undefined) {
      const C = voxels[apex];
      seams.push({ of: [of(n, right), of(right, apex), of(apex, n)], out, x: A.x + .5, y: (2 * A.y + C.y) / 3 });
    }
  }
  for (const s of seams) for (const i of s.of) (rotors[i].seams ??= []).push(s);
  const last = rows - 1;
  rotors.forEach(r => {
    const A = voxels[r.from], B = voxels[r.to];
    r.rail = r.kind === 'level' && (A.r === 0 || A.r === last);                       // top and bottom edge
    r.end = r.kind !== 'level' && r.seams.length < 2 ? (r.x < cols / 2 - .5 ? 'left' : 'right') : null;   // the two open ends
  });
  return { voxels, rotors, seams, wall: of, voxel: v, width: cols - 1, height: last * H };
}

/* The strip on the page. Top and bottom walls are clamped, like the two conductors of a line. The end walls count half and carry
   the net's own impedance sqrt(T J) = 1 as a load, are left free, or are clamped. */
function strip(rows, cols, ends = 'load', type = dial) {
  const f = flatFoam(rows, cols);
  for (const r of f.rotors) { r.held = r.rail; if (r.end) r.J = .5 }
  const net = new Net(type, f.rotors, f.seams);
  Object.assign(net, { voxels: f.voxels, wall: f.wall, voxel: f.voxel, width: f.width, height: f.height });
  net.ends = kind => { for (const r of net.rotors) if (r.end) { r.load = kind === 'load' ? 1 : 0; r.held = kind === 'clamped' } };
  net.ends(ends);
  net.charge = n => net.rotors.reduce((q, r) => q + (r.held && !r.hand ? 0 : (r.from === n) * r.J * r.w - (r.to === n) * r.J * r.w), 0);
  return net;
}

/* What a hand can do to the strip. */
const hands = {
  // turn all walls of the left end out and back once: a plane wobble sets off to the right
  wobble(net, size = .9, time = 12) {
    const of = net.rotors.flatMap((r, i) => r.end === 'left' ? [i] : []), sign = of.map(i => net.rotors[i].kind === 'left' ? 1 : -1);
    const a0 = of.map(i => net.rotors[i].a);
    return net.addHand({ of, until: time, move: (n, t) => a0[n] + sign[n] * size * (t <= 0 || t >= time ? 0 : Math.sin(Math.PI * t / time) ** 2) });
  },
  // turn one wall by a whole turn in the given time, then hold it for a while
  turn(net, i, time, hold = 0, turns = 1) {
    const a0 = net.rotors[i].a, s = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * u * (10 - 15 * u + 6 * u * u);
    return net.addHand({ of: [i], until: time + hold, move: (n, t) => a0 + turns * 2 * Math.PI * s(t / time) });
  },
  // push along a row of walls: leaves plus on the first voxel and minus on the last
  charge(net, path, size = 1, time = 24) {
    const of = [], sign = []; for (let k = 1; k < path.length; k++) { const i = net.wall(path[k - 1], path[k]); of.push(i); sign.push(net.rotors[i].from === path[k - 1] ? 1 : -1) }
    return net.addHand({ of, until: time, push: (n, t) => sign[n] * size * 2 / time * Math.sin(Math.PI * t / time) ** 2 });
  }
};

if (typeof module !== 'undefined') module.exports = { dial, Net, flatFoam, strip, hands };
