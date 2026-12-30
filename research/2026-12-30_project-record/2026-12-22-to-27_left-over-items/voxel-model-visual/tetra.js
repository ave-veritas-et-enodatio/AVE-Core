/* The srs net's repeating unit as a tetrahedron's frame, the paired wave on it at the zone corner P,
   and how the net's own turns act on that pair. Sphere diameter d = 1. No DOM. Needs core.js. */
if(typeof require!=='undefined')Object.assign(globalThis,require('./core.js'));
(function(){
const AC=4/Math.SQRT2;                                  /* cube side of the net, 2.83 d */
const BASE=[[1,1,1],[3,7,5],[5,3,7],[7,5,3]].map(p=>p.map(x=>x/8*AC));   /* one sphere of each kind */
const HALF=[AC/2,AC/2,AC/2];
/* complex numbers as [re, im] */
const cx=(r,i=0)=>[r,i],cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cadd=(a,b)=>[a[0]+b[0],a[1]+b[1]],
  conj=a=>[a[0],-a[1]],cabs=a=>Math.hypot(a[0],a[1]),carg=a=>Math.atan2(a[1],a[0]),cexp=t=>[Math.cos(t),Math.sin(t)],cscale=(a,s)=>[a[0]*s,a[1]*s];
const zeros=(n,m)=>Array.from({length:n},()=>Array.from({length:m},()=>[0,0]));
const mmul=(A,B)=>{const n=A.length,m=B[0].length,k=B.length,C=zeros(n,m);for(let i=0;i<n;i++)for(let j=0;j<m;j++){let s=[0,0];for(let l=0;l<k;l++)s=cadd(s,cmul(A[i][l],B[l][j]));C[i][j]=s;}return C;};
const dag=A=>A[0].map((_,j)=>A.map(r=>conj(r[j])));
const ident=n=>{const I=zeros(n,n);for(let i=0;i<n;i++)I[i][i]=[1,0];return I;};
const mdiff=(A,B)=>{let d=0;for(let i=0;i<A.length;i++)for(let j=0;j<A[0].length;j++)d=Math.max(d,cabs(cadd(A[i][j],cscale(B[i][j],-1))));return d;};
const mscale=(A,z)=>A.map(r=>r.map(x=>cmul(x,z)));
const det2=u=>cadd(cmul(u[0][0],u[1][1]),cscale(cmul(u[0][1],u[1][0]),-1));
const tr2=u=>cadd(u[0][0],u[1][1]);
const csqrt=z=>{const r=Math.sqrt(cabs(z)),t=carg(z)/2;return [r*Math.cos(t),r*Math.sin(t)];};
const cinv=z=>{const n=z[0]*z[0]+z[1]*z[1];return [z[0]/n,-z[1]/n];};
/* which kind of sphere sits at x, or -1 if none does */
function kindAt(x){for(let s=0;s<4;s++)for(const c of [[0,0,0],HALF]){let ok=true;for(let a=0;a<3;a++){const u=(x[a]-BASE[s][a]-c[a])/AC;if(Math.abs(u-Math.round(u))>1e-7){ok=false;break;}}if(ok)return s;}return -1;}
/* the three neighbours of one sphere of each kind: [kind, step] */
function neighbours(){const nb=[[],[],[],[]];
  for(let s=0;s<4;s++)for(let s2=0;s2<4;s2++)for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)for(let k=-2;k<=2;k++)for(const c of [[0,0,0],HALF]){
    const r=[BASE[s2][0]+i*AC+c[0]-BASE[s][0],BASE[s2][1]+j*AC+c[1]-BASE[s][1],BASE[s2][2]+k*AC+c[2]-BASE[s][2]];
    if(Math.abs(len(r)-1)<1e-9)nb[s].push([s2,r]);}
  return nb;}
const NB=neighbours();
const KP=[Math.PI/AC,Math.PI/AC,Math.PI/AC];           /* the zone corner P */
/* hop matrix at wave vector k: entry [s][s2] is the phase picked up stepping from kind s to kind s2 */
function hop(k){const m=zeros(4,4);for(let s=0;s<4;s++)for(const [s2,r] of NB[s])m[s][s2]=cadd(m[s][s2],cexp(dot(k,r)));return m;}
const FACES=[[0,1,2],[0,2,3],[0,3,1],[1,3,2]];
const faceTurns=m=>FACES.map(([i,j,l])=>carg(cmul(cmul(m[i][j],m[j][l]),m[l][i]))/(2*Math.PI));
/* the 24 proper turns of a cube, and for each the shift that lands the net on itself */
function netTurns(){const ops=[],perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  const core=[...BASE,...BASE.map(b=>add(b,HALF))];
  for(const p of perms)for(let sg=0;sg<8;sg++){const R=[[0,0,0],[0,0,0],[0,0,0]];for(let i=0;i<3;i++)R[i][p[i]]=(sg>>i)&1?-1:1;
    const det=R[0][0]*(R[1][1]*R[2][2]-R[1][2]*R[2][1])-R[0][1]*(R[1][0]*R[2][2]-R[1][2]*R[2][0])+R[0][2]*(R[1][0]*R[2][1]-R[1][1]*R[2][0]);
    if(Math.abs(det-1)>1e-9)continue;const ap=x=>[0,1,2].map(i=>R[i][0]*x[0]+R[i][1]*x[1]+R[i][2]*x[2]);
    let found=null;for(let j=0;j<4&&!found;j++)for(const c of [[0,0,0],HALF]){const t=sub(add(BASE[j],c),ap(BASE[0]));
      if(core.every(q=>kindAt(add(ap(q),t))>=0)){found=t;break;}}
    if(found){const trc=R[0][0]+R[1][1]+R[2][2];ops.push({R,t:found,ap,angle:Math.round(Math.acos(Math.max(-1,Math.min(1,(trc-1)/2)))*180/Math.PI)});}}
  return ops;}
/* how a turn acts on the four amplitudes at wave vector k, or null if it does not keep k */
function actOn(op,k){const Rk=op.ap(k),G=[0,1,2].map(i=>(Rk[i]-k[i])/(2*Math.PI/AC));
  if(!G.every(g=>Math.abs(g-Math.round(g))<1e-7)||Math.abs(Math.round(G[0]+G[1]+G[2]))%2!==0)return null;
  const D=zeros(4,4),perm=[0,0,0,0],Rt=x=>[0,1,2].map(i=>op.R[0][i]*x[0]+op.R[1][i]*x[1]+op.R[2][i]*x[2]);
  for(let sp=0;sp<4;sp++){const y=Rt(sub(BASE[sp],op.t)),s=kindAt(y);D[sp][s]=cexp(dot(k,sub(y,BASE[sp])));perm[s]=sp;}
  return {D,perm};}
/* everything the figures need, worked out once */
function buildPair(upper=true){
  const M=hop(KP),E=Math.sqrt(3)*(upper?1:-1);
  /* M squared is 3: so (E + M)/2E projects on the pair at level E */
  const Pj=zeros(4,4);for(let i=0;i<4;i++)for(let j=0;j<4;j++)Pj[i][j]=cscale(cadd(M[i][j],i===j?[E,0]:[0,0]),1/(2*E));
  const col=j=>Pj.map(r=>r[j]),nrm=v=>Math.sqrt(v.reduce((s,z)=>s+z[0]*z[0]+z[1]*z[1],0)),inner=(a,b)=>a.reduce((s,z,i)=>cadd(s,cmul(conj(z),b[i])),[0,0]);
  let v1=col(0);v1=v1.map(z=>cscale(z,1/nrm(v1)));
  let v2=col(1);const o=inner(v1,v2);v2=v2.map((z,i)=>cadd(z,cscale(cmul(o,v1[i]),-1)));v2=v2.map(z=>cscale(z,1/nrm(v2)));
  const V=[0,1,2,3].map(i=>[v1[i],v2[i]]);            /* 4 x 2: the pair */
  const ops=netTurns(),keep=[];
  for(const op of ops){const a=actOn(op,KP);if(!a)continue;const u=mmul(dag(V),mmul(a.D,V)),g=cinv(csqrt(det2(u)));let U=mscale(u,g),gg=g;
    if(op.angle===120&&tr2(U)[0]<0){U=mscale(U,[-1,0]);gg=cscale(g,-1);}      /* count a third-turn as a third of a turn */
    keep.push({...op,D:a.D,perm:a.perm,U,g:gg,commutes:mdiff(mmul(a.D,M),mmul(M,a.D))});}
  return {M,E,V,ops,keep,faces:faceTurns(M),M2:mmul(M,M)};
}
/* ---- the frame drawn in space: corner s points along the threefold axis of a sphere of kind s */
const VDIR=[[1,1,1],[-1,-1,1],[1,-1,-1],[-1,1,-1]].map(v=>unit(v));
const SIG=[[[[0,0],[1,0]],[[1,0],[0,0]]],[[[0,0],[0,-1]],[[0,1],[0,0]]],[[[1,0],[0,0]],[[0,0],[-1,0]]]];   /* Pauli matrices */
const bloch=c=>{const z=cmul(conj(c[0]),c[1]),n=c[0][0]**2+c[0][1]**2+c[1][0]**2+c[1][1]**2;return [2*z[0]/n,2*z[1]/n,(c[0][0]**2+c[0][1]**2-c[1][0]**2-c[1][1]**2)/n];};
const m3v=(O,v)=>[0,1,2].map(i=>O[i][0]*v[0]+O[i][1]*v[1]+O[i][2]*v[2]);
const m3t=O=>[0,1,2].map(i=>[0,1,2].map(j=>O[j][i]));
const det3=R=>R[0][0]*(R[1][1]*R[2][2]-R[1][2]*R[2][1])-R[0][1]*(R[1][0]*R[2][2]-R[1][2]*R[2][0])+R[0][2]*(R[1][0]*R[2][1]-R[1][1]*R[2][0]);
/* axis and angle of a proper turn R (angle 0, a third or a half of a turn) */
function axisOf(R){const tr=R[0][0]+R[1][1]+R[2][2],ang=Math.acos(Math.max(-1,Math.min(1,(tr-1)/2)));
  if(ang<1e-9)return {axis:[0,0,1],ang:0};
  if(Math.abs(ang-Math.PI)<1e-9){const i=[0,1,2].find(i=>R[i][i]>0);const a=[0,0,0];a[i]=1;return {axis:a,ang};}
  return {axis:unit([R[2][1]-R[1][2],R[0][2]-R[2][0],R[1][0]-R[0][1]]),ang};}
/* turn a point about an axis through the origin */
function turnAbout(p,axis,ang){const c=Math.cos(ang),s=Math.sin(ang),d=dot(axis,p),x=cross(axis,p);return [0,1,2].map(i=>p[i]*c+x[i]*s+axis[i]*d*(1-c));}
/* the pair, with a pointer in space: weight on corner s = (1 + pointer . corner direction)/4 */
function buildFrame(upper=true){const B=buildPair(upper),V=B.V;
  const u=[0,1,2,3].map(s=>bloch([conj(V[s][0]),conj(V[s][1])]));
  const O=[0,1,2].map(i=>[0,1,2].map(j=>0.75*(u[0][i]*VDIR[0][j]+u[1][i]*VDIR[1][j]+u[2][i]*VDIR[2][j]+u[3][i]*VDIR[3][j])));
  const dO=det3(O);let worst=0;
  for(const op of B.keep){const {axis,ang}=axisOf(op.R);op.axis=axis;op.ang=ang;
    if(ang<1e-9){op.Uc=ident(2);continue;}
    const n=m3v(O,axis).map(x=>x*dO),ch=Math.cos(ang/2),sh=Math.sin(ang/2);
    const Uc=[[0,1].map(b=>0),[0,1].map(b=>0)].map((row,a)=>row.map((_,b)=>{let z=[a===b?ch:0,0];for(let q=0;q<3;q++)z=cadd(z,cmul([0,-sh*n[q]],SIG[q][a][b]));return z;}));
    const dPlus=mdiff(Uc,op.U),dMinus=mdiff(Uc,mscale(op.U,[-1,0]));worst=Math.max(worst,Math.min(dPlus,dMinus));op.Uc=Uc;}
  const pointer=c=>m3v(m3t(O),bloch(c));
  const stateFor=p=>{const n=m3v(O,unit(p)),th=Math.acos(Math.max(-1,Math.min(1,n[2]))),ph=Math.atan2(n[1],n[0]);return [[Math.cos(th/2),0],cscale(cexp(ph),Math.sin(th/2))];};
  const amps=c=>mmul(V,[[c[0]],[c[1]]]).map(r=>r[0]);
  const find=R=>B.keep.find(o=>o.R.every((row,i)=>row.every((x,j)=>x===R[i][j])));
  return {...B,O,detO:dO,liftError:worst,pointer,stateFor,amps,
    hx:find([[1,0,0],[0,-1,0],[0,0,-1]]),hy:find([[-1,0,0],[0,1,0],[0,0,-1]]),s3:find([[0,0,1],[1,0,0],[0,1,0]])};}
/* the two half-turns about x and y, done in the two orders, on a wave with wave vector k: the factor between them */
function orderFactor(k){const ops=netTurns(),pick=R=>ops.find(o=>o.R.every((row,i)=>row.every((x,j)=>x===R[i][j])));
  const a=actOn(pick([[1,0,0],[0,-1,0],[0,0,-1]]),k),b=actOn(pick([[-1,0,0],[0,1,0],[0,0,-1]]),k);if(!a||!b)return null;
  const C=mmul(mmul(a.D,b.D),mmul(dag(a.D),dag(b.D)));return {factor:C[0][0],spread:mdiff(C,mscale(ident(4),C[0][0]))};}
/* a ball of the net round a point: spheres with their kind, and the contacts between them */
function netBall(centre,R){const sph=[],n=Math.ceil(R/AC)+1;
  for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++)for(let k=-n;k<=n;k++)for(const c of [[0,0,0],HALF])for(let s=0;s<4;s++){
    const p=[BASE[s][0]+i*AC+c[0],BASE[s][1]+j*AC+c[1],BASE[s][2]+k*AC+c[2]];if(len(sub(p,centre))<=R)sph.push({p,kind:s});}
  const con=[];for(let a=0;a<sph.length;a++)for(let b=a+1;b<sph.length;b++)if(Math.abs(len(sub(sph[a].p,sph[b].p))-1)<1e-6)con.push([a,b]);
  return {sph,con};}
