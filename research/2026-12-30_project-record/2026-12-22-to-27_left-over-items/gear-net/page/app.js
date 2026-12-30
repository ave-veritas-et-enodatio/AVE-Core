'use strict';
/* Draws the three figures of the page and wires the controls. The physics of figure 1 is in gears.js. */
{
const $ = id => document.getElementById(id), TAU = 2 * Math.PI, DEG = 180 / Math.PI, H = Math.sqrt(3) / 2;
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const num = (x, n = 2) => (Math.abs(x) < .5 * 10 ** -n ? 0 : x).toFixed(n).replace('-', '−');

/* ---------- things all figures share ---------- */
const NAMES = ['bg', 'cell', 'cellon', 'pale', 'red', 'rim', 'shaft', 'dull', 'dullred', 'flux', 'onflux', 'mark', 'ink', 'soft', 'line', 'strain'];
const inks = host => {                              // the colors of the band a canvas sits in, as the theme has them now
  const probe = host.parentNode.appendChild(document.createElement('i')), out = {};
  for (const n of NAMES) { probe.style.color = `var(--${n})`; out[n] = getComputedStyle(probe).color }
  probe.remove(); return out;
};
const stages = [];
const stage = (canvas, tall, draw, before) => {     // a canvas that follows its width, the pixel density and the theme
  const s = { canvas, g: canvas.getContext('2d'), w: 0, h: 0 };
  s.fit = force => {
    const w = canvas.clientWidth; if (!w) return;
    before?.(w); const h = Math.round(tall(w)), k = Math.min(devicePixelRatio || 1, 2.5);
    if (!force && w === s.w && h === s.h) return;
    canvas.style.height = h + 'px'; canvas.width = Math.round(w * k); canvas.height = Math.round(h * k);
    s.g.setTransform(k, 0, 0, k, 0, 0); s.w = w; s.h = h; s.c = inks(canvas); s.draw();
  };
  s.draw = () => { if (s.w) { s.g.clearRect(0, 0, s.w, s.h); draw(s.g, s.c, s.w, s.h) } };
  stages.push(s); s.watch = new ResizeObserver(() => s.fit()); s.watch.observe(canvas);
  return s;
};
const repaint = () => stages.forEach(s => s.fit(true));
const themeWatch = new MutationObserver(repaint); themeWatch.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', repaint);
document.fonts?.ready.then(repaint);

const font = (g, size, weight = 500) => { g.font = `${weight} ${size}px Barlow, "Helvetica Neue", Arial, sans-serif` };
const line = (g, c, w, ...p) => { g.beginPath(); p.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.strokeStyle = c; g.lineWidth = w; g.stroke() };
const spot = (g, c, x, y, r) => { g.beginPath(); g.arc(x, y, r, 0, TAU); g.fillStyle = c; g.fill() };
// a rotor: a round magnet, one half red. At angle 0 the red half is up; angles grow counterclockwise.
const rotor = (g, c, x, y, r, a, still) => {
  spot(g, still ? c.dull : c.pale, x, y, r);
  g.beginPath(); g.arc(x, y, r, Math.PI - a, TAU - a); g.closePath(); g.fillStyle = still ? c.dullred : c.red; g.fill();
  g.beginPath(); g.arc(x, y, r, 0, TAU); g.strokeStyle = c.rim; g.lineWidth = Math.max(1, r * .09); g.stroke();
};
// strain at a seam: a dot is flux toward the reader, a cross is flux away; `off` in radians
const flux = (g, c, x, y, r, off) => {
  const big = r * Math.abs(Math.sin(off / 2)) ** .4; if (big < r * .15) return;
  spot(g, c.flux, x, y, big);
  if (Math.sin(off) >= 0) spot(g, c.onflux, x, y, big * .32);
  else { const q = big * .45; line(g, c.onflux, big * .26, [x - q, y - q], [x + q, y + q]); line(g, c.onflux, big * .26, [x + q, y - q], [x - q, y + q]) }
};
const arrow = (g, c, w, x0, y0, x1, y1) => {
  const a = Math.atan2(y1 - y0, x1 - x0), h = w * 3.6; line(g, c, w, [x0, y0], [x1 - h * .7 * Math.cos(a), y1 - h * .7 * Math.sin(a)]);
  g.beginPath(); g.moveTo(x1, y1); for (const d of [2.6, -2.6]) g.lineTo(x1 + h * Math.cos(a + d), y1 + h * Math.sin(a + d)); g.closePath(); g.fillStyle = c; g.fill();
};
// the ledger: one bar for what went in, and one that splits it into where it is now
const books = (box, words) => {
  const keys = ['put', 'back', 'out', 'turning', 'strain'].filter(k => words[k]);
  box.innerHTML = `<div class="track" aria-hidden="true"><i class="i-put"></i></div><div class="track" aria-hidden="true">${keys.slice(1).map(k => `<i class="i-${k}"></i>`).join('')}</div><ul>${keys.map(k => `<li><i class="i-${k}"></i>${words[k]}<b></b></li>`).join('')}${words.gap ? `<li>${words.gap}<b></b></li>` : ''}</ul>`;
  const bars = [...box.querySelectorAll('.track i')], figures = [...box.querySelectorAll('li b')];
  return b => {
    const some = b.put > 1e-6;
    keys.forEach((k, i) => { const part = some ? b[k] / b.put : 0; bars[i].style.width = `${(100 * part).toFixed(2)}%`; bars[i].style.display = part > .0005 ? '' : 'none'; figures[i].textContent = num(b[k]) });
    if (words.gap) figures[keys.length].textContent = Math.abs(b.gap) < 1e-5 ? 'under 0.00001' : num(b.gap, 5);
  };
};
// a drag that starts on something; anywhere else a finger still scrolls the page
const dragging = (canvas, find, move, drop) => {
  const at = e => { const b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top] };
  let id = null;
  canvas.addEventListener('touchstart', e => { if (e.touches.length === 1 && find(...at(e.touches[0]), true)) e.preventDefault() }, { passive: false });
  canvas.addEventListener('pointerdown', e => {
    const [x, y] = at(e); if (e.button || id !== null || !find(x, y, e.pointerType !== 'mouse')) return;
    id = e.pointerId; canvas.setPointerCapture(id); canvas.style.cursor = 'grabbing'; move(x, y, true);
  });
  canvas.addEventListener('pointermove', e => { const [x, y] = at(e); if (e.pointerId === id) move(x, y, false); else if (e.pointerType === 'mouse') canvas.style.cursor = find(x, y, false) ? 'grab' : '' });
  for (const n of ['pointerup', 'pointercancel']) canvas.addEventListener(n, e => { if (e.pointerId === id) { id = null; canvas.style.cursor = ''; drop() } });
};
const turnFrom = (a, b) => b - a - TAU * Math.round((b - a) / TAU);   // the shortest turn from a to b
const loop = (canvas, tick) => {                    // calls tick(seconds) for as long as it returns true and the canvas is in sight
  let last = 0, on = false, seen = true;
  const go = now => { const dt = Math.min(.05, (now - last) / 1000); last = now; if (seen && !document.hidden && tick(dt)) requestAnimationFrame(go); else on = false };
  const wake = () => { if (!on) { on = true; requestAnimationFrame(t => { last = t; go(t) }) } };
  const eye = new IntersectionObserver(e => { seen = e.at(-1).isIntersecting; if (seen) wake() }); eye.observe(canvas);
  document.addEventListener('visibilitychange', wake);
  return wake;
};

