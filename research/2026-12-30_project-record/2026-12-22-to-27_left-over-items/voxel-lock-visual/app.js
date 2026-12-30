/* Drawing and controls for the five figures. Numerics live in core.js. */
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
function arrow(v,c,a,b,col,wd,alpha){const A=v.P(a),B=v.P(b),dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy),w=Math.max(1.2,wd*B[3]);
  c.globalAlpha=alpha;c.strokeStyle=col;c.fillStyle=col;c.lineWidth=w;c.lineCap='round';
  if(L<w*1.6){c.beginPath();c.arc(B[0],B[1],w*1.25,0,TAU);c.fill();c.globalAlpha=1;return;}
  const ux=dx/L,uy=dy/L,h=Math.min(L*.55,w*3.8);
  c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0]-ux*h*.8,B[1]-uy*h*.8);c.stroke();
  c.beginPath();c.moveTo(B[0],B[1]);c.lineTo(B[0]-ux*h-uy*h*.48,B[1]-uy*h+ux*h*.48);c.lineTo(B[0]-ux*h+uy*h*.48,B[1]-uy*h-ux*h*.48);c.closePath();c.fill();
  c.globalAlpha=1;}
/* two great circles and the poles, so a turning sphere can be seen to turn */
function marks(v,c,p,R,q){const P0=v.P(p);c.lineWidth=Math.max(1,0.03*P0[3]);c.strokeStyle='rgba(237,243,246,.6)';c.lineCap='round';
  for(let circ=0;circ<2;circ++){c.beginPath();let pen=false;
    for(let a=0;a<=44;a++){const t=a/44*TAU,b=circ?[Math.cos(t),Math.sin(t),0]:[Math.cos(t),0,Math.sin(t)];
      const Q=v.P(add(p,mul(qrot(q,b),R)));
      if(Q[2]>=P0[2]){if(pen)c.lineTo(Q[0],Q[1]);else c.moveTo(Q[0],Q[1]);pen=true;}else pen=false;}
    c.stroke();}
  for(const s of [1,-1]){const Q=v.P(add(p,mul(qrot(q,[0,s,0]),R)));
    if(Q[2]>=P0[2]){c.fillStyle=s>0?COL.chalk:COL.dim;c.beginPath();c.arc(Q[0],Q[1],Math.max(1.6,0.075*Q[3]),0,TAU);c.fill();}}}

/* ------------------------------------------------------------- controls */
function seg(id,fn){const el=$(id);el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;
  for(const x of el.querySelectorAll('button'))x.setAttribute('aria-pressed',x===b?'true':'false');fn(b.dataset.v);});}
function playButton(id,fig){const b=$(id);const lab=()=>{b.textContent=fig.play?'Pause':'Play';};lab();
  b.addEventListener('click',()=>{fig.play=!fig.play;lab();});}
const set=(id,t)=>{const el=$(id);if(el.textContent!==String(t))el.textContent=t;};
const num=e=>(Math.abs(e)<0.005?0:e).toFixed(2);
/* 4.9 x 10^12 as HTML, and with raised digits for canvas text */
const sciParts=x=>{let e=Math.floor(Math.log10(x)),m=x/Math.pow(10,e);if(m>=9.95){m=1;e+=1;}return [m.toFixed(1),e];};
const sci=x=>{const [m,e]=sciParts(x);return m+' \u00d7 10<sup>'+String(e).replace('-','\u2212')+'</sup>';};
/* the same on a canvas, ending at xr: a raised exponent drawn small */
const sciDraw=(c,x,unit,xr,y,px)=>{const [m,e]=sciParts(x),mono=cssv('--mono'),a=m+' \u00d7 10',ex=String(e).replace('-','\u2212');
  c.textAlign='left';c.font=px+'px '+mono;const wa=c.measureText(a).width,wu=c.measureText(unit).width;c.font=(px-3)+'px '+mono;const we=c.measureText(ex).width;
  let x0=xr-wa-we-wu;c.font=px+'px '+mono;c.fillText(a,x0,y);c.font=(px-3)+'px '+mono;c.fillText(ex,x0+wa,y-px*0.4);c.font=px+'px '+mono;c.fillText(unit,x0+wa+we,y);};

/* ================================================================ Fig 1 */
const fig1={cv:$('#c1'),mode:'four',apart:0,
  init(){this.view=new View(this.cv,{yaw:.6,pitch:.3,extent:2.6,auto:.3});
    seg('#f1mode',v=>{this.mode=v;this.view.pitch=v==='ring10'?0.85:0.3;this.read();});
    $('#f1apart').addEventListener('input',e=>{this.apart=+e.target.value;});this.read();},
  read(){const cl=CLUSTERS[this.mode];set('#r1n',cl.pos.length);set('#r1c',cl.con.length);
    set('#r1f',freeMotions(gearSystem(cl.pos,cl.con,false)));set('#r1g',freeMotions(gearSystem(cl.pos,cl.con,true)));
    $('#k1ghost').hidden=this.mode!=='ring10';
    set('#s1',this.mode==='four'?'Locked. Every sphere touches the other three, and none can turn without slipping.'
      :'Not locked. Counted alone, the loop can still turn as a gear train.');},
  step(dt){this.view.tick(dt);},
  draw(){const v=this.view,cl=CLUSTERS[this.mode],ring=this.mode==='ring10',f=1+0.75*this.apart;
    v.extent=(ring?5.9:2.55)*(1+0.5*this.apart);const c=v.begin(),items=[],ap=this.apart;
    const pos=cl.pos.map(p=>mul(p,f));
    pos.forEach(p=>items.push({z:v.P(p)[2],f:()=>ball(v,c,p,1,SPR.blue,1)}));
    const link=(a,b,alpha)=>{const n=unit(sub(b,a)),pa=add(a,n),pb=sub(b,n),z=v.P(mul(add(pa,pb),.5))[2];
      const f=k=>()=>{const A=v.P(pa),B=v.P(pb);c.globalAlpha=alpha*k;
        if(ap>0.01){c.strokeStyle=COL.chalk;c.lineWidth=1;c.setLineDash([3,3]);c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke();c.setLineDash([]);}
        c.fillStyle=COL.chalk;for(const E of [A,B]){c.beginPath();c.arc(E[0],E[1],Math.max(2,0.1*E[3]),0,TAU);c.fill();}c.globalAlpha=1;};
      items.push({z:z+0.01,f:f(1)});items.push({z:1e9,f:f(.3)});};
    cl.con.forEach(([i,j])=>link(pos[i],pos[j],1));
    if(ring)cl.outer.forEach((o,k)=>{const p=mul(o,f);items.push({z:v.P(p)[2],f:()=>ball(v,c,p,1,SPR.blue,.26)});link(pos[k],p,.45);});
    paint(items);}
};

