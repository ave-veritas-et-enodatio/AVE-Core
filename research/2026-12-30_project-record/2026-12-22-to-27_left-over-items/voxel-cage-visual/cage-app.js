/* Drawing and controls for the cage figure. Geometry lives in cages.js, helpers in core.js. */
(()=>{
'use strict';
const $=s=>document.querySelector(s);
const cssv=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const COL={ground:cssv('--ground'),panel:cssv('--panel'),rule:cssv('--rule'),chalk:cssv('--chalk'),
  dim:cssv('--dim'),brass:cssv('--brass'),coral:cssv('--coral'),aqua:cssv('--aqua')};
const REDUCE=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const TAU=Math.PI*2;

/* ------------------------------------------------------------- sprites */
function ballSprite(stops){const s=144,cv=document.createElement('canvas');cv.width=cv.height=s;const g=cv.getContext('2d');
  const gr=g.createRadialGradient(s*.37,s*.33,s*.03,s*.5,s*.5,s*.5);stops.forEach(([o,c])=>gr.addColorStop(o,c));
  g.fillStyle=gr;g.beginPath();g.arc(s/2,s/2,s/2-1,0,TAU);g.fill();
  g.strokeStyle='rgba(237,243,246,.3)';g.lineWidth=1.5;g.beginPath();g.arc(s/2,s/2,s/2-1.5,0,TAU);g.stroke();return cv;}
function glowSprite(rgb){const s=96,cv=document.createElement('canvas');cv.width=cv.height=s;const g=cv.getContext('2d');
  const gr=g.createRadialGradient(s/2,s/2,0,s/2,s/2,s/2);gr.addColorStop(0,`rgba(${rgb},1)`);gr.addColorStop(.25,`rgba(${rgb},.75)`);gr.addColorStop(1,`rgba(${rgb},0)`);
  g.fillStyle=gr;g.fillRect(0,0,s,s);return cv;}
const SPR={blue:ballSprite([[0,'#a3c8df'],[.45,'#376a8c'],[1,'#133650']]),
  warm:ballSprite([[0,'#fff1c6'],[.45,'#cb9a3c'],[1,'#5c4317']]),
  glow:glowSprite('255,133,98')};

/* ------------------------------------------------------------- 3D view */
class View{
  constructor(cv,o){this.cv=cv;this.ctx=cv.getContext('2d');this.yaw=o.yaw??0.5;this.pitch=o.pitch??0.3;this.extent=o.extent??3;
    this.auto=REDUCE?0:(o.auto??0);this.idle=9;this.drag=null;
    cv.addEventListener('pointerdown',e=>{this.drag={x:e.clientX,y:e.clientY,yaw:this.yaw,pitch:this.pitch,touch:e.pointerType==='touch'};
      try{cv.setPointerCapture(e.pointerId);}catch(_){}cv.style.cursor='grabbing';});
    cv.addEventListener('pointermove',e=>{if(!this.drag)return;this.yaw=this.drag.yaw+(e.clientX-this.drag.x)*0.011;
      if(!this.drag.touch)this.pitch=clamp(this.drag.pitch+(e.clientY-this.drag.y)*0.011,-1.3,1.3);this.idle=0;});
    const end=()=>{this.drag=null;cv.style.cursor='';};
    cv.addEventListener('pointerup',end);cv.addEventListener('pointercancel',end);}
  tick(dt){if(!this.drag){this.idle+=dt;if(this.idle>2.5)this.yaw+=this.auto*dt;}}
  begin(){const r=this.cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
    const W=Math.max(1,Math.round(r.width*d)),H=Math.max(1,Math.round(r.height*d));
    if(this.cv.width!==W||this.cv.height!==H){this.cv.width=W;this.cv.height=H;}
    this.w=r.width;this.h=r.height;const c=this.ctx;c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,this.w,this.h);
    this.cy=Math.cos(this.yaw);this.sy=Math.sin(this.yaw);this.cp=Math.cos(this.pitch);this.sp=Math.sin(this.pitch);
    this.k0=Math.min(this.w,this.h)/(2*this.extent);this.D=this.extent*7;return c;}
  /* world point -> [screen x, screen y, depth toward the viewer, pixels per unit] */
  P(p){const x1=p[0]*this.cy+p[2]*this.sy,z1=-p[0]*this.sy+p[2]*this.cy;
    const y2=p[1]*this.cp-z1*this.sp,z2=p[1]*this.sp+z1*this.cp,f=this.D/(this.D-z2);
    return [this.w/2+x1*this.k0*f,this.h/2-y2*this.k0*f,z2,this.k0*f];}
}
const paint=items=>{items.sort((a,b)=>a.z-b.z);for(const it of items)it.f();};
function ball(v,c,p,R,spr,alpha){const q=v.P(p),r=R*q[3];c.globalAlpha=alpha;c.drawImage(spr,q[0]-r,q[1]-r,2*r,2*r);c.globalAlpha=1;}
/* ------------------------------------------------------------- controls */
function seg(id,fn){const el=$(id);el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;
  for(const x of el.querySelectorAll('button'))x.setAttribute('aria-pressed',x===b?'true':'false');fn(b.dataset.v);});}