/* ---------- figure 1: the net ---------- */
{
const ROWS = 5, DT = .01, FAST = 3, SLOW = 30, SIZE = 1.2, canvas = $('net');
const LONG = { 6: 7.5, 8: 9, 10: 11, 12: 12 }, INSET = { 6: 1, 8: 2, 10: 2, 12: 3 };                // by columns: how long a wobble lasts, where + and − go
const columns = w => w < 460 ? 6 : w < 600 ? 8 : w < 900 ? 10 : 12, unit = w => (w - 4) / cols, ring = d => d * .29;
const place = (o, d) => [2 + (o.x + .5) * d, 2 + (o.y + 1 / Math.sqrt(3)) * d];
let net, cols = 0, picked, state = 'wobble', ends = 'load', charged = false, demo = !calm, playing = !calm, grip = null, wait = 0, carry = 0, idle = 0, said;
const ledger = books($('netbooks'), { put: 'Put in by hand', back: 'Given back to the hand', out: 'Soaked up at the ends', turning: 'In turning rotors', strain: 'In strained seams', gap: 'Gap' });
const fresh = () => { net = strip(ROWS, cols, ends); grip = null; carry = wait = 0; charged = false };
const send = () => hands.wobble(net, SIZE, LONG[cols]);
const left = () => { const e = net.energy(); return e.turning + e.strain };

const SAY = {
  wobble: 'A hand turned the left end out and back once. Rotors on slanted walls turn, neighbors in opposite ways, and rotors on upright walls stay still. So the shake is sideways, as light’s is. It runs at half a voxel per unit of time, with half of its energy in turning rotors and half in strained seams.',
  free: 'Open ends. The wobble comes back the same way up, and right at the end the rotors turn nearly twice as fast. Nothing is soaked up, so it runs to and fro for good.',
  clamped: 'Shorted ends. The wobble comes back upside down, and right at the end the seams strain nearly twice as much. Nothing is soaked up, so it runs to and fro for good.',
  fast: 'The ringed rotor makes one whole turn in 3 units of time, shown slowed down. Its neighbors can’t follow that fast, so the seams at both of its ends wind up.',
  slipped: 'The seams at both ends went past half a turn and let go. That is one pole slip: one count of magnetic flux, h/e, crossed the wall. The hand got most of its energy back. The rest was thrown into the net and rings there, leaving slowly through the ends.',
  slow: 'The same whole turn, ten times slower. At each end of the wall the two other rotors follow by half a turn each, so every sum still holds. Nothing slips and the hand gets its energy back. A motor’s control loop runs the same race against its rotor.',
  pair: 'A push along the middle row puts plus on one voxel and minus on another. After that nobody touches the net, yet its rotors keep turning at steady speeds. That is an electric field at rest, with all of its energy in turning and none in strain. Send a wobble, and it passes straight through.',
  hand: 'You are turning the ringed rotor. Go slowly and its neighbors keep up. Whip it round in half a second or less and its seams slip. Let go while it spins, and it runs on and can slip again and again.',
  rest: 'Everything is at rest and nothing has been put in. Pick a button, or drag the knob of the ringed rotor.'
};
const say = () => {
  const over = state === 'fast' && net.time >= FAST && net.slips.length, pairs = Math.floor(net.slips.length / 2);
  const text = SAY[over ? 'slipped' : state === 'wobble' && ends !== 'load' ? ends : state] + (state === 'hand' && pairs ? ` Slips so far: ${pairs}.` : '');
  if (text !== said) $('say').textContent = said = text;
};
const play = on => { playing = on; idle = 0; $('play').textContent = on ? 'Pause' : 'Play'; if (on) wake() };
const show = () => { pic.draw(); ledger(net.books()); say() };
const act = what => {
  demo = false;
  if (what !== 'wobble' || !(state === 'wobble' || state === 'pair')) fresh();      // a wobble may run over another one, or over + and −
  if (what === 'wobble') { send(); if (state !== 'pair') state = what }
  else {
    state = what;
    if (what === 'fast' || what === 'slow') hands.turn(net, picked, what === 'fast' ? FAST : SLOW, 1e9);     // and then holds it still
    if (what === 'pair') { const row = []; for (let c = INSET[cols]; c < cols - INSET[cols]; c++) row.push(net.voxel(2, c)); hands.charge(net, row, 2, 24); charged = true }
  }
  show(); play(true);
};

const pic = stage(canvas, w => { const d = unit(w); return (ROWS - 1) * H * d + 2 * d / Math.sqrt(3) + 4 }, (g, c, w) => {
  const d = unit(w), hex = d / Math.sqrt(3) * .91, P = net.rotors.map(r => place(r, d));
  net.voxels.forEach((v, n) => {                    // voxels, and the charge on each, read off its own walls
    const [x, y] = place(v, d), q = charged && v.r > 0 && v.r < ROWS - 1 && v.c > 0 && v.c < cols - 1 - v.r % 2 ? net.charge(n) : 0, lit = Math.abs(q) > .15;
    g.beginPath(); for (let k = 0; k < 6; k++) g.lineTo(x + hex * Math.cos(Math.PI / 6 + k * TAU / 6), y + hex * Math.sin(Math.PI / 6 + k * TAU / 6));
    g.closePath(); g.fillStyle = lit ? c.cellon : c.cell; g.fill();
    if (lit) { const s = d * .15 * Math.min(1, Math.abs(q) / 2), t = Math.max(2, d * .05); line(g, c.mark, t, [x - s, y], [x + s, y]); if (q > 0) line(g, c.mark, t, [x, y - s], [x, y + s]) }
  });
  for (const s of net.seams) for (const i of s.of) line(g, c.shaft, Math.max(1, d * .02), place(s, d), P[i]);
  net.rotors.forEach((r, i) => rotor(g, c, ...P[i], d * .158, r.a, r.held && !r.hand));
  for (const s of net.seams) { spot(g, c.shaft, ...place(s, d), Math.max(1.5, d * .032)); flux(g, c, ...place(s, d), d * .18, s.sum * s.out) }
  const me = net.rotors[picked], [x, y] = P[picked], K = ring(d), a = me.a - me.tilt;
  g.beginPath(); g.arc(x, y, K, 0, TAU); g.strokeStyle = c.mark; g.lineWidth = Math.max(1.5, d * .022); g.stroke();
  spot(g, c.mark, x + K * Math.cos(a), y - K * Math.sin(a), Math.max(6, d * .08)); spot(g, c.rim, x + K * Math.cos(a), y - K * Math.sin(a), Math.max(2.5, d * .033));
  const [p, q] = me.seams.map(s => net.slips.filter(l => l.seam === s).at(-1));                       // after a slip at both ends: one count of flux went across
  if (p && q && Math.abs(p.time - q.time) < 1.5 && (state === 'fast' || net.time - Math.max(p.time, q.time) < 10)) {
    const [from, to] = p.by * p.seam.out > 0 ? [p, q] : [q, p], [x0, y0] = place(from.seam, d), [x1, y1] = place(to.seam, d), L = Math.hypot(x1 - x0, y1 - y0);
    let nx = (y1 - y0) / L, ny = (x0 - x1) / L; if (nx < 0) nx = -nx, ny = -ny;                       // beside the wall, on its right
    const ux = (x1 - x0) / L, uy = (y1 - y0) / L, cx = x + nx * d * .4, cy = y + ny * d * .4, size = Math.max(15, d * .19);
    arrow(g, c.flux, Math.max(2.5, d * .045), cx - ux * d * .25, cy - uy * d * .25, cx + ux * d * .25, cy + uy * d * .25);
    font(g, size, 600); g.fillStyle = c.flux; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('h/e', cx + nx * (d * .06 + 4), cy + ny * (d * .06 + 4));
  }
}, w => layout(w));
const layout = w => {                               // a new width can call for more or fewer columns
  if (columns(w) === cols) return;
  cols = columns(w); fresh(); picked = net.wall(net.voxel(2, cols / 2 - 1), net.voxel(2, cols / 2));
  if (demo || !playing) { state = 'wobble'; send(); while (net.time < LONG[cols] + 1) net.step(DT) } else state = 'rest';
};

const pace = () => $('slowmo').checked || state === 'fast' && net.time < FAST + 2 ? 1 : state === 'slow' && net.time < SLOW ? 5 : 4;      // units of time a second
const wake = loop(canvas, dt => {
  if (!playing) return false;
  carry += dt * pace(); while (carry >= DT) { net.step(DT); carry -= DT }
  if (demo && !net.hands.length && left() < .003 * net.ledger.put && (wait += dt) > .8) { fresh(); send() }
  show(); if ((idle += dt) > 240) { play(false); return false }                                        // nobody has touched it for four minutes
  return demo || net.hands.length > 0 || left() > 1e-5;
});

/* turning the ringed rotor by hand: the hand pulls through a stiff spring, and a rotor let go while it spins runs on */
const grab = by => {
  if (!grip) {
    if (state !== 'hand' && !charged) fresh();
    state = 'hand'; demo = false; const me = net.rotors[picked]; grip = { to: me.a }; const mine = grip;
    net.hands = net.hands.filter(h => !h.of.includes(picked)); grip.hand = net.addHand({ of: [picked], until: 1e9, push: () => 100 * (mine.to - me.a) - 20 * me.w });
  }
  grip.to += by; play(true);
};
const letGo = () => { if (grip) net.hands = net.hands.filter(h => h !== grip.hand); grip = null };
const pick = i => { if (i !== picked) { letGo(); picked = i; pic.draw() } };
const find = (x, y, finger) => {                    // the ringed rotor first; a finger can only pull that one, and taps to pick another
  const d = unit(pic.w), far = i => { const [a, b] = place(net.rotors[i], d); return Math.hypot(x - a, y - b) };
  if (far(picked) < Math.max(ring(d) + 8, finger ? 34 : 0)) return { i: picked };
  if (finger) return null;
  const i = net.rotors.findIndex((r, i) => !r.rail && !r.end && far(i) < d * .23); return i < 0 ? null : { i };
};
let was = null;
dragging(canvas, find, (x, y, first) => {
  if (first) { pick(find(x, y, false)?.i ?? picked); was = null }
  const [px, py] = place(net.rotors[picked], unit(pic.w)); if (Math.hypot(x - px, y - py) < 5) return;
  const a = Math.atan2(py - y, x - px); if (was === null) { was = a; return }
  const by = turnFrom(was, a); if (!grip && Math.abs(by) < .06) return;
  grab(by); was = a;
}, letGo);
canvas.addEventListener('click', e => { const b = canvas.getBoundingClientRect(), f = find(e.clientX - b.left, e.clientY - b.top, false); if (f) pick(f.i) });
let release;
canvas.addEventListener('keydown', e => {
  const way = { ArrowLeft: 1, ArrowRight: -1 }[e.key]; if (!way) return;
  e.preventDefault(); grab(way * Math.PI / 9); clearTimeout(release); release = setTimeout(letGo, 1500);
});

$('wobble').onclick = () => act('wobble'); $('slip').onclick = () => act('fast'); $('slow').onclick = () => act('slow'); $('pair').onclick = () => act('pair');
$('play').onclick = () => play(!playing);
$('clear').onclick = () => { demo = false; state = 'rest'; fresh(); show() };
document.querySelectorAll('[name=ends]').forEach(b => b.onchange = () => { ends = b.value; state = 'rest'; act('wobble') });
layout(canvas.clientWidth || 720); pic.fit(); show(); play(playing);
globalThis.gearNet = { get net() { return net }, get state() { return state }, get cols() { return cols }, get picked() { return picked }, act, play, place: i => place(net.rotors[i], unit(pic.w)) };     // for the tests
}