/* ================================================================ Fig 2 */
const AXES={up:[0,1,0],side:[1,0,0],tilt:unit([.5,.6,.62])};
const fig2={cv:$('#c2'),cluster:'pair',axis:'up',grip:false,play:!REDUCE,
  init(){this.view=new View(this.cv,{yaw:.42,pitch:.42,extent:2.7,auto:0});
    seg('#f2cluster',v=>{this.cluster=v;this.setup();});
    seg('#f2axis',v=>{this.axis=v;this.solve();});
    seg('#f2twist',v=>{this.grip=v==='grip';this.solve();});
    playButton('#f2play',this);this.setup();},
  setup(){this.cl=CLUSTERS[this.cluster];this.q=this.cl.pos.map(()=>[1,0,0,0]);this.view.pitch=this.cluster==='ring10'?0.8:0.42;this.solve();},
  solve(){const cl=this.cl,sys=gearSystem(cl.pos,cl.con,this.grip),n=sys.n;
    const tau=new Float64Array(3*n);tau.set(AXES[this.axis],0);
    const r=respond(sys,tau),w0=len(r.omega[0]);
    this.jam=w0<1e-6;this.om=r.omega.map(w=>this.jam?[0,0,0]:mul(w,1.5/w0));
    const lm=Math.max(...r.load);this.load=Array.from(r.load,x=>x/Math.max(lm,0.3));
    this.free=freeMotions(sys);
    const turning=this.om.filter(w=>len(w)>1e-4).length;
    set('#r2f',this.free);set('#r2of','of '+3*n);set('#r2t',turning);set('#r2tn','of '+n);
    let s;
    if(this.jam&&this.free===0)s='Locked. No push can turn any sphere without slipping, so the whole push goes into the contacts.';
    else if(this.jam)s='This push jams and goes into the contacts. Other push directions can still turn the cluster.';
    else if(turning===1)s='Only the pushed sphere turns. With twist free, a spin about the line through the contact is not passed on.';
    else if(turning<n)s=turning+' of '+n+' spheres turn.';
    else s='All '+n+' turn together, each one driven through its contacts.';
    set('#s2',s);},
  step(dt){this.view.tick(dt);if(!this.play||this.jam)return;
    this.om.forEach((w,i)=>{const l=len(w);if(l>1e-6)this.q[i]=qunit(qmul(qaxis(mul(w,1/l),l*dt),this.q[i]));});},
  draw(){const v=this.view,cl=this.cl;v.extent=this.cluster==='ring10'?4.7:(this.cluster==='pair'?2.9:3.0);
    const c=v.begin(),items=[];
    cl.pos.forEach((p,i)=>{items.push({z:v.P(p)[2],f:()=>{ball(v,c,p,1,SPR.blue,1);marks(v,c,p,1,this.q[i]);}});
      const w=this.om[i],l=len(w);if(l<1e-4)return;const d=mul(w,1/l),m=l/1.5;
      const a=add(p,mul(d,1.02)),b=add(p,mul(d,1.3+0.75*m)),t0=sub(p,mul(d,1.02)),t1=sub(p,mul(d,1.28));
      items.push({z:v.P(b)[2]+0.02,f:()=>arrow(v,c,a,b,COL.brass,0.085,1)});
      items.push({z:v.P(t1)[2]+0.02,f:()=>{const A=v.P(t0),B=v.P(t1);c.strokeStyle=COL.brass;c.lineWidth=Math.max(1.2,0.085*B[3]);c.lineCap='round';
        c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke();}});});
    cl.con.forEach(([i,j],k)=>{const m=mul(add(cl.pos[i],cl.pos[j]),.5),ld=this.load[k];
      const g=a=>()=>{const Q=v.P(m),r=(0.34+0.5*ld)*Q[3];c.globalAlpha=a*clamp(ld,0,1);c.drawImage(SPR.glow,Q[0]-r,Q[1]-r,2*r,2*r);
        c.globalAlpha=a;c.fillStyle=COL.chalk;c.beginPath();c.arc(Q[0],Q[1],Math.max(1.6,0.07*Q[3]),0,TAU);c.fill();c.globalAlpha=1;};
      items.push({z:v.P(m)[2]+0.01,f:g(1)});items.push({z:1e9,f:g(.45)});});
    items.push({z:2e9,f:()=>{const Q=v.P(cl.pos[0]);c.strokeStyle=COL.chalk;c.lineWidth=1.5;c.setLineDash([5,5]);
      c.beginPath();c.arc(Q[0],Q[1],Q[3]*1.0+5,0,TAU);c.stroke();c.setLineDash([]);}});
    paint(items);}
};

/* ================================================================ Fig 3 */
const FOURFACES=(()=>{const pos=CLUSTERS.four.pos;return [[0,1,2],[0,1,3],[0,2,3],[1,2,3]].map(f=>{let [A,B,C]=f;
  const nrm=cross(sub(pos[B],pos[A]),sub(pos[C],pos[A])),mid=mul(add(add(pos[A],pos[B]),pos[C]),1/3);
  if(dot(nrm,mid)<0){const t=B;B=C;C=t;}return [A,B,C];});})();
function drawBlock(v,c,b,o){const items=[],ctr=b.centre,R=b.R;
  for(let i=0;i<b.n;i++){const p=sub(b.pos[i],ctr),s=b.s[i],hot=o.hot&&o.hot.has(i),skin=b.skin[i];
    const z=v.P(p)[2],dep=clamp(0.3+0.7*(z+R)/(2*R),0.25,1);
    items.push({z,f:()=>ball(v,c,p,0.7071,hot?SPR.warm:SPR.blue,hot?0.62:0.075)});
    const a=sub(p,mul(s,0.3)),e=add(p,mul(s,0.62));
    const held=skin&&o.hold,col=skin?(held?COL.chalk:COL.dim):COL.brass,al=(skin?(held?0.5:0.55):0.95)*dep;
    items.push({z:v.P(e)[2]+0.01,f:()=>{arrow(v,c,a,e,col,0.075,al);
      if(held){const Q=v.P(a),h=Math.max(1.5,0.07*Q[3]);c.globalAlpha=al;c.fillStyle=COL.chalk;c.fillRect(Q[0]-h,Q[1]-h,2*h,2*h);c.globalAlpha=1;}}});}
  if(o.extra)o.extra(items);
  paint(items);}
