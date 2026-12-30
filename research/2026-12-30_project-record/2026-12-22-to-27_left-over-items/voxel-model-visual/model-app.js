/* Drawing and controls for "The model today". The few numbers live in model.js, the net of spheres comes from
   tetra.js, shared vector helpers from core.js. Standalone: nothing here comes from the AVE-Core engine. */
(()=>{
'use strict';
const T=window.TET,M=window.MODEL;
const $=s=>document.querySelector(s);
const cssv=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const COL={ground:cssv('--ground'),panel:cssv('--panel'),rule:cssv('--rule'),chalk:cssv('--chalk'),
  dim:cssv('--dim'),brass:cssv('--brass'),coral:cssv('--coral'),aqua:cssv('--aqua'),guess:cssv('--guess'),bad:cssv('--bad')};
const REDUCE=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const TAU=Math.PI*2;
const MONO='"IBM Plex Mono",ui-monospace,Menlo,monospace';
const SANS='"IBM Plex Sans",system-ui,sans-serif';

/* ------------------------------------------------------------- sprites */
function ballSprite(stops){const s=144,cv=document.createElement('canvas');cv.width=cv.height=s;const g=cv.getContext('2d');
  const gr=g.createRadialGradient(s*.37,s*.33,s*.03,s*.5,s*.5,s*.5);stops.forEach(([o,c])=>gr.addColorStop(o,c));
  g.fillStyle=gr;g.beginPath();g.arc(s/2,s/2,s/2-1,0,TAU);g.fill();
  g.strokeStyle='rgba(237,243,246,.3)';g.lineWidth=1.5;g.beginPath();g.arc(s/2,s/2,s/2-1.5,0,TAU);g.stroke();return cv;}
function glowSprite(rgb){const s=96,cv=document.createElement('canvas');cv.width=cv.height=s;const g=cv.getContext('2d');
  const gr=g.createRadialGradient(s/2,s/2,0,s/2,s/2,s/2);gr.addColorStop(0,`rgba(${rgb},1)`);gr.addColorStop(.25,`rgba(${rgb},.75)`);gr.addColorStop(1,`rgba(${rgb},0)`);
  g.fillStyle=gr;g.fillRect(0,0,s,s);return cv;}
const SPR={blue:ballSprite([[0,'#a3c8df'],[.45,'#376a8c'],[1,'#133650']]),
  grey:ballSprite([[0,'#93a9b8'],[.45,'#3f596d'],[1,'#172b3b']]),
  up:ballSprite([[0,'#fff6dc'],[.45,'#f0a63c'],[1,'#6b3f10']]),
  down:ballSprite([[0,'#d9f3ff'],[.45,'#2f8fd6'],[1,'#0c2f5e']]),
  gUp:glowSprite('240,166,60'),gDown:glowSprite('70,160,230'),gChalk:glowSprite('237,243,246'),gBrass:glowSprite('236,192,95')};

/* ------------------------------------------------------------- 3D view */
class View{
  constructor(cv,o){this.cv=cv;this.ctx=cv.getContext('2d');this.yaw=o.yaw??0.5;this.pitch=o.pitch??0.3;this.extent=o.extent??3;this.oy=o.oy??0;
    this.auto=REDUCE?0:(o.auto??0);this.idle=9;this.drag=null;
    cv.addEventListener('pointerdown',e=>{this.drag={x:e.clientX,y:e.clientY,yaw:this.yaw,pitch:this.pitch,touch:e.pointerType==='touch'};
      try{cv.setPointerCapture(e.pointerId);}catch(_){}cv.style.cursor='grabbing';});
    cv.addEventListener('pointermove',e=>{if(!this.drag)return;this.yaw=this.drag.yaw+(e.clientX-this.drag.x)*0.011;
      if(!this.drag.touch)this.pitch=clamp(this.drag.pitch+(e.clientY-this.drag.y)*0.011,-1.3,1.3);this.idle=0;});
    const end=()=>{this.drag=null;cv.style.cursor='';};
    cv.addEventListener('pointerup',end);cv.addEventListener('pointercancel',end);}
  tick(dt){if(!this.drag){this.idle+=dt;if(this.idle>2.5)this.yaw+=this.auto*dt;}}
  begin(){const c=fit(this);this.cy=Math.cos(this.yaw);this.sy=Math.sin(this.yaw);this.cp=Math.cos(this.pitch);this.sp=Math.sin(this.pitch);
    this.k0=Math.min(this.w,this.h)/(2*this.extent);this.D=this.extent*7;return c;}
  /* world point -> [screen x, screen y, depth toward the viewer, pixels per unit] */
  P(p){const x1=p[0]*this.cy+p[2]*this.sy,z1=-p[0]*this.sy+p[2]*this.cy;
    const y2=p[1]*this.cp-z1*this.sp,z2=p[1]*this.sp+z1*this.cp,f=this.D/(this.D-z2);
    return [this.w/2+x1*this.k0*f,this.h*(.5+this.oy)-y2*this.k0*f,z2,this.k0*f];}
  /* a direction in the viewer's frame: [right, up, toward the viewer] */
  dir(n){const x1=n[0]*this.cy+n[2]*this.sy,z1=-n[0]*this.sy+n[2]*this.cy;return [x1,n[1]*this.cp-z1*this.sp,n[1]*this.sp+z1*this.cp];}
}
/* size a canvas to its box and clear it; o gets w and h in CSS pixels */
function fit(o){const r=o.cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
  const W=Math.max(1,Math.round(r.width*d)),H=Math.max(1,Math.round(r.height*d));
  if(o.cv.width!==W||o.cv.height!==H){o.cv.width=W;o.cv.height=H;}
  o.w=r.width;o.h=r.height;const c=o.ctx||(o.ctx=o.cv.getContext('2d'));c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,o.w,o.h);return c;}
const paint=items=>{items.sort((a,b)=>a.z-b.z);for(const it of items)it.f();};
function sprite(c,spr,x,y,r,alpha){if(alpha<=0.01||r<=0.2)return;c.globalAlpha=alpha>1?1:alpha;c.drawImage(spr,x-r,y-r,2*r,2*r);c.globalAlpha=1;}
function text(c,s,x,y,col,align,px,halo,font){c.font=`${px||11}px ${font||MONO}`;c.fillStyle=col;c.textAlign=align||'left';c.textBaseline='middle';
  if(halo){c.strokeStyle=typeof halo==='string'?halo:COL.ground;c.lineWidth=3.5;c.lineJoin='round';c.strokeText(s,x,y);}c.fillText(s,x,y);}
function arrow2(c,x0,y0,x1,y1,col,wd,head){const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy);if(L<2)return;const ux=dx/L,uy=dy/L,h=Math.min(head||9,L*.6);
  c.strokeStyle=col;c.fillStyle=col;c.lineWidth=wd;c.lineCap='round';c.beginPath();c.moveTo(x0,y0);c.lineTo(x1-ux*h*.7,y1-uy*h*.7);c.stroke();
  c.beginPath();c.moveTo(x1,y1);c.lineTo(x1-ux*h-uy*h*.5,y1-uy*h+ux*h*.5);c.lineTo(x1-ux*h+uy*h*.5,y1-uy*h-ux*h*.5);c.closePath();c.fill();}