/* ---------- figure 2: one seam, turned so slowly that nothing swings ---------- */
{
const a = [0, 0, 0], L = { put: 0, back: 0, out: 0 }; let from = 0, snapped = false;
const sum = () => a[0] + a[1] + a[2], store = () => 1 - Math.cos(sum()), held = i => i === 0 || $('hold' + i).checked, free = () => [1, 2].filter(i => !held(i));
const ledger = books($('seambooks'), { put: 'Put in by hand', back: 'Given back to the hand', out: 'Thrown off in a slip', strain: 'Stored in the seam' });
const turn = to => {                                // a degree at a time, so that what goes in and what comes back are counted apart
  const n = Math.max(1, Math.ceil(Math.abs(to - from))), by = (to - from) / n / DEG, others = free();
  for (let k = 0; k < n; k++) { const e = store(); a[0] += by; others.forEach(i => a[i] -= by / others.length); const w = store() - e; if (w > 0) L.put += w; else L.back -= w }
  from = to;
};
const settle = () => {                              // a rotor that has been let go turns to where the sum is a whole number of turns
  const others = free(), off = sum() - TAU * Math.round(sum() / TAU); if (!others.length || Math.abs(off) < 1e-9) return;
  L.out += store(); others.forEach(i => a[i] -= off / others.length); snapped = true;
};
const text = () => {
  if (snapped) return 'You let a rotor go while the seam was strained. It snapped to the nearest whole turn of the sum and threw the stored energy off.';
  if (free().length === 2) return 'The sum stays where it was. Each free rotor turns back by half of what you turn, with no strain and no torque.';
  if (free().length === 1) return 'One rotor is held, so the other turns back by as much as you turn. That is an ordinary magnetic gear.';
  if (from < .5) return 'The three angles add up to zero, and the seam is at rest.';
  if (from < 89.5) return 'The sum is off, and the seam pulls all three shafts back equally hard. In a synchronous motor this is the load angle.';
  if (from < 90.5) return 'Pull-out. At a quarter turn the seam pulls as hard as it can, with a torque T on each shaft.';
  if (from < 179.5) return 'Past pull-out. The further you go the weaker the pull, so a steady load would run away from here.';
  if (from < 180.5) return 'Half a turn. The seam stores the most it can, 2 T, and pulls neither way.';
  if (from < 359.5) return 'Over the top. Now the seam pulls you forward and hands the energy back.';
  return 'One whole turn, and one pole has slipped. All of the energy came back and the seam looks as it did at the start, but one count of flux, h/e, has gone through.';
};
const near = stage($('seam'), w => Math.min(w * .9, 470), (g, c, w, h) => {
  const x = w / 2, y = h * .5, all = Math.min(w, h) / 2 - 4, R = all * .27, far = all * .56, at = [[0, -1], [-H, .5], [H, .5]], gap = all * .03;
  for (const t of [Math.PI / 2, -5 * Math.PI / 6, -Math.PI / 6]) {                                     // the three voxels
    const cx = x + gap / H * Math.cos(t), cy = y + gap / H * Math.sin(t);
    g.beginPath(); g.moveTo(cx, cy); g.arc(x, y, all, t - Math.PI / 3 + gap / all, t + Math.PI / 3 - gap / all); g.closePath(); g.fillStyle = c.cell; g.fill();
    font(g, 15); g.fillStyle = c.soft; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('voxel', x + all * .76 * Math.cos(t), y + all * .76 * Math.sin(t));
  }
  at.forEach(([u, v]) => line(g, c.shaft, all * .03, [x, y], [x + u * all, y + v * all]));
  at.forEach(([u, v], i) => rotor(g, c, x + u * far, y + v * far, R, a[i], i > 0 && held(i)));
  spot(g, c.shaft, x, y, all * .045); flux(g, c, x, y, all * .2, sum());
  font(g, 16, 600); g.textBaseline = 'middle';
  at.forEach(([u, v], i) => {                       // each angle on a plate below its rotor
    const t = `${num(a[i] * DEG, 0)}°`, m = g.measureText(t).width + 12, px = x + u * far, py = y + v * far + R + 13;
    g.fillStyle = c.bg; g.beginPath(); g.roundRect(px - m / 2, py - 12, m, 24, 5); g.fill(); g.fillStyle = c.ink; g.textAlign = 'center'; g.fillText(t, px, py + 1);
  });
});
const curve = stage($('curve'), w => Math.max(176, Math.min(230, w * .36)), (g, c, w, h) => {
  const l = 8, r = w - 8, t = 24, b = h - 42, mid = (t + b) / 2, X = q => l + (r - l) * q / 360, Y = q => mid - Math.sin(q / DEG) * (b - t) / 2;
  const s = ((sum() * DEG) % 360 + 360) % 360, q1 = s > 359.99 || s < .01 ? (free().length || from < 1 ? 0 : 360) : s;
  line(g, c.line, 1, [l, mid], [r, mid]); for (const q of [0, 90, 180, 270, 360]) line(g, c.line, 1, [X(q), t], [X(q), b]);
  g.beginPath(); g.moveTo(X(0), mid); for (let q = 0; q < q1; q += 2) g.lineTo(X(q), Y(q)); g.lineTo(X(q1), Y(q1)); g.lineTo(X(q1), mid); g.closePath(); g.globalAlpha = .45; g.fillStyle = c.strain; g.fill(); g.globalAlpha = 1;
  g.beginPath(); for (let q = 0; q <= 360; q += 3) g.lineTo(X(q), Y(q)); g.strokeStyle = c.ink; g.lineWidth = 2; g.stroke();
  spot(g, c.bg, X(q1), Y(q1), 10); spot(g, c.red, X(q1), Y(q1), 8);
  font(g, 14); g.fillStyle = c.soft; g.textBaseline = 'top';
  for (const q of [0, 90, 180, 270, 360]) { g.textAlign = q === 0 ? 'left' : q === 360 ? 'right' : 'center'; g.fillText(`${q}°`, X(q), b + 5) }
  g.textAlign = 'center'; g.fillText('sum of the three angles', X(180), b + 24);
  g.textBaseline = 'bottom'; g.fillText('pulls hardest, T', X(90), t - 4); g.textAlign = 'right'; g.fillText('one count, h/e', r, t - 4);
});
const show = () => {
  $('cranklabel').textContent = `Turn the first rotor: ${Math.round(from)}°`; $('crank').setAttribute('aria-valuetext', `${Math.round(from)} degrees`);
  $('seamsay').textContent = text(); ledger({ ...L, strain: store() }); near.draw(); curve.draw();
};
const reset = to => { a.fill(0); L.put = L.back = L.out = 0; from = 0; snapped = false; $('hold1').checked = $('hold2').checked = true; $('crank').value = to; turn(to); show() };
$('crank').addEventListener('input', () => { snapped = false; turn(+$('crank').value); show() });
for (const id of ['hold1', 'hold2']) $(id).addEventListener('change', () => { snapped = false; settle(); show() });
$('again').onclick = () => reset(0);
reset(60);
globalThis.gearSeam = { a, L, store, sum };                                                               // for the tests
}

