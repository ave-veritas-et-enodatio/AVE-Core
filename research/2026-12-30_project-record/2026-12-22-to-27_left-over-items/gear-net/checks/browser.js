// opens the page in headless Chrome and hands back a small driver; no packages needed
const { spawn } = require('child_process'), fs = require('fs'), http = require('http'), path = require('path');
const wait = ms => new Promise(r => setTimeout(r, ms));
async function open({ w = 1240, h = 900, theme = '', calm = false, touch = false, port = 9300 + Math.floor(Math.random() * 500), scale = 1, file = path.join(__dirname, '../page/index.html') } = {}) {
  const dir = fs.mkdtempSync('/tmp/chrome-'), args = ['--headless=new', '--no-sandbox', '--hide-scrollbars', '--remote-debugging-port=' + port, '--user-data-dir=' + dir, '--window-size=' + w + ',' + h, 'about:blank'];
  if (process.env.HTTPS_PROXY) args.unshift('--proxy-server=' + process.env.HTTPS_PROXY.replace(/\/$/, ''));
  const chrome = spawn('/usr/bin/google-chrome', args, { stdio: 'ignore' });
  const get = u => new Promise((ok, no) => http.get(u, r => { let s = ''; r.on('data', d => s += d); r.on('end', () => ok(JSON.parse(s))) }).on('error', no));
  let tabs; for (let i = 0; i < 80; i++) { try { tabs = await get(`http://127.0.0.1:${port}/json`); if (tabs.some(t => t.type === 'page')) break } catch {} await wait(100) }
  const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const jobs = {}, errors = [];
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { const j = jobs[d.id]; delete jobs[d.id]; d.error ? j.no(new Error(JSON.stringify(d.error))) : j.ok(d.result) } else if (d.method === 'Runtime.exceptionThrown') errors.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); else if (d.method === 'Runtime.consoleAPICalled' && ['error', 'warning'].includes(d.params.type)) errors.push(d.params.args.map(a => a.value).join(' ')) };
  const send = (method, params = {}) => new Promise((ok, no) => { jobs[++id] = { ok, no }; ws.send(JSON.stringify({ id, method, params })) });
  await send('Runtime.enable'); await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: scale, mobile: touch });
  if (touch) await send('Emulation.setTouchEmulationEnabled', { enabled: true });
  await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: calm ? 'reduce' : 'no-preference' }, { name: 'prefers-color-scheme', value: theme === 'system-dark' ? 'dark' : 'light' }] });
  if (theme && theme !== 'system-dark') await send('Page.addScriptToEvaluateOnNewDocument', { source: `document.documentElement?document.documentElement.dataset.theme='${theme}':addEventListener('DOMContentLoaded',()=>document.documentElement.dataset.theme='${theme}');new MutationObserver((m,o)=>{if(document.documentElement){document.documentElement.dataset.theme='${theme}';o.disconnect()}}).observe(document,{childList:true})` });
  await send('Page.navigate', { url: 'file://' + file });
  const ev = async code => { const r = await send('Runtime.evaluate', { expression: code, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value };
  for (let i = 0; i < 60; i++) { if (await ev(`document.readyState==='complete' && !!globalThis.gearRings`).catch(() => false)) break; await wait(100) }
  await ev('document.fonts.ready.then(()=>1)'); await wait(300);
  const shot = async (name, full = false, clip) => {
    let p = { format: 'png', captureBeyondViewport: full };
    if (full) { const H = await ev('document.documentElement.scrollHeight'); p.clip = { x: 0, y: 0, width: w, height: H, scale: 1 } } if (clip) { p.clip = { ...clip, scale: 1 }; p.captureBeyondViewport = true }
    const r = await send('Page.captureScreenshot', p); fs.writeFileSync(path.join(__dirname, 'shots', name + '.png'), Buffer.from(r.data, 'base64'));
  };
  const mouse = (type, x, y, o = {}) => send('Input.dispatchMouseEvent', { type, x, y, button: type === 'mouseMoved' && !o.down ? 'none' : 'left', buttons: o.down || type === 'mousePressed' ? 1 : 0, clickCount: 1 });
  const finger = (type, pts) => send('Input.dispatchTouchEvent', { type, touchPoints: pts.map(([x, y]) => ({ x, y })) });
  const close = async () => { try { await send('Browser.close') } catch {} chrome.kill(); await wait(200); fs.rmSync(dir, { recursive: true, force: true }) };
  return { ev, shot, mouse, finger, send, wait, close, errors };
}
module.exports = { open, wait };
