/* Core numerics. No DOM. Standalone: nothing here comes from the AVE-Core engine. */
const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]];
const mul=(a,s)=>[a[0]*s,a[1]*s,a[2]*s];
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const len=a=>Math.hypot(a[0],a[1],a[2]);
const unit=a=>{const l=len(a)||1;return [a[0]/l,a[1]/l,a[2]/l];};
/* quaternions as [w,x,y,z] */
const qmul=(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],
  a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
  a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],
  a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]];
const qrot=(q,v)=>{const w=q[0],x=q[1],y=q[2],z=q[3];
  const t=[2*(y*v[2]-z*v[1]),2*(z*v[0]-x*v[2]),2*(x*v[1]-y*v[0])];
  return [v[0]+w*t[0]+(y*t[2]-z*t[1]),v[1]+w*t[1]+(z*t[0]-x*t[2]),v[2]+w*t[2]+(x*t[1]-y*t[0])];};
const qunit=q=>{const l=Math.hypot(q[0],q[1],q[2],q[3])||1;return [q[0]/l,q[1]/l,q[2]/l,q[3]/l];};
const qaxis=(ax,ang)=>{const s=Math.sin(ang/2);return [Math.cos(ang/2),ax[0]*s,ax[1]*s,ax[2]*s];};

/* small seeded random source, so every visit starts the same way */
function rng(seed){let s=seed>>>0;return ()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^(t>>>15),t|1);
  t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296;};}

/* ------------------------------------------------------------------ clusters */
const S2=Math.SQRT2;
const CLUSTERS={
  pair:{pos:[[-1,0,0],[1,0,0]],con:[[0,1]],extent:2.7},
  triangle:{pos:[90,210,330].map(d=>{const a=d*Math.PI/180,r=2/Math.sqrt(3);return [r*Math.cos(a),0,r*Math.sin(a)];}),
    con:[[0,1],[1,2],[2,0]],extent:2.9},
  four:{pos:[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]].map(p=>mul(p,1/S2)),
    con:[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],extent:2.9},
  /* A shortest closed loop of the srs net (ten spheres), sphere radius 1,
     computed from the net's 8 points per cubic cell. */
  ring10:{pos:[[-2.8284,0,1],[-2.8284,0,-1],[-1.4142,-1,-2],[0,0,-3],[1.4142,1,-2],
    [2.8284,0,-1],[2.8284,0,1],[1.4142,-1,2],[0,0,3],[-1.4142,1,2]],
    con:[0,1,2,3,4,5,6,7,8,9].map(k=>[k,(k+1)%10]),extent:5.0,
    /* each loop sphere's third neighbour in the net */
    outer:[[-4.2426,-1,2],[-4.2426,1,-2],[-1.4142,-3,-2],[0,0,-5],[1.4142,3,-2],
      [4.2426,-1,-2],[4.2426,1,2],[1.4142,-3,2],[0,0,5],[-1.4142,3,2]]}
};

/* ------------------------------------------------------- rolling contact rule
   Two touching spheres roll without slipping when (w_i + w_j) x n = 0, with n
   the line through the contact. "Gripped" adds no relative twist: (w_i - w_j).n = 0. */
function gearSystem(pos,con,gripped){
  const n=pos.length,rows=[],owner=[];
  con.forEach(([i,j],c)=>{
    const nr=unit(sub(pos[j],pos[i]));
    const a=Math.abs(nr[0])<0.9?[1,0,0]:[0,1,0];
    const t1=unit(cross(nr,a)),t2=cross(nr,t1);
    for(const t of [t1,t2]){const r=new Float64Array(3*n);
      for(let k=0;k<3;k++){r[3*i+k]=t[k];r[3*j+k]=t[k];}rows.push(r);owner.push(c);}
    if(gripped){const r=new Float64Array(3*n);
      for(let k=0;k<3;k++){r[3*i+k]=nr[k];r[3*j+k]=-nr[k];}rows.push(r);owner.push(c);}
  });
  return {n,rows,owner,ncon:con.length};
}
function rankOf(rows,ncol){
  const A=rows.map(r=>Float64Array.from(r));let rank=0;
  for(let c=0;c<ncol&&rank<A.length;c++){
    let p=rank;for(let r=rank+1;r<A.length;r++)if(Math.abs(A[r][c])>Math.abs(A[p][c]))p=r;
    if(Math.abs(A[p][c])<1e-9)continue;
    [A[rank],A[p]]=[A[p],A[rank]];
    for(let r=rank+1;r<A.length;r++){const f=A[r][c]/A[rank][c];if(f)for(let k=c;k<ncol;k++)A[r][k]-=f*A[rank][k];}
    rank++;
  }
  return rank;
}
const freeMotions=sys=>3*sys.n-rankOf(sys.rows,3*sys.n);
/* Push with torque tau (length 3n). The part of the push the contacts allow
   becomes turning (omega). The rest is carried by the contacts (load). */
