/* Drawing and controls for the tetrahedron page. The numbers live in tetra.js, shared vector helpers in core.js. */
(()=>{
'use strict';
const T=window.TET;
const $=s=>document.querySelector(s);
const cssv=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const COL={ground:cssv('--ground'),panel:cssv('--panel'),rule:cssv('--rule'),chalk:cssv('--chalk'),
  dim:cssv('--dim'),brass:cssv('--brass'),coral:cssv('--coral'),aqua:cssv('--aqua')};
const REDUCE=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const TAU=Math.PI*2;
const MONO='"IBM Plex Mono",ui-monospace,Menlo,monospace';

/* ------------------------------------------------------------- sprites */
function ballSprite(stops){const s=144,cv=document.createElement('canvas');cv.width=cv.height=s;const g=cv.getContext('2d');
  const gr=g.createRadialGradient(s*.37,s*.33,s*.03,s*.5,s*.5,s*.5);stops.forEach(([o,c])=>gr.addColorStop(o,c));
  g.fillStyle=gr;g.beginPath();g.arc(s/2,s/2,s/2-1,0,TAU);g.fill();
  g.strokeStyle='rgba(237,243,246,.3)';g.lineWidth=1.5;g.beginPath();g.arc(s/2,s/2,s/2-1.5,0,TAU);g.stroke();return cv;}
function glowSprite(rgb){const s=96,cv=document.createElement('canvas');cv.width=cv.height=s;const g=cv.getContext('2d');
  const gr=g.createRadialGradient(s/2,s/2,0,s/2,s/2,s/2);gr.addColorStop(0,`rgba(${rgb},1)`);gr.addColorStop(.25,`rgba(${rgb},.75)`);gr.addColorStop(1,`rgba(${rgb},0)`);
  g.fillStyle=gr;g.fillRect(0,0,s,s);return cv;}
/* the four kinds of sphere: gold, coral, green, violet */
const KCOL=['#ecc05f','#ff8562','#88e2d3','#c2bdff'],KNAME=['gold','coral','green','violet'];
const KSPR=[[[0,'#fff1c6'],[.45,'#cb9a3c'],[1,'#5c4317']],[[0,'#ffd9cc'],[.45,'#d9623f'],[1,'#5e2415']],
  [[0,'#dcfff8'],[.45,'#4fb5a4'],[1,'#17483f']],[[0,'#ecebff'],[.45,'#8a83d6'],[1,'#33305f']]].map(ballSprite);
const SPR={blue:ballSprite([[0,'#a3c8df'],[.45,'#376a8c'],[1,'#133650']]),
  up:ballSprite([[0,'#fff6dc'],[.45,'#f0a63c'],[1,'#6b3f10']]),
  down:ballSprite([[0,'#d9f3ff'],[.45,'#2f8fd6'],[1,'#0c2f5e']]),
  grey:ballSprite([[0,'#93a9b8'],[.45,'#3f596d'],[1,'#172b3b']]),
  glow:glowSprite('237,243,246')};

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
  begin(){const r=this.cv.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
    const W=Math.max(1,Math.round(r.width*d)),H=Math.max(1,Math.round(r.height*d));
    if(this.cv.width!==W||this.cv.height!==H){this.cv.width=W;this.cv.height=H;}
    this.w=r.width;this.h=r.height;const c=this.ctx;c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,this.w,this.h);
    this.cy=Math.cos(this.yaw);this.sy=Math.sin(this.yaw);this.cp=Math.cos(this.pitch);this.sp=Math.sin(this.pitch);
    this.k0=Math.min(this.w,this.h)/(2*this.extent);this.D=this.extent*7;return c;}
  /* world point -> [screen x, screen y, depth toward the viewer, pixels per unit] */
  P(p){const x1=p[0]*this.cy+p[2]*this.sy,z1=-p[0]*this.sy+p[2]*this.cy;
    const y2=p[1]*this.cp-z1*this.sp,z2=p[1]*this.sp+z1*this.cp,f=this.D/(this.D-z2);
    return [this.w/2+x1*this.k0*f,this.h*(.5+this.oy)-y2*this.k0*f,z2,this.k0*f];}
}
const paint=items=>{items.sort((a,b)=>a.z-b.z);for(const it of items)it.f();};
function ball(v,c,p,R,spr,alpha){const q=v.P(p),r=R*q[3];c.globalAlpha=alpha;c.drawImage(spr,q[0]-r,q[1]-r,2*r,2*r);c.globalAlpha=1;}
function line(v,c,a,b,col,wd,alpha,dash){const A=v.P(a),B=v.P(b);c.globalAlpha=alpha;c.strokeStyle=col;c.lineWidth=wd;c.lineCap='round';
  if(dash)c.setLineDash(dash);c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke();if(dash)c.setLineDash([]);c.globalAlpha=1;}