const fig3={cv:$('#c3'),mode:'four',hold:false,run:false,N:14,frame:0,
  init(){this.view=new View(this.cv,{yaw:.55,pitch:.3,extent:2.9,auto:.22});this.rand=rng(11);this.block=new Block(4);
    seg('#f3mode',v=>{this.mode=v;this.hold=false;this.view.pitch=v==='ring'?0.62:0.3;this.ui();this.reset();});
    seg('#f3hold',v=>{this.hold=v==='on';this.reset();});
    $('#f3n').addEventListener('input',e=>{this.N=+e.target.value;set('#f3nv',this.N);this.reset();});
    $('#f3go').addEventListener('click',()=>this.go());$('#f3reset').addEventListener('click',()=>this.reset());
    this.ui();this.reset();},
  ui(){const m=this.mode,on=$('#f3holdon'),off=$('#f3hold button[data-v="off"]');
    off.setAttribute('aria-pressed','true');on.setAttribute('aria-pressed','false');
    on.disabled=m==='four';on.textContent=m==='four'?'Nothing to hold':(m==='block'?'Hold the outer shell':'Hold the tilt fixed');
    $('#f3nrow').hidden=m!=='ring';
    set('#r3wl',m==='ring'?'Turns of the two angles':'Hedgehogs present');
    $('#k3').innerHTML=m==='ring'
      ?'<span><i class="sw brass"></i>frame axis</span><span><i class="sw aqua"></i>frame twist mark</span><span><i class="sw dot" style="background:var(--brass)"></i>small square: angle 1 across, angle 2 up, one dot per sphere</span>'
      :'<span><i class="sw brass"></i>each sphere&rsquo;s arrow</span>'+(m==='block'?'<span><i class="sw pin"></i>held by hand</span><span><i class="sw dot"></i>gap holding the hedgehog</span>':'');},
  reset(){this.run=false;this.t=0;const r=this.rand;
    if(this.mode==='four')this.s4=CLUSTERS.four.pos.map(p=>{const u=unit(p);return unit([u[0]+.012*(r()-.5),u[1]+.012*(r()-.5),u[2]+.012*(r()-.5)]);});
    if(this.mode==='block'){const b=this.block;b.hedgehog(b.centre,false);let k=0;while(b.sweep(1.7,true)>1e-9&&k<400)k++;this.jit=false;}
    if(this.mode==='ring')this.ring=new Ring23(this.N,7);
    set('#s3','Ready. Press Let it go.');this.read();},
  go(){if(this.run)return;this.run=true;
    if(this.mode==='block'&&!this.hold&&!this.jit){this.block.jitter(0.05,this.rand);this.jit=true;}},
  e4(){let e=0;for(const [i,j] of CLUSTERS.four.con)e+=1-dot(this.s4[i],this.s4[j]);return e;},
  w4(){let a=0;for(const f of FOURFACES)a+=solid(this.s4[f[0]],this.s4[f[1]],this.s4[f[2]]);return Math.round(a/(4*Math.PI));},
  step(dt){this.view.tick(dt);if(!this.run)return;this.t+=dt;
    if(this.mode==='four'){for(let k=0;k<2;k++)for(let i=0;i<4;i++){let S=[0,0,0];for(let j=0;j<4;j++)if(j!==i)S=add(S,this.s4[j]);
      this.s4[i]=unit(add(this.s4[i],mul(S,0.006)));}}
    else if(this.mode==='block'){for(let k=0;k<2;k++)this.block.sweep(0.3,this.hold);}
    else{for(let k=0;k<2;k++)this.hold?this.ring.stepHeld(0.03):this.ring.stepFree(0.018);}
    if((this.frame++&3)===0)this.read();},
  read(){let s=null;
    if(this.mode==='four'){const e=this.e4(),w=this.w4();set('#r3w',w);set('#r3e',num(e));
      if(this.run)s=e<0.01?'Unwound. All four arrows now point the same way and the stored energy is gone.':'Falling off the top of the hill.';}
    else if(this.mode==='block'){const b=this.block,e=b.energy(),ws=b.windings();this.ws=ws;
      set('#r3w',ws.reduce((a,x)=>a+x.w,0));set('#r3e',num(e));
      if(this.run)s=this.hold?'Holding. With the shell held by hand the hedgehog stays where it is.'
        :(ws.length?'Let go. The hedgehog is drifting toward the edge of the block.'
          :(e<0.5?'Unwound. The hedgehog left through the shell and every arrow now agrees.':'Gone. The hedgehog has left the block and the arrows are settling.'));}
    else{const g=this.ring,w=g.windings(),e=g.energy();set('#r3w','('+w[0]+', '+w[1]+')');set('#r3e',num(e));
      const kept=w[0]===2&&w[1]===3;
      if(this.run){if(this.hold)s=kept?(this.t>5?'Holding. With the tilt held fixed, this ring keeps its (2,3).':'Relaxing with the tilt held fixed.')
          :'Lost even with the tilt held. Below 13 spheres the steps between neighbours are too large.';
        else s=kept?'Relaxing. The frames are tilting off the surface that carries the winding.'
          :(e<0.01&&!w[0]&&!w[1]?'Unwound to (0, 0). Every frame now agrees.':'The (2,3) is lost. The rest is unwinding.');}}
    if(s)set('#s3',s);},
  draw(){const v=this.view;
    if(this.mode==='four'){v.extent=3.1;const c=v.begin(),items=[];
      CLUSTERS.four.pos.forEach((p,i)=>{items.push({z:v.P(p)[2],f:()=>ball(v,c,p,1,SPR.blue,.92)});
        const s=this.s4[i],a=add(p,mul(s,0.55)),b=add(p,mul(s,1.95));items.push({z:v.P(b)[2]+0.02,f:()=>arrow(v,c,a,b,COL.brass,0.1,1)});});
      paint(items);return;}
    if(this.mode==='block'){v.extent=4.75;const c=v.begin(),b=this.block,ws=this.ws||[];
      drawBlock(v,c,b,{hold:this.hold,extra:items=>{for(const w of ws){const p=sub(w.cell.c,b.centre);
        items.push({z:1e9,f:()=>{const Q=v.P(p),r=0.75*Q[3];c.globalAlpha=.95;c.drawImage(SPR.glow,Q[0]-r,Q[1]-r,2*r,2*r);c.globalAlpha=1;}});}}});return;}
    const g=this.ring,N=g.N,rho=1/Math.sin(Math.PI/N);v.extent=rho+2.4;const c=v.begin(),items=[];
    for(let i=0;i<N;i++){const t=TAU*i/N,p=[rho*Math.cos(t),0,rho*Math.sin(t)],Q=g.Q[i];
      items.push({z:v.P(p)[2],f:()=>ball(v,c,p,1,SPR.blue,.9)});
      const ax=qrot(Q,[0,1,0]),tw=qrot(Q,[1,0,0]);
      const a1=add(p,mul(ax,0.7)),b1=add(p,mul(ax,1.75)),a2=add(p,mul(tw,0.7)),b2=add(p,mul(tw,1.45));
      items.push({z:v.P(b1)[2]+0.02,f:()=>arrow(v,c,a1,b1,COL.brass,0.1,1)});
      items.push({z:v.P(b2)[2]+0.02,f:()=>arrow(v,c,a2,b2,COL.aqua,0.08,.95)});}
    paint(items);
    /* inset: the two angles of every sphere, each from 0 to a full turn */
    const S=Math.round(Math.min(v.w,v.h)*0.25),x0=22,y0=v.h-S-22,A=g.angles(),norm=a=>((a%TAU)+TAU)%TAU/TAU;
    c.fillStyle='rgba(11,32,50,.9)';c.fillRect(x0,y0,S,S);c.strokeStyle=COL.rule;c.lineWidth=1;c.strokeRect(x0+.5,y0+.5,S,S);
    c.strokeStyle='rgba(236,192,95,.55)';c.lineWidth=1;c.beginPath();
    for(let i=0;i<N;i++){const j=(i+1)%N,ax=norm(A[i][0]),ay=norm(A[i][1]),bx=norm(A[j][0]),by=norm(A[j][1]);
      if(Math.abs(ax-bx)<.5&&Math.abs(ay-by)<.5){c.moveTo(x0+ax*S,y0+S-ay*S);c.lineTo(x0+bx*S,y0+S-by*S);}}
    c.stroke();c.fillStyle=COL.brass;
    for(let i=0;i<N;i++){c.beginPath();c.arc(x0+norm(A[i][0])*S,y0+S-norm(A[i][1])*S,2.6,0,TAU);c.fill();}
    c.fillStyle=COL.dim;c.font='10px '+cssv('--mono');c.textAlign='center';c.fillText('angle 1',x0+S/2,y0+S+14);
    c.save();c.translate(x0-7,y0+S/2);c.rotate(-Math.PI/2);c.fillText('angle 2',0,0);c.restore();c.textAlign='start';}
};