function respond(sys,tau){
  const m=sys.rows.length,N=3*sys.n;
  const A=[],b=new Float64Array(m);
  for(let r=0;r<m;r++){A.push(new Float64Array(m));
    for(let s=0;s<m;s++){let v=0;for(let k=0;k<N;k++)v+=sys.rows[r][k]*sys.rows[s][k];A[r][s]=v;}
    A[r][r]+=1e-9;let v=0;for(let k=0;k<N;k++)v+=sys.rows[r][k]*tau[k];b[r]=v;}
  for(let c=0;c<m;c++){let p=c;for(let r=c+1;r<m;r++)if(Math.abs(A[r][c])>Math.abs(A[p][c]))p=r;
    [A[c],A[p]]=[A[p],A[c]];const tb=b[c];b[c]=b[p];b[p]=tb;
    for(let r=c+1;r<m;r++){const f=A[r][c]/A[c][c];if(f){for(let k=c;k<m;k++)A[r][k]-=f*A[c][k];b[r]-=f*b[c];}}}
  const lam=new Float64Array(m);
  for(let r=m-1;r>=0;r--){let v=b[r];for(let k=r+1;k<m;k++)v-=A[r][k]*lam[k];lam[r]=v/A[r][r];}
  const om=Float64Array.from(tau);
  for(let r=0;r<m;r++)for(let k=0;k<N;k++)om[k]-=sys.rows[r][k]*lam[r];
  const load=new Float64Array(sys.ncon);
  for(let r=0;r<m;r++)load[sys.owner[r]]+=lam[r]*lam[r];
  for(let c=0;c<load.length;c++)load[c]=Math.sqrt(load[c]);
  const omega=[];for(let i=0;i<sys.n;i++)omega.push([om[3*i],om[3*i+1],om[3*i+2]]);
  return {omega,load};
}

/* -------------------------------------------------- arrows on a close packing
   Port of the project's toy 2. Sphere centres are the whole-number points with
   an even sum; each sphere touches 12 others. Every sphere carries one arrow.
   Energy = sum over contacts of (1 - cos angle): touching arrows want to agree. */