function arrow(v,c,a,b,col,wd){const A=v.P(a),B=v.P(b),dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy);if(L<3)return;
  const ux=dx/L,uy=dy/L,h=Math.min(13,L*.45);c.strokeStyle=col;c.fillStyle=col;c.lineWidth=wd;c.lineCap='round';
  c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0]-ux*h*.7,B[1]-uy*h*.7);c.stroke();
  c.beginPath();c.moveTo(B[0],B[1]);c.lineTo(B[0]-ux*h-uy*h*.5,B[1]-uy*h+ux*h*.5);c.lineTo(B[0]-ux*h+uy*h*.5,B[1]-uy*h-ux*h*.5);c.closePath();c.fill();}
function text(c,s,x,y,col,align,px,halo){c.font=`${px||11}px ${MONO}`;c.fillStyle=col;c.textAlign=align||'left';c.textBaseline='middle';
  if(halo){c.strokeStyle=COL.ground;c.lineWidth=3.5;c.lineJoin='round';c.strokeText(s,x,y);}c.fillText(s,x,y);}
/* a clock face on the screen: a hand of length |z| at angle arg z, anticlockwise from three o'clock */
function hand(c,x,y,r,z,col,wd,dash){const m=Math.hypot(z[0],z[1]);if(m<1e-6)return;c.strokeStyle=col;c.lineWidth=wd;c.lineCap='round';
  if(dash)c.setLineDash(dash);c.beginPath();c.moveTo(x,y);c.lineTo(x+r*z[0],y-r*z[1]);c.stroke();if(dash)c.setLineDash([]);}

/* ------------------------------------------------------------- controls */
function seg(id,fn){const el=$(id);el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;
  for(const x of el.querySelectorAll('button'))x.setAttribute('aria-pressed',x===b?'true':'false');fn(b.dataset.v);});}
const set=(id,t)=>{const el=$(id);if(el.textContent!==String(t))el.textContent=t;};
const ease=u=>u>=1?1:u<=0?0:0.5-0.5*Math.cos(Math.PI*u);
const I3=()=>[[1,0,0],[0,1,0],[0,0,1]];
const m3mul=(A,B)=>[0,1,2].map(i=>[0,1,2].map(j=>A[i][0]*B[0][j]+A[i][1]*B[1][j]+A[i][2]*B[2][j]));
const m3v=(A,p)=>[0,1,2].map(i=>A[i][0]*p[0]+A[i][1]*p[1]+A[i][2]*p[2]);
const m3t=A=>[0,1,2].map(i=>[0,1,2].map(j=>A[j][i]));
const isI=A=>A.every((r,i)=>r.every((x,j)=>Math.abs(x-(i===j?1:0))<1e-9));
const invPerm=p=>{const q=[];p.forEach((x,i)=>{q[x]=i;});return q;};
const undo=t=>({axis:t.axis,ang:-t.ang,U:t.U&&T.dag(t.U),R:m3t(t.R),perm:t.perm&&invPerm(t.perm),label:'undo '+t.label,name:t.name});

