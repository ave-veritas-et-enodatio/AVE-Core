/* Small numerics for "The model today". No DOM. Runs in node for checks. */
(function(){
/* measured or bounded figures used on the page (metres unless said) */
const GRAIN=5e-28;            /* largest grain allowed if light is on the net (a bound) */
const LBAR=3.8616e-13;        /* the electron's own length, hbar/(m c) */
const ALPHA=1/137.035999;
/* Two waves on one line. A is the pattern's own wave: free inside [a,b], with a rest rate outside,
   so it cannot run there and is turned back. B is light from outside: free everywhere, unless
   mirror is set, in which case it is the one that cannot enter [a,b]. Units: one cell, speed 1. */
class TwoWaves{
  constructor(N=360){this.N=N;this.a=Math.round(N*0.37);this.b=Math.round(N*0.63);this.dt=0.5;this.M2=3;this.mirror=false;
    this.A=new Float64Array(N);this.Av=new Float64Array(N);this.B=new Float64Array(N);this.Bv=new Float64Array(N);this.env=new Float64Array(N);this.reset();}
  pulse(u,v,c,w,dir){for(let i=1;i<this.N-1;i++){const z=(i-c)/w,g=Math.exp(-z*z);u[i]+=g;v[i]+=dir*g*2*(i-c)/(w*w);}}
  reset(){this.A.fill(0);this.Av.fill(0);this.B.fill(0);this.Bv.fill(0);this.env.fill(0);this.t=0;this.sent=0;
    this.pulse(this.A,this.Av,(this.a+this.b)/2,7,1);this.sendLight();}
  sendLight(){this.B.fill(0);this.Bv.fill(0);this.pulse(this.B,this.Bv,34,9,1);this.sent=this.t;}
  step(){const N=this.N,A=this.A,Av=this.Av,B=this.B,Bv=this.Bv,dt=this.dt,a=this.a,b=this.b,M=this.M2;
    for(let i=1;i<N-1;i++){const out=i<a||i>b;Av[i]+=dt*(A[i-1]+A[i+1]-2*A[i]-(out?M:0)*A[i]);}
    for(let i=1;i<N-1;i++)A[i]+=dt*Av[i];
    const l0=B[0],l1=B[1],r0=B[N-1],r1=B[N-2],k=(dt-1)/(dt+1);
    for(let i=1;i<N-1;i++){const blocked=this.mirror&&i>=a&&i<=b;Bv[i]+=dt*(B[i-1]+B[i+1]-2*B[i]-(blocked?M:0)*B[i]);}
    for(let i=1;i<N-1;i++)B[i]+=dt*Bv[i];
    B[0]=l1+k*(B[1]-l0);B[N-1]=r1+k*(B[N-2]-r0);
    const rate=0.004;for(let i=0;i<N;i++)this.env[i]+=(A[i]*A[i]-this.env[i])*rate;
    this.t+=dt;}
  peak(u,i0,i1){let m=0;for(let i=i0;i<=i1;i++)if(Math.abs(u[i])>Math.abs(m))m=u[i];return m;}
}
/* Two partner waves on a line: one carries its wave a cell to the right each step, the other a cell to the left,
   and a link turns each point of one into the same point of the other by the angle th each step.
   Together they obey the wave equation with a rest rate th. The sum of squares is kept exactly. */
class Partners{
  constructor(N=560){this.N=N;this.u=new Float64Array(N);this.w=new Float64Array(N);this.th=0;this.width=60;this.reset();}
  reset(){this.u.fill(0);this.w.fill(0);this.t=0;const c=this.N/2;for(let i=0;i<this.N;i++){const z=(i-c)/this.width;this.u[i]=Math.exp(-z*z);}
    const m=this.measure();this.e0=m.tot;this.x0=m.centre;this.s0=m.spread;}
  step(){const N=this.N,u=this.u,w=this.w;
    for(let i=N-1;i>0;i--)u[i]=u[i-1];u[0]=0;for(let i=0;i<N-1;i++)w[i]=w[i+1];w[N-1]=0;
    if(this.th){const c=Math.cos(this.th),s=Math.sin(this.th);for(let i=0;i<N;i++){const a=u[i],b=w[i];u[i]=a*c-b*s;w[i]=b*c+a*s;}}
    this.t++;}
  measure(){let a=0,b=0,x=0,xx=0;const N=this.N,u=this.u,w=this.w;for(let i=0;i<N;i++){const p=u[i]*u[i],q=w[i]*w[i];a+=p;b+=q;x+=i*(p+q);xx+=i*i*(p+q);}
    const tot=a+b,centre=tot?x/tot:0;return {one:a,two:b,tot,centre,spread:tot?Math.sqrt(Math.max(0,xx/tot-centre*centre)):0};}
}
/* share of a mass's closing that is left at r grains, if a voxel's core holds a size of its own
   (the core step's tested figures: 0.24 per cent at 6 grains, 6 parts in a million at 12) */
const SCREEN_LEN=6/Math.log(1/0.0024);
const leftShare=r=>Math.exp(-r/SCREEN_LEN);
/* a point and its outward normal on a ring: phi the long way, theta the short way, axis along y */
function ringPoint(R,a,phi,theta){const c=Math.cos(theta),s=Math.sin(theta),cp=Math.cos(phi),sp=Math.sin(phi);
  return {p:[(R+a*c)*cp,a*s,(R+a*c)*sp],n:[c*cp,s,c*sp]};}
/* number as [mantissa, exponent] with the mantissa to the given places */
function sciParts(x,places=1){if(!isFinite(x)||x===0)return [0,0];let e=Math.floor(Math.log10(Math.abs(x)));let m=x/10**e;
  if(+m.toFixed(places)>=10){m/=10;e+=1;}return [+m.toFixed(places),e];}
const api={GRAIN,LBAR,ALPHA,TwoWaves,Partners,SCREEN_LEN,leftShare,ringPoint,sciParts};
if(typeof module!=='undefined')module.exports=api;else window.MODEL=api;
})();