const NB12=[[1,1,0],[1,-1,0],[-1,1,0],[-1,-1,0],[1,0,1],[1,0,-1],[-1,0,1],[-1,0,-1],[0,1,1],[0,1,-1],[0,-1,1],[0,-1,-1]];
const solid=(a,b,c)=>2*Math.atan2(dot(a,cross(b,c)),1+dot(a,b)+dot(b,c)+dot(c,a));
class Block{
  constructor(R,centre=[0.5,0.5,0.5]){
    this.R=R;this.centre=centre;this.pos=[];const idx=new Map(),m=Math.ceil(R)+2;
    for(let i=-m;i<=m+1;i++)for(let j=-m;j<=m+1;j++)for(let k=-m;k<=m+1;k++){
      if((i+j+k)&1)continue;
      if(Math.hypot(i-centre[0],j-centre[1],k-centre[2])<=R){idx.set(i+','+j+','+k,this.pos.length);this.pos.push([i,j,k]);}}
    this.n=this.pos.length;this.idx=idx;
    this.nb=this.pos.map(p=>{const o=[];for(const d of NB12){const j=idx.get((p[0]+d[0])+','+(p[1]+d[1])+','+(p[2]+d[2]));if(j!==undefined)o.push(j);}return o;});
    this.skin=this.nb.map(o=>o.length<12);
    this.bonds=[];this.nb.forEach((o,i)=>o.forEach(j=>{if(i<j)this.bonds.push([i,j]);}));
    this.cells=[];
    const corners=[];for(const a of [0,1])for(const b of [0,1])for(const c of [0,1])corners.push([a,b,c]);
    const key=v=>v[0]+','+v[1]+','+v[2];
    for(let i=-m-1;i<=m+1;i++)for(let j=-m-1;j<=m+1;j++)for(let k=-m-1;k<=m+1;k++){
      const vs=corners.map(c=>[i+c[0],j+c[1],k+c[2]]).filter(v=>((v[0]+v[1]+v[2])&1)===0);
      if(vs.every(v=>idx.has(key(v))))
        this._cell('four',vs.map(v=>idx.get(key(v))),[i+.5,j+.5,k+.5],[[0,1,2],[0,1,3],[0,2,3],[1,2,3]]);
      if((i+j+k)&1){
        const os=[[i+1,j,k],[i-1,j,k],[i,j+1,k],[i,j-1,k],[i,j,k+1],[i,j,k-1]];
        if(os.every(v=>idx.has(key(v)))){const f=[];for(const a of [0,1])for(const b of [2,3])for(const c of [4,5])f.push([a,b,c]);
          this._cell('six',os.map(v=>idx.get(key(v))),[i,j,k],f);}
      }
    }
    this.s=this.pos.map(()=>[0,0,1]);
  }
  _cell(kind,nodes,c,faces){
    const F=faces.map(f=>{let A=nodes[f[0]],B=nodes[f[1]],C=nodes[f[2]];
      const pa=this.pos[A],pb=this.pos[B],pc=this.pos[C];
      const nrm=cross(sub(pb,pa),sub(pc,pa)),mid=mul(add(add(pa,pb),pc),1/3);
      if(dot(nrm,sub(mid,c))<0){const t=B;B=C;C=t;}return [A,B,C];});
    this.cells.push({kind,nodes,c,faces:F});
  }
  hedgehog(c,onlySkin){for(let i=0;i<this.n;i++)if(!onlySkin||this.skin[i])this.s[i]=unit(sub(this.pos[i],c));}
  jitter(amp,rand){for(let i=0;i<this.n;i++){const s=this.s[i];
    this.s[i]=unit([s[0]+amp*(rand()-.5),s[1]+amp*(rand()-.5),s[2]+amp*(rand()-.5)]);}}
  /* one pass: turn each free arrow part of the way toward its neighbours' mean */
  sweep(f,holdSkin){
    let moved=0;
    for(let i=0;i<this.n;i++){
      if(holdSkin&&this.skin[i])continue;
      const o=this.nb[i];let m=[0,0,0];for(const j of o){const t=this.s[j];m[0]+=t[0];m[1]+=t[1];m[2]+=t[2];}
      const l=len(m);if(l<1e-12)continue;m=[m[0]/l,m[1]/l,m[2]/l];
      const s=this.s[i],nw=unit([s[0]+f*(m[0]-s[0]),s[1]+f*(m[1]-s[1]),s[2]+f*(m[2]-s[2])]);
      moved=Math.max(moved,Math.abs(nw[0]-s[0])+Math.abs(nw[1]-s[1])+Math.abs(nw[2]-s[2]));
      this.s[i]=nw;
    }
    return moved;
  }
  energy(){let e=0;for(const [i,j] of this.bonds)e+=1-dot(this.s[i],this.s[j]);return e;}
  /* which gaps hold a whole wrap of directions */
  windings(){const out=[];for(const c of this.cells){let a=0;
      for(const f of c.faces)a+=solid(this.s[f[0]],this.s[f[1]],this.s[f[2]]);
      const w=Math.round(a/(4*Math.PI));if(w)out.push({cell:c,w});}
    return out;}
}