/* one turn after another, each drawn as a motion; R is where the spheres have got to */
class Turner{
  constructor(done){this.R=I3();this.q=[];this.cur=null;this.last=null;this.hold=0;this.done=done;}
  push(t){if(this.q.length<6)this.q.push(t);}
  reset(){this.R=I3();this.q=[];this.cur=null;this.last=null;this.hold=0;}
  step(dt){if(!this.cur&&this.q.length)this.cur={t:this.q.shift(),u:0};
    if(this.cur){this.cur.u+=dt/(REDUCE?0.001:Math.abs(this.cur.t.ang)>3?1.25:1.0);
      if(this.cur.u>=1){const t=this.cur.t;this.R=m3mul(t.R,this.R);this.last=t;this.hold=1.4;this.cur=null;this.done(t);}}
    else if(this.hold>0)this.hold-=dt;}
  pos(p){let q=m3v(this.R,p);if(this.cur)q=T.turnAbout(q,this.cur.t.axis,this.cur.t.ang*ease(this.cur.u));return q;}
  get busy(){return !!this.cur||this.q.length>0;}
  get back(){return isI(this.R);}
  shown(){return this.cur?{t:this.cur.t,a:1}:this.hold>0&&this.last?{t:this.last,a:clamp(this.hold,0,1)}:null;}
}
function drawAxis(v,c,sh,L){if(!sh)return;const a=sh.t.axis;line(v,c,mul(a,-L),mul(a,L),COL.aqua,1.4,.75*sh.a,[5,5]);
  const E=v.P(mul(a,L*1.08));c.globalAlpha=sh.a;text(c,sh.t.name,E[0],E[1],COL.aqua,'center',12);c.globalAlpha=1;}
const histText=h=>h.length?(h.length>6?'… ':'')+h.slice(-6).join(', '):'none yet';

