{
const $=i=>document.getElementById(i);
// the two blocks. unit: how many of the file's own steps make one electron length; start and side in those lengths; step: ticks from one look to the next
const nets={foam:{N:118,looks:60,step:2,unit:1,start:9,side:28.2046,marks:[0,40,80,118],run:{pushed:[],rest:[]},dots:{}},
rows:{N:150,looks:51,step:3,unit:3.61696,start:9,side:28.0936,marks:[0,50,100,150],run:{pushed:[],rest:[]},dots:{}}};
let net='foam',scene='pushed',t=0,playing=false,last=null,raf=0,ready=false,pal=null,hover=null,foam=null,walls=null;
const at=()=>nets[net],n0=x=>Math.round(x).toLocaleString('en-US'),sg=(x,d)=>(x>0?'+':x<0?'−':'')+Math.abs(x).toFixed(d);
const rec=()=>at().run[scene],lerp=(k,T=t)=>{const N=at().N,i=Math.min(N-1,Math.floor(T)),u=T-i,a=rec();return a[i][k]*(1-u)+a[i+1][k]*u},len=(k,T)=>lerp(k,T)/at().unit;

// ---------------------------------------------------------------- the lines
const put=(id,rows)=>$(id).tBodies[0].innerHTML=rows.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td${r[2]=='Held'?'':' class="no"'}>${r[2]}</td></tr>`).join('');
put('lines',[
['At rest, it stays put, and nothing in it swings','Moved 0.002 of a spacing. Its cloud widened as any free electron’s does. Energy steady to 0.01 per cent. But the split between in step and out of step swings by 0.4 per cent either way, twice a beat, where I had allowed 0.2: the cloud I started with was not quite pure.','Held, but for the swing'],
['The same push carries it equally far in three directions, to 0.5 per cent','26.62, 26.63 and 26.63 spacings. Speeds at the end 0.818, 0.818 and 0.816.','Held'],
['In every direction 3.3 per cent less way than Einstein’s law gives, and 4.4 per cent slower','3.5 per cent less way, and 4.7 to 5.0 per cent slower. By the first run’s measure, 1 per cent off Einstein, this foam fails everywhere, as I had said.','Held'],
['Voxels 0.7 times as large cut both misses to about half','@L4@','@V4@'],
['The weight falls 5 per cent over the push, and power factor and speed come apart, 0.869 and 0.821','@L5@','@V5@'],
['The books close to 0.1 per cent at every tick, and light takes what Maxwell’s equations say without voxels','Gap 0.02 per cent at most. The field round it took 0.250 keV, and Maxwell’s equations give 0.249 for this cloud on this way.','Held'],
['Less than 1 per cent goes astray in the disorder','0.2 per cent, and 0.06 on the finer foam.','Held'],
['Light goes through it, stays ahead, and runs at 0.991 of long light’s speed','0.9911. It lent the electron at most 0.17 keV.','Held'],
['The slide from its spin is a quarter short','0.32, 0.25 and 0.30 lengths, where Dirac’s equation has 0.42, 0.34 and 0.41. The side is right.','Held']]);
put('lines1',[
['At rest, it stays put and nothing swings','Moved 0.000 of a contact. Energy steady to 0.01 per cent. The cloud widened a little more than I had said, because its thin tails meet round so small a block.','Held, but for the width'],
['Pushed, it keeps Einstein’s law to 1 per cent','31.95 contacts of way against 32.00, and 0.860 of light’s speed against 0.858.','Held'],
['The weight, as reactive power, stays within 1.5 per cent, and the power factor is the speed','Weight 1.3 per cent down at the end. Power factor 0.861, speed 0.860.','Held'],
['The books close to 0.1 per cent at every tick, and light takes 0.3 to 3 keV','Gap 0.01 per cent at most. The light field took 0.27 keV, just under my floor. Maxwell’s equations without voxels give the same 0.27 for this cloud in this closed room. My range came from a point charge in the open.','Held, but for light’s share'],
['The four numbers that an electron does not use stay quiet','2.33 per cent of the whole at the end, as worked out beforehand.','Held'],
['Light goes through it, stays ahead, and runs at 0.9885 of long light’s speed','It did stay ahead, and lent at most 0.2 keV. It ran at 0.982. I had taken one wave’s figure, and a short flash holds shorter waves too: 0.982 for its mix.','Held, but for the flash’s speed'],
['Charge stays whole','To 13 digits. The rule could hardly do otherwise.','Held'],
['As fast along a contact as along an axis, to 1 per cent','4.4 per cent slower. I had said it would fail.','Failed'],
['Voxels half as large cut each miss to a third','Direction 4.4 to 1.4 per cent, light’s lag 1.8 to 0.5, unused numbers 2.3 to 0.7.','Held']]);
const X=v=>(v-.80)/.08*100,race=[['Neat rows, voxels 0.32 lengths wide: along an axis, along a contact',.8596,.8221],['No pattern, just as wide: along x, the diagonal and a slanted line',.8182,.8156],['No pattern, 0.7 times as wide: along x',@SF@,null],['Neat rows, half as wide',.8586,.8467]];
$('race').innerHTML=race.map(([w,a,c])=>{const near=c!=null&&a-c<.006;return`<p>${w}</p><div class="lane"><s style="left:${X(.8583)}%"></s>${c==null?'':`<u class="c" style="left:${X(c)}%"></u>`}<u style="left:${X(a)}%"></u>${c==null||near?'':`<q style="right:${100-X(c)}%;margin-right:14px">${c.toFixed(3)}</q>`}<q style="left:${X(a)}%;margin-left:14px">${near?'0.818, 0.818, 0.816':a.toFixed(3)}</q></div>`}).join('')+`<div class="axis">${[.8,.82,.84,.86,.88].map((v,i)=>`<span style="left:${X(v)}%;transform:translateX(${i==0?0:i==4?-100:-50}%)">${v.toFixed(2)}</span>`).join('')}</div>`;

// ---------------------------------------------------------------- the slice
const cv=$('dots'),cx=cv.getContext('2d'),ROWS=91,WIDE=88,OFF=19;                          // neat rows: the lowest row is row 19 of the block
const rgb=k=>{const e=document.createElement('i');e.style.color=`var(${k})`;document.body.append(e);const c=getComputedStyle(e).color.match(/[\d.]+/g).slice(0,3).map(Number);e.remove();return c};
function colours(){const a=rgb('--ink'),b=rgb('--red');pal={ink:Array.from({length:33},(_,i)=>`rgb(${a.map((v,j)=>Math.round(v+(b[j]-v)*Math.min(1,i/24)))})`),plate:`rgb(${rgb('--plate')})`,wall:`rgb(${rgb('--rule')})`};walls=null}
function field(){const a=at(),f=Math.min(a.looks-1.0001,t/a.step),i=Math.floor(f),A=rec()[i*a.step].field,B=rec()[(i+1)*a.step].field;return{i,u:f-i,e:x=>A?(A[x]*(1-(f-i))+B[x]*(f-i))/99:0}}
function rowsPic(k){                                                                       // k: pixels for a step of 1/sqrt3 of a contact
 const F=field(),D=at().dots[scene],n=ROWS*WIDE,a=F.i*n,b=a+n,u=F.u,lanes=Array.from({length:33},()=>[]),small=.17*k,full=.93*k;
 for(let x=0;x<176;x++){const e=F.e(x);lanes[Math.min(32,Math.round(Math.abs(e)*32))].push([x,e])}
 lanes.forEach((l,q)=>{if(!l.length)return;cx.fillStyle=pal.ink[q];cx.beginPath();
  for(const[x,e]of l){const px=(x+.5)*k,dy=-e*2.1*k;
   for(let r=0;r<ROWS;r++){const Y=ROWS-1-r;                                              // rows are stored from below
    if((r+OFF+x)&1)continue;
    const j=r*WIDE+(x>>1),v=(D[a+j]*(1-u)+D[b+j]*u)/255,R=small+full*v,py=(Y+1)*k+dy;
    cx.moveTo(px+R,py);cx.arc(px,py,R,0,6.2832)}}
  cx.fill()});
}
function foamPic(k){                                                                       // k: pixels for a spacing
 const H=cv.height/2,F=field(),D=at().dots[scene],n=foam.n.length,a=F.i*n,b=a+n,u=F.u,lanes=Array.from({length:33},()=>[]),E=Array.from({length:176},(_,x)=>F.e(x));
 if(!walls){walls=document.createElement('canvas');walls.width=cv.width;walls.height=cv.height;const w=walls.getContext('2d');w.strokeStyle=pal.wall;w.lineWidth=Math.max(.5,k*.045);w.beginPath();
  for(let i=0;i<n;i++){const m=foam.from[i],e=foam.from[i+1];for(let j=m;j<e;j++){const x=(foam.x[i]+foam.dx[j])*k,y=H-(foam.y[i]+foam.dy[j])*k;j==m?w.moveTo(x,y):w.lineTo(x,y)}w.closePath()}w.stroke()}
 cx.drawImage(walls,0,0);
 for(let i=0;i<n;i++){const e=E[Math.max(0,Math.min(175,Math.floor(foam.x[i]/nets.foam.box*176)))];lanes[Math.min(32,Math.round(Math.abs(e)*32))].push(i)}
 lanes.forEach((l,q)=>{if(!l.length)return;cx.fillStyle=pal.ink[q];cx.beginPath();
  for(const i of l){const v=(D[a+i]*(1-u)+D[b+i]*u)/255,s=Math.min(.94,.16+.13*q/32+.8*v),e=E[Math.max(0,Math.min(175,Math.floor(foam.x[i]/nets.foam.box*176)))],px=foam.x[i]*k,py=H-(foam.y[i]+e*SHIFT)*k;
   for(let j=foam.from[i],m=j,z=foam.from[i+1];j<z;j++){const x=px+foam.dx[j]*s*k,y=py-foam.dy[j]*s*k;j==m?cx.moveTo(x,y):cx.lineTo(x,y)}}
  cx.fill()});
}
const SHIFT=.55;
function draw(){
 if(!ready||!cv.width)return;
 const W=cv.width,H=cv.height,a=at();
 cx.fillStyle=pal.plate;cx.fillRect(0,0,W,H);
 net=='rows'?rowsPic(W/176):foamPic(W/a.box);
 // straight ahead, and where the middle is
 const z=W/a.side,x0=a.start*z,y0=H/2,mx=x0+len('x')*z,my=y0-len('y')*z,lw=Math.max(1.5,W/620);
 if(scene=='pushed'){const f=net=='foam';cx.beginPath();cx.moveTo(x0,y0);cx.lineTo(f?Math.min(W*.985,mx+a.start*z):W*.985,y0);if(f){cx.lineWidth=lw*2.8;cx.strokeStyle=pal.plate;cx.stroke()}cx.lineWidth=f?lw*1.2:lw;cx.setLineDash([lw*4,lw*4]);cx.strokeStyle=f?pal.ink[0]:pal.plate;cx.stroke();cx.setLineDash([])}
 cx.lineWidth=lw*2.2;cx.strokeStyle=pal.plate;cx.beginPath();cx.arc(mx,my,lw*5.5,0,6.2832);cx.stroke();
}

// ---------------------------------------------------------------- everything that follows the clock
const pc=x=>(at().start+x)/at().side*100+'%';
function books(){
 const s=$('books'),N=at().N,w=s.clientWidth,h=300,L=46,R=10,T=26,B=34,x=v=>L+v/N*(w-L-R),y=v=>h-B-v/1100*(h-T-B),A=rec();
 const line=(f,rev)=>{const p=A.map((r,i)=>`${x(i).toFixed(1)} ${y(f(r)).toFixed(1)}`);return(rev?p.reverse():p).join('L')};
 let g='';for(const v of[0,250,500,750,1000])g+=`<path d="M${L} ${y(v)}H${w-R}" stroke="var(--rule)"/><text class="s" x="${L-8}" y="${y(v)+4}" text-anchor="end">${v.toLocaleString('en-US')}</text>`;
 for(const v of at().marks)g+=`<text class="s" x="${x(v)}" y="${h-12}" text-anchor="${v==N?'end':v?'middle':'start'}">${v?v:'tick 0'}</text>`;
 g+=`<path d="M${line(r=>r.tie)}L${line(r=>0,1)}Z" fill="var(--ink)"/><path d="M${line(r=>r.S)}L${line(r=>r.tie,1)}Z" fill="var(--mid)" stroke="var(--field)" stroke-width="2"/>`;
 g+=`<path d="M${line(r=>A[0].S+r.paid)}" fill="none" stroke="var(--red)" stroke-width="3" stroke-dasharray="9 6"/>`;
 g+=`<text x="${L}" y="14" class="s">keV</text><text class="w" x="${x(N*.05)}" y="${y(170)}">held in the tie between its halves</text>`;
 if(scene=='pushed')g+=`<text x="${x(N*.973)}" y="${y(480)}" text-anchor="end">in its motion</text><text x="${x(N*.027)}" y="${y(w>520?760:880)}">${w>520?'start, plus what the push paid':'paid by the push'}</text>`;
 else g+=`<text x="${x(N*.05)}" y="${y(600)}">in the motion inside the cloud</text>`;
 const c=x(hover??t);g+=`<path d="M${c} ${T-8}V${h-B}" stroke="var(--ink)" stroke-width="1.5"/>`;
 s.setAttribute('viewBox',`0 0 ${w} ${h}`);s.innerHTML=g;
}
function ledger(){
 const T=hover??t,q=k=>lerp(k,T),A=rec(),dS=q('S')-A[0].S,paid=q('paid'),lent=q('lent'),own=q('own'),gap=paid+lent-dS-own;
 $('lt').textContent=Math.round(T);
 $('led').tBodies[0].innerHTML=[['In, from the push',sg(paid,1)],['Stored in the electron, since the start',sg(dS,1)],['Stored in the field around it',sg(own,2)],['Stored in the light beside it',sg(-lent,2)],['Out','0'],['Gap',sg(gap,2)]].map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td></tr>`).join('');
}
function show(){
 if(!ready)return;
 draw();
 const S=lerp('S'),P=lerp('P'),Q=Math.sqrt(S*S-P*P),k=.268,x0=34,y0=184,X=x0+P*k,Y=y0-Q*k,N=at().N;
 $('pf').textContent=Math.abs(lerp('v')).toFixed(2);$('v').textContent=(P/S).toFixed(2);$('S').textContent=n0(S)+' keV';$('P').textContent=n0(P)+' keV';$('Q').textContent=n0(Q)+' keV';
 $('tri').innerHTML=`<path d="M${x0} ${y0}H${X}V${Y}Z" fill="#2b3339"/><path d="M${x0} ${y0}H${X}" stroke="#b9c3ca" stroke-width="5"/><path d="M${X} ${y0+2.5}V${Y}" stroke="#ff5a4f" stroke-width="5"/><path d="M${x0} ${y0}L${X} ${Y}" stroke="#f1f4f6" stroke-width="5" stroke-linecap="round"/><text x="${X+10}" y="${(y0+Y)/2+5}">Q</text>`+(P>90?`<text x="${(x0+X)/2}" y="${y0+20}" text-anchor="middle">P</text>`:'')+`<text x="${(x0+X)/2-12}" y="${(y0+Y)/2-8}" text-anchor="end">S</text>`;
 const e=len('x'),lit=scene=='pushed',g=at();
 $('s0').style.left=pc(0);$('eM').style.left=pc(e);$('law').style.left=pc(len('law'));$('lM').hidden=$('lT').hidden=!lit;
 $('eT').style.left=pc(e);$('eT').style.transform='translateX(-50%)';$('eT').textContent=lit?`electron, ${Math.max(0,e).toFixed(1)} of its lengths on`:'electron, where it started';
 if(lit){const l=len('light');$('lM').style.left=pc(l);$('lT').style.left=pc(l);$('lT').style.transform=`translateX(-${Math.min(100,Math.max(50,50+(g.start+l-17.1)*7.9))}%)`;$('lT').textContent=`light, ${l.toFixed(1)}`}
 $('at').value=Math.round(t);$('tick').textContent=`tick ${Math.round(t)} of ${N}`;
 if(hover==null){books();ledger()}
}
const caps={foam:{pushed:'A slice through the foam. Each cell is one bubble where the slice cuts it, and it fills with the electron’s share in it. Red marks are shifted and tinted by light’s field, but the voxels do not move. The ring on the track is where Einstein’s law puts the electron: here it falls 0.3 lengths behind. Light is ahead from the first step and ends 6.4 lengths in front. The dashed line is straight ahead: the electron ends 0.3 lengths below it, because it spins.',
rest:'No push and no light. On foam too the electron stays where it is and gives nothing off. Its energy keeps to 0.07 keV in 530, and its own field pays for that. The cloud widens by itself, as any free electron’s does.'},
rows:{pushed:'The first run. Each dot is one voxel in a slice through neat rows, and it swells with the electron’s share in it. Pushed along an axis of the rows, as here, the electron keeps Einstein’s law to 0.2 per cent. Along a contact between neighbors it ends 4 per cent slow. Light ends 5.8 lengths in front.',
rest:'The first run, at rest. The electron stays where it is and gives nothing off, and its energy keeps to 0.06 keV in 530.'}};
function pick(n,s){const u=t/at().N;net=n;scene=s;t=u*at().N;$('n0').setAttribute('aria-pressed',n=='foam');$('n1').setAttribute('aria-pressed',n=='rows');$('b0').setAttribute('aria-pressed',s=='pushed');$('b1').setAttribute('aria-pressed',s=='rest');$('cap').textContent=caps[n][s];$('at').max=at().N}
function frame(now){if(!playing)return;if(last==null)last=now;const N=at().N;t=Math.min(N,t+Math.max(0,now-last)/1e4*N);last=now;show();if(t>=N)stop();else raf=requestAnimationFrame(frame)}
function stop(){playing=false;$('play').textContent=t>=at().N?'Replay':'Play'}
function go(){if(t>=at().N)t=0;playing=true;last=null;$('play').textContent='Pause';cancelAnimationFrame(raf);raf=requestAnimationFrame(frame)}
$('play').onclick=()=>playing?(stop(),show()):go();
$('b0').onclick=()=>{pick(net,'pushed');t=0;playing=false;go()};$('b1').onclick=()=>{pick(net,'rest');t=0;playing=false;go()};
const swap=n=>{pick(n,scene);if(!playing){stop();show()}};                                   // the other block, at the same moment
$('n0').onclick=()=>swap('foam');$('n1').onclick=()=>swap('rows');
$('at').oninput=e=>{t=+e.target.value;stop();show()};
const under=e=>{const r=$('books').getBoundingClientRect(),N=at().N;return Math.max(0,Math.min(N,(e.clientX-r.left-46)/(r.width-56)*N))};
$('books').onpointermove=e=>{if(!ready||playing)return;hover=under(e);books();ledger()};
$('books').onpointerleave=()=>{hover=null;if(ready){books();ledger()}};
$('books').onclick=e=>{if(!ready)return;t=under(e);hover=null;stop();show()};
$('books').onkeydown=e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(d&&ready){e.preventDefault();t=Math.max(0,Math.min(at().N,Math.round(t)+d));stop();show()}};
const size=()=>{const w=Math.round(cv.clientWidth*Math.min(2,devicePixelRatio||1));if(w&&w!=cv.width){cv.width=w;cv.height=Math.round(w*92/176);walls=null}if(!playing)show()};
const roC=new ResizeObserver(size);roC.observe(cv);
const roB=new ResizeObserver(()=>{if(ready&&!playing)books()});roB.observe($('books'));
const theme=()=>{colours();show()};
const moT=new MutationObserver(theme);moT.observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',theme);
async function look(n,s,name){const b=await createImageBitmap(await(await fetch(name+'.png')).blob()),c=document.createElement('canvas');c.width=b.width;c.height=b.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(b,0,0);const d=g.getImageData(0,0,b.width,b.height).data,o=new Uint8Array(b.width*b.height);for(let i=0;i<o.length;i++)o[i]=d[4*i];nets[n].dots[s]=o}
const list=(n,name)=>fetch(name+'.json').then(r=>r.json()).then(a=>a.forEach(r=>nets[n].run[r.run].push(r)));
async function cells(){const c=await(await fetch('cells.json')).json(),n=c.corners.length,m=c.corners.reduce((a,b)=>a+b,0),f={n:c.corners,from:new Int32Array(n+1),x:new Float32Array(n),y:new Float32Array(n),dx:new Float32Array(m),dy:new Float32Array(m)};
 for(let i=0,j=0,p=0;i<n;i++){f.from[i]=j;const k=c.corners[i];let x=0,y=0,sx=0,sy=0;for(let q=0;q<k;q++){x+=c.steps[p++];y+=c.steps[p++];f.dx[j+q]=x/50;f.dy[j+q]=y/50;sx+=x/50;sy+=y/50}
  f.x[i]=sx/k;f.y[i]=sy/k;for(let q=0;q<k;q++){f.dx[j+q]-=f.x[i];f.dy[j+q]-=f.y[i]}j+=k;f.from[i+1]=j}
 nets.foam.box=c.side;foam=f}
pick('foam','pushed');$('cap').textContent='Loading the recorded runs…';
Promise.all([list('rows','run'),list('foam','foam'),cells(),look('rows','pushed','pushed'),look('rows','rest','rest'),look('foam','pushed','foam_pushed'),look('foam','rest','foam_rest')]).then(()=>{ready=true;colours();pick(net,scene);size();if(matchMedia('(prefers-reduced-motion: reduce)').matches){t=at().N;stop();show()}else go()}).catch(e=>{$('cap').textContent='The recorded runs did not load. Reload the page to try again.';console.error(e)});
}
