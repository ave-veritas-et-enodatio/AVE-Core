/* Candidate cages round one voxel. Sphere diameter d = 1. No DOM. Needs core.js. */
if(typeof require!=='undefined')Object.assign(globalThis,require('./core.js'));
(function(){
const S3=Math.sqrt(3),H=Math.sqrt(2/3);
const ringXY=(n,R,z=0,a0=0)=>Array.from({length:n},(_,k)=>{const a=a0+2*Math.PI*k/n;return [R*Math.cos(a),R*Math.sin(a),z];});
const tri=(z,a0)=>ringXY(3,1/S3,z,a0);
function contactsOf(pos,tol=1e-6){const con=[];for(let i=0;i<pos.length;i++)for(let j=i+1;j<pos.length;j++)if(Math.abs(len(sub(pos[i],pos[j]))-1)<tol)con.push([i,j]);return con;}
/* each cage: cage sphere centres, where the inner voxel sits (or null), size of the inner sphere drawn */
function buildCages(){
  const out={};
  out.ring10={name:'Flat ring of ten',cage:ringXY(10,1/(2*Math.sin(Math.PI/10))),inner:[0,0,0],innerD:1};
  out.ring6={name:'Flat ring of six',cage:ringXY(6,1),inner:[0,0,0],innerD:1};
  out.nineOpen={name:'Nine, open on one side',cage:[...ringXY(6,1),...tri(H,Math.PI/6)],inner:[0,0,0],innerD:1};
  out.nineClosed={name:'Nine, all round',cage:[...ringXY(3,1),...tri(H,Math.PI/6),...tri(-H,-Math.PI/6)],inner:[0,0,0],innerD:1};
  out.twelve={name:'Twelve',cage:[...ringXY(6,1),...tri(H,Math.PI/6),...tri(-H,Math.PI/2)],inner:[0,0,0],innerD:1};
  /* tetrahedral stack of ten: 6 + 3 + 1, with its centre moved to the origin */
  {const a1=[0,1,1].map(x=>x/Math.SQRT2),a2=[1,0,1].map(x=>x/Math.SQRT2),a3=[1,1,0].map(x=>x/Math.SQRT2),p=[];
    for(let i=0;i<=2;i++)for(let j=0;i+j<=2;j++)for(let k=0;i+j+k<=2;k++)p.push(add(add(mul(a1,i),mul(a2,j)),mul(a3,k)));
    const c=mul(p.reduce((s,q)=>add(s,q),[0,0,0]),1/p.length);
    out.tet10={name:'Tetrahedral ten',cage:p.map(q=>sub(q,c)),inner:[0,0,0],innerD:Math.SQRT2-1,ghost:true};}
  /* one cell of the srs net: 14 spheres on three loops of ten, the gap in the middle */
  {const L=new LockField(3.7),idx=[...L.own];
    out.srsCell={name:'A gap of the srs net',cage:idx.map(i=>L.spheres[i]),inner:[0,0,0],innerD:1,
      far:L.spheres.filter((p,i)=>!L.own.has(i)),next:L.cells[L.other]};}
  /* stand every cage on its own axis, so "above" and "below" in the text are up and down on screen */
  const stand=(g,a)=>{a=unit(a);const y=[0,1,0],v=cross(a,y),s=len(v),c=dot(a,y);
    const R=p=>{if(s<1e-9)return c>0?p.slice():[p[0],-p[1],-p[2]];const vp=cross(v,p),vvp=cross(v,vp);return add(add(p,vp),mul(vvp,(1-c)/(s*s)));};
    g.cage=g.cage.map(R);g.inner=R(g.inner);if(g.far)g.far=g.far.map(R);if(g.next)g.next=R(g.next);};
  for(const k of ['ring10','ring6','nineOpen','nineClosed','twelve'])stand(out[k],[0,0,1]);
  stand(out.tet10,out.tet10.cage.reduce((b,p)=>len(p)>len(b)?p:b,[0,0,0]));
  stand(out.srsCell,out.srsCell.cage.reduce((b,p)=>len(p)<len(b)?p:b,[9,9,9]));
  for(const k in out){const g=out[k];g.key=k;
    g.cageCon=contactsOf(g.cage);
    g.innerCon=g.ghost?[]:g.cage.map((p,i)=>i).filter(i=>Math.abs(len(sub(g.cage[i],g.inner))-1)<1e-6);
    g.clear=Math.min(...g.cage.map(p=>len(sub(p,g.inner))))-0.5-g.innerD/2;}
  return out;
}
/* can the inner voxel move, and can it get out? Flood fill of where its centre may be, cage held fixed. */
function roomOf(g,step=0.06,Rmax=3.6){
  if(g.ghost)return {room:0,out:false};
  const obs=[...g.cage,...(g.far||[])],free=p=>{for(const q of obs){const dx=p[0]-q[0],dy=p[1]-q[1],dz=p[2]-q[2];if(dx*dx+dy*dy+dz*dz<1-1e-9)return false;}return true;};
  const N=Math.ceil(Rmax/step),key=(i,j,k)=>((i+N)*(2*N+1)+(j+N))*(2*N+1)+(k+N),seen=new Set([key(0,0,0)]),q=[[0,0,0]];let room=0,out=false;
  for(let h=0;h<q.length;h++){const [i,j,k]=q[h],r=step*Math.hypot(i,j,k);if(r>room)room=r;if(r>Rmax-step){out=true;continue;}
    for(const [a,b,c] of [[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]){const I=i+a,J=j+b,K=k+c,kk=key(I,J,K);
      if(seen.has(kk))continue;seen.add(kk);const p=[g.inner[0]+I*step,g.inner[1]+J*step,g.inner[2]+K*step];if(free(p))q.push([I,J,K]);}}
  return {room,out,cells:q.length};
}
/* the rolling rule of the first visual, on cage plus inner voxel */
/* an inner voxel that touches nothing is left out: its three spins are its own */
function gearsOf(g){const pos=(g.ghost||!g.innerCon.length)?g.cage:[...g.cage,g.inner],con=contactsOf(pos);
  return {n:pos.length,con:con.length,free:freeMotions(gearSystem(pos,con,false)),grip:freeMotions(gearSystem(pos,con,true))};}
/* which inner voxels the flood fill found held, checked in node with roomOf (step 0.06 d, out to 3.6 d) */
const HELD={twelve:true,nineClosed:true,nineOpen:false,ring6:false,ring10:false,srsCell:false,tet10:null};
const api={buildCages,roomOf,gearsOf,contactsOf,HELD};
if(typeof module!=='undefined')module.exports=api;else Object.assign(window,api);
})();