/* ============================================================= Fig. 1  the net and the walk round a face */
const fig1={cv:$('#c1'),f:0,t:0,
  init(){this.view=new View(this.cv,{yaw:.7,pitch:.3,extent:3.12,oy:.06,auto:.16});
    seg('#face',v=>{this.f=+v;this.build();});
    $('#walk').addEventListener('click',()=>{this.t=0;});
    this.build();},
  build(){const w=T.faceWalk(this.f);this.w=w;const cen=mul(add(add(w.pts[0],w.pts[1]),add(w.pts[2],w.pts[3])),.25);
    const B=T.netBall(cen,2.75);this.sph=B.sph.map(s=>({p:sub(s.p,cen),kind:s.kind}));this.path=w.pts.map(p=>sub(p,cen));
    const on=p=>this.path.findIndex(q=>len(sub(p,q))<1e-6);
    this.con=B.con.map(([a,b])=>{const ia=on(this.sph[a].p),ib=on(this.sph[b].p);return {a,b,leg:ia>=0&&ib>=0&&Math.abs(ia-ib)===1?Math.min(ia,ib):-1,from:ia<ib?a:b,to:ia<ib?b:a};});
    this.t=REDUCE?9:0;
    set('#r1a','4');set('#r1b','3');set('#r1c',w.length.toFixed(2)+' d');
    set('#r1d',Math.abs(Math.abs(w.turns)-.25)<1e-9?'¼ turn':w.turns.toFixed(2)+' turn');
    const tot=[0,1,2,3].reduce((s,f)=>s+Math.abs(T.faceWalk(f).turns),0);set('#r1e',Math.abs(tot-1)<1e-9?'1 whole turn':tot.toFixed(2)+' turn');
    const k=w.kinds.map(i=>KNAME[i]);
    set('#st1',`Face ${this.f+1}: ${k[0]} to ${k[1]} to ${k[2]} and on to ${k[3]}. Three contacts later you stand on the next ${k[0]} sphere, not the one you left.`);},
  step(dt){this.view.tick(dt);if(!REDUCE){this.t+=dt;if(this.t>10)this.t=0;}},
  draw(){const v=this.view,c=v.begin(),items=[],u=clamp((this.t-0.6)/1.1,0,3),done=u>=3,fade=clamp((this.t-0.6-3.3)/0.6,0,1),R=0.27;
    const mk=u>=3?this.path[3]:add(this.path[Math.floor(u)],mul(sub(this.path[Math.floor(u)+1],this.path[Math.floor(u)]),ease(u-Math.floor(u))));
    for(const k of this.con){const A=this.sph[k.a].p,B=this.sph[k.b].p,n=unit(sub(B,A)),pa=add(A,mul(n,R)),pb=sub(B,mul(n,R)),z=v.P(mul(add(A,B),.5))[2];
      items.push({z:z-0.05,f:()=>line(v,c,pa,pb,COL.chalk,1.3,.3)});
      if(k.leg>=0&&u>k.leg){const F=this.sph[k.from].p,G=this.sph[k.to].p,fr=clamp(ease(u-k.leg),0,1);
        items.push({z:z+0.02,f:()=>line(v,c,F,add(F,mul(sub(G,F),u-k.leg>=1?1:fr)),COL.chalk,3.4,1)});}}
    for(const s of this.sph){const z=v.P(s.p)[2];items.push({z,f:()=>ball(v,c,s.p,R,KSPR[s.kind],.96)});}
    items.push({z:v.P(mk)[2]+0.3,f:()=>{const Q=v.P(mk),r=0.62*Q[3];c.globalAlpha=.8;c.drawImage(SPR.glow,Q[0]-r,Q[1]-r,2*r,2*r);c.globalAlpha=1;}});
    if(fade>0)items.push({z:1e8,f:()=>{line(v,c,this.path[0],this.path[3],COL.coral,2,fade,[6,5]);
      const turn=this.w.turns*TAU;[[this.path[0],0],[this.path[3],turn]].forEach(([p,a],i)=>{const Q=v.P(p),x=Q[0],y=Q[1]-R*Q[3]-17,r=12;c.globalAlpha=fade;
        c.fillStyle=COL.ground;c.strokeStyle=COL.chalk;c.lineWidth=1.5;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.stroke();
        hand(c,x,y,r*.82,[Math.cos(Math.PI/2+a),Math.sin(Math.PI/2+a)],COL.coral,2.4);text(c,i?'end':'start',x,y-r-8,COL.chalk,'center',11,true);c.globalAlpha=1;});}});
    paint(items);
    /* the frame, drawn small: the same walk on the wiring diagram */
    const s=Math.min(104,this.view.w*.26),ox=10+s/2,oy=12+s/2,cy=Math.cos(.55),sy=Math.sin(.55),cp=Math.cos(.32),sp=Math.sin(.32);
    const pr=p=>{const x=p[0]*cy+p[2]*sy,z=-p[0]*sy+p[2]*cy;return [ox+x*s*.42,oy-(p[1]*cp-z*sp)*s*.42,p[1]*sp+z*cp];};
    c.fillStyle='rgba(11,32,50,.94)';c.strokeStyle=COL.rule;c.lineWidth=1;c.beginPath();c.rect(6,6,s+8,s+26);c.fill();c.stroke();
    const V=T.VDIR.map(pr);c.lineCap='round';
    for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){c.strokeStyle=COL.dim;c.globalAlpha=.55;c.lineWidth=1.2;c.beginPath();c.moveTo(V[i][0],V[i][1]);c.lineTo(V[j][0],V[j][1]);c.stroke();}
    c.globalAlpha=1;const ks=this.w.kinds;c.fillStyle='rgba(237,243,246,.10)';c.beginPath();c.moveTo(V[ks[0]][0],V[ks[0]][1]);c.lineTo(V[ks[1]][0],V[ks[1]][1]);c.lineTo(V[ks[2]][0],V[ks[2]][1]);c.closePath();c.fill();
    let mx=V[ks[0]][0],my=V[ks[0]][1];
    for(let g=0;g<3;g++){if(u<=g)break;const A=V[ks[g]],B=V[ks[g+1]],fr=u-g>=1?1:ease(u-g);mx=A[0]+(B[0]-A[0])*fr;my=A[1]+(B[1]-A[1])*fr;
      c.strokeStyle=COL.chalk;c.lineWidth=2.6;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(mx,my);c.stroke();}
    V.map((q,i)=>[q,i]).sort((a,b)=>a[0][2]-b[0][2]).forEach(([q,i])=>{c.fillStyle=KCOL[i];c.strokeStyle=COL.ground;c.lineWidth=1.5;c.beginPath();c.arc(q[0],q[1],5.5,0,TAU);c.fill();c.stroke();});
    c.fillStyle=COL.chalk;c.globalAlpha=.9;c.beginPath();c.arc(mx,my,3,0,TAU);c.fill();c.globalAlpha=1;
    text(c,'the frame',ox,12+s+12,COL.dim,'center',10.5);}
};