/* ---------- figure 3: rings of three and four ---------- */
{
const RATE = { half: 2.2, mesh: 7 }, set = [3, 4].map(n => ({ n, a: Array(n).fill(0), put: 0, back: 0, out: 0, hold: null, ledger: books($('book' + n), { put: 'Put in', back: 'Given back', out: 'Carried off', strain: 'Still stored' }) }));
let wish = 'half', closed = true, crank = null;
const cost = (p, q) => wish === 'half' ? 1 + Math.cos(p - q) : 1 - Math.cos(p + q);                     // of one wall, in units of W
const walls = r => r.a.map((_, i) => [i, (i + 1) % r.n]).slice(0, closed ? r.n : r.n - 1);
const store = r => walls(r).reduce((e, [i, j]) => e + cost(r.a[i], r.a[j]), 0);
const pull = r => {
  const f = Array(r.n).fill(0);
  for (const [i, j] of walls(r)) { const p = r.a[i], q = r.a[j], s = wish === 'half' ? Math.sin(p - q) : -Math.sin(p + q); f[i] += s; f[j] += wish === 'half' ? -s : s }
  return f;
};
const ease = (r, dt) => {                           // friction lets the rotors settle, and what it takes counts as carried off
  for (let k = 0; k < 8; k++) { const e = store(r); pull(r).forEach((q, i) => { if (r.hold !== i) r.a[i] += RATE[wish] * q * dt / 8 }); r.out += e - store(r) }
};
const move = (r, i, by) => {                        // a hand turns one rotor; where the ring can turn as a whole the others come along for free
  const n = Math.max(1, Math.ceil(Math.abs(by) * 30)), along = wish === 'half' ? () => 1 : closed && r.n % 2 ? k => +(k === i) : k => (k - i) % 2 ? -1 : 1;
  for (let k = 0; k < n; k++) { const e = store(r); r.a = r.a.map((a, j) => a + along(j) * by / n); const w = store(r) - e; if (w > 0) r.put += w; else r.back -= w }
};
const last = r => cost(r.a[r.n - 1], r.a[0]);       // the wall that closes the ring
const join = r => { r.put += last(r); const e = store(r), by = Math.random() < .5 ? -.05 : .05; r.a[0] += by; r.a[r.n - 1] -= r.n === 3 ? by : -by; r.out += e - store(r) };       // and a nudge, so that chance picks the hand
const start = () => { crank = null; for (const r of set) { r.a = r.a.map((_, i) => wish === 'half' ? i % 2 * Math.PI : 0); r.put = r.back = r.out = 0; r.hold = null; if (closed) join(r) } };
const SAY = {
  'half closed': 'Each rotor wants to stand opposite to its neighbors. Four in a ring all can. Three can’t: they settle a third of a turn apart, and 1.5 W of the 2 W that it took to close the ring stays in the walls for good. Chance picks whether they go round clockwise or counterclockwise. In foam a seam always has three voxels round it, so there the strain can’t be avoided.',
  'half open': 'With one wall cut, both chains get what they want. Every rotor stands opposite to its neighbors, and nothing is stored.',
  'mesh closed': 'Plain meshed gears, for comparison. At rest neither ring is strained. Turn one gear, and four go round freely. Three jam until the pull gets too strong, and then a pole slips with a jolt.',
  'mesh open': 'With one wall cut, a chain of three gears turns as freely as a chain of four.'
};
const spots = (r, w, h) => {
  const R = Math.min(w / 2 - 8, h) * .49, x = w * (r.n === 3 ? .25 : .75), y = h / 2, half = Math.PI / r.n;
  return { x, y, R, half, size: R * (r.n === 3 ? .27 : .24), at: r.a.map((_, i) => { const t = -Math.PI / 2 + i * 2 * half + (r.n === 4 ? half : 0); return { t, x: x + R * .56 * Math.cos(t), y: y + R * .56 * Math.sin(t) } }) };
};
const pic = stage($('ringcanvas'), w => Math.min(w / 2, 400), (g, c, w, h) => {
  for (const r of set) {
    const { x, y, R, half, size, at } = spots(r, w, h), gap = R * .035;
    for (const { t } of at) { g.beginPath(); g.moveTo(x + gap / Math.sin(half) * Math.cos(t), y + gap / Math.sin(half) * Math.sin(t)); g.arc(x, y, R, t - half + gap / R, t + half - gap / R); g.closePath(); g.fillStyle = c.cell; g.fill() }
    at.forEach(({ t }, i) => {
      const p = r.a[i], q = r.a[(i + 1) % r.n], u = Math.cos(t + half), v = Math.sin(t + half);
      if (i === r.n - 1 && !closed) { line(g, c.bg, gap * 6, [x, y], [x + R * 1.03 * u, y + R * 1.03 * v]); return }
      const e = cost(p, q); if (e > .002) spot(g, c.flux, x + R * .7 * u, y + R * .7 * v, R * .22 * Math.sqrt(e / 2));
      if (wish === 'half' && R > 95) {              // the angle between the two neighbors
        font(g, Math.max(14, R * .085), 600); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = e > .2 ? c.onflux : c.soft;
        const aside = e > .2 ? 0 : R * .13; g.fillText(`${Math.round(Math.acos(Math.cos(p - q)) * DEG)}°`, x + R * .7 * u - aside * v, y + R * .7 * v + aside * u);
      }
    });
    at.forEach((p, i) => rotor(g, c, p.x, p.y, size, r.a[i], false));
  }
});
const show = () => { pic.draw(); for (const r of set) r.ledger({ ...r, strain: store(r) }); $('ringsay').textContent = SAY[`${wish} ${closed ? 'closed' : 'open'}`] };
const wake = loop($('ringcanvas'), dt => {
  if (crank) { const s0 = crank.s, u = Math.min(1, (crank.t += dt) / 6); crank.s = u * u * (3 - 2 * u); for (const r of set) { move(r, 0, TAU * (crank.s - s0)); if (u === 1) r.hold = null } if (u === 1) crank = null }
  set.forEach(r => ease(r, dt)); show();
  return !!crank || set.some(r => r.hold !== null || pull(r).some(q => Math.abs(q) > 1e-4));
});
document.querySelectorAll('[name=wish]').forEach(b => b.onchange = () => { wish = b.value; start(); show(); wake() });
document.querySelectorAll('[name=ring]').forEach(b => b.onchange = () => {
  crank = null; const to = b.value === 'closed'; for (const r of set) { r.hold = null; if (!to) r.back += last(r) }
  closed = to; if (to) set.forEach(join); show(); wake();
});
$('round').onclick = () => { crank = { t: 0, s: 0 }; set.forEach(r => r.hold = 0); wake() };
const find = (x, y) => { for (const r of set) { const s = spots(r, pic.w, pic.h), i = s.at.findIndex(p => Math.hypot(x - p.x, y - p.y) < Math.max(s.size * 1.2, 22)); if (i >= 0) return { r, i } } return null };
let mine = null, was = null;
dragging($('ringcanvas'), find, (x, y, first) => {
  if (first) { mine = find(x, y); was = crank = null; set.forEach(r => r.hold = null); mine.r.hold = mine.i }
  const p = spots(mine.r, pic.w, pic.h).at[mine.i]; if (Math.hypot(x - p.x, y - p.y) < 5) return;
  const a = Math.atan2(p.y - y, x - p.x); if (was !== null) move(mine.r, mine.i, turnFrom(was, a)); was = a; wake();
}, () => { mine.r.hold = null; wake() });
start(); for (let k = 0; k < 900; k++) set.forEach(r => ease(r, .02)); show();                       // opens settled, with the ledger of closing the rings
globalThis.gearRings = { set, store, last, get wish() { return wish }, get closed() { return closed } };  // for the tests
}
}