/* ------------------------------------------------------------- controls */
function seg(id,fn){const el=$(id);el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;
  for(const x of el.querySelectorAll('button'))x.setAttribute('aria-pressed',x===b?'true':'false');fn(b.dataset.v);});}
const set=(id,t)=>{const el=$(id);if(el.textContent!==String(t))el.textContent=t;};
const setH=(id,t)=>{const el=$(id);if(el.dataset.h!==t){el.dataset.h=t;el.innerHTML=t;}};
const sup=n=>String(n).replace('-','\u2212');
const sci=(x,places=1)=>{const [m,e]=M.sciParts(x,places);return `${m}\u00d710<sup>${sup(e)}</sup>`;};
const fmt=(x,n)=>x.toLocaleString('en-US',{minimumFractionDigits:n,maximumFractionDigits:n});

/* ============================================================= Fig. 1  the medium: spheres, surfaces, contacts */
const fig1={cv:$('#c1'),mode:'surf',lam:9,ph:0,
  init(){this.v=new View(this.cv,{yaw:.55,pitch:.26,extent:3.85,auto:.14});
    const net=T.netBall([0,0,0],3.3),n=net.sph.length;
    const c0=net.sph.reduce((s,q)=>add(s,q.p),[0,0,0]).map(x=>x/n);
    this.P=net.sph.map(q=>sub(q.p,c0));this.con=net.con;this.N=unit([1,.2,.34]);
    const deg=new Array(n).fill(0);for(const [a,b] of net.con){deg[a]++;deg[b]++;}
    this.count={n,contacts:net.con.length,inner:deg.filter(d=>d===3).length};
    seg('#show',m=>{this.mode=m;this.words();});
    const sl=$('#lam');sl.addEventListener('input',()=>{this.lam=+sl.value;this.words();});
    this.words();},
  words(){const share=2*Math.sin(Math.PI/this.lam);
    set('#r1c',this.mode==='mat'?'no wave shown':`${fmt(100*share,0)}%`);set('#lamv',`${this.lam} voxel diameters`);
    set('#st1',this.mode==='mat'?'The spheres alone: the part of the material that is never observed directly.':
      this.mode==='surf'?'Each surface swings as one piece. Warm is one way, cool the other. The wave passes from surface to surface.':
      'Each contact glows by the step between the two surfaces it joins. Lengthen the wave and the steps shrink.');},
  step(dt){this.v.tick(dt);if(!REDUCE)this.ph+=dt*2.3;},
  draw(){const v=this.v,c=v.begin(),k=TAU/this.lam,P=this.P,mode=this.mode;
    const u=P.map(p=>Math.cos(k*dot(p,this.N)-this.ph)),items=[];
    P.forEach((p,i)=>{const q=v.P(p),r=.5*q[3];items.push({z:q[2],f:()=>{
      if(mode==='mat')sprite(c,SPR.blue,q[0],q[1],r,1);
      else if(mode==='surf'){sprite(c,SPR.grey,q[0],q[1],r,1);sprite(c,u[i]>0?SPR.up:SPR.down,q[0],q[1],r,Math.abs(u[i])*.95);}
      else{sprite(c,SPR.grey,q[0],q[1],r,.16);c.strokeStyle='rgba(166,189,204,.42)';c.lineWidth=1;c.beginPath();c.arc(q[0],q[1],r-.5,0,TAU);c.stroke();}}});});
    for(const [a,b] of this.con){const m=mul(add(P[a],P[b]),.5),q=v.P(m),s=u[a]-u[b];
      items.push({z:q[2]+.02,f:()=>{
        if(mode==='con'){const m2=Math.min(1,Math.abs(s)/.7);sprite(c,s>0?SPR.gUp:SPR.gDown,q[0],q[1],(.2+.5*Math.sqrt(m2))*q[3],.3+.7*m2);}
        sprite(c,SPR.gChalk,q[0],q[1],.085*q[3],mode==='con'?.9:.75);}});}
    paint(items);
    if(mode!=='mat'){const d=v.dir(this.N),L=Math.hypot(d[0],d[1])||1,ux=d[0]/L,uy=-d[1]/L,ax=184,ay=v.h-17;
      text(c,'the wave runs this way',14,v.h-16,COL.aqua,'left',11,true);arrow2(c,ax-ux*13,ay-uy*13,ax+ux*13,ay+uy*13,COL.aqua,1.7,8);}}
};