/* ============================================================= Fig. 2  the paired wave on the frame, and the turns */
const P0=unit([0.9,0.5,0.2]);       /* where the pointer starts: leaning to the gold and green corners */
const fig2={cv:$('#c2'),tau:0,upper:true,
  init(){this.view=new View(this.cv,{yaw:.5,pitch:.28,extent:2.12,auto:0});
    this.turner=new Turner(t=>this.after(t));
    seg('#lev',v=>{this.upper=v==='up';this.setup();});
    const q=(...ts)=>()=>ts.forEach(t=>this.turner.push(t));
    $('#tx').addEventListener('click',()=>this.turner.push(this.X));
    $('#ty').addEventListener('click',()=>this.turner.push(this.Y));
    $('#ts').addEventListener('click',()=>this.turner.push(this.S));
    $('#tloop').addEventListener('click',()=>{this.clear();[this.X,this.Y,undo(this.X),undo(this.Y)].forEach(t=>this.turner.push(t));});
    $('#treset').addEventListener('click',()=>{this.clear();this.read();});
    this.setup();},
  setup(){const F=T.buildFrame(this.upper);this.F=F;const mk=(op,label,name)=>({axis:op.axis,ang:op.ang,U:op.Uc,R:op.R,perm:op.perm,label,name});
    this.X=mk(F.hx,'half x','x');this.Y=mk(F.hy,'half y','y');this.S=mk(F.s3,'third','');
    this.c0=F.stateFor(P0);this.clear();
    const fc=F.faces.map(x=>Math.abs(x));const whole=fc.reduce((p,q)=>p+q,0);set('#r2d',fc.every(x=>Math.abs(x-.25)<1e-9)&&Math.abs(whole-1)<1e-9?'¼ turn, and 1 whole turn':fc.map(x=>x.toFixed(2)).join(' '));
    this.read();},
  clear(){this.turner.reset();this.c=this.c0.map(z=>z.slice());this.place=[0,1,2,3];this.hist=[];},
  apply(U,c){return T.mmul(U,[[c[0]],[c[1]]]).map(r=>r[0]);},
  after(t){this.c=this.apply(t.U,this.c);this.place=this.place.map(p=>t.perm[p]);this.hist.push(t.label);this.read();},
  compare(){const z=T.cadd(T.cmul(T.conj(this.c0[0]),this.c[0]),T.cmul(T.conj(this.c0[1]),this.c[1])),m=T.cabs(z);
    if(m<1-1e-6)return 0;const ph=T.carg(z)/TAU;return Math.abs(ph)<1e-6?1:Math.abs(Math.abs(ph)-.5)<1e-6?-1:2;},
  read(){const back=this.turner.back,k=this.compare(),h=this.hist;this.sign=k;
    set('#r2a',histText(h));set('#r2b',back?'yes':'no');
    set('#r2c',k===1?'× +1':k===-1?'× −1':k===0?'another of the pair':'the same, shifted');
    const all=(n,l)=>h.length===n&&h.every(x=>x===l);
    let s;
    if(!h.length)s='Press a turn. The frame will land on itself each time. Watch the hands and the white arrow.';
    else if(back&&k===-1)s=(all(2,'half x')||all(2,'half y')?'Two half-turns. ':all(3,'third')?'Three third-turns. ':h.length===4&&h[2]==='undo half x'?'x, then y, then both undone. ':'')+
      'Every sphere is back where it began, and every hand points opposite to its faint twin. The wave has come back times −1.';
    else if(back&&k===1)s=(all(4,'half x')||all(4,'half y')?'Four half-turns. ':all(6,'third')?'Six third-turns. ':'')+'Every sphere is back and so is the wave, times +1.';
    else s='The frame has landed on itself with its spheres changed round. The wave is now another member of the pair.';
    set('#st2',s);},
  step(dt){this.view.tick(dt);this.turner.step(dt);if(!REDUCE)this.tau+=dt;},
  draw(){const v=this.view,c=v.begin(),items=[],tu=this.turner,F=this.F,cur=tu.cur,S=1.5;
    const Pc=[0,1,2,3].map(s=>tu.pos(mul(T.VDIR[s],S)));
    const sh=tu.shown();if(sh)items.push({z:-1e9,f:()=>drawAxis(v,c,sh,2.15)});
    for(const [i,j,l] of T.FACES){const cen=mul(add(add(Pc[i],Pc[j]),Pc[l]),1/3);
      items.push({z:v.P(cen)[2]-0.6,f:()=>{const A=v.P(Pc[i]),B=v.P(Pc[j]),C=v.P(Pc[l]);c.fillStyle='rgba(237,243,246,.05)';c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.lineTo(C[0],C[1]);c.closePath();c.fill();}});}
    for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){const z=v.P(mul(add(Pc[i],Pc[j]),.5))[2];items.push({z:z-0.25,f:()=>line(v,c,Pc[i],Pc[j],COL.chalk,2,.55+.25*clamp(z/1.5,-1,1))});}
    /* the pointer rides with the frame */
    let pt=F.pointer(this.c);if(cur)pt=T.turnAbout(pt,cur.t.axis,cur.t.ang*ease(cur.u));
    items.push({z:v.P(mul(pt,.55))[2],f:()=>{arrow(v,c,[0,0,0],mul(pt,1.05),COL.chalk,3.4);const O=v.P([0,0,0]);c.fillStyle=COL.chalk;c.beginPath();c.arc(O[0],O[1],3.2,0,TAU);c.fill();}});
    /* the clocks: one on each sphere, carried with it */
    const a0=F.amps(this.c0),a1=F.amps(this.c),a2=cur?F.amps(this.apply(cur.t.U,this.c)):null;
    const spin=-Math.sign(F.E)*this.tau*TAU/8,rot=(z,a)=>[z[0]*Math.cos(a)-z[1]*Math.sin(a),z[0]*Math.sin(a)+z[1]*Math.cos(a)];
    const ghost=!cur&&tu.back&&this.hist.length>0;
    for(let s=0;s<4;s++){const pl=this.place[s];let z=a1[pl];
      if(cur){const zn=a2[cur.t.perm[pl]];let d=Math.atan2(zn[1],zn[0])-Math.atan2(z[1],z[0]);d-=TAU*Math.round(d/TAU);z=rot(z,d*ease(cur.u));}
      z=rot(z,spin);const g=rot(a0[s],spin);
      items.push({z:v.P(Pc[s])[2]+0.4,f:()=>{const Q=v.P(Pc[s]),r=0.37*Q[3],k=r*0.92/Math.SQRT1_2;
        c.fillStyle='rgba(11,32,50,.9)';c.strokeStyle=KCOL[s];c.lineWidth=3;c.beginPath();c.arc(Q[0],Q[1],r,0,TAU);c.fill();c.stroke();
        if(ghost)hand(c,Q[0],Q[1],k,g,COL.dim,2,[3,4]);
        hand(c,Q[0],Q[1],k,z,COL.chalk,2.8);c.fillStyle=COL.chalk;c.beginPath();c.arc(Q[0],Q[1],2.2,0,TAU);c.fill();}});}
    paint(items);}
};

