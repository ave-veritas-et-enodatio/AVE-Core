"""index.html of the page, from the first run's page: same dress, two nets to choose from"""
s=open('/mnt/project-files/voxel-run/page-source/first_index.html').read()
css=s[s.index('<style>'):s.index('</style>')+8]
css=css.replace("#lines td:last-child{font-weight:600}.no{color:var(--red)}","table.v td:last-child{font-weight:600}.no{color:var(--red)}details{margin-top:26px;border-top:2px solid var(--ink)}summary{font:600 17px \"Inter Tight\",Inter,sans-serif;min-height:48px;display:flex;align-items:center;gap:10px;cursor:pointer}summary::before{content:'+';width:1em;font-size:22px}details[open] summary::before{content:'−'}summary::-webkit-details-marker{display:none}.gap{flex:0 0 100%;height:0}.ctl .set{display:flex;gap:0}.ctl .set button+button{border-left:0}")
css=css.replace(".lane q{",".lane u.c,.lane u{transition:none}.lane q{")
head='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Electron in a voxel block</title>
<meta name="claude:search" content="A moving picture of two recorded simulations: one electron stepped in time through a block of 360,448 voxels, once as bubbles of foam thrown at random and once in neat rows. A slice through the block shows each bubble filling with the electron's share while a red ripple of light runs beside it. Switch between foam and neat rows, pushed and at rest, play, pause or scrub. A power triangle and an energy chart follow the same clock. Below: the same push in every direction, nine lines fixed before each run with their verdicts, and the limits. Steel, black, white and red.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600&display=swap">
'''
body='''</head>
<body>
<header class="band field"><div class="in">
<h1>Without a pattern, every direction is alike</h1>
<p>The second run puts the electron on 360,448 bubbles of foam, thrown at random, in place of neat rows. The same push now drives it equally far in three directions, to 0.01 per cent. The slowness has not gone, though. Neat rows lost 4 per cent of the speed along a contact and nothing along an axis. This foam loses 5 per cent every way, and @FINE@ with voxels 0.7 times as large.</p>
<div class="hero">
<div class="left"><div class="plate">
<canvas id="dots" role="img" aria-label="A slice through the block of voxels. A round cloud of filled voxels, the electron, moves to the right while a red ripple, the light, runs ahead of it."></canvas>
<div class="track" id="track" aria-hidden="true"><i></i><em id="s0"></em><b id="law"></b><b id="lM"></b><b id="eM"></b><span id="lT" style="top:3px"></span><span id="eT" style="top:49px"></span></div>
</div>
<div class="ctl"><button id="play" type="button">Pause</button><input id="at" type="range" min="0" max="118" step="1" value="0" aria-label="Tick of the run"><span class="key" id="tick" style="min-width:8.5em">tick 0 of 118</span><span class="gap"></span>
<span class="set" role="group" aria-label="Which voxels"><button id="n0" type="button" aria-pressed="true">No pattern</button><button id="n1" type="button" aria-pressed="false">Neat rows</button></span><span class="set" role="group" aria-label="Which run"><button id="b0" type="button" aria-pressed="true">Pushed, with light</button><button id="b1" type="button" aria-pressed="false">At rest</button></span></div>
</div>
<div class="dial">
<div><div class="big" id="pf">0.00</div><small>speed over light’s, measured</small></div>
<svg viewBox="0 0 320 206" role="img" aria-label="Power triangle. The level side is momentum times c, the upright side is the weight, the slanted side is the energy."><g id="tri"></g></svg>
<div class="strip"><span>Power factor, P/S</span><b id="v"></b><span>S, energy</span><b id="S"></b><span>P, momentum × c</span><b id="P"></b><span>Q, weight</span><b id="Q"></b></div>
</div>
</div>
<p class="key" id="cap"></p>
</div></header>