const set=(id,t)=>{const el=$(id);if(el.textContent!==String(t))el.textContent=t;};

const ORDER=['twelve','nineClosed','nineOpen','ring6','ring10','srsCell','tet10'];
const INFO={
  twelve:{ext:1.95,pitch:0.38,sym:'cubic',room:'none',
    st:'Held. Twelve contacts, the most that can touch one sphere, and no room to move.'},
  nineClosed:{ext:1.95,pitch:0.3,sym:'threefold',room:'none',
    st:'Held. Three above, three round the middle and three below. Nine contacts and no room to move.'},
  nineOpen:{ext:1.95,pitch:0.42,sym:'threefold',room:'none in the cage, open below',
    st:'Not held. It touches all nine, but one side is open and it can leave that way.'},
  ring6:{ext:1.95,pitch:0.8,sym:'sixfold',room:'none in the plane',
    st:'Held in the plane only. It touches all six, and nothing holds it above or below.'},
  ring10:{ext:2.6,pitch:0.85,sym:'tenfold',room:'0.62 d each way',
    st:'Loose. The hole is 2.24 voxels across. The inner voxel touches nothing and can leave through either face.'},
  srsCell:{ext:2.6,pitch:0.3,sym:'threefold',room:'0.22 d to the nearest two',
    st:'Loose. A voxel fits in the gap and touches nothing. It can pass through each loop of ten into the next gap.'},
  tet10:{ext:1.95,pitch:0.25,sym:'tetrahedral',room:'a hole 0.41 d across',
    st:'No room for a voxel. The gold ball is the largest sphere that fits at the centre: 0.41 of a voxel across.'}
};
const fig={cv:$('#c1'),key:'twelve',apart:0,shake:false,p:[0,0,0],vel:[0,0,0],gone:0,note:'',
  init(){this.G=buildCages();for(const k of ORDER)this.G[k].gears=gearsOf(this.G[k]);
    this.view=new View(this.cv,{yaw:.6,pitch:.42,extent:2,auto:.22});
    seg('#pick',v=>{this.key=v;this.view.pitch=INFO[v].pitch;this.stop();this.read();});
    $('#apart').addEventListener('input',e=>{this.apart=+e.target.value;if(this.shake||this.moved())this.stop();});
    $('#shake').addEventListener('click',()=>{if(this.shake)this.stop();else this.start();});
    $('#back').addEventListener('click',()=>this.stop());
    this.table();this.read();},
  g(){return this.G[this.key];},
  moved(){return len(sub(this.p,this.g().inner))>1e-6;},
  kick(){let u;do{u=[Math.random()*2-1,Math.random()*2-1,Math.random()*2-1];}while(len(u)<0.2||len(u)>1);this.vel=mul(unit(u),1.5);},
  start(){const g=this.g();if(g.ghost){this.note='There is no inner voxel to shake in this one.';this.read();return;}
    this.apart=0;$('#apart').value=0;this.p=g.inner.slice();this.kick();this.shake=true;this.gone=0;this.t=0;this.note='';$('#shake').textContent='Stop shaking';this.read();},
  stop(){this.shake=false;this.gone=0;this.note='';this.p=this.g().inner.slice();$('#shake').textContent='Shake the inner voxel';this.read();},
  read(){const g=this.g(),I=INFO[this.key],held=HELD[this.key];
    set('#rn',g.cage.length);set('#ri',g.ghost?'none':g.innerCon.length);set('#rc',g.cageCon.length);set('#rr',I.room);
    set('#rh',held===null?'no inner voxel':(held?'yes':'no'));
    set('#rg',g.gears.free+' / '+g.gears.grip);set('#rg2','twist free / gripped');
    set('#st',this.note||I.st);
    for(const tr of $('#tb').children)tr.className=tr.dataset.k===this.key?'on':'';},
  table(){const tb=$('#tb');for(const k of ORDER){const g=this.G[k],tr=document.createElement('tr');tr.dataset.k=k;
      const lock=g.gears.free===0?'yes':(g.gears.grip===0?'if gripped':'no'),held=HELD[k];
      const cells=[[$('#pick [data-v='+k+']').textContent,''],[g.ghost?'\u2013':g.innerCon.length,'num'],[g.cageCon.length,'num'],[held===null?'\u2013':(held?'yes':'no'),''],[lock,'']];
      for(const [t,cl] of cells){const td=document.createElement('td');td.textContent=t;if(cl)td.className=cl;tr.appendChild(td);}
      tb.appendChild(tr);}},
  /* the inner voxel as a hard sphere among fixed ones: move, and bounce off whatever it meets */
  step(dt){this.view.tick(dt);if(!this.shake)return;const g=this.g();
    if(this.gone>0){this.gone-=dt;if(this.gone<=0){this.p=g.inner.slice();this.kick();this.note='';this.t=0;this.read();}return;}
    if(HELD[this.key]){if(!this.note){this.note='Shaken, and it does not move. Every way out is blocked by a contact.';this.read();}return;}
    const obs=g.far?g.cage.concat(g.far):g.cage,n=10,h=dt/n;this.t+=dt;
    for(let k=0;k<n;k++){this.p=add(this.p,mul(this.vel,h));
      for(let pass=0;pass<3;pass++)for(const q of obs){const r=sub(this.p,q),L=len(r);if(L<1){const u=mul(r,1/L),vn=dot(this.vel,u);if(vn<0)this.vel=sub(this.vel,mul(u,2*vn));this.p=add(q,u);}}}
    const out=len(sub(this.p,g.inner));
    if(out>(g.far?2.1:INFO[this.key].ext+1.1)){this.gone=1.3;this.note=g.far?'It has left the gap through a loop of ten. Nothing held it.':'It is out. Nothing held it on that side.';this.read();}
    else if(this.t>14&&!this.note){this.kick();this.t=0;}},
  draw(){const v=this.view,g=this.g(),I=INFO[this.key],ap=this.apart,f=1+0.6*ap;v.extent=I.ext*(1+0.55*ap);const c=v.begin(),items=[];
    const pin=this.p,zin=v.P(pin)[2],rin=g.innerD/2,cage=g.cage.map(p=>mul(p,f));
    if(g.far)for(const p of g.far){if(len(p)>3.3)continue;const q=mul(p,f);items.push({z:v.P(q)[2],f:()=>ball(v,c,q,0.5,SPR.blue,0.1)});}
    const Qi=v.P(pin);
    cage.forEach(p=>{const Q=v.P(p),z=Q[2],over=z>zin+0.05&&Math.hypot(Q[0]-Qi[0],Q[1]-Qi[1])<(0.5*Q[3]+rin*Qi[3])*0.97;items.push({z,f:()=>ball(v,c,p,0.5,SPR.blue,over?0.34:0.96)});});
    const visible=this.gone<=0||this.gone>0.9;
    if(visible)items.push({z:zin,f:()=>{const Q=v.P(pin),r=(rin+0.3)*Q[3];c.globalAlpha=.55;c.drawImage(SPR.glow,Q[0]-r,Q[1]-r,2*r,2*r);c.globalAlpha=1;ball(v,c,pin,rin,SPR.warm,1);}});
    const link=(a,b,ra,rb,col)=>{const n=unit(sub(b,a)),pa=add(a,mul(n,ra)),pb=sub(b,mul(n,rb)),z=v.P(mul(add(pa,pb),.5))[2];
      const dr=k=>()=>{const A=v.P(pa),B=v.P(pb);c.globalAlpha=k;
        if(ap>0.01){c.strokeStyle=col;c.lineWidth=1;c.setLineDash([3,3]);c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke();c.setLineDash([]);}
        c.fillStyle=col;for(const E of [A,B]){c.beginPath();c.arc(E[0],E[1],Math.max(1.8,(col===COL.coral?0.055:0.042)*E[3]),0,TAU);c.fill();}c.globalAlpha=1;};
      items.push({z:z+0.01,f:dr(1)});items.push({z:1e9,f:dr(.3)});};
    g.cageCon.forEach(([i,j])=>link(cage[i],cage[j],.5,.5,COL.chalk));
    if(!g.ghost&&visible)for(const i of g.innerCon)if(Math.abs(len(sub(g.cage[i],pin))-1)<0.02)link(pin,cage[i],.5,.5,COL.coral);
    paint(items);}
};
fig.init();fig.visible=true;fig.draw();
let last=0;
function loop(t){const dt=Math.min(0.05,last?(t-last)/1000:0.016);last=t;fig.step(dt);fig.draw();requestAnimationFrame(loop);}
requestAnimationFrame(loop);
window.__fig=fig;
})();