/* ============================================================= Fig. 3  the free stack of ten */
const fig3={cv:$('#c3'),
  init(){this.view=new View(this.cv,{yaw:.5,pitch:.28,extent:2.25,auto:0});this.G=T.stack10();
    this.turner=new Turner(t=>{this.hist.push(t.label);this.read();});
    const hx=T.axisOf([[1,0,0],[0,-1,0],[0,0,-1]]),s3=T.axisOf([[0,0,1],[1,0,0],[0,1,0]]);
    this.X={axis:hx.axis,ang:hx.ang,R:[[1,0,0],[0,-1,0],[0,0,-1]],label:'half x',name:'x'};
    this.S={axis:s3.axis,ang:s3.ang,R:[[0,0,1],[1,0,0],[0,1,0]],label:'third',name:''};
    this.w0=[2,-1,-1];this.hist=[];
    $('#ux').addEventListener('click',()=>this.turner.push(this.X));
    $('#us').addEventListener('click',()=>this.turner.push(this.S));
    $('#ureset').addEventListener('click',()=>{this.turner.reset();this.hist=[];this.read();});
    set('#r3d',this.G.con.length);set('#r3e',this.G.spread.toFixed(3));
    const h=this.G.hopOn(this.G.wave(this.w0));set('#r3f',(h[4]/this.G.wave(this.w0)[4]).toFixed(0).replace('-','−')+' hops');
    this.read();},
  /* the wave as it now lies in space: the number on the pair of spheres sitting on each of x, y, z */
  now(){const R=this.turner.R;return [0,1,2].map(a=>this.w0[[0,1,2].find(m=>Math.abs(R[a][m])>.5)]);},
  read(){const w=this.now(),same=w.every((x,i)=>x===this.w0[i]),opp=w.every((x,i)=>x===-this.w0[i]),back=this.turner.back,h=this.hist;
    set('#r3a',histText(h));set('#r3b',back?'yes':'no');set('#r3c',same?'× +1':opp?'× −1':'another of the pair');
    const all=(n,l)=>h.length===n&&h.every(x=>x===l);
    set('#st3',!h.length?'Press a turn. The stack will land on itself each time.':
      same&&!back?'The spheres have changed round, and the wave lies exactly as it did. A half-turn does nothing to this pair.':
      same?(all(2,'half x')?'Two half-turns. ':all(3,'third')?'Three third-turns. ':'')+'Every sphere is back and so is the wave, times +1. No sign appears.':
      'The warm pair now lies along another axis. The wave is another member of the pair.');},
  step(dt){this.view.tick(dt);this.turner.step(dt);},
  draw(){const v=this.view,c=v.begin(),items=[],tu=this.turner,G=this.G,m=Math.max(...this.w0.map(Math.abs));
    const ax=k=>{[[1,0,0],[0,1,0],[0,0,1]].forEach((a,i)=>{line(v,c,mul(a,-1.85),mul(a,1.85),COL.dim,1.1,k,[2,5]);const E=v.P(mul(a,2.0));c.globalAlpha=Math.min(1,k*2.4);text(c,'xyz'[i],E[0],E[1],COL.dim,'center',11.5);c.globalAlpha=1;});};
    items.push({z:-1e9,f:()=>ax(.55)});
    const sh=tu.shown();if(sh&&!sh.t.name)items.push({z:-1e9+1,f:()=>drawAxis(v,c,sh,1.95)});
    G.pts.forEach((p,i)=>{const q=tu.pos(p),z=v.P(q)[2];
      items.push({z,f:()=>{if(G.kind[i]>=0){ball(v,c,q,.5,SPR.grey,.97);const Q=v.P(q);c.strokeStyle=KCOL[G.kind[i]];c.lineWidth=3;c.beginPath();c.arc(Q[0],Q[1],.5*Q[3]-2,0,TAU);c.stroke();return;}
        const val=this.w0[G.axis[i]]/m;ball(v,c,q,.5,SPR.blue,.97);ball(v,c,q,.5,val>0?SPR.up:SPR.down,Math.abs(val)*.95);}});});
    items.push({z:1e9,f:()=>{ax(.22);if(sh&&sh.t.name)line(v,c,mul(sh.t.axis,-1.85),mul(sh.t.axis,1.85),COL.aqua,1.6,.8*sh.a,[5,5]);}});
    paint(items);}
};