/* ============================================================= Fig. 2  one voxel: a surface and a core that trade */
const fig2={cv:$('#c2'),mode:'rest',hand:1,t:0,trace:[],
  init(){seg('#vox',m=>{this.mode=m;this.t=0;this.trace=[];for(const b of $('#hand').querySelectorAll('button'))b.disabled=m!=='hand';this.words();});
    seg('#hand',h=>{this.hand=+h;});
    for(const b of $('#hand').querySelectorAll('button'))b.disabled=true;
    set('#r2e',`${fmt(100*M.leftShare(6),2)}%`);set('#r2f',`${fmt(1e6*M.leftShare(12),0)} parts in a million`);
    this.words();},
  words(){const m=this.mode;
    $('#own-read').hidden=m!=='own';$('#flow-read').hidden=m==='own';
    set('#st2',m==='rest'?'At rest nothing flows. The pull on each link is steady, like a weight hanging on a line.':
      m==='size'?'Energy crosses between the links and the core only while the size changes, and it all comes back.':
      m==='own'?'A core that holds a size of its own hides a mass\u2019s pull within a few grains. Gravity is not hidden like that.':
      'The same exchange with a swirl. Both hands ring at exactly the same frequencies, so the law prefers neither.');},
  step(dt){if(!REDUCE)this.t+=dt;},
  draw(){const c=fit(this),w=this.w,h=this.h,m=this.mode,t=this.t;
    const W=1.9,s=Math.sin(W*t),ds=Math.cos(W*t),moving=m==='size'||m==='hand';
    const cx=w/2,cy=h*.40,R0=Math.min(w,h)*.235,R=R0*(1+(moving?.07*s:0)),rc=R0*.36;
    /* the three neighbours, touching at the contacts */
    const angs=[-Math.PI/2,Math.PI/6+Math.PI*2/3,Math.PI/6];
    c.save();c.beginPath();c.rect(0,0,w,h*.69);c.clip();c.lineWidth=1.4;for(const a of angs){const nx=cx+Math.cos(a)*(R+R0),ny=cy+Math.sin(a)*(R+R0);
      c.strokeStyle='rgba(166,189,204,.5)';c.setLineDash([4,5]);c.beginPath();c.arc(nx,ny,R0,0,TAU);c.stroke();c.setLineDash([]);}c.restore();
    /* body, surface and core */
    const g=c.createRadialGradient(cx,cy,rc*.6,cx,cy,R);g.addColorStop(0,'rgba(55,106,140,.55)');g.addColorStop(1,'rgba(19,54,80,.9)');
    c.fillStyle=g;c.beginPath();c.arc(cx,cy,R,0,TAU);c.fill();
    c.strokeStyle=COL.chalk;c.lineWidth=3;c.beginPath();c.arc(cx,cy,R,0,TAU);c.stroke();
    const lvl=moving?.5+.5*s:.5;
    sprite(c,SPR.gBrass,cx,cy,rc*(2.1+.5*lvl),.35+.4*lvl);
    c.fillStyle='rgba(236,192,95,.9)';c.beginPath();c.arc(cx,cy,rc,0,TAU);c.fill();
    c.strokeStyle='#6b4a14';c.lineWidth=1.2;c.stroke();
    if(m==='own'){c.strokeStyle=COL.coral;c.lineWidth=1.6;c.setLineDash([3,4]);c.beginPath();c.arc(cx,cy,R0*.78,0,TAU);c.stroke();c.setLineDash([]);
      for(let i=0;i<6;i++){const a=i*TAU/6+.3,x0=cx+Math.cos(a)*R0*.78,y0=cy+Math.sin(a)*R0*.78;arrow2(c,x0,y0,cx+Math.cos(a)*R0*.93,cy+Math.sin(a)*R0*.93,COL.coral,1.4,6);}
      text(c,'a core pressing out to a size of its own',cx,cy+R0+15,COL.coral,'center',10.5,true);}
    /* the exchange: beads between surface and core */
    if(m!=='own'){const nb=16,nj=5,flow=moving?ds:0,ph=moving?.5+.5*s:.5;
      for(let i=0;i<nb;i++){const a0=i*TAU/nb+.2;for(let j=0;j<nj;j++){
        /* beads move inward while the voxel grows, outward while it shrinks, and stand still at rest */
        let f=((j+.5)/nj+(moving?-.2*s:0))%1;if(f<0)f+=1;
        const r=rc*1.14+(R-4-rc*1.14)*f,a=a0+(m==='hand'?this.hand*1.15*(1-f):0);
        sprite(c,SPR.gChalk,cx+Math.cos(a)*r,cy+Math.sin(a)*r,2.7,m==='rest'?.3:.4+.5*Math.abs(flow));}}
      if(moving&&Math.abs(flow)>.25){for(let i=0;i<4;i++){const a=i*TAU/4+.78,r0=flow>0?R*.86:rc*1.5,r1=flow>0?rc*1.5:R*.86;
        const tw=m==='hand'?this.hand*.5:0;arrow2(c,cx+Math.cos(a)*r0,cy+Math.sin(a)*r0,cx+Math.cos(a+tw)*r1,cy+Math.sin(a+tw)*r1,COL.brass,1.6,8);}}
      set('#r2a',!moving?'none':Math.abs(flow)<.25?'turning round':flow>0?'into the core':'back to the links');
      set('#r2b',!moving?'steady':`${fmt(100*ph,0)}% of its swing`);}
    /* the pull on each link */
    for(const a of angs){const x0=cx+Math.cos(a)*(R-2),y0=cy+Math.sin(a)*(R-2);sprite(c,SPR.gChalk,x0,y0,6,.95);
      arrow2(c,cx+Math.cos(a)*(R*.62),cy+Math.sin(a)*(R*.62),cx+Math.cos(a)*(R*.93),cy+Math.sin(a)*(R*.93),COL.aqua,1.8,8);}
    text(c,'surface',cx+R*.72,cy-R*.86,COL.chalk,'left',11,true);text(c,'core',cx,cy,'#3a2806','center',11);
    text(c,'a link to a neighbour, pulling',cx,cy-R-13,COL.aqua,'center',10.5,true);
    /* lower strip: a meter for the mode */
    const x0=26,x1=w-16,y0=h*.775,y1=h*.955,pw=x1-x0,ph2=y1-y0;
    c.strokeStyle=COL.rule;c.lineWidth=1;c.beginPath();c.moveTo(x0,y0);c.lineTo(x0,y1);c.lineTo(x1,y1);c.stroke();
    if(m==='own'){/* closing left at r grains: one over distance against a screened fall, both set to 1 at one grain */
      const X=r=>x0+pw*(r-1)/11,Y=f=>y1-ph2*f;
      c.strokeStyle=COL.chalk;c.lineWidth=1.8;c.beginPath();for(let r=1;r<=12;r+=.25){const x=X(r),y=Y(1/r);r===1?c.moveTo(x,y):c.lineTo(x,y);}c.stroke();
      c.strokeStyle=COL.coral;c.lineWidth=2;c.beginPath();for(let r=1;r<=12;r+=.25){const x=X(r),y=Y(M.leftShare(r)/M.leftShare(1)/r);r===1?c.moveTo(x,y):c.lineTo(x,y);}c.stroke();
      text(c,'1',X(1),y1+9,COL.dim,'center',10);text(c,'6',X(6),y1+9,COL.dim,'center',10);text(c,'12 grains from a mass',x1,y1+9,COL.dim,'right',10);
      c.strokeStyle=COL.chalk;c.lineWidth=1.8;c.beginPath();c.moveTo(x1-222,y0+7);c.lineTo(x1-206,y0+7);c.stroke();
      text(c,'measured: one over distance',x1,y0+7,COL.chalk,'right',10.5,true);
      c.strokeStyle=COL.coral;c.lineWidth=2;c.beginPath();c.moveTo(x1-222,y0+23);c.lineTo(x1-206,y0+23);c.stroke();
      text(c,'with a size of its own',x1-34,y0+23,COL.coral,'right',10.5,true);
      text(c,'how far a mass closes the net',x0+4,y0-9,COL.dim,'left',10);}
    else{/* energy held in the core, against time */
      if(!REDUCE){this.trace.push(moving?s:0);if(this.trace.length>pw)this.trace.shift();}
      const n=this.trace.length;c.strokeStyle=COL.brass;c.lineWidth=1.8;c.beginPath();
      for(let i=0;i<n;i++){const x=x1-(n-1-i),y=(y0+y1)/2-this.trace[i]*ph2*.36;i?c.lineTo(x,y):c.moveTo(x,y);}c.stroke();
      c.strokeStyle='rgba(166,189,204,.35)';c.setLineDash([2,4]);c.beginPath();c.moveTo(x0,(y0+y1)/2);c.lineTo(x1,(y0+y1)/2);c.stroke();c.setLineDash([]);
      text(c,'energy held in the core',x0+4,y0-9,COL.dim,'left',10);text(c,'time',x1,y1+9,COL.dim,'right',10);}}
};