/* -------------------------------------------------------- (2,3) on a ring
   Port of the project's toy 1. Each sphere carries a full frame, a unit
   4-vector (a,b,c,d) read as two angles phi1, phi2 and a tilt eta:
     (cos eta cos phi1, cos eta sin phi1, sin eta cos phi2, sin eta sin phi2).
   Going once round the ring, phi1 makes 2 turns and phi2 makes 3. */
class Ring23{
  constructor(N,seed=7){this.N=N;this.rand=rng(seed);this.reset();}
  reset(){const N=this.N,eta=Math.PI/4;this.eta=eta;this.p1=[];this.p2=[];this.Q=[];
    for(let i=0;i<N;i++){const t=2*Math.PI*i/N;
      this.p1.push(2*t+0.03*(this.rand()-.5));this.p2.push(3*t+0.03*(this.rand()-.5));}
    this._fromPhases();
    for(let i=0;i<N;i++){const q=this.Q[i];this.Q[i]=qunit(q.map(c=>c+0.02*(this.rand()-.5)));}
    this.t=0;}
  _fromPhases(){const c=Math.cos(this.eta),s=Math.sin(this.eta);
    for(let i=0;i<this.N;i++)this.Q[i]=[c*Math.cos(this.p1[i]),c*Math.sin(this.p1[i]),s*Math.cos(this.p2[i]),s*Math.sin(this.p2[i])];}
  /* free frames: plain downhill steps on the unit 4-sphere */
  stepFree(dt){const N=this.N,Q=this.Q,G=[];
    for(let i=0;i<N;i++){const a=Q[(i+N-1)%N],b=Q[(i+1)%N],q=Q[i];
      const g=[a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3]];
      const d=g[0]*q[0]+g[1]*q[1]+g[2]*q[2]+g[3]*q[3];
      G.push([g[0]-d*q[0],g[1]-d*q[1],g[2]-d*q[2],g[3]-d*q[3]]);}
    for(let i=0;i<N;i++){const q=Q[i],g=G[i];Q[i]=qunit([q[0]+dt*g[0],q[1]+dt*g[1],q[2]+dt*g[2],q[3]+dt*g[3]]);}
    this.t+=dt;}
  /* tilt held fixed: only the two angles can move */
  stepHeld(dt){const N=this.N,c2=Math.cos(this.eta)**2,s2=Math.sin(this.eta)**2;
    const d1=[],d2=[];
    for(let i=0;i<N;i++){const a=(i+N-1)%N,b=(i+1)%N;
      d1.push(c2*(Math.sin(this.p1[b]-this.p1[i])+Math.sin(this.p1[a]-this.p1[i])));
      d2.push(s2*(Math.sin(this.p2[b]-this.p2[i])+Math.sin(this.p2[a]-this.p2[i])));}
    for(let i=0;i<N;i++){this.p1[i]+=dt*d1[i];this.p2[i]+=dt*d2[i];}
    this._fromPhases();this.t+=dt;}
  angles(){return this.Q.map(q=>[Math.atan2(q[1],q[0]),Math.atan2(q[3],q[2])]);}
  windings(){const A=this.angles(),N=this.N;let w1=0,w2=0;
    const wrap=x=>Math.atan2(Math.sin(x),Math.cos(x));
    for(let i=0;i<N;i++){const j=(i+1)%N;w1+=wrap(A[j][0]-A[i][0]);w2+=wrap(A[j][1]-A[i][1]);}
    return [Math.round(w1/(2*Math.PI)),Math.round(w2/(2*Math.PI))];}
  energy(){let e=0;const N=this.N,Q=this.Q;for(let i=0;i<N;i++){const a=Q[i],b=Q[(i+1)%N];
      e+=1-(a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]);}return e;}
}

/* ------------------------------------------------------------ a small wave
   A plain 2D wave whose speed depends on place. The slowing (or speeding) in the
   strained zone is picked by hand for the picture. No contact law gives it yet. */
