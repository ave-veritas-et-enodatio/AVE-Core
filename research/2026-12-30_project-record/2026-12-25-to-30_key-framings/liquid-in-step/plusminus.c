/* Can a plus-and-minus pattern last in a fluid?  By hand, a throwaway check.
   N places with helium-4's own lowest-state weight, exp(-sum (b/r)^5), b = 0.836 of a spacing (McMillan 1965),
   and a sign on each, with an extra weight exp(-K s_i s_j w(r)) that makes near neighbors opposite.
   Lengths in units of the mean spacing (one place per unit volume). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
static unsigned long long S[2];
static inline unsigned long long rotl(unsigned long long x,int k){return (x<<k)|(x>>(64-k));}
static inline unsigned long long nx(void){unsigned long long s0=S[0],s1=S[1],r=s0+s1;s1^=s0;S[0]=rotl(s0,24)^s1^(s1<<16);S[1]=rotl(s1,37);return r;}
static inline double U(void){return (nx()>>11)*(1.0/9007199254740992.0);}
#define RC 2.0
static int N,M; static double L; static double (*x)[3]; static double (*x0)[3]; static int *s,*head,*nxt,*cell;
static double B5;
static inline double w(double r){ if(r<1.25) return 1; if(r>1.65) return 0; double t=(1.65-r)/0.4; return t*t*(3-2*t);}
static inline double pbc(double d){return d-L*rint(d/L);}
static int cid(const double*p){int a=(int)(p[0]/L*M),b=(int)(p[1]/L*M),c=(int)(p[2]/L*M);if(a>=M)a=M-1;if(b>=M)b=M-1;if(c>=M)c=M-1;return (a*M+b)*M+c;}
static void rem(int i){int c=cell[i];int*j=&head[c];while(*j!=i)j=&nxt[*j];*j=nxt[i];}
static void add(int i){int c=cid(x[i]);cell[i]=c;nxt[i]=head[c];head[c]=i;}
static double en(int i,const double*p,int si,double K,double*sgn){ /* returns repulsion + K s_i s_j w ; sgn gets the sign part */
  int a=(int)(p[0]/L*M),b=(int)(p[1]/L*M),c=(int)(p[2]/L*M);double e=0,g=0;
  for(int da=-1;da<=1;da++)for(int db=-1;db<=1;db++)for(int dc=-1;dc<=1;dc++){
    int q=(((a+da+M)%M)*M+(b+db+M)%M)*M+(c+dc+M)%M;
    for(int j=head[q];j>=0;j=nxt[j]) if(j!=i){
      double d0=pbc(p[0]-x[j][0]),d1=pbc(p[1]-x[j][1]),d2=pbc(p[2]-x[j][2]);double r2=d0*d0+d1*d1+d2*d2;
      if(r2<RC*RC){double r=sqrt(r2);e+=B5/(r2*r2*r);if(r<1.65)g+=s[j]*w(r);}
    }}
  *sgn=g; return e+K*si*g;
}
int main(int c,char**v){
  int n=atoi(v[1]); double K=atof(v[2]); int eq=atoi(v[3]),ms=atoi(v[4]); int frozen=atoi(v[5]); S[0]=0x9E3779B97F4A7C15ULL^(unsigned long long)atoi(v[6]);S[1]=0xD1B54A32D192ED03ULL; for(int i=0;i<50;i++)nx();
  int start=atoi(v[7]); /* 0 random liquid start, 1 the ordered pattern (bcc, plus and minus taking turns) */
  N=2*n*n*n; L=cbrt((double)N); M=(int)(L/RC); if(M<3){fprintf(stderr,"box too small\n");return 1;}
  x=malloc(sizeof(double[3])*N);x0=malloc(sizeof(double[3])*N);s=malloc(sizeof(int)*N);head=malloc(sizeof(int)*M*M*M);nxt=malloc(sizeof(int)*N);cell=malloc(sizeof(int)*N);
  B5=pow(0.836,5); double a=L/n; int k=0;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int l=0;l<n;l++)for(int b=0;b<2;b++){x[k][0]=(i+0.25+0.5*b)*a;x[k][1]=(j+0.25+0.5*b)*a;x[k][2]=(l+0.25+0.5*b)*a;s[k]=b?1:-1;k++;}
  if(!start){for(int i=0;i<N;i++){for(int d=0;d<3;d++)x[i][d]=U()*L;s[i]=U()<0.5?1:-1;}}
  for(int i=0;i<M*M*M;i++)head[i]=-1; for(int i=0;i<N;i++)add(i);
  double st=0.25; long acc=0,tr=0; double G;
  int pre= start?0:600;            /* let the random start become a liquid first, signs free */
  double (*un)[3]=malloc(sizeof(double[3])*N); 
  int NB=120; double dr=0.1; double*gp=calloc(NB,8),*gs=calloc(NB,8);
  int nq=0; static double Sq[4000],Ss[4000]; static long cq[4000]; double dq=2*M_PI/L; int QM=(int)(10.0/dq);
  double frac=0; long fr=0; long nm=0;
  for(int i=0;i<N;i++)for(int d=0;d<3;d++)un[i][d]=x[i][d];
  int total=pre+eq+ms;
  for(int sw=0;sw<total;sw++){
    double Kc = sw<pre?0:K; int fr0 = frozen && sw>=pre; if(frozen&&sw>=pre&&sw<pre+eq) Kc=K*(sw-pre+1.0)/eq; /* slow annealing when places are held */
    if(sw==pre+eq) for(int i=0;i<N;i++)for(int d=0;d<3;d++)x0[i][d]=un[i][d];
    for(int t=0;t<N;t++){int i=(int)(U()*N);
      if(!fr0){double p[3];double dd[3];for(int d=0;d<3;d++){dd[d]=st*(2*U()-1);p[d]=x[i][d]+dd[d];p[d]-=L*floor(p[d]/L);if(p[d]>=L)p[d]=0;}
        double e0=en(i,x[i],s[i],Kc,&G),e1=en(i,p,s[i],Kc,&G);tr++;
        if(e1<=e0||U()<exp(e0-e1)){acc++;rem(i);for(int d=0;d<3;d++){x[i][d]=p[d];un[i][d]+=dd[d];}add(i);}}
      i=(int)(U()*N); en(i,x[i],s[i],Kc,&G); double de=-2*Kc*s[i]*G; if(de<=0||U()<exp(-de)) s[i]=-s[i];
    }
    if(sw<pre+eq&&sw%50==49&&tr){double r=(double)acc/tr;if(r>0.45)st*=1.1;if(r<0.35)st*=0.9;if(st>0.6)st=0.6;acc=tr=0;}
    if(sw>=pre+eq&&(sw-pre-eq)%100==99){nm++;
      for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){double d0=pbc(x[i][0]-x[j][0]),d1=pbc(x[i][1]-x[j][1]),d2=pbc(x[i][2]-x[j][2]);double r=sqrt(d0*d0+d1*d1+d2*d2);int b=(int)(r/dr);if(b<NB){gp[b]+=1;gs[b]+=s[i]*s[j];}if(r<1.45){frac+=(s[i]!=s[j]);fr++;}}
      for(int hx=0;hx<=QM;hx++)for(int hy=-QM;hy<=QM;hy++)for(int hz=-QM;hz<=QM;hz++){int h2=hx*hx+hy*hy+hz*hz;if(!h2||h2>QM*QM)continue; if(h2>40&&(hx+3*hy+7*hz+h2)%11!=0&&start==0&&0)continue; double q=dq*sqrt(h2); if(q>10)continue; if(((hx*73856093)^(hy*19349663)^(hz*83492791))%12) continue;
        double cr=0,ci=0,sr=0,si=0;for(int i=0;i<N;i++){double f=dq*(hx*x[i][0]+hy*x[i][1]+hz*x[i][2]);double cc=cos(f),sn=sin(f);cr+=cc;ci+=sn;sr+=s[i]*cc;si+=s[i]*sn;}
        int b=(int)(q/0.1);Sq[b]+=(cr*cr+ci*ci)/N;Ss[b]+=(sr*sr+si*si)/N;cq[b]++; static double mx=0; }
    }
  }
  double msd=0;if(!frozen)for(int i=0;i<N;i++)for(int d=0;d<3;d++){double q=un[i][d]-x0[i][d];msd+=q*q;}msd/=N;
  printf("# N %d K %g frozen %d start %d step %.3f  rms drift over the measured part %.3f spacings  opposite among near neighbors %.4f\n",N,K,frozen,start,st,sqrt(msd),frac/fr);
  for(int b=0;b<NB;b++){double r=(b+0.5)*dr;if(r>L/2)break;double sh=4*M_PI*r*r*dr*N/2.0;printf("g %.2f %.5f %.5f %.5f\n",r,gp[b]/nm/sh,gs[b]/nm/sh,gp[b]?gs[b]/gp[b]:0);}
  for(int b=0;b<100;b++)if(cq[b])printf("S %.2f %.4f %.4f %ld\n",(b+0.5)*0.1,Sq[b]/cq[b],Ss[b]/cq[b],cq[b]);
}