/* ============================================================= Fig. 3  the electron as a spinning ring */
const RAMP=(()=>{const dark=[19,49,71],warm=[244,172,66],cool=[52,150,222],out=[];
  for(let i=0;i<=40;i++){const v=i/20-1,a=Math.pow(Math.abs(v),.8),t=v>0?warm:cool;out.push([0,1,2].map(k=>dark[k]+(t[k]-dark[k])*a));}return out;})();
const WINDS={'11':[1,1],'12':[1,2],'22':[2,2],'23':[2,3]};
const fig3={cv:$('#c3'),form:'one',p:2,q:3,ph:0,R:1.5,a:.62,
  init(){this.v=new View(this.cv,{yaw:.5,pitch:.62,extent:2.5,auto:.12,oy:.03});
    seg('#form',f=>{this.form=f;this.words();});
    seg('#wind',k=>{[this.p,this.q]=WINDS[k];this.words();});
    /* quads of the smooth ring, beads of the ring of many */
    this.NP=56;this.NT=20;this.BP=38;this.BT=11;this.words();},
  words(){const {p,q}=this,pr=p*q/6;
    set('#r3a',p);set('#r3b',q);
    set('#r3c',pr===1?'1':`${fmt(pr,2)} to ${fmt(Math.sqrt(pr),2)}`);
    set('#r3cs',pr===1?'the winding taken as the electron':'lighter than the 2, 3; nothing yet forbids it');
    setH('#r3e',this.form==='one'?'The ring is one voxel\u2019s own surface, pierced through, about one grain across. A whole sphere\u2019s surface has no loop that cannot shrink to a point. Pierced, it has exactly two: the long way and the short way.':
      `The ring is built of many voxels and is as wide as the electron. The true count across is at least ${sci(7.7e14)}, not the few drawn, and each is disturbed by about ${sci(3.6e-31)} of its full scale.`);
    set('#st3',`Count the warm bands: ${p} going once round the long way, ${q} going once round the short way. The bands turn because the ring spins.`);},
  step(dt){this.v.tick(dt);if(!REDUCE)this.ph+=dt*1.5;},
  draw(){const v=this.v,c=v.begin(),{p,q,R,a,ph}=this,items=[],L=unit([-.4,.62,.68]);
    const shadeOf=n=>{const d=v.dir(n);return {face:d[2],s:.4+.6*Math.max(0,d[0]*L[0]+d[1]*L[1]+d[2]*L[2])};};
    if(this.form==='one'){const NP=this.NP,NT=this.NT,S=[];
      for(let i=0;i<=NP;i++){S[i]=[];for(let j=0;j<=NT;j++)S[i][j]=v.P(M.ringPoint(R,a,i*TAU/NP,j*TAU/NT).p);}
      for(let i=0;i<NP;i++)for(let j=0;j<NT;j++){const phi=(i+.5)*TAU/NP,th=(j+.5)*TAU/NT,g=M.ringPoint(R,a,phi,th),sh=shadeOf(g.n);
        if(sh.face<-.12)continue;const A=S[i][j],B=S[i+1][j],C=S[i+1][j+1],D=S[i][j+1];
        const val=Math.cos(p*phi+q*th-ph),k=RAMP[Math.round((val+1)*20)],col=`rgb(${k[0]*sh.s|0},${k[1]*sh.s|0},${k[2]*sh.s|0})`;
        items.push({z:(A[2]+B[2]+C[2]+D[2])/4,f:()=>{c.fillStyle=col;c.strokeStyle=col;c.lineWidth=.7;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.lineTo(C[0],C[1]);c.lineTo(D[0],D[1]);c.closePath();c.fill();c.stroke();}});}}
    else{const BP=this.BP,BT=this.BT;
      for(let i=0;i<BP;i++)for(let j=0;j<BT;j++){const phi=(i+(j%2)*.5)*TAU/BP,th=j*TAU/BT,g=M.ringPoint(R,a,phi,th),Q=v.P(g.p);
        const val=Math.cos(p*phi+q*th-ph),rr=(.105+.05*Math.cos(th))*Q[3];
        items.push({z:Q[2],f:()=>{sprite(c,SPR.grey,Q[0],Q[1],rr,1);sprite(c,val>0?SPR.up:SPR.down,Q[0],Q[1],rr,Math.abs(val)*.95);}});}}
    /* the two ways round, and the axis of the kept turning */
    const segs=(pts,col,wd,dash)=>{for(let i=0;i<pts.length-1;i++){const A=v.P(pts[i]),B=v.P(pts[i+1]);
      items.push({z:(A[2]+B[2])/2+.03,f:()=>{c.strokeStyle=col;c.lineWidth=wd;c.lineCap='round';if(dash&&i%2)return;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke();}});}};
    const long=[],short=[],phi0=-v.yaw+Math.PI*.5+.55;
    for(let i=0;i<=72;i++){long.push(M.ringPoint(R,a*1.07,i*TAU/72,0).p);short.push(M.ringPoint(R,a*1.09,phi0,i*TAU/72).p);}
    segs(long,COL.brass,2.2);segs(short,COL.aqua,2.2);
    const ax=[];for(let i=0;i<=24;i++)ax.push([0,-1.55+3.2*i/24,0]);segs(ax,COL.chalk,1.5,true);
    paint(items);
    const top=v.P([0,1.65,0]),t2=v.P([0,1.98,0]);arrow2(c,top[0],top[1],t2[0],t2[1],COL.chalk,1.8,9);
    text(c,'kept turning',t2[0]+9,t2[1]+2,COL.chalk,'left',11,true);
    const lp=v.P(M.ringPoint(R,a*1.07,phi0+2.2,0).p);text(c,`the long way: ${p}`,clamp(lp[0],60,v.w-60),lp[1]+14,COL.brass,'center',11.5,true);
    const sp=v.P(M.ringPoint(R,a*1.09,phi0,Math.PI*.5).p);text(c,`the short way: ${q}`,clamp(sp[0],64,v.w-64),sp[1]-13,COL.aqua,'center',11.5,true);}
};