/* ================================================================ Fig 4 */
const fig4={cv:$('#c4'),play:!REDUCE,sign:1,amt:0.45,
  init(){this.w=new Wave2D(132,88,30);this.ctx=this.cv.getContext('2d');
    this.off=document.createElement('canvas');this.off.width=this.w.vx;this.off.height=this.w.vy;this.octx=this.off.getContext('2d');
    this.img=this.octx.createImageData(this.w.vx,this.w.vy);
    const hex=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
    this.g=hex(COL.panel);this.a=hex(COL.aqua);this.d=[4,14,24];
    seg('#f4sign',v=>{this.sign=v==='slow'?1:-1;this.medium();});
    $('#f4amt').addEventListener('input',e=>{this.amt=+e.target.value;this.medium();});
    playButton('#f4play',this);this.medium();
    for(let k=0;k<700;k++)this.w.step();},
  medium(){this.w.setMedium(this.amt,this.sign);set('#r4c',Math.round(100*this.w.centreSpeed()));
    set('#r4b',this.amt<0.03?'not at all':(this.sign>0?'toward the zone':'away from the zone'));
    set('#s4',this.amt<0.03?'No strain effect. The wave crosses in straight fronts.'
      :(this.sign>0?'The fronts lag inside the zone and fold in behind it.':'The fronts run ahead inside the zone and spread apart behind it.'));},
  step(){if(this.play)for(let k=0;k<3;k++)this.w.step();},
  draw(){const cv=this.cv,r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
    const W=Math.max(1,Math.round(r.width*d)),H=Math.max(1,Math.round(r.height*d));if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;}
    const c=this.ctx,w=this.w,nx=w.vx,ny=w.vy,px=this.img.data,g=this.g,a=this.a,dk=this.d;
    for(let y=0;y<ny;y++)for(let x=0;x<nx;x++){const u=clamp(w.at(x,y)/1.5,-1,1),o=4*(y*nx+x),m=u>0?a:dk,t=Math.abs(u)*.82;
      px[o]=g[0]+(m[0]-g[0])*t;px[o+1]=g[1]+(m[1]-g[1])*t;px[o+2]=g[2]+(m[2]-g[2])*t;px[o+3]=255;}
    this.octx.putImageData(this.img,0,0);
    c.setTransform(d,0,0,d,0,0);c.imageSmoothingEnabled=true;c.drawImage(this.off,0,0,r.width,r.height);
    const sx=r.width/nx,sy=r.height/ny,st=7,L=st*sx*0.4;
    c.strokeStyle='rgba(237,243,246,.8)';c.lineWidth=1.3;c.lineCap='round';c.beginPath();
    const tips=[];
    for(let gy=3;gy<ny;gy+=st)for(let gx=3;gx<nx;gx+=st){const th=clamp(w.at(gx,gy),-1.7,1.7)*0.55,X=(gx+.5)*sx,Y=(gy+.5)*sy,dx=Math.sin(th),dy=-Math.cos(th);
      c.moveTo(X-dx*L*.45,Y-dy*L*.45);c.lineTo(X+dx*L,Y+dy*L);tips.push(X+dx*L,Y+dy*L);}
    c.stroke();c.fillStyle=COL.chalk;for(let i=0;i<tips.length;i+=2){c.beginPath();c.arc(tips[i],tips[i+1],1.7,0,TAU);c.fill();}
    if(this.amt>=0.03){const z=w.zone,X=z.x*sx,Y=(z.y-w.pad)*sy,R=z.r*1.25*sx;c.strokeStyle=COL.chalk;c.lineWidth=1.5;c.setLineDash([6,6]);
      c.beginPath();c.arc(X,Y,R,0,TAU);c.stroke();c.setLineDash([]);}}
};

