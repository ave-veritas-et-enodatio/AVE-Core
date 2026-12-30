// Drives the published page's own files in headless Chrome with real clicks, drags and touches, and reads the numbers off the page.
const { open } = require('./browser.js');
let bad = 0; const check = (ok, what, got = '') => { if (!ok) bad++; console.log((ok ? '  ok    ' : '  WRONG ') + what + (got === '' ? '' : ': ' + got)) };
const books = (p, id) => p.ev(`Object.fromEntries([...document.querySelectorAll('#${id} li')].map(l=>[l.textContent.replace(l.querySelector('b').textContent,''),l.querySelector('b').textContent]))`);
const mid = (p, sel) => p.ev(`(()=>{const e=document.querySelector('${sel}');e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2,b.left,b.top,b.width,b.height]})()`);
const click = async (p, sel) => { const [x, y] = await mid(p, sel); await p.mouse('mousePressed', x, y); await p.mouse('mouseReleased', x, y); await p.wait(60) };
const until = async (p, code, ms = 15000) => { const t = Date.now(); while (Date.now() - t < ms) { if (await p.ev(code)) return true; await p.wait(50) } return false };

const jobs = {
  async buttons() {
    const p = await open({ w: 1240, h: 900 });
    check(await p.ev('gearNet.net.time') > 12, 'opens with a wobble under way');
    const t0 = await p.ev('gearNet.net.time'); await p.wait(500); check(await p.ev('gearNet.net.time') > t0 + 1, 'and it runs by itself');
    await click(p, '#slip'); check(await until(p, `gearNet.net.time>5.2`), 'slip button runs the turn'); let b = await books(p, 'netbooks');
    check(b['Put in by hand'] === '12.64' && b['Given back to the hand'] === '9.90', 'slip ledger', JSON.stringify(b)); check(await p.ev('gearNet.net.slips.length') === 2, 'one slip at each end of the wall'); check((await p.ev(`document.getElementById('say').textContent`)).includes('one pole slip'), 'text says so');
    await click(p, '#slow'); check(await until(p, `gearNet.net.time>30.5`), 'slow turn runs'); b = await books(p, 'netbooks'); check(await p.ev('gearNet.net.slips.length') === 0 && b['Put in by hand'] === '0.28' && +b['Given back to the hand'] > .26, 'slow turn: no slip, energy back', JSON.stringify(b));
    await click(p, '#pair'); check(await until(p, `gearNet.net.time>30`), 'charges go down'); b = await books(p, 'netbooks'); check(b['Put in by hand'] === '0.96' && +b['In turning rotors'] > .93 && b['In strained seams'] === '0.00', 'charge ledger', JSON.stringify(b));
    await click(p, '#wobble'); check(await until(p, `gearNet.net.time>85`, 25000), 'wobble over the charges'); b = await books(p, 'netbooks'); check(Math.abs(await p.ev('gearNet.net.charge(gearNet.net.voxel(2,3))') - 2) < 1e-3 && +b['In turning rotors'] > .93 && +b['In turning rotors'] < .97, 'charges are untouched by it', JSON.stringify(b));
    await click(p, '#play'); const t1 = await p.ev('gearNet.net.time'); await p.wait(300); check(await p.ev('gearNet.net.time') === t1 && await p.ev(`document.getElementById('play').textContent`) === 'Play', 'pause holds it');
    await click(p, '#clear'); b = await books(p, 'netbooks'); check(b['Put in by hand'] === '0.00', 'clear empties the ledger');
    console.log('  errors:', p.errors.length ? p.errors : 'none'); bad += p.errors.length; await p.close();
  },
  async ends() {
    const p = await open({ w: 1240, h: 900 });
    for (const [id, word] of [['ends-free', 'Open ends'], ['ends-clamped', 'Shorted ends']]) {
      await p.ev(`document.getElementById('${id}').click()`); await until(p, 'gearNet.net.time>55'); const b = await books(p, 'netbooks');
      check((await p.ev(`document.getElementById('say').textContent`)).startsWith(word) && b['Soaked up at the ends'] === '0.00' && Math.abs(+b['In turning rotors'] + +b['In strained seams'] - 2.27) < .02, word + ' keep all of the energy', JSON.stringify(b)); await p.shot('e-' + id);
    }
    await p.ev(`document.getElementById('ends-load').click()`); await until(p, 'gearNet.net.time>50'); const b = await books(p, 'netbooks'); check(b['Soaked up at the ends'] === '2.27', 'matched ends soak it all up', JSON.stringify(b)); bad += p.errors.length; await p.close();
  },
  async mouse() {
    const p = await open({ w: 1240, h: 900 }), spin = async (seconds, turns = 1) => {
      await click(p, '#clear'); const [, , l, t] = await mid(p, '#net'), [x, y] = await p.ev('gearNet.place(gearNet.picked)'), R = 34, n = Math.round(seconds * 50);
      await p.mouse('mousePressed', l + x + R, t + y); const t0 = Date.now(); for (let k = 1; k <= n; k++) { const a = turns * 2 * Math.PI * k / n; await p.mouse('mouseMoved', l + x + R * Math.cos(a), t + y - R * Math.sin(a), { down: true }); await p.wait(Math.max(0, t0 + 1000 * seconds * k / n - Date.now())) }
      const angle = await p.ev('gearNet.net.rotors[gearNet.picked].a'); await p.mouse('mouseReleased', l + x + R, t + y); await p.wait(50); return { slips: await p.ev('gearNet.net.slips.length'), angle: +(angle * 57.2958).toFixed(0), hands: await p.ev('gearNet.net.hands.length'), say: await p.ev(`document.getElementById('say').textContent`) };
    };
    const fast = await spin(.5); check(fast.slips === 2 && fast.angle > 300, 'a whole turn by mouse in half a second slips one pole', JSON.stringify(fast)); await p.shot('m-fast');
    const slow = await spin(4); check(slow.slips === 0 && slow.angle > 340, 'the same turn in 4 seconds slips nothing', JSON.stringify(slow)); check(slow.hands === 0, 'the hand is gone after letting go');
    const [, , l, t] = await mid(p, '#net'), other = await p.ev(`gearNet.net.wall(gearNet.net.voxel(1,3),gearNet.net.voxel(2,4))`), [x, y] = await p.ev(`gearNet.place(${other})`); await p.mouse('mousePressed', l + x, t + y); await p.mouse('mouseReleased', l + x, t + y); await p.wait(60); check(await p.ev('gearNet.picked') === other, 'a click picks another rotor');
    await click(p, '#slip'); await until(p, 'gearNet.net.time>5'); check(await p.ev('gearNet.net.slips.length') === 2, 'and that one can slip too'); await p.shot('m-other');
    await p.ev(`document.getElementById('net').focus()`); await click(p, '#clear'); await p.ev(`document.getElementById('net').focus()`); for (let k = 0; k < 6; k++) { await p.send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'ArrowLeft', code: 'ArrowLeft', windowsVirtualKeyCode: 37 }); await p.wait(120) } await p.wait(500); check(Math.abs(await p.ev('gearNet.net.rotors[gearNet.picked].a') * 57.3 - 120) < 25, 'arrow keys turn it', (await p.ev('gearNet.net.rotors[gearNet.picked].a') * 57.3).toFixed(0) + ' degrees after six presses of 20'); await p.wait(1300); check(await p.ev('gearNet.net.hands.length') === 0, 'and let go by themselves');
    console.log('  errors:', p.errors.length ? p.errors : 'none'); bad += p.errors.length; await p.close();
  },
  async touch() {                                   // headless Chrome passes on one touch every 50 ms
    const p = await open({ w: 360, h: 760, touch: true }); await p.ev('scrollTo(0,200)'); await p.wait(100);
    const box = () => p.ev(`(()=>{const b=document.getElementById('net').getBoundingClientRect();return [b.left,b.top,b.width,b.height]})()`);
    let [l, t] = await box(), [x, y] = await p.ev('gearNet.place(gearNet.picked)'); const y0 = await p.ev('scrollY');
    await p.finger('touchStart', [[l + x + 20, t + y]]); for (let k = 1; k <= 9; k++) { const a = 2 * Math.PI * k / 8; await p.finger('touchMove', [[l + x + 26 * Math.cos(a), t + y - 26 * Math.sin(a)]]) } await p.finger('touchEnd', []); await p.wait(60);
    check(await p.ev('gearNet.state') === 'hand' && await p.ev('gearNet.net.slips.length') >= 2, 'a finger turns the ringed rotor and slips a pole', 'slips ' + await p.ev('gearNet.net.slips.length')); check(await p.ev('scrollY') === y0, 'and the page stays put');
    const [l2, t2] = await box(), far = await p.ev(`gearNet.place(gearNet.net.wall(gearNet.net.voxel(1,0),gearNet.net.voxel(1,1)))`); await p.finger('touchStart', [[l2 + far[0], t2 + far[1]]]); for (let k = 1; k <= 12; k++) { await p.finger('touchMove', [[l2 + far[0], t2 + far[1] - 12 * k]]); await p.wait(16) } await p.finger('touchEnd', []); await p.wait(400); check(await p.ev('scrollY') > y0 + 40, 'a finger elsewhere on the net scrolls the page', y0 + ' to ' + await p.ev('scrollY'));
    await p.ev('scrollTo(0,200)'); await p.wait(200); const [l3, t3] = await box(); await p.finger('touchStart', [[l3 + far[0], t3 + far[1]]]); await p.finger('touchEnd', []); await p.wait(400); check(await p.ev(`gearNet.picked===gearNet.net.wall(gearNet.net.voxel(1,0),gearNet.net.voxel(1,1))`), 'a tap picks another rotor');
    console.log('  errors:', p.errors.length ? p.errors : 'none'); bad += p.errors.length; await p.close();
  },
  async seam() {
    const p = await open({ w: 1240, h: 900 }), set = v => p.ev(`(()=>{const c=document.getElementById('crank');c.value=${v};c.dispatchEvent(new Event('input',{bubbles:true}))})()`), text = () => p.ev(`document.getElementById('seamsay').textContent`);
    let b = await books(p, 'seambooks'); check(b['Put in by hand'] === '0.50' && b['Stored in the seam'] === '0.50', 'opens at 60 degrees with 0.50 T stored');
    await set(90); check((await text()).startsWith('Pull-out'), 'pull-out at 90'); await set(180); b = await books(p, 'seambooks'); check(b['Put in by hand'] === '2.00' && b['Stored in the seam'] === '2.00', '2 T in and stored at 180', JSON.stringify(b)); await p.shot('s-180', true);
    await set(360); b = await books(p, 'seambooks'); check(b['Put in by hand'] === '2.00' && b['Given back to the hand'] === '2.00' && b['Stored in the seam'] === '0.00', '2 T back at 360', JSON.stringify(b)); check((await text()).startsWith('One whole turn'), 'text at 360');
    await click(p, '#again'); await click(p, '#hold2'); await set(100); let a = await p.ev('gearSeam.a.map(x=>Math.round(x*57.29578))'); check(a.join() === '100,0,-100', 'one held: the other turns back by as much', a.join()); b = await books(p, 'seambooks'); check(b['Put in by hand'] === '0.00', 'at no cost');
    await click(p, '#again'); await click(p, '#hold1'); await click(p, '#hold2'); await set(100); a = await p.ev('gearSeam.a.map(x=>Math.round(x*57.29578))'); check(a.join() === '100,-50,-50', 'both free: each turns back by half', a.join());
    await click(p, '#again'); await set(200); await click(p, '#hold1'); a = await p.ev('gearSeam.a.map(x=>Math.round(x*57.29578))'); b = await books(p, 'seambooks'); check(a.join() === '200,160,0' && b['Thrown off in a slip'] === '1.94', 'let go at 200: it snaps ahead to a whole turn', a.join() + ' ' + JSON.stringify(b));
    console.log('  errors:', p.errors.length ? p.errors : 'none'); bad += p.errors.length; await p.close();
  },
  async rings() {
    const p = await open({ w: 1240, h: 900 }), tap = id => p.ev(`document.getElementById('${id}').click()`), sums = async () => [await books(p, 'book3'), await books(p, 'book4')], still = () => until(p, `gearRings.set.every(r=>r.hold===null)&&(()=>{const s=JSON.stringify(gearRings.set.map(r=>r.a));return new Promise(k=>setTimeout(()=>k(JSON.stringify(gearRings.set.map(r=>r.a))===s),120))})()`);
    let [a, b] = await sums(); check(a['Put in'] === '2.00' && a['Carried off'] === '0.50' && a['Still stored'] === '1.50', 'three open settled: 2 in, 1.5 stored, 0.5 off', JSON.stringify(a)); check(Object.values(b).every(v => v === '0.00'), 'four: nothing', JSON.stringify(b));
    const apart = () => p.ev(`gearRings.set.map(r=>r.a.map((x,i)=>Math.round(Math.acos(Math.cos(x-r.a[(i+1)%r.n]))*57.29578)).join(' '))`); check((await apart()).join('|') === '120 120 120|180 180 180 180', 'angles between neighbors', (await apart()).join(' | '));
    await mid(p, '#ringcanvas'); await tap('ring-open'); await still(); [a] = await sums(); check(a['Given back'] === '0.50' && a['Still stored'] === '0.00' && a['Carried off'] === '1.50', 'cut: all of it comes out', JSON.stringify(a)); await p.shot('r-cut');
    await tap('ring-closed'); await p.wait(500); await p.shot('r-closing'); await still(); [a] = await sums(); check(a['Put in'] === '4.00' && a['Still stored'] === '1.50', 'closed again: 2 more in, 1.5 stored', JSON.stringify(a));
    await tap('wish-mesh'); await p.wait(200); [a, b] = await sums(); check([a, b].every(r => Object.values(r).every(v => v === '0.00')), 'meshed gears rest without strain'); await tap('round'); let top3 = 0, top4 = 0; for (let k = 0; k < 80; k++) { const s = await p.ev('gearRings.set.map(gearRings.store)'); top3 = Math.max(top3, s[0]); top4 = Math.max(top4, s[1]); if (k === 14) await p.shot('r-mesh'); await p.wait(80) } await still(); [a, b] = await sums();
    check(top3 > 1 && top4 < .3, 'turning one gear strains three and not four', `largest store ${top3.toFixed(2)} against ${top4.toFixed(2)} W`); console.log('         afterwards', JSON.stringify(a), JSON.stringify(b));
    await tap('ring-open'); await tap('ring-closed'); await tap('wish-half'); await still(); const [, , l, t, w, h] = await mid(p, '#ringcanvas'), R = Math.min(w / 2 - 8, h) * .49, x = l + w * .25, y = t + h / 2 - R * .56, r = 40; await p.mouse('mousePressed', x + r, y); for (let k = 1; k <= 60; k++) { await p.mouse('mouseMoved', x + r * Math.cos(k / 60 * 6.283), y - r * Math.sin(k / 60 * 6.283), { down: true }); await p.wait(25) } await p.mouse('mouseReleased', x + r, y); await still(); check((await apart())[0] === '120 120 120', 'dragged once round, the three follow and stay 120 apart', (await apart())[0]);
    console.log('  errors:', p.errors.length ? p.errors : 'none'); bad += p.errors.length; await p.close();
  },
  async widths() {
    await Promise.all([[320, 'light'], [360, 'dark'], [400, ''], [600, 'system-dark'], [720, 'dark'], [840, ''], [1024, 'dark'], [1240, 'dark'], [1700, '']].map(async ([w, theme]) => {
      const p = await open({ w, h: 860, theme, calm: true, touch: w < 700 }), over = await p.ev(`(()=>{const W=document.documentElement.clientWidth;return [document.documentElement.scrollWidth-W,...[...document.querySelectorAll('body *')].filter(e=>{const b=e.getBoundingClientRect();return b.width&&(b.right>W+1||b.left<-1)}).map(e=>e.tagName+'#'+e.id)]})()`);
      const small = await p.ev(`[...document.querySelectorAll('button,.seg label,.tick,input[type=range]')].filter(e=>e.getBoundingClientRect().height<43.5).length`), tiny = await p.ev(`[...document.querySelectorAll('body *')].filter(e=>e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<13).length`);
      check(over.length === 1 && over[0] === 0 && !small && !tiny && !p.errors.length, `${w} wide ${theme || 'default'}`, `overflow ${over.join(' ')} small targets ${small} tiny text ${tiny} errors ${p.errors.length} columns ${await p.ev('gearNet.cols')} paused ${await p.ev(`document.getElementById('play').textContent`) === 'Play'}`); await p.shot(`w-${w}`, true); await p.close();
    }));
  }
};
(async () => { const want = process.argv.slice(2), t0 = Date.now(); for (const n of want.length ? want : Object.keys(jobs)) { console.log(n.toUpperCase()); try { await jobs[n]() } catch (e) { bad++; console.log('  WRONG ', e.message) } } console.log(bad ? `${bad} wrong` : 'all right', `in ${((Date.now() - t0) / 1000).toFixed(0)} s`); process.exit(bad ? 1 : 0) })();