class Wave2D{
  /* nx by ny cells are shown. The grid is taller and longer than that, with
     absorbing edges outside the view, so nothing bounces back into the picture. */
  constructor(nx,ny,pad=30){this.vx=nx;this.vy=ny;this.pad=pad;this.nx=nx+16;this.ny=ny+2*pad;const NX=this.nx,NY=this.ny,n=NX*NY;
    this.u=new Float32Array(n);this.v=new Float32Array(n);this.c2=new Float32Array(n);this.damp=new Float32Array(n);
    this.dt=0.33;this.t=0;this.lambda=11;this.zone={x:nx*0.45,y:pad+ny*0.5,r:ny*0.19};
    const edge=16;
    for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){const e=Math.min(NX-1-x,y,NY-1-y);
      this.damp[y*NX+x]=e<edge?0.012*(edge-e)*(edge-e)/edge:0;}
    this.setMedium(0.6,1);}
  /* sign +1: slower in the zone. sign -1: faster in the zone. */
  setMedium(strength,sign){this.strength=strength;this.sign=sign;const {x:cx,y:cy,r}=this.zone;
    for(let y=0;y<this.ny;y++)for(let x=0;x<this.nx;x++){
      const g=Math.exp(-((x-cx)**2+(y-cy)**2)/(2*r*r)),k=sign>0?1/(1+strength*g):1+strength*g;
      this.c2[y*this.nx+x]=k*k;}}
  centreSpeed(){return this.sign>0?1/(1+this.strength):1+this.strength;}
  clear(){this.u.fill(0);this.v.fill(0);this.t=0;}
  at(x,y){return this.u[(y+this.pad)*this.nx+x];}
  step(){const nx=this.nx,ny=this.ny,u=this.u,v=this.v,dt=this.dt;
    const w=2*Math.PI/this.lambda,ramp=Math.min(1,this.t/25);
    for(let y=0;y<ny;y++){u[y*nx]=ramp*Math.sin(w*this.t);v[y*nx]=0;}
    for(let y=1;y<ny-1;y++){
      for(let x=1;x<nx-1;x++){const i=y*nx+x;
        const lap=u[i-1]+u[i+1]+u[i-nx]+u[i+nx]-4*u[i];
        v[i]=(v[i]+dt*this.c2[i]*lap)*(1-this.damp[i]);}}
    for(let y=1;y<ny-1;y++)for(let x=1;x<nx-1;x++){const i=y*nx+x;u[i]+=dt*v[i];}
    this.t+=dt;}
}

/* ================================================================ 22 Dec medium
   One number (an angle) on every contact of the srs net. The ten-sphere rings
   close into cells, one per sphere, whose centres sit in the gaps and form the
   mirror-image net. A whole turn held in one cell is the "lock". Its field on
   the rings is the lattice form of an inverse-square field, found here by
   relaxing a potential on the net of gaps (edge of that net = one ring). */
const SRS_CUBE=2*Math.SQRT2;                 /* cube edge when a contact has length 1 */
const SRS_A=[[1,1,1],[3,7,5],[7,5,3],[5,3,7],[5,5,5],[7,3,1],[3,1,7],[1,7,3]].map(p=>p.map(x=>x/8));
const SRS_B=SRS_A.map(p=>p.map(x=>(1-x)%1));  /* the gaps: point inversion of the spheres */
function srsBall(base,R,centre){const out=[],m=Math.ceil(R/SRS_CUBE)+1;
  for(let i=-m;i<=m;i++)for(let j=-m;j<=m;j++)for(let k=-m;k<=m;k++)for(const v of base){
    const p=[(v[0]+i)*SRS_CUBE,(v[1]+j)*SRS_CUBE,(v[2]+k)*SRS_CUBE];
    if(len(sub(p,centre))<=R+1e-9)out.push(sub(p,centre));}
  return out;}