/* ============================================================= Fig. 4  minus one looking out, an average looking in */
const fig4={cv:$('#c4'),acc:0,lightAge:0,
  init(){const W=this.W=new M.TwoWaves();
    /* the time average of its own wave, taken once over many crossings */
    const tmp=new M.TwoWaves(),sum=new Float64Array(tmp.N),n=6016;for(let s=0;s<n;s++){tmp.step();for(let i=0;i<tmp.N;i++)sum[i]+=tmp.A[i]*tmp.A[i];}
    let mx=0;for(let i=0;i<tmp.N;i++){sum[i]/=n;if(sum[i]>mx)mx=sum[i];}this.env=sum;this.envMax=mx;this.span=W.b-W.a;
    seg('#wall',m=>{W.mirror=m==='both';W.sendLight();this.lightAge=0;this.words();});
    $('#send').addEventListener('click',()=>{W.sendLight();this.lightAge=0;});this.words();},
  words(){set('#st4',this.W.mirror?'Now the wall turns outside light back as well. Hard X-rays and gamma rays rule this out: short waves would scatter 7,042 times too strongly.':
    'The ring\u2019s own wave cannot run outside, so it is turned back, upside down, every time. Outside light runs straight through and meets only the average.');},
  step(dt){if(REDUCE)return;const W=this.W;this.acc+=dt*120;let n=Math.min(12,Math.floor(this.acc));this.acc-=n;while(n-->0)W.step();
    this.lightAge+=dt;if(this.lightAge>7.5){W.sendLight();this.lightAge=0;}
    if(W.t>2300){const B=W.B.slice(),Bv=W.Bv.slice(),sent=W.sent;W.reset();W.B.set(B);W.Bv.set(Bv);W.sent=sent-2300;}},
  draw(){const c=fit(this),w=this.w,h=this.h,W=this.W,N=W.N,X=i=>8+(w-16)*i/(N-1),y0=h*.56,amp=h*.30;
    const xa=X(W.a),xb=X(W.b);
    c.fillStyle='rgba(236,192,95,.07)';c.fillRect(xa,10,xb-xa,h-20);
    /* the time average, as a soft hump */
    c.fillStyle='rgba(194,189,255,.22)';c.beginPath();c.moveTo(X(0),y0);for(let i=0;i<N;i++)c.lineTo(X(i),y0-amp*.62*this.env[i]/this.envMax);c.lineTo(X(N-1),y0);c.closePath();c.fill();
    c.strokeStyle='rgba(194,189,255,.75)';c.lineWidth=1.2;c.setLineDash([4,4]);c.beginPath();for(let i=0;i<N;i++){const y=y0-amp*.62*this.env[i]/this.envMax;i?c.lineTo(X(i),y):c.moveTo(X(i),y);}c.stroke();c.setLineDash([]);
    c.strokeStyle='rgba(166,189,204,.35)';c.lineWidth=1;c.beginPath();c.moveTo(X(0),y0);c.lineTo(X(N-1),y0);c.stroke();
    for(const x of [xa,xb]){c.strokeStyle=W.mirror?COL.bad:COL.brass;c.lineWidth=W.mirror?3:2;c.beginPath();c.moveTo(x,12);c.lineTo(x,h-12);c.stroke();}
    const wave=(u,col,wd,i0,i1)=>{c.strokeStyle=col;c.lineWidth=wd;c.lineJoin='round';c.beginPath();for(let i=i0;i<=i1;i++){const y=y0-amp*u[i];i>i0?c.lineTo(X(i),y):c.moveTo(X(i),y);}c.stroke();};
    wave(W.B,COL.aqua,2,0,N-1);wave(W.A,'#f0a63c',2.4,W.a-5,W.b+5);
    text(c,'inside the ring',(xa+xb)/2,h-17,COL.brass,'center',10.5,true);text(c,'the bulk',(X(0)+xa)/2,h-17,COL.dim,'center',10.5,true);text(c,'the bulk',(xb+X(N-1))/2,h-17,COL.dim,'center',10.5,true);
    text(c,'wall',xa,9,COL.dim,'center',10);text(c,'wall',xb,9,COL.dim,'center',10);
    /* readouts, measured from the strip */
    const hits=Math.max(0,Math.floor((W.t+this.span/2)/this.span)),pk=W.peak(W.A,W.a,W.b);
    const mid=Math.abs(((W.t+this.span/2)%this.span))<9||Math.abs(((W.t+this.span/2)%this.span)-this.span)<9;
    set('#r4a',`${hits} ${hits===1?'time':'times'}`);
    if(!mid)set('#r4b',pk<0?'upside down':'as sent');
    let out=0;for(let i=0;i<W.a-4;i++)out=Math.max(out,Math.abs(W.A[i]));for(let i=W.b+5;i<N;i++)out=Math.max(out,Math.abs(W.A[i]));
    this.outMax=Math.max(this.outMax||0,out);set('#r4d',this.outMax<1e-3?'under 0.1%':`${fmt(100*this.outMax,1)}%`);
    let im=0;for(let i=1;i<N;i++)if(Math.abs(W.B[i])>Math.abs(W.B[im]))im=i;const bp=Math.abs(W.B[im]);
    const age=W.t-W.sent;
    set('#r4c',bp<.05?'gone by':W.mirror?(age<96?'on its way in':'turned back, upside down'):im>W.b?'through, unchanged':im>=W.a?'crossing the ring':'on its way in');}
};