<section class="band"><div class="in">
<h2>The same push, one direction after the other</h2>
<div class="two">
<div><div class="race" id="race"></div>
<p class="key" id="two"><span><u></u>best direction tried</span><span><u class="c"></u>worst direction tried</span><span>upright line: Einstein’s law, 0.858</span></p><p class="key">Speed at the end, over light’s. Lengths are the electron’s own, 3.9 × 10⁻¹³ m.</p></div>
<div><p><b>What the foam cures.</b> Neat rows have directions, and the electron feels them. Foam has none. Along x, along the diagonal and along a slanted line it goes 8.53 of its own lengths each time.</p>
<p><b>What it doesn’t cure.</b> The voxels are far too coarse here, and foam makes every direction pay for that alike: 3.5 per cent less way than Einstein’s law. On the dial, speed and power factor should be one number, and they end at 0.82 and 0.87. The miss shrinks about with the square of the voxel’s size.</p>
<p><b>For real electrons</b> it would show in the fastest first. Those of 2.3 PeV in the Crab nebula ask for voxels finer than about 3&nbsp;×&nbsp;10⁻³²&nbsp;m on neat rows. On a foam that stands still they ask for 2 to 4&nbsp;×&nbsp;10⁻³⁴&nbsp;m, because the uneven walls throw them off their way. Losing the pattern makes no room for larger voxels, it asks for finer ones.</p><p class="key"><i>Corrected on 26 December: I had 4&nbsp;×&nbsp;10⁻³²&nbsp;m for foam, which counts only the electron’s pace.</i></p></div>
</div>
</div></section>

<section class="band field"><div class="in two">
<div><h2>The push pays, and nothing goes missing</h2>
<svg id="books" role="img" tabindex="0" aria-label="Energy of the electron against time, in kiloelectronvolts. It climbs as it is pushed, and the dashed line of what the push has paid lies on its upper edge."></svg></div>
<div><table id="led"><thead><tr><th>At tick <span id="lt">118</span></th><th style="text-align:right">keV</th></tr></thead><tbody></tbody></table>
<p class="key" style="margin-top:12px">Nobody pays the gap. It comes from how the electron’s energy is read, from three ticks in a row, and on foam with voxels and ticks 0.7 times as large it is @GAPF@.</p></div>
</div></section>

<section class="band"><div class="in">
<h2>Nine lines were fixed before the foam was run</h2>
<table class="stack v" id="lines"><thead><tr><th style="width:34%">What had to happen</th><th>What came out</th><th style="width:19%">Verdict</th></tr></thead><tbody></tbody></table>
<details><summary>The nine lines of the first run, on neat rows</summary>
<table class="stack v" id="lines1"><thead><tr><th style="width:34%">What had to happen</th><th>What came out</th><th style="width:19%">Verdict</th></tr></thead><tbody></tbody></table></details>
</div></section>

<section class="band field"><div class="in">
<h2>What it is, and what it isn’t</h2>
<ul>
<li>Known physics goes in through the rule at each wall: Planck’s constant, light’s speed, 1/137 and the electron’s weight. A pass says that this rule carries an electron and light at once, also on foam, and keeps its books. It is no sign that the vacuum has voxels.</li>
<li>Two numbers are set by hand. Light’s speed is set once for each block, 11 per cent above what the rule has by itself on this foam and 8.5 on the neat rows, so that a slow electron’s inertia fits its energy. A heavier kind of particle would need another setting. And the waves at a voxel that an electron does not use are sent on a quarter beat late.</li>
<li>The foam is held still. What holds it, and what the electron would feel if bubbles changed neighbors, is not asked here.</li>
<li>A voxel is 0.32 of the electron’s length wide in both blocks, 1.2&nbsp;×&nbsp;10⁻¹³&nbsp;m, and so far too coarse. What the runs say about real voxels goes by how fast the misses shrink.</li>
<li>A wall stores light’s field like a plate capacitor, area over gap. That is a working choice and not settled.</li>
<li>One electron only: no second one, no pairs, no light in whole counts. No voxel has a state of its own here, the wave belongs to the whole block. The cloud feels its own field, which a single electron does not.</li>
<li>Another Claude thread has checked it with code of its own and got every saved number back. No person has checked it.</li>
</ul>
<p class="key" style="margin:14px 0 0">Recordings, not a live model. Rule, stepper and outputs: AVE-Core, branch analysis/voxel-pitch-kill-tests, sections 9ZB and 9ZC.</p>
</div></section>

<script>
new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true});
</script>
'''
js=open('/mnt/project-files/voxel-run/page-source/page.js').read()
import json,sys
V=json.load(open('/mnt/project-files/voxel-run/page-source/values.json'))
out=head+css+'\n'+body+'<script>\n'+js+'</script>\n</body>\n</html>\n'
for k,v in V.items(): out=out.replace('@'+k+'@',v)
assert '@' not in out.replace('@media','').replace('css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600','').replace('@keyframes',''), [out[i-40:i+40] for i in range(len(out)) if out[i]=='@' and out[i:i+6]!='@media'][:4]
open('/mnt/project-files/voxel-run/page/index.html','w').write(out)
print(len(out))