/* ================================================================ Fig 5 */
const fig5={cv:$('#c5'),play:!REDUCE,s:-1.3,dirn:1,hops:0,grab:false,
  init(){this.view=new View(this.cv,{yaw:Math.PI/4,pitch:.3,extent:4.75,auto:0});this.b=new Block(4);this.dir=unit([1,0,1]);
    const b=this.b;b.hedgehog(this.c(),false);let k=0;while(b.sweep(1.7,true)>1e-9&&k<600)k++;
    const sl=$('#f5s');sl.addEventListener('input',e=>{this.s=+e.target.value;});
    sl.addEventListener('pointerdown',()=>{this.grab=true;});
    for(const ev of ['pointerup','pointercancel','change'])sl.addEventListener(ev,()=>{this.grab=false;});
    playButton('#f5play',this);this.apply(true);},
  c(){return add(this.b.centre,mul(this.dir,this.s));},
  apply(first){const b=this.b;b.hedgehog(this.c(),true);for(let k=0;k<6;k++)b.sweep(1.7,true);
    const ws=b.windings(),key=ws.map(w=>w.cell.c.join(',')).join('|');
    if(!first&&key!==this.key&&ws.length)this.hops++;
    if(ws.length||first)this.key=key;this.ws=ws;
    set('#r5w',ws.reduce((a,x)=>a+x.w,0));if(ws.length)set('#r5k',ws[0].cell.nodes.length);set('#r5h',this.hops);
    if(ws.length)set('#s5',ws[0].cell.kind==='four'?'Held in the gap between four spheres that all touch.':'Held in the gap between six spheres.');},
  step(dt){this.view.tick(dt);
    if(this.play&&!this.grab){this.s+=this.dirn*dt*0.3;if(this.s>1.3){this.s=1.3;this.dirn=-1;}if(this.s<-1.3){this.s=-1.3;this.dirn=1;}
      $('#f5s').value=this.s;}
    if(this.s!==this.last){this.apply(false);this.last=this.s;}},
  draw(){const v=this.view,c=v.begin(),b=this.b,hot=new Set();for(const w of this.ws||[])for(const i of w.cell.nodes)hot.add(i);
    drawBlock(v,c,b,{hold:true,hot,extra:items=>{
      const a=mul(this.dir,-1.3),e=mul(this.dir,1.3),p=mul(this.dir,this.s);
      items.push({z:1e9,f:()=>{const A=v.P(a),E=v.P(e),Q=v.P(p);c.strokeStyle=COL.coral;c.globalAlpha=.7;c.lineWidth=1.5;c.setLineDash([4,5]);
        c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(E[0],E[1]);c.stroke();c.setLineDash([]);c.globalAlpha=1;
        c.fillStyle=COL.coral;c.beginPath();c.arc(Q[0],Q[1],5,0,TAU);c.fill();c.strokeStyle=COL.ground;c.lineWidth=1.5;c.stroke();}});}});}
};

/* ================================================================ Fig 6 */
const fig6={cv:$('#c6'),mode:'field',lam:0,
  init(){this.view=new View(this.cv,{yaw:.7,pitch:.32,extent:4.2,auto:.18});this.L=new LockField(3.7);this.F=this.L.field(0);
    seg('#f6mode',v=>{this.mode=v;this.read();});
    $('#f6push').addEventListener('input',e=>{this.lam=+e.target.value;this.F=this.L.field(this.lam);
      if(this.mode!=='field'){this.mode='field';for(const b of $('#f6mode').querySelectorAll('button'))b.setAttribute('aria-pressed',b.dataset.v==='field'?'true':'false');}
      this.read();});
    this.read();},
  read(){const L=this.L,t=2*Math.PI,own=L.ownEdges.map(k=>Math.abs(this.F[k])/t);
    set('#r6a',(Math.abs(this.F[L.shared])/t).toFixed(2));
    set('#r6b',(100*L.extra(this.lam)/LOCK_ENERGY).toFixed(1));
    set('#r6c',this.lam<=0.5?'first cell':'next cell');
    set('#s6',this.mode==='cell'?'One cell: two end spheres joined by three paths of spheres. Each pair of paths is a loop of ten. One number sits on each of the 15 contacts.'
      :(this.lam===0?'At rest. A third of a turn passes through each of the cell\u2019s three loops and a sixth through each of the next six.'
        :(this.lam<=0.5?'Pushed. The loop between the two cells is being wound up toward half a turn. That costs energy.':(this.lam<1?'Over the top at half a turn. The whole turn now sits in the next cell and the loop is unwinding.':'Arrived. The whole turn sits in the next cell, with the same field around it as before.'))));},
  step(dt){this.view.tick(dt);},
  draw(){const v=this.view,L=this.L,cell=this.mode==='cell';v.extent=cell?2.5:4.3;const c=v.begin(),items=[];
    if(cell){
      L.spheres.forEach((p,i)=>{const own=L.own.has(i);if(!own&&len(p)>2.6)return;
        items.push({z:v.P(p)[2],f:()=>ball(v,c,p,0.5,own?SPR.blue:SPR.blue,own?0.95:0.1)});});
      for(const [i,j] of L.contacts){if(!L.own.has(i)||!L.own.has(j))continue;const m=mul(add(L.spheres[i],L.spheres[j]),.5);
        const f=a=>()=>{const Q=v.P(m);c.globalAlpha=a;c.fillStyle=COL.aqua;c.beginPath();c.arc(Q[0],Q[1],Math.max(2.5,0.11*Q[3]),0,TAU);c.fill();c.globalAlpha=1;};
        items.push({z:v.P(m)[2]+0.01,f:f(1)});items.push({z:1e9,f:f(.35)});}
      items.push({z:1e9,f:()=>{const Q=v.P([0,0,0]),r=0.5*Q[3];c.globalAlpha=.9;c.drawImage(SPR.glow,Q[0]-r,Q[1]-r,2*r,2*r);c.globalAlpha=1;}});
      paint(items);return;}
    L.spheres.forEach((p,i)=>{const own=L.own.has(i);items.push({z:v.P(p)[2],f:()=>ball(v,c,p,0.5,own?SPR.warm:SPR.blue,own?0.3:0.07)});});
    const F=this.F,unitF=2*Math.PI/3;
    L.edges.forEach((e,k)=>{const f=F[k],m=Math.abs(f)/unitF;if(m<0.04)return;
      const d=mul(unit(sub(e.b,e.a)),f>0?1:-1),h=0.13+0.3*Math.min(1,m),a=sub(e.mid,mul(d,h)),b=add(e.mid,mul(d,h));
      items.push({z:v.P(e.mid)[2]+0.02,f:()=>arrow(v,c,a,b,COL.brass,0.035+0.11*Math.min(1.5,m),clamp(0.1+1.15*m,0,1))});});
    const at=this.lam<=0.5?[0,0,0]:L.cells[L.other];
    items.push({z:1e9,f:()=>{const Q=v.P(at),r=0.62*Q[3];c.globalAlpha=.95;c.drawImage(SPR.glow,Q[0]-r,Q[1]-r,2*r,2*r);c.globalAlpha=1;}});
    paint(items);
    /* inset: energy against position between the two cells */
    const S=Math.round(Math.min(v.w,v.h)*0.36),H=Math.round(S*0.5),x0=14,y0=v.h-H-26;
    c.fillStyle='rgba(11,32,50,.9)';c.fillRect(x0,y0,S,H);c.strokeStyle=COL.rule;c.lineWidth=1;c.strokeRect(x0+.5,y0+.5,S,H);
    const top=L.extra(0.5),Y=l=>y0+H-6-(H-24)*L.extra(l)/top;
    c.strokeStyle=COL.brass;c.lineWidth=1.5;c.beginPath();for(let k=0;k<=40;k++){const l=k/40,X=x0+6+(S-12)*l;if(k)c.lineTo(X,Y(l));else c.moveTo(X,Y(l));}c.stroke();
    c.fillStyle=COL.coral;c.beginPath();c.arc(x0+6+(S-12)*this.lam,Y(this.lam),4,0,TAU);c.fill();
    c.fillStyle=COL.dim;c.font='10px '+cssv('--mono');c.textAlign='left';c.fillText('first cell',x0,y0+H+13);c.textAlign='right';c.fillText('next cell',x0+S,y0+H+13);
    c.textAlign='left';c.fillText('step: 10.65%',x0+6,y0+12);c.textAlign='start';}
};