/* ============================================================= Fig. 5  which ring: how wide, how heavy, how magnetic */
const RINGS={
  seat:{m:5e-28,col:'#edf3f6',name:'one pierced voxel: a grain across, or less',lens:`${sci(1.3e-15)} <small>or less</small>`,al:'Weight, as the whole electron',
    a:`${sci(1.9e15)} <small>electrons or more</small>`,b:'not worked',
    say:'Its surface can carry the 2 and the 3. As the whole electron it is too heavy by fifteen places. It can only be the seat.',tag:'failed',tagText:'Failed as the whole electron'},
  el:{m:9.55e-13,col:'#88e2d3',name:'ring keeping electric flux',lens:'2.47',al:'Weight',
    a:'one electron, put in',b:'not worked',
    say:'About the electron\u2019s own length. This is reach and not a test: it rests on an estimate and on putting the weight in. It still needs carriers in step on the ring alone, a pull, and a wall only its own wave meets.',tag:'open',tagText:'Still standing'},
  m2:{m:1.12e-9,col:'#ffa3b0',name:'ring keeping magnetic flux, h/2e',lens:'2,902',al:'Weight',
    a:'one electron, put in',b:'9.6 or more',
    say:'As wide as a small molecule, which every scattering experiment would see, and at least 9.6 times too magnetic.',tag:'failed',tagText:'Failed'},
  m1:{m:4.48e-9,col:'#ffa3b0',name:'ring keeping magnetic flux, h/e',lens:'11,607',al:'Weight',
    a:'one electron, put in',b:'71 or more',
    say:'Nine nanometres across and at least 71 times too magnetic.',tag:'failed',tagText:'Failed'}};