/* ------------------------------------------------------------- the small tables */
function tables(){const A=T.AC,fmt=r=>!r||r.spread>1e-9?'?':Math.abs(r.factor[1])>1e-9?'?':r.factor[0]>0?'+1':'−1';
  set('#of0',fmt(T.orderFactor([0,0,0])));set('#ofH',fmt(T.orderFactor([TAU/A,0,0])));set('#ofP',fmt(T.orderFactor(T.KP)));
  const F=T.buildFrame(true),I=T.ident(2),m1=T.mscale(I,[-1,0]),X=F.hx.Uc,Y=F.hy.Uc,S=F.s3.Uc,mm=(...a)=>a.reduce((x,y)=>T.mmul(x,y));
  const pm=M=>T.mdiff(M,m1)<1e-9?'−1':T.mdiff(M,I)<1e-9?'+1':'?';
  set('#cf2',pm(mm(X,X)));set('#cf3',pm(mm(S,S,S)));set('#cfo',pm(mm(X,Y,T.dag(X),T.dag(Y))));}

/* ------------------------------------------------------------- run */
const figs=[fig1,fig2,fig3];
for(const f of figs){f.init();f.visible=true;f.draw();}
tables();
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{for(const e of es){const f=figs.find(g=>g.cv===e.target);if(f)f.visible=e.isIntersecting;}},{rootMargin:'120px'});
  for(const f of figs)io.observe(f.cv);}
let last=0;
function loop(t){const dt=Math.min(0.05,last?(t-last)/1000:0.016);last=t;for(const f of figs)if(f.visible){f.step(dt);f.draw();}requestAnimationFrame(loop);}
requestAnimationFrame(loop);
window.__tet={fig1,fig2,fig3,figs};
})();