class LockField{
  constructor(R=3.7){
    const c0=mul(SRS_B[0],SRS_CUBE),key=p=>p.map(x=>Math.round(x*1000)).join(',');
    this.cells=srsBall(SRS_B,R,c0);const far=srsBall(SRS_B,R+1.2,c0),idx=new Map();
    this.cells.forEach((p,i)=>idx.set(key(p),i));
    const near=(p,q)=>Math.abs(len(sub(p,q))-1)<1e-6;
    this.nb=this.cells.map(p=>far.filter(q=>near(p,q)).map(q=>({j:idx.has(key(q))?idx.get(key(q)):-1,q})));
    this.src=this.cells.findIndex(p=>len(p)<1e-6);
    this.edges=[];
    this.nb.forEach((o,i)=>o.forEach(({j,q})=>{if(j<0||i<j)this.edges.push({i,j,a:this.cells[i],b:q,mid:mul(add(this.cells[i],q),.5)});}));
    this.spheres=srsBall(SRS_A,R+0.3,c0);
    this.contacts=[];for(let i=0;i<this.spheres.length;i++)for(let j=i+1;j<this.spheres.length;j++)if(near(this.spheres[i],this.spheres[j]))this.contacts.push([i,j]);
    /* the ten spheres round an edge of the gap net are the ten nearest to its middle */
    const ringOf=e=>this.spheres.map((p,i)=>[len(sub(p,e.mid)),i]).sort((x,y)=>x[0]-y[0]).slice(0,10).map(x=>x[1]);
    this.ownEdges=this.edges.map((e,k)=>k).filter(k=>this.edges[k].i===this.src||this.edges[k].j===this.src);
    this.ownRings=this.ownEdges.map(k=>ringOf(this.edges[k]));
    this.own=new Set(this.ownRings.flat());
    this.other=this.nb[this.src][0].j;
    this.shared=this.edges.findIndex(e=>(e.i===this.src&&e.j===this.other)||(e.j===this.src&&e.i===this.other));
    this.sign=this.edges[this.shared].i===this.src?1:-1;
    this.FA=this.solve(this.src);this.FB=this.solve(this.other);
  }
  /* field on every ring (radians, counted from cell i toward j) for one whole turn held in cell s */
  solve(s){const n=this.cells.length,phi=new Float64Array(n);
    for(let it=0;it<700;it++)for(let i=0;i<n;i++){let t=i===s?2*Math.PI:0;for(const o of this.nb[i])if(o.j>=0)t+=phi[o.j];phi[i]=t/3;}
    return this.edges.map(e=>phi[e.i]-(e.j>=0?phi[e.j]:0));}
  /* pushed a fraction lam of the way to the next cell. The count is whole, so it
     sits in the first cell until half way and in the second after. */
  field(lam){const F=this.FA.map((f,k)=>f+lam*(this.FB[k]-f));
    F[this.shared]+=this.sign*2*Math.PI*(lam<=0.5?lam:lam-1);return F;}
  energy(F){let e=0;for(const f of F)e+=0.5*f*f;return e;}
  /* extra energy while pushed, in units of the ring stiffness: pi^2/6 at the half-way point */
  extra(lam){const m=Math.min(lam,1-lam);return (2*Math.PI*Math.PI/3)*m*m;}
}
const LOCK_ENERGY=15.44;          /* one unit in an endless medium, from the project's own run */

/* ------------------------------------------- narrow sticks, wide glides
   A standard stand-in, not the srs medium: a line of grains, each with one
   angle, joined by springs (stiffness K), each preferring whole turns. One full
   turn shared along the line is a pattern of width about sqrt(K) grains. */