const fig5={cv:$('#c5'),sel:'el',
  init(){seg('#kind',k=>{this.sel=k;this.words();});this.words();},
  words(){const r=RINGS[this.sel];
    setH('#r5a',this.sel==='seat'?`${sci(5e-28,0)} m <small>or less</small>`:`${sci(r.m,2)} m`);
    setH('#r5b',r.lens);set('#r5al',r.al);setH('#r5c',r.a);set('#r5d',r.b);
    const tg=$('#r5tag');tg.className='tag '+r.tag;tg.textContent=r.tagText;set('#st5',r.say);},
  step(){},
  draw(){const c=fit(this),w=this.w,h=this.h,x0=14,x1=w-14,e0=-29,e1=-7,X=m=>x0+(x1-x0)*(Math.log10(m)-e0)/(e1-e0),ya=h*.45;
    c.strokeStyle=COL.dim;c.lineWidth=1.2;c.beginPath();c.moveTo(x0,ya);c.lineTo(x1,ya);c.stroke();
    for(let e=-28;e<=-8;e++){const x=X(10**e),big=e%4===0;c.strokeStyle=big?COL.dim:COL.rule;c.beginPath();c.moveTo(x,ya-(big?6:3));c.lineTo(x,ya+(big?6:3));c.stroke();
      if(big){c.font=`10px ${MONO}`;c.fillStyle=COL.dim;c.textAlign='center';c.textBaseline='middle';const s='10',tw=c.measureText(s).width;c.fillText(s,x-4,ya+17);c.font=`8px ${MONO}`;c.textAlign='left';c.fillText(sup(e),x-4+tw/2+1,ya+13);}}
    text(c,'metres',x1,ya+33,COL.dim,'right',10);
    /* fixed marks, below the line */
    const fixed=[[5e-28,'the grain, at most','left'],[2.8e-19,'limit on a sharp seat','center'],[3.8616e-13,'the electron\u2019s own length','right']];
    fixed.forEach(([m,s,al],i)=>{const x=X(m),y=ya+50+i*16;c.strokeStyle='rgba(237,243,246,.55)';c.lineWidth=1;c.setLineDash([2,3]);c.beginPath();c.moveTo(x,ya+27);c.lineTo(x,y-7);c.stroke();c.setLineDash([]);
      c.fillStyle=COL.chalk;c.beginPath();c.arc(x,ya,2.6,0,TAU);c.fill();
      text(c,s,al==='left'?x-3:al==='right'?Math.min(x+4,x1):x,y,COL.chalk,al==='right'?'right':al,10.5,true);});
    /* the four candidates, above the line */
    for(const k of ['seat','el','m2','m1']){const r=RINGS[k],x=X(r.m),on=k===this.sel,y=ya-(on?30:15);
      c.strokeStyle=on?r.col:'rgba(166,189,204,.6)';c.lineWidth=on?2:1;c.beginPath();c.moveTo(x,ya-3);c.lineTo(x,y+6);c.stroke();
      c.fillStyle=on?r.col:COL.panel;c.strokeStyle=on?r.col:COL.dim;c.lineWidth=1.4;c.beginPath();c.moveTo(x,y-6);c.lineTo(x+6,y);c.lineTo(x,y+6);c.lineTo(x-6,y);c.closePath();c.fill();c.stroke();
      if(on){const al=x<w*.3?'left':x>w*.7?'right':'center';text(c,r.name,al==='left'?x-6:al==='right'?x+6:x,y-17,r.col,al,11.5,true);}}
}
};