/* ================================================================ Fig 7 */
const fig7={cv:$('#c7'),play:false,w:0.5,
  init(){this.ctx=this.cv.getContext('2d');this.ch=new Chain(44);this.setW(0.5);
    $('#f7w').addEventListener('input',e=>{this.setW(+e.target.value);});
    const b=$('#f7push');b.addEventListener('click',()=>{this.play=!this.play;b.textContent=this.play?'Stop pushing':'Push it';});
    $('#f7reset').addEventListener('click',()=>this.setW(this.w));
    const g=$('#f7d');g.addEventListener('input',()=>this.grain());this.grain();},
  setW(w){this.w=w;this.ch.setWidth(w);this.c0=this.ch.centre();set('#f7wv',w.toFixed(1));
    clearTimeout(this.tm);this.tm=setTimeout(()=>{set('#r7b',this.pct(100*chainBarrier(w).share));},REDUCE?0:120);this.read();},
  pct(x){return x>=1?x.toFixed(1):(x>=0.01?x.toFixed(2):'under 0.01');},
  read(){const m=this.ch.centre()-this.c0;set('#r7m',m.toFixed(1));
    set('#s7',!this.play?(Math.abs(m)<0.3?'Ready. Press Push it.':'Stopped.'):(Math.abs(m)<0.45?'Stuck. This push does not carry it over the step to the next grain.':'Gliding. Spread over several grains, the same push carries it along.'));},
  /* the scale strip under the figure */
  grain(){const lg=+$('#f7d').value,d=Math.pow(10,lg);
    $('#f7dv').innerHTML=sci(d)+' m';
    const mass=2.448e-15/d,wide=3.8616e-13/d;
    $('#r7mass').innerHTML=mass>=100||mass<0.1?sci(mass):mass.toFixed(1);
    $('#r7wide').innerHTML=wide>=100?sci(wide):wide.toFixed(1);
    set('#r7light',lg<=-27.295?'yes':'no');this.lg=lg;},
  step(dt){if(!this.play)return;for(let k=0;k<6;k++)this.ch.step(0.05,-0.03,0.15);this.read();},
  draw(){const cv=this.cv,r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
    const W=Math.max(1,Math.round(r.width*d)),H=Math.max(1,Math.round(r.height*d));if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;}
    const c=this.ctx,w=r.width,h=r.height,ch=this.ch,N=ch.N;c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);
    const dx=w/N,y1=h*0.34,Ln=Math.min(h*0.19,34),yA=h*0.93,yB=h*0.66;
    /* how much of the turn is done, grain by grain */
    c.strokeStyle=COL.rule;c.lineWidth=1;c.beginPath();c.moveTo(0,yA);c.lineTo(w,yA);c.moveTo(0,yB);c.lineTo(w,yB);c.stroke();
    c.fillStyle=COL.dim;c.font='10px '+cssv('--mono');c.fillText('one whole turn',6,yB-5);c.fillText('none',6,yA-5);
    /* the line is a loop: near the pattern follow the grains, far from it a whole turn and none are the same state */
    const c0=((ch.centre()%N)+N)%N,reach=Math.max(4,5*this.w);
    const sw=i=>{let s=i-c0;return s-N*Math.round(s/N);};
    const val=i=>{const u=ch.th[i]/TAU,s=sw(i);let f=u-Math.floor(u);
      if(Math.abs(s)<reach){if(s>0&&f<0.25)f=1;else if(s<=0&&f>0.75)f=0;}else f=i>c0?1:0;return f;};
    c.strokeStyle=COL.brass;c.lineWidth=2;c.lineJoin='round';c.beginPath();let prev=null;
    for(let i=0;i<N;i++){const f=val(i),X=(i+.5)*dx,Y=yA-(yA-yB)*f,s=sw(i),rise=s>0&&s<=1;
      if(prev!==null&&(Math.abs(f-prev)<0.5||rise))c.lineTo(X,Y);else c.moveTo(X,Y);prev=f;}
    c.stroke();
    for(let i=0;i<N;i++){const X=(i+.5)*dx,th=ch.th[i],busy=Math.sin(th/2)**2>0.03;
      c.strokeStyle=c.fillStyle=busy?COL.brass:'rgba(166,189,204,.5)';c.lineWidth=busy?2.2:1.4;
      c.beginPath();c.moveTo(X,y1);c.lineTo(X+Math.sin(th)*Ln,y1-Math.cos(th)*Ln);c.stroke();
      c.beginPath();c.arc(X,y1,busy?2.4:1.8,0,TAU);c.fill();}
    /* scale strip: drawn in the second canvas */
    const s2=$('#c7b'),r2=s2.getBoundingClientRect(),W2=Math.max(1,Math.round(r2.width*d)),H2=Math.max(1,Math.round(r2.height*d));
    if(s2.width!==W2||s2.height!==H2){s2.width=W2;s2.height=H2;}
    const g=s2.getContext('2d');g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,r2.width,r2.height);
    const lo=-28.6,hi=-11.6,X=l=>14+(r2.width-28)*(l-lo)/(hi-lo),ym=r2.height*0.52;
    g.strokeStyle=COL.dim;g.lineWidth=1;g.beginPath();g.moveTo(X(lo),ym);g.lineTo(X(hi),ym);g.stroke();
    g.fillStyle=COL.dim;g.font='10px '+cssv('--mono');g.textAlign='center';
    const pow=(e,x,y)=>{g.textAlign='left';g.font='10px '+cssv('--mono');const w1=g.measureText('10').width;g.font='8px '+cssv('--mono');const w2=g.measureText(''+e).width;g.font='10px '+cssv('--mono');const w3=g.measureText(' m').width,x0=x-(w1+w2+w3)/2;
      g.fillText('10',x0,y);g.font='8px '+cssv('--mono');g.fillText(''+e,x0+w1,y-4);g.font='10px '+cssv('--mono');g.fillText(' m',x0+w1+w2,y);g.textAlign='center';};
    for(const e of [-28,-23,-18,-13]){g.beginPath();g.moveTo(X(e),ym-4);g.lineTo(X(e),ym+4);g.stroke();pow(e,X(e),ym+20);}
    const marks=[[Math.log10(5e-28),'1',COL.aqua],[-18,'2',COL.chalk],[Math.log10(2.448e-15),'3',COL.coral],[Math.log10(3.8616e-13),'4',COL.brass]];
    for(const [l,n,col] of marks){g.fillStyle=col;g.beginPath();g.arc(X(l),ym,5,0,TAU);g.fill();g.fillText(n,X(l),ym-15);}
    g.strokeStyle=COL.chalk;g.lineWidth=2;g.beginPath();g.arc(X(this.lg),ym,9.5,0,TAU);g.stroke();g.textAlign='start';}
};