class Chain{
  constructor(N=44){this.N=N;this.th=new Float64Array(N);this.om=new Float64Array(N);this.setWidth(1);}
  setWidth(w){this.w=w;this.K=w*w;const N=this.N,c=N/2-0.5;
    for(let i=0;i<N;i++){this.th[i]=4*Math.atan(Math.exp((i-c)/w));this.om[i]=0;}
    for(let k=0;k<1500;k++)this.step(0.05,0,2);this.om.fill(0);this.start=this.centre();}
  acc(i,f){const N=this.N,th=this.th,a=i>0?th[i-1]:th[N-1]-2*Math.PI,b=i<N-1?th[i+1]:th[0]+2*Math.PI;
    return this.K*(a+b-2*th[i])-Math.sin(th[i])+f;}
  step(dt,f,gamma){const N=this.N;for(let i=0;i<N;i++)this.om[i]+=dt*(this.acc(i,f)-gamma*this.om[i]);
    for(let i=0;i<N;i++)this.th[i]+=dt*this.om[i];}
  /* where the turn is half done, in grains (can run past the ends: the line is a loop) */
  centre(){let s=0;for(let i=0;i<this.N;i++)s+=this.th[i];return this.N-0.5-s/(2*Math.PI);}
  energy(){const N=this.N,th=this.th;let e=0;for(let i=0;i<N;i++){const b=i<N-1?th[i+1]:th[0]+2*Math.PI;
      e+=0.5*this.K*(b-th[i])**2+1-Math.cos(th[i])+0.5*this.om[i]**2;}return e;}
}
/* cost of stepping one grain, as a share of the pattern's own energy: relax the
   pattern centred on a grain (the hilltop) and between two grains (the valley) */
function chainBarrier(w){const K=w*w,M=60;
  const relax=site=>{const th=new Float64Array(2*M+1);
    for(let i=-M;i<=M;i++)th[i+M]=4*Math.atan(Math.exp((i-(site?0:0.5))/Math.max(w,0.3)));
    const dt=0.2/(1+4*K);
    for(let k=0;k<6000;k++){for(let i=1;i<2*M;i++){if(site&&i===M)continue;
        th[i]+=dt*(K*(th[i-1]+th[i+1]-2*th[i])-Math.sin(th[i]));}
      if(site)th[M]=Math.PI;}
    let e=0;for(let i=0;i<2*M;i++)e+=0.5*K*(th[i+1]-th[i])**2;for(let i=0;i<=2*M;i++)e+=1-Math.cos(th[i]);return e;};
  const top=relax(true),low=relax(false);return {low,top,share:(top-low)/low};}

/* -------------------------------------------- in step: a mirror
   A line that carries a wave. To the right of the wall the wave has a rest
   frequency (strength m2), which is what light gets when the sphere angles are
   in step. A pulse sent at the wall comes back upside down. */
class Line{
  constructor(N=300){this.N=N;this.u=new Float32Array(N);this.v=new Float32Array(N);this.wall=Math.round(N*0.56);this.m2=0;this.dt=0.5;this.t=0;this.sent=false;}
  pulse(){const N=this.N,x0=N*0.25,s=N*0.03;this.t=0;this.sent=true;this.u.fill(0);this.v.fill(0);
    for(let i=0;i<N;i++){const g=Math.exp(-((i-x0)**2)/(2*s*s));this.u[i]=g;this.v[i]=g*(i-x0)/(s*s);}}
  step(){const N=this.N,u=this.u,v=this.v,dt=this.dt,a0=u[0],a1=u[1],b0=u[N-1],b1=u[N-2],k=(dt-1)/(dt+1);
    for(let i=1;i<N-1;i++){const m=i>=this.wall?this.m2*Math.min(1,(N-1-i)/30):0;v[i]+=dt*(u[i-1]+u[i+1]-2*u[i]-m*u[i]);}
    for(let i=1;i<N-1;i++)u[i]+=dt*v[i];
    /* open ends: what reaches an end leaves and does not come back */
    u[0]=a1+k*(u[1]-a0);u[N-1]=b1+k*(u[N-2]-b0);
    this.t+=dt;}
  /* tallest point left of the wall and right of it, with sign */
  peaks(){let a=0,b=0;for(let i=30;i<this.wall-2;i++)if(Math.abs(this.u[i])>Math.abs(a))a=this.u[i];
    for(let i=this.wall+8;i<this.N-30;i++)if(Math.abs(this.u[i])>Math.abs(b))b=this.u[i];return [a,b];}
}

if(typeof module!=='undefined')module.exports={add,sub,mul,dot,cross,len,unit,qmul,qrot,qunit,qaxis,rng,CLUSTERS,gearSystem,rankOf,freeMotions,respond,Block,Ring23,Wave2D,solid,LockField,LOCK_ENERGY,Chain,chainBarrier,Line};
