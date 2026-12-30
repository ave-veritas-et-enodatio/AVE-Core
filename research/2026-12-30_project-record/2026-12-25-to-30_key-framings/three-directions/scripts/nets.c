/* A net of tetrahedra = a foam by who touches whom (point = voxel, line = wall, triangle = seam, tetrahedron = corner).
   Neighbors swap by the 2-3 and 3-2 moves, voxels come and go by the 1-4 and 4-1 moves. Thrown with dice (Metropolis).
   Weight of a net: exp(-S), S = kv*N0 + kc*N3 + ev*(N0-V0)^2 + ec*(N3-C0)^2 + b*sum_walls (sides - q0)^2 + g*sum_voxels (neighbors - z0)^2
   Nothing stands behind the net: no lengths, no places. Only who touches whom. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MAXT 400000
#define MAXV 60000
#define HB 21
#define HS (1u<<HB)
#define HM (HS-1)
typedef uint64_t u64; typedef uint32_t u32;
static int Tv[MAXT][4],Tn[MAXT][4]; static int alive[MAXT],pos_[MAXT],nT=0,freeT[MAXT],nfree=0,topT=0;
static int Vuse[MAXV],Vdeg[MAXV],Vz[MAXV],Vpos[MAXV],Vlist[MAXV],nV=0,freeV[MAXV],nfv=0,topV=0; /* Vdeg = tetrahedra at voxel, Vz = neighbors */
static long nE=0; static int noneck=0; static int *NB[MAXV],NBcap[MAXV],NBn[MAXV]; static long nforb=0;
static void nbadd(int a,int b){if(NBn[a]>=NBcap[a]){NBcap[a]=NBcap[a]?2*NBcap[a]:32;NB[a]=realloc(NB[a],sizeof(int)*NBcap[a]);}NB[a][NBn[a]++]=b;}
static void nbdel(int a,int b){for(int i=0;i<NBn[a];i++)if(NB[a][i]==b){NB[a][i]=NB[a][--NBn[a]];return;}fprintf(stderr,"no such neighbor\n");exit(1);}
/* rng xoshiro */
static u64 s[4]; static inline u64 rotl(u64 x,int k){return (x<<k)|(x>>(64-k));}
static inline u64 rnd(void){u64 r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double u01(void){return (rnd()>>11)*(1.0/9007199254740992.0);} static inline u32 rint_(u32 n){return (u32)(((rnd()>>32)*(u64)n)>>32);}
static void seed(u64 x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;u64 z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
/* hash tables with backward-shift deletion */
typedef struct{u64 k;int c;}H; static H *HE,*HT;
static inline u32 hh(u64 k){k^=k>>33;k*=0xff51afd7ed558ccdULL;k^=k>>33;k*=0xc4ceb9fe1a85ec53ULL;k^=k>>33;return (u32)k&HM;}
static int hget(H*t,u64 k){u32 i=hh(k);while(t[i].k){if(t[i].k==k)return t[i].c;i=(i+1)&HM;}return 0;}
static int hadd(H*t,u64 k,int d){u32 i=hh(k);while(t[i].k){if(t[i].k==k){t[i].c+=d;int c=t[i].c;if(c==0){u32 j=i;for(;;){j=(j+1)&HM;if(!t[j].k)break;u32 h=hh(t[j].k);if((i<=j)?(i<h&&h<=j):(i<h||h<=j))continue;t[i]=t[j];i=j;}t[i].k=0;t[i].c=0;}return c;}i=(i+1)&HM;}t[i].k=k;t[i].c=d;return d;}
static inline u64 ek(int a,int b){if(a>b){int x=a;a=b;b=x;}return (((u64)a+1)<<32)|(u64)(b+1);}
static inline u64 tk(int a,int b,int c){int x;if(a>b){x=a;a=b;b=x;}if(b>c){x=b;b=c;c=x;}if(a>b){x=a;a=b;b=x;}return (((u64)a+1)<<42)|(((u64)b+1)<<21)|(u64)(c+1);}
static int newT(void){int t=nfree?freeT[--nfree]:topT++;if(t>=MAXT){fprintf(stderr,"too many corners\n");exit(1);}pos_[t]=nT;alive[nT++]=t;return t;}
static void delT(int t){int p=pos_[t];int l=alive[--nT];alive[p]=l;pos_[l]=p;freeT[nfree++]=t;}
static int newV(void){int v=nfv?freeV[--nfv]:topV++;if(v>=MAXV){fprintf(stderr,"too many voxels\n");exit(1);}Vuse[v]=1;Vdeg[v]=0;Vz[v]=0;Vpos[v]=nV;Vlist[nV++]=v;return v;}
static void delV(int v){int p=Vpos[v],l=Vlist[--nV];Vlist[p]=l;Vpos[l]=p;Vuse[v]=0;freeV[nfv++]=v;}
static double kv,kc,ev,ec,V0,C0,b_,q0,g_,z0; static double Sb=0,Sg=0;
static inline double fb(int q){double d=q-q0;return b_*d*d;} static inline double fg(int z){double d=z-z0;return g_*d*d;}
static void setT(int t,int a,int b,int c,int d){Tv[t][0]=a;Tv[t][1]=b;Tv[t][2]=c;Tv[t][3]=d;}
static void edgeadd(int a,int b,int d){int c=hadd(HE,ek(a,b),d);if(d==1&&c==1){nE++;Vz[a]++;Vz[b]++;nbadd(a,b);nbadd(b,a);}if(d==-1&&c==0){nE--;Vz[a]--;Vz[b]--;nbdel(a,b);nbdel(b,a);}}
static void regT(int t,int d){int*v=Tv[t];for(int i=0;i<4;i++){Vdeg[v[i]]+=d;for(int j=i+1;j<4;j++)edgeadd(v[i],v[j],d);}for(int i=0;i<4;i++)hadd(HT,tk(v[(i+1)&3],v[(i+2)&3],v[(i+3)&3]),d);}
static inline int ix(int t,int v){int*w=Tv[t];return w[0]==v?0:w[1]==v?1:w[2]==v?2:w[3]==v?3:-1;}
static inline void relink(int o,int from,int to){for(int i=0;i<4;i++)if(Tn[o][i]==from){Tn[o][i]=to;return;}fprintf(stderr,"broken link\n");exit(1);}
static int acc(double dS,double ratio){double p=ratio*exp(-dS);return p>=1||u01()<p;}
static double dV(int d){double n=nV;return kv*d+ev*((n+d-V0)*(n+d-V0)-(n-V0)*(n-V0));} static double dC(int d){double n=nT;return kc*d+ec*((n+d-C0)*(n+d-C0)-(n-C0)*(n-C0));}
static long nacc[4],ntry[4];
/* the rule "no necks": three voxels that touch each other pairwise share a seam, four share a corner */
static int neck23(int a,int b,int x,int y,int z){if(NBn[a]>NBn[b]){int t=a;a=b;b=t;}for(int i=0;i<NBn[a];i++){int w=NB[a][i];if(w==x||w==y||w==z)continue;if(hget(HE,ek(b,w)))return 1;}return 0;}
static int neck32(int a,int b,int x,int y,int z){for(int i=0;i<NBn[x];i++){int w=NB[x][i];if(w==a||w==b||w==y||w==z)continue;if(hget(HE,ek(y,w))&&hget(HE,ek(z,w)))return 1;}return 0;}
static int pinch(int a,int b,int x,int y,int z){for(int i=0;i<NBn[x];i++){int w=NB[x][i];if(w==a||w==b||w==y||w==z)continue;if(hget(HT,tk(x,y,w))&&hget(HT,tk(x,z,w))&&hget(HT,tk(y,z,w)))return 1;}return 0;}
static int m23(void){int t1=alive[rint_(nT)],i=rint_(4),t2=Tn[t1][i];int a=Tv[t1][i];int x=Tv[t1][(i+1)&3],y=Tv[t1][(i+2)&3],z=Tv[t1][(i+3)&3];int k=0;for(;k<4;k++){int w=Tv[t2][k];if(w!=x&&w!=y&&w!=z)break;}int b=Tv[t2][k];if(a==b)return 0;if(hget(HE,ek(a,b)))return 0;if(noneck==1&&neck23(a,b,x,y,z)){nforb++;return 0;}
 double dS=dC(+1);if(b_!=0){int q[9]={hget(HE,ek(a,x)),hget(HE,ek(a,y)),hget(HE,ek(a,z)),hget(HE,ek(b,x)),hget(HE,ek(b,y)),hget(HE,ek(b,z)),hget(HE,ek(x,y)),hget(HE,ek(y,z)),hget(HE,ek(x,z))};
  for(int j=0;j<6;j++)dS+=fb(q[j]+1)-fb(q[j]);for(int j=6;j<9;j++)dS+=fb(q[j]-1)-fb(q[j]);dS+=fb(3);}
 if(g_!=0)dS+=fg(Vz[a]+1)-fg(Vz[a])+fg(Vz[b]+1)-fg(Vz[b]);
 if(!acc(dS,(double)nT/(nT+1)))return 0;
 int nax=Tn[t1][ix(t1,x)],nay=Tn[t1][ix(t1,y)],naz=Tn[t1][ix(t1,z)],nbx=Tn[t2][ix(t2,x)],nby=Tn[t2][ix(t2,y)],nbz=Tn[t2][ix(t2,z)];
 regT(t1,-1);regT(t2,-1);int t3=newT();/* t1=(a,b,y,z) no x; t2=(a,b,x,z) no y; t3=(a,b,x,y) no z */
 setT(t1,a,b,y,z);setT(t2,a,b,x,z);setT(t3,a,b,x,y);
 Tn[t1][0]=nbx;Tn[t1][1]=nax;Tn[t1][2]=t2;Tn[t1][3]=t3; /* t1: opposite y is the triangle abz shared with t2 (a,b,x,z)*/
 Tn[t2][0]=nby;Tn[t2][1]=nay;Tn[t2][2]=t1;Tn[t2][3]=t3; /* opposite x: abz -> t1; opposite z: abx -> t3 */
 Tn[t3][0]=nbz;Tn[t3][1]=naz;Tn[t3][2]=t1;Tn[t3][3]=t2; /* opposite x: aby -> t1; opposite y: abx -> t2 */
 /* t1 opposite z: aby -> t3 ok */
 if(nax!=t1&&nax!=t2)relink(nax,t1,t1);if(nbx!=t1)relink(nbx,t2,t1);relink(nay,t1,t2);if(nby!=t2)relink(nby,t2,t2);relink(naz,t1,t3);relink(nbz,t2,t3);
 regT(t1,1);regT(t2,1);regT(t3,1);return 1;}
static int m32(void){static const int E[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};int t1=alive[rint_(nT)],e=rint_(6);int a=Tv[t1][E[e][0]],b=Tv[t1][E[e][1]];if(hget(HE,ek(a,b))!=3)return 0;
 int o[2],n=0;for(int i=0;i<4;i++)if(Tv[t1][i]!=a&&Tv[t1][i]!=b)o[n++]=Tv[t1][i];int y=o[0],z=o[1];int t2=Tn[t1][ix(t1,y)],t3=Tn[t1][ix(t1,z)];int x=-1;for(int i=0;i<4;i++){int w=Tv[t2][i];if(w!=a&&w!=b&&w!=z)x=w;}
 if(hget(HT,tk(x,y,z)))return 0;if((noneck==1&&neck32(a,b,x,y,z))||(noneck==2&&pinch(a,b,x,y,z))){nforb++;return 0;}
 double dS=dC(-1);if(b_!=0){int q[9]={hget(HE,ek(a,x)),hget(HE,ek(a,y)),hget(HE,ek(a,z)),hget(HE,ek(b,x)),hget(HE,ek(b,y)),hget(HE,ek(b,z)),hget(HE,ek(x,y)),hget(HE,ek(y,z)),hget(HE,ek(x,z))};
  for(int j=0;j<6;j++)dS+=fb(q[j]-1)-fb(q[j]);for(int j=6;j<9;j++)dS+=fb(q[j]+1)-fb(q[j]);dS-=fb(3);}
 if(g_!=0)dS+=fg(Vz[a]-1)-fg(Vz[a])+fg(Vz[b]-1)-fg(Vz[b]);
 if(!acc(dS,(double)nT/(nT-1)))return 0;
 /* t1=(a,b,y,z) t2=(a,b,z,x) t3=(a,b,x,y) */
 int nax=Tn[t1][ix(t1,b)],nbx=Tn[t1][ix(t1,a)],nay=Tn[t2][ix(t2,b)],nby=Tn[t2][ix(t2,a)],naz=Tn[t3][ix(t3,b)],nbz=Tn[t3][ix(t3,a)];
 regT(t1,-1);regT(t2,-1);regT(t3,-1);setT(t1,a,x,y,z);setT(t2,b,x,y,z);
 Tn[t1][0]=t2;Tn[t1][1]=nax;Tn[t1][2]=nay;Tn[t1][3]=naz;Tn[t2][0]=t1;Tn[t2][1]=nbx;Tn[t2][2]=nby;Tn[t2][3]=nbz;
 relink(nay,t2,-7);relink(nbx,t1,-8);relink(naz,t3,t1);relink(nbz,t3,t2);relink(nay,-7,t1);relink(nbx,-8,t2);
 regT(t1,1);regT(t2,1);delT(t3);return 1;}
static int m14(void){int t=alive[rint_(nT)];int*v=Tv[t];int a=v[0],b=v[1],c=v[2],d=v[3];double dS=dV(1)+dC(3);if(b_!=0){int E[6]={hget(HE,ek(a,b)),hget(HE,ek(a,c)),hget(HE,ek(a,d)),hget(HE,ek(b,c)),hget(HE,ek(b,d)),hget(HE,ek(c,d))};for(int j=0;j<6;j++)dS+=fb(E[j]+1)-fb(E[j]);dS+=4*fb(3);}
 if(g_!=0)dS+=fg(Vz[a]+1)-fg(Vz[a])+fg(Vz[b]+1)-fg(Vz[b])+fg(Vz[c]+1)-fg(Vz[c])+fg(Vz[d]+1)-fg(Vz[d])+fg(4);
 if(!acc(dS,(double)nT/(nT+3)))return 0;int o[4];memcpy(o,Tn[t],sizeof o);regT(t,-1);int p=newV();int t1=t,t2=newT(),t3=newT(),t4=newT();
 setT(t1,p,b,c,d);setT(t2,a,p,c,d);setT(t3,a,b,p,d);setT(t4,a,b,c,p);int T[4]={t1,t2,t3,t4};for(int i=0;i<4;i++)for(int j=0;j<4;j++)Tn[T[i]][j]=(i==j)?o[i]:T[j];
 for(int i=1;i<4;i++)relink(o[i],t,T[i]);for(int i=0;i<4;i++)regT(T[i],1);return 1;}
static int m41(void){int t=alive[rint_(nT)],i=rint_(4);int p=Tv[t][i];if(Vdeg[p]!=4||nT<=5)return 0;int o[3],n=0;for(int j=0;j<4;j++)if(j!=i)o[n++]=Tv[t][j];int a=o[0],b=o[1],c=o[2];int ta=Tn[t][ix(t,a)],tb=Tn[t][ix(t,b)],tc=Tn[t][ix(t,c)];int d=-1;for(int j=0;j<4;j++){int w=Tv[ta][j];if(w!=p&&w!=b&&w!=c)d=w;}
 /* tetrahedra: t=(p,a,b,c) ta=(p,b,c,d) tb=(p,a,c,d) tc=(p,a,b,d) */
 int od=Tn[t][ix(t,p)],oa=Tn[ta][ix(ta,p)],ob=Tn[tb][ix(tb,p)],oc=Tn[tc][ix(tc,p)];if(od==oa)return 0;
 double dS=dV(-1)+dC(-3);if(b_!=0){int E[6]={hget(HE,ek(a,b)),hget(HE,ek(a,c)),hget(HE,ek(a,d)),hget(HE,ek(b,c)),hget(HE,ek(b,d)),hget(HE,ek(c,d))};for(int j=0;j<6;j++)dS+=fb(E[j]-1)-fb(E[j]);dS-=4*fb(3);}
 if(g_!=0)dS+=fg(Vz[a]-1)-fg(Vz[a])+fg(Vz[b]-1)-fg(Vz[b])+fg(Vz[c]-1)-fg(Vz[c])+fg(Vz[d]-1)-fg(Vz[d])-fg(4);
 if(!acc(dS,(double)nT/(nT-3)))return 0;regT(t,-1);regT(ta,-1);regT(tb,-1);regT(tc,-1);setT(t,a,b,c,d);Tn[t][0]=oa;Tn[t][1]=ob;Tn[t][2]=oc;Tn[t][3]=od;relink(oa,ta,t);relink(ob,tb,t);relink(oc,tc,t);regT(t,1);delT(ta);delT(tb);delT(tc);delV(p);return 1;}
static void link_all(void){/* set Tn from Tv by matching triangles */typedef struct{u64 k;int t,i;}R;R*r=malloc(sizeof(R)*4*nT);int n=0;for(int a=0;a<nT;a++){int t=alive[a];for(int i=0;i<4;i++){r[n].k=tk(Tv[t][(i+1)&3],Tv[t][(i+2)&3],Tv[t][(i+3)&3]);r[n].t=t;r[n].i=i;n++;}}
 int cmp(const void*x,const void*y){u64 a=((R*)x)->k,b=((R*)y)->k;return a<b?-1:a>b;}qsort(r,n,sizeof(R),cmp);for(int j=0;j<n;j+=2){if(r[j].k!=r[j+1].k||(j+2<n&&r[j+2].k==r[j].k)){fprintf(stderr,"start net is no closed net\n");exit(1);}Tn[r[j].t][r[j].i]=r[j+1].t;Tn[r[j+1].t][r[j+1].i]=r[j].t;}free(r);}
/* Kelvin's foam: points of a body-centred grid, L x L x L cells, wrapped round in all three directions. */
static void kelvin(int L){int id(int x,int y,int z,int c){x=(x%L+L)%L;y=(y%L+L)%L;z=(z%L+L)%L;return 2*(x+L*(y+L*z))+c;}
 for(int i=0;i<2*L*L*L;i++)newV();
 /* each corner of Kelvin's foam: two corner points one step apart along an axis and two middle points on both sides of the square's edge.
    The tetrahedra: for axis u, corner points P and P+u; the four middles around that edge in order; each pair of neighbors in the ring gives one tetrahedron. */
 for(int z=0;z<L;z++)for(int y=0;y<L;y++)for(int x=0;x<L;x++)for(int u=0;u<3;u++){int P=id(x,y,z,0),Q=id(x+(u==0),y+(u==1),z+(u==2),0);int R[4];/* middle c=1 of cell (x,y,z) is at +1/2,+1/2,+1/2 */
   static const int off[4][2]={{0,0},{-1,0},{-1,-1},{0,-1}};for(int k=0;k<4;k++){int d[3]={0,0,0};int v=(u+1)%3,w=(u+2)%3;d[v]=off[k][0];d[w]=off[k][1];R[k]=id(x+d[0],y+d[1],z+d[2],1);}
   for(int k=0;k<4;k++){int t=newT();setT(t,P,Q,R[k],R[(k+1)&3]);}}
 /* middles one step apart along u with corner points around: the same tetrahedra seen from the other side (each has one corner-corner line and one middle-middle line) */
 link_all();for(int a=0;a<nT;a++)regT(alive[a],1);}
static void sphere(void){for(int i=0;i<5;i++)newV();for(int i=0;i<5;i++){int t=newT();int v[4],n=0;for(int j=0;j<5;j++)if(j!=i)v[n++]=j;setT(t,v[0],v[1],v[2],v[3]);}link_all();for(int a=0;a<nT;a++)regT(alive[a],1);}
static void check(void){/* every triangle in two corners, links match, Euler count */long f=0;for(u32 i=0;i<HS;i++)if(HT[i].k){f++;if(HT[i].c!=2){fprintf(stderr,"triangle in %d corners\n",HT[i].c);exit(1);}}
 for(int a=0;a<nT;a++){int t=alive[a];for(int i=0;i<4;i++){int o=Tn[t][i];int m=0;for(int j=0;j<4;j++)if(ix(o,Tv[t][j])>=0)m++;if(m!=3){fprintf(stderr,"link wrong\n");exit(1);}int back=0;for(int j=0;j<4;j++)back+=Tn[o][j]==t;if(back!=1){fprintf(stderr,"link not mutual\n");exit(1);}}}
 if(nV-nE+f-nT!=0||f!=2L*nT){fprintf(stderr,"Euler count %ld\n",nV-nE+f-nT);exit(1);}/* round every voxel its corners make a ball: V-E+F=2 -> z = deg/2+2 */for(int i=0;i<nV;i++){int v=Vlist[i];if(2*Vz[v]!=Vdeg[v]+4){fprintf(stderr,"voxel %d is no ball: %d neighbors %d corners\n",v,Vz[v],Vdeg[v]);exit(1);}}}
/* how far apart are the voxels, counted in walls crossed */
static int *adj,*adp; static void build(void){adj=realloc(adj,sizeof(int)*(2*nE+10));adp=realloc(adp,sizeof(int)*(topV+2));memset(adp,0,sizeof(int)*(topV+2));for(int v=0;v<topV;v++)adp[v+1]=adp[v]+(Vuse[v]?Vz[v]:0);int*f=malloc(sizeof(int)*(topV+1));memcpy(f,adp,sizeof(int)*(topV+1));for(u32 i=0;i<HS;i++)if(HE[i].k){int a=(int)(HE[i].k>>32)-1,b=(int)(HE[i].k&0xffffffff)-1;adj[f[a]++]=b;adj[f[b]++]=a;}free(f);}
static int dist[MAXV],queue_[MAXV];
static double shells(int ns,double*sh,int nm,double*mx){build();for(int r=0;r<nm;r++)sh[r]=0;double m=0,far=0;for(int k=0;k<ns;k++){int s0=Vlist[rint_(nV)];for(int i=0;i<nV;i++)dist[Vlist[i]]=-1;int h=0,t=0;queue_[t++]=s0;dist[s0]=0;while(h<t){int v=queue_[h++];if(dist[v]<nm)sh[dist[v]]+=1.0;m+=dist[v];for(int j=adp[v];j<adp[v+1];j++)if(dist[adj[j]]<0){dist[adj[j]]=dist[v]+1;queue_[t++]=adj[j];}}far+=dist[queue_[t-1]];if(t!=nV){fprintf(stderr,"net fell apart\n");exit(1);}}for(int r=0;r<nm;r++)sh[r]/=ns;*mx=far/ns;return m/ns/nV;}
static long necks(void){long n=0;for(int i=0;i<nV;i++){int a=Vlist[i];for(int p=0;p<NBn[a];p++){int b=NB[a][p];if(b<=a)continue;for(int q=0;q<NBn[a];q++){int c=NB[a][q];if(c<=b)continue;if(hget(HE,ek(b,c))&&!hget(HT,tk(a,b,c)))n++;}}}return n;}
static long pinches(void){long n=0;for(u32 i=0;i<HS;i++)if(HT[i].k){int a=(int)(HT[i].k>>42)-1,b=(int)((HT[i].k>>21)&0x1fffff)-1,c=(int)(HT[i].k&0x1fffff)-1;for(int q=0;q<NBn[a];q++){int w=NB[a][q];if(w<=c)continue;if(hget(HT,tk(a,b,w))&&hget(HT,tk(a,c,w))&&hget(HT,tk(b,c,w)))n++;}}return n-nT;}
static void stats(const char*tag,double sweeps,int full){double sh[4000],mx;double m=shells(60,sh,4000,&mx);int zm=0;double z2=0,z1=0;int few=0;for(int i=0;i<nV;i++){int z=Vz[Vlist[i]];if(z>zm)zm=z;z1+=z;z2+=(double)z*z;if(z<=6)few++;}double q[12]={0};long E=0;double qb=0;for(u32 i=0;i<HS;i++)if(HE[i].k){int c=HE[i].c;E++;q[c<11?c:11]++;qb+=(c-5.1043)*(c-5.1043);}
 printf("%s sweeps %.0f voxels %d corners %d neighbors %.2f spread %.2f most %d | mean way %.2f farthest %.1f | walls with 3:%.3f 4:%.3f 5:%.3f 6:%.3f 7+:%.3f\n",tag,sweeps,nV,nT,z1/nV,sqrt(z2/nV-z1*z1/nV/nV),zm,m,mx,q[3]/E,q[4]/E,q[5]/E,q[6]/E,(q[7]+q[8]+q[9]+q[10]+q[11])/E);
 if(full){double c=0;printf("  within r walls:");for(int r=0;r<40&&sh[r]>0;r++){c+=sh[r];printf(" %.1f",c);}printf("\n");}fflush(stdout);}
int main(int ac,char**av){/* args: start(kelvin L | sphere) L V0 C0 kv kc ev ec b q0 g z0 moves(1=swaps only,2=all) sweeps prints seed */
 if(ac<17){fprintf(stderr,"args\n");return 1;}HE=calloc(HS,sizeof(H));HT=calloc(HS,sizeof(H));int st=atoi(av[1]);int L=atoi(av[2]);V0=atof(av[3]);C0=atof(av[4]);kv=atof(av[5]);kc=atof(av[6]);ev=atof(av[7]);ec=atof(av[8]);b_=atof(av[9]);q0=atof(av[10]);g_=atof(av[11]);z0=atof(av[12]);int mv=atoi(av[13]);double sw=atof(av[14]);int pr=atoi(av[15]);seed(atoll(av[16]));
 if(st==1)kelvin(L);else sphere();check();{char*nn=getenv("NONECK");noneck=nn?atoi(nn):0;}
 if(st==0&&V0>0&&mv==1){/* grow a round start of V0 voxels by 1-4 moves at random corners, no price */double kv_=kv,kc_=kc,ev_=ev,ec_=ec,b2=b_,g2=g_;kv=kc=ev=ec=b_=g_=0;while(nV<V0)m14();kv=kv_;kc=kc_;ev=ev_;ec=ec_;b_=b2;g_=g2;}
 stats("start",0,1);{char*pe=getenv("PRE");if(pe){double b2=b_,g2=g_;b_=0;{char*pg=getenv("PREG");g_=pg?atof(pg):0;}for(long k=0;k<(long)(atof(pe)*nT);k++){(rnd()>>63)?m23():m32();}b_=b2;g_=g2;stats("after the first stage",atof(pe),1);memset(nacc,0,sizeof nacc);memset(ntry,0,sizeof ntry);}}{char*lo_=getenv("STOPLOW");if(lo_){double thr=atof(lo_);double sh[4000],mx;double d=0,m5=0;while(d<sw){for(int r=0;r<200;r++){for(int k=0;k<nT;k++){(rnd()>>63)?m23():m32();}}d+=200;double w=shells(30,sh,4000,&mx);if(w<thr){printf("BACK after %.0f rounds, way %.2f\n",d,w);return 0;}}printf("STILL IN THREADS after %.0f rounds, way %.2f\n",d,shells(60,sh,4000,&mx));return 0;}}
 {char*sw_=getenv("STOPWAY");if(sw_){double thr=atof(sw_);double sh[4000],mx;double d=0;while(d<sw){for(int r=0;r<100;r++){for(int k=0;k<nT;k++){(rnd()>>63)?m23():m32();}}d+=100;double w=shells(8,sh,4000,&mx);if(w>thr){printf("LEFT after %.0f rounds, way %.2f\n",d,w);return 0;}}printf("STILL THERE after %.0f rounds, way %.2f\n",d,shells(8,sh,4000,&mx));return 0;}}
 double done=0;for(int p=1;p<=pr;p++){double tgt=sw*pow((double)p/pr,3);while(done<tgt){for(int k=0;k<nT;k++){int m=mv==1?(int)(rnd()>>63):(int)(rnd()>>62);ntry[m]++;int a=m==0?m23():m==1?m32():m==2?m14():m41();nacc[m]+=a;}done+=1;}char tg[32];snprintf(tg,32,"%2d",p);stats(tg,done,p==pr);}
 {char*me=getenv("MEAS");if(me){int M=atoi(me);char*ie=getenv("EVERY");double iv=ie?atof(ie):50;double a=0,a2=0,zf=0,c3=0,mz=0;double*w=malloc(sizeof(double)*M);double acs[40]={0};for(int k=0;k<M;k++){for(double d=0;d<iv;d+=1)for(int j=0;j<nT;j++){int m=mv==1?(int)(rnd()>>63):(int)(rnd()>>62);int g=m==0?m23():m==1?m32():m==2?m14():m41();(void)g;}double sh[4000],mx;double r=shells(20,sh,4000,&mx);w[k]=r;a+=r;a2+=r*r;zf+=2.0*nE/nV;c3+=(double)nT/nV;int zz=0;for(int i=0;i<nV;i++)if(Vz[Vlist[i]]>zz)zz=Vz[Vlist[i]];mz+=zz;double c=0;for(int q=0;q<40;q++){c+=sh[q];acs[q]+=c;}}
 double h1=0,h2=0;for(int k=0;k<M/2;k++)h1+=w[k];for(int k=M/2;k<M;k++)h2+=w[k];h1/=M/2;h2/=M-M/2;printf("AVERAGE voxels %d corners/voxel %.3f neighbors %.2f most %.0f mean way %.3f (first half %.3f second half %.3f, scatter %.3f)\n within r walls:",nV,c3/M,zf/M,mz/M,a/M,h1,h2,sqrt(a2/M-a*a/M/M));for(int q=0;q<16;q++)printf(" %.1f",acs[q]/M);printf("\n");}}
 {char*df=getenv("DUMP");if(df){FILE*f=fopen(df,"w");for(int a=0;a<nT;a++){int t=alive[a];fprintf(f,"%d %d %d %d\n",Tv[t][0],Tv[t][1],Tv[t][2],Tv[t][3]);}fclose(f);}}
 check();printf("pinches (four voxels, all four seams, no corner): %ld; ",pinches());printf("triples that touch without a seam: %ld for %d voxels; forbidden tries %ld\n",necks(),nV,nforb);printf("taken 2-3 %.4f 3-2 %.4f 1-4 %.4f 4-1 %.4f; swaps taken for each voxel %.1f\n",(double)nacc[0]/(ntry[0]+1),(double)nacc[1]/(ntry[1]+1),(double)nacc[2]/(ntry[2]+1),(double)nacc[3]/(ntry[3]+1),(double)(nacc[0]+nacc[1])/nV);return 0;}