/* ================================================================ Fig 8 */
const fig8={cv:$('#c8'),play:!REDUCE,instep:true,m2:0.3,back:0,through:0,res:null,
  init(){this.ctx=this.cv.getContext('2d');this.L=new Line(300);this.apply();this.L.pulse();
    seg('#f8state',v=>{this.instep=v==='step';$('#f8m').disabled=!this.instep;this.apply();this.send();});
    $('#f8m').addEventListener('input',e=>{this.m2=+e.target.value;this.apply();this.send();});
    $('#f8send').addEventListener('click',()=>this.send());playButton('#f8play',this);
    if(REDUCE)for(let k=0;k<480;k++)this.tick();this.read();},
  apply(){this.L.m2=this.instep?this.m2:0;},
  /* a fresh pulse; keep=true leaves the last measured result on show */
  send(keep){this.L.pulse();this.back=0;this.through=0;if(!keep)this.res=null;this.read();},
  tick(){const L=this.L;L.step();const [a,b]=L.peaks();
    if(L.t>150&&L.t<235&&Math.abs(a)>Math.abs(this.back))this.back=a;
    if(L.t>110&&L.t<230&&Math.abs(b)>Math.abs(this.through))this.through=b;
    if(L.t>=235&&L.t<235+L.dt)this.res={back:this.back,through:Math.abs(this.through)};},
  read(){const L=this.L,r=this.res;set('#r8a',r?num(r.back):'\u2026');set('#r8b',r?num(r.through):'\u2026');
    set('#s8',!r?(L.t<80?'A pulse is on its way to the wall.':'Meeting the wall.')
      :(r.back<-0.9?'Thrown back upside down. To a small wave, a medium with its sphere angles in step is a mirror.'
        :(r.through>0.9&&Math.abs(r.back)<0.1?(this.instep?'Straight through. The tie is too weak to stop this pulse.':'Straight through. With the angles spread, light stays free.')
          :'Partly thrown back, partly let through and smeared out. A weak tie stops only slow waves.')));},
  step(){if(!this.play)return;for(let k=0;k<3;k++)this.tick();if(this.L.t>300)this.send(true);this.read();},
  draw(){const cv=this.cv,r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
    const W=Math.max(1,Math.round(r.width*d)),H=Math.max(1,Math.round(r.height*d));if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;}
    const c=this.ctx,w=r.width,h=r.height,L=this.L,N=L.N,i0=30,i1=N-30,X=i=>(i-i0)/(i1-i0)*w,ym=h*0.52,amp=h*0.36;
    c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);
    const xw=X(L.wall);
    if(this.instep){c.fillStyle='rgba(236,192,95,.12)';c.fillRect(xw,0,w-xw,h);}
    c.strokeStyle=COL.brass;c.globalAlpha=this.instep?1:.55;c.lineWidth=1.5;c.setLineDash([5,5]);c.beginPath();c.moveTo(xw,0);c.lineTo(xw,h);c.stroke();c.setLineDash([]);c.globalAlpha=1;
    c.fillStyle=COL.dim;c.font='11px '+cssv('--mono');c.textAlign='left';c.fillText('free medium',8,16);
    c.textAlign='right';c.fillText(this.instep?'sphere angles in step':'sphere angles spread',w-8,16);c.textAlign='start';
    c.strokeStyle=COL.rule;c.lineWidth=1;c.beginPath();c.moveTo(0,ym);c.lineTo(w,ym);c.stroke();
    c.beginPath();c.moveTo(0,ym);for(let i=i0;i<=i1;i++)c.lineTo(X(i),ym-amp*clamp(L.u[i],-1.2,1.2));c.lineTo(w,ym);c.closePath();
    c.fillStyle='rgba(136,226,211,.18)';c.fill();
    c.strokeStyle=COL.aqua;c.lineWidth=2;c.beginPath();for(let i=i0;i<=i1;i++){const Y=ym-amp*clamp(L.u[i],-1.2,1.2);if(i===i0)c.moveTo(X(i),Y);else c.lineTo(X(i),Y);}c.stroke();}
};