/* walking round face f of the frame in the real net: three contacts, ending one step of the net away */
function faceWalk(f){const [i,j,l]=FACES[f],st=(a,b)=>NB[a].find(x=>x[0]===b)[1];
  const p0=BASE[i],p1=add(p0,st(i,j)),p2=add(p1,st(j,l)),p3=add(p2,st(l,i)),L=sub(p3,p0);
  let turns=dot(KP,L)/(2*Math.PI);turns-=Math.round(turns);
  return {kinds:[i,j,l,i],pts:[p0,p1,p2,p3],L,length:len(L),turns};}
/* the free tetrahedral stack of ten: four corner spheres and six on the edges, set like the frame */
function stack10(){const pts=[],kind=[],axis=[];
  for(let s=0;s<4;s++){pts.push(mul(VDIR[s],Math.sqrt(1.5)));kind.push(s);axis.push(-1);}
  for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){const p=mul(add(VDIR[a],VDIR[b]),Math.sqrt(1.5)/2);pts.push(p);kind.push(-1);axis.push([0,1,2].find(i=>Math.abs(p[i])>0.1));}
  const con=[];for(let a=0;a<10;a++)for(let b=a+1;b<10;b++)if(Math.abs(len(sub(pts[a],pts[b]))-1)<1e-9)con.push([a,b]);
  /* a plain wave of its twofold level: one number on each pair of opposite edge spheres, the three adding to zero */
  const wave=w=>pts.map((p,i)=>axis[i]<0?0:w[axis[i]]);
  const hopOn=a=>a.map((_,i)=>con.reduce((s,[x,y])=>s+(x===i?a[y]:y===i?a[x]:0),0));
  return {pts,kind,axis,con,wave,hopOn,spread:pts.reduce((s,p)=>s+dot(p,p),0)};}
const api={AC,BASE,HALF,NB,KP,FACES,VDIR,kindAt,hop,faceTurns,netTurns,actOn,buildPair,buildFrame,orderFactor,netBall,faceWalk,stack10,axisOf,turnAbout,bloch,
  cx,cmul,cadd,conj,cabs,carg,cexp,cscale,mmul,dag,ident,mdiff,mscale,det2,tr2,zeros};
if(typeof module!=='undefined')module.exports=api;else window.TET=api;
})();