/* ============================================================= Fig. 6  two partners with a link, and nothing held open */
const LINKS={none:0,small:.045,large:.12};
const fig6={cv:$('#c6'),acc:0,link:'large',gone:0,
  init(){this.S=new M.Partners();this.S.th=LINKS[this.link];
    seg('#link',k=>{this.link=k;this.S.th=LINKS[k];this.S.reset();this.gone=0;this.words();});
    $('#again').addEventListener('click',()=>{this.S.reset();this.gone=0;});this.words();},
  words(){set('#st6',this.link==='none'?'No link. The wave stays on the line it began on and runs off at light\u2019s speed. It cannot rest.':
    this.link==='small'?'A small link. Each line is turned into the other, slowly. The pair no longer runs off, but it is a light wave: it drifts and spreads quickly.':
    'A larger link. The pair trades faster, stays nearly where it began, and spreads slowly: more link, more inertia.');},
  step(dt){if(REDUCE)return;const S=this.S;this.acc+=dt*60;let n=Math.min(8,Math.floor(this.acc));this.acc-=n;while(n-->0)S.step();
    const m=S.measure();if(m.tot<.03*S.e0||S.t>1500||(this.link!=='none'&&m.tot<.9*S.e0)){this.gone+=dt;if(this.gone>1.3){S.reset();this.gone=0;}}},
  draw(){const c=fit(this),w=this.w,h=this.h,S=this.S,N=S.N,X=i=>8+(w-16)*i/(N-1),y1=h*.31,y2=h*.69,amp=h*.2;
    /* the link, drawn as rungs between the two lines */
    if(S.th){c.strokeStyle=COL.guess;c.lineWidth=1;c.globalAlpha=this.link==='large'?.5:.26;c.setLineDash([2,4]);
      for(let i=10;i<N;i+=20){c.beginPath();c.moveTo(X(i),y1+4);c.lineTo(X(i),y2-4);c.stroke();}c.setLineDash([]);c.globalAlpha=1;}
    for(const y of [y1,y2]){c.strokeStyle='rgba(166,189,204,.4)';c.lineWidth=1;c.beginPath();c.moveTo(X(0),y);c.lineTo(X(N-1),y);c.stroke();}
    const wave=(u,y0,col)=>{c.strokeStyle=col;c.lineWidth=2.2;c.lineJoin='round';c.beginPath();for(let i=0;i<N;i+=2){const y=y0-amp*u[i];i?c.lineTo(X(i),y):c.moveTo(X(i),y);}c.stroke();};
    wave(S.u,y1,'#f0a63c');wave(S.w,y2,'#46a0e6');
    text(c,'line one carries its wave this way',12,13,'#f0a63c','left',10.5,true);arrow2(c,w-46,13,w-14,13,'#f0a63c',1.6,8);
    text(c,'line two carries its wave this way',w-12,h-13,'#46a0e6','right',10.5,true);arrow2(c,46,h-13,14,h-13,'#46a0e6',1.6,8);
    if(S.th)text(c,'the link',14,(y1+y2)/2,COL.guess,'left',10.5,true);
    const m=S.measure(),left=m.tot>.03*S.e0;
    set('#r6a',left?`${fmt(100*m.one/m.tot,0)}%`:'gone');set('#r6b',left?`${fmt(100*m.two/m.tot,0)}%`:'gone');
    if(S.t>20&&left)set('#r6c',`${fmt(100*Math.abs(m.centre-S.x0)/S.t,0)}% of light\u2019s`);else if(S.t<=20)set('#r6c','starting');
    if(left)set('#r6d',`${fmt(m.spread/S.s0,1)} times its first width`);}
};

/* ------------------------------------------------------------- run */
const figs=[fig1,fig2,fig3,fig4,fig5,fig6];
for(const f of figs){f.init();f.visible=true;f.draw();}
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{for(const e of es){const f=figs.find(g=>g.cv===e.target);if(f)f.visible=e.isIntersecting;}},{rootMargin:'120px'});
  for(const f of figs)io.observe(f.cv);}
let last=0;
function loop(t){const dt=Math.min(0.05,last?(t-last)/1000:0.016);last=t;for(const f of figs)if(f.visible){f.step(dt);f.draw();}requestAnimationFrame(loop);}
requestAnimationFrame(loop);
addEventListener('resize',()=>{for(const f of figs)f.draw();});
window.__model={fig1,fig2,fig3,fig4,fig5,fig6,figs};
})();