/* ================================================================ Fig 9 */
/* the TKI translation of a pattern of size l carrying one charge e and rest energy hbar c / l */
const TKI={V:l=>1.973270e-7/l,I:l=>4.803205e-11/l,Z:4108.24,LE:Math.log10(3.8616e-13),LG:Math.log10(5e-28)};
const fig9={cv:$('#c9'),lg:TKI.LE,
  init(){this.ctx=this.cv.getContext('2d');const s=$('#f9l');s.value=this.lg;
    s.addEventListener('input',()=>{this.lg=+s.value;this.read();});
    for(const b of $('#f9jump').querySelectorAll('button'))b.addEventListener('click',()=>{this.lg=b.dataset.v==='grain'?TKI.LG:TKI.LE;s.value=this.lg;this.read();});
    this.read();},
  volts(v){return v<999500?(v/1e3).toFixed(0)+' kV':null;},
  read(){const l=Math.pow(10,this.lg),v=TKI.V(l),i=TKI.I(l);
    $('#f9lv').innerHTML=sci(l)+' m';
    $('#r9v').innerHTML=this.volts(v)||sci(v)+' V';$('#r9i').innerHTML=i<999.5?i.toFixed(0)+' A':sci(i)+' A';
    const atE=this.lg>TKI.LE-0.02,atG=this.lg<TKI.LG+0.02;
    set('#s9',atE?'At the electron\u2019s own length: 511 kV and 124 A.':(atG?'At one grain: the same line, at a level about 10\u00b9\u2075 times higher.':'A smaller pattern sits at a higher level. Voltage and current rise by the same factor, so their ratio has not moved.'));},
  step(){},
  draw(){const cv=this.cv,r=cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
    const W=Math.max(1,Math.round(r.width*d)),H=Math.max(1,Math.round(r.height*d));if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;}
    const c=this.ctx,w=r.width,h=r.height;c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);
    const l=Math.pow(10,this.lg),v=TKI.V(l),i=TKI.I(l),lz=Math.log10(TKI.Z),span=16.9,pad=16;
    const lv0=Math.log10(TKI.V(Math.pow(10,TKI.LE)))-1,X=(lgv,lo)=>pad+(w-2*pad)*(lgv-lo)/span;
    const rows=[{name:'voltage',lo:lv0,val:v,txt:this.volts(v),unit:' V',refs:[[TKI.V(3.8616e-13),'electron'],[TKI.V(5e-28),'one grain']]},
      {name:'current',lo:lv0-lz,val:i,txt:i<999.5?i.toFixed(0)+' A':null,unit:' A',refs:[[TKI.I(3.8616e-13),'electron'],[TKI.I(5e-28),'one grain']]},
      {name:'voltage \u00f7 current',lo:lz-span/2,val:TKI.Z,txt:'4,108 \u03a9',refs:[]}];
    const rh=h/3;c.font='10px '+cssv('--mono');
    /* the two moving marks stay one above the other */
    const xm=X(Math.log10(v),rows[0].lo);c.strokeStyle='rgba(236,192,95,.35)';c.lineWidth=1;c.setLineDash([3,4]);c.beginPath();c.moveTo(xm,rh*0.5);c.lineTo(xm,rh*1.5);c.stroke();c.setLineDash([]);
    rows.forEach((R,k)=>{const y=rh*(k+0.5);
      c.fillStyle=COL.dim;c.textAlign='left';c.fillText(R.name,pad,y-16);
      c.fillStyle=COL.chalk;if(R.txt){c.textAlign='right';c.font='12px '+cssv('--mono');c.fillText(R.txt,w-pad,y-15);}else sciDraw(c,R.val,R.unit,w-pad,y-15,12);c.font='10px '+cssv('--mono');
      c.strokeStyle=COL.dim;c.lineWidth=1;c.beginPath();c.moveTo(pad,y);c.lineTo(w-pad,y);
      for(let e=Math.ceil(R.lo);e<=R.lo+span;e++){const x=X(e,R.lo);c.moveTo(x,y-3);c.lineTo(x,y+3);}c.stroke();
      c.fillStyle=COL.dim;
      R.refs.forEach(([val,lab],n)=>{const x=X(Math.log10(val),R.lo);c.strokeStyle=COL.chalk;c.lineWidth=1.5;c.beginPath();c.moveTo(x,y-7);c.lineTo(x,y+7);c.stroke();
        c.textAlign=n?'right':'left';c.fillText(lab,x+(n?4:-4),y+19);});
      const x=X(Math.log10(R.val),R.lo);c.fillStyle=k<2?COL.brass:COL.aqua;c.beginPath();c.arc(x,y,6,0,TAU);c.fill();c.strokeStyle=COL.ground;c.lineWidth=1.5;c.stroke();
      if(k===2){c.fillStyle=COL.dim;c.textAlign='center';c.fillText('the same at every size',x,y+19);}});
    c.textAlign='start';}
};

/* ================================================================ Fig 10 */
/* a charge near a pole: their crossed fields carry a flow of energy round the line between them.
   Flow density at (x along the line, r off it) is s r / (r1^3 r2^3); the picture only changes scale with s. */
const fig10={cv:$('#c10'),s:2,ph:0,
  init(){this.view=new View(this.cv,{yaw:.55,pitch:.34,extent:3.5,auto:.1});
    $('#f10s').addEventListener('input',e=>{this.s=+e.target.value;this.read();});this.read();},
  read(){set('#r10d',this.s.toFixed(1));},
  step(dt){this.view.tick(dt);if(!REDUCE)this.ph+=dt*0.8;},
  draw(){const v=this.view,c=v.begin(),s=this.s,items=[],A=[-s/2,0,0],B=[s/2,0,0];
    const mag=(x,r)=>{const r1=Math.hypot(x+0.5,r),r2=Math.hypot(x-0.5,r);return r/(r1*r1*r1*r2*r2*r2);},ref=mag(0,0.3);
    const fade=clamp(Math.pow(1.5/s,1.3),0.3,1);
    for(const fx of [-0.62,-0.22,0.22,0.62])for(const [fr,n] of [[0.3,8],[0.6,12],[0.95,16]]){
      const m=Math.min(1,mag(fx,fr)/ref),x=fx*s,r=fr*s,hl=r*Math.PI/n*0.62,al=clamp((0.18+0.82*m)*fade,0,1);
      for(let k=0;k<n;k++){const an=this.ph*(0.5+0.5*m)+k*TAU/n,p=[x,r*Math.cos(an),r*Math.sin(an)],t=[0,-Math.sin(an),Math.cos(an)];
        const a=sub(p,mul(t,hl)),b=add(p,mul(t,hl));items.push({z:v.P(p)[2],f:()=>arrow(v,c,a,b,COL.brass,(0.025+0.045*m)*s/2,al)});}}
    items.push({z:-1e9,f:()=>{const P=v.P(A),Q=v.P(B);c.strokeStyle=COL.dim;c.globalAlpha=.6;c.lineWidth=1;c.setLineDash([4,5]);c.beginPath();c.moveTo(P[0],P[1]);c.lineTo(Q[0],Q[1]);c.stroke();c.setLineDash([]);c.globalAlpha=1;}});
    const dot=(p,col,lab)=>items.push({z:v.P(p)[2],f:()=>{const Q=v.P(p);c.fillStyle=col;c.beginPath();c.arc(Q[0],Q[1],7,0,TAU);c.fill();c.strokeStyle=COL.ground;c.lineWidth=2;c.stroke();
      c.fillStyle=COL.chalk;c.font='11px '+cssv('--mono');c.textAlign='center';c.fillText(lab,Q[0],Q[1]-13);c.textAlign='start';}});
    dot(A,COL.brass,'charge');dot(B,COL.coral,'pole');
    paint(items);}
};

/* ------------------------------------------------------------- run */
const figs=[fig1,fig2,fig3,fig4,fig5,fig6,fig7,fig8,fig9,fig10];
const io='IntersectionObserver' in window?new IntersectionObserver(es=>{for(const e of es)e.target._fig.visible=e.isIntersecting;},{rootMargin:'120px'}):null;
for(const f of figs){f.init();f.visible=!io;f.cv._fig=f;if(io)io.observe(f.cv);f.draw();}
let last=0;
function loop(t){const dt=Math.min(0.05,last?(t-last)/1000:0.016);last=t;
  for(const f of figs)if(f.visible){f.step(dt);f.draw();}
  requestAnimationFrame(loop);}
requestAnimationFrame(loop);
window.__figs=figs;
})();
