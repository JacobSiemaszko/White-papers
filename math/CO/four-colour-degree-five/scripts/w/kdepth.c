// Adversarial search: disc with 5-ring (vertex 0 removed). Split canonical 4-colourings into Kempe classes,
// minimise the smallest per-class fraction of "good" colourings (ring uses 3 colours). Conjecture-per-class: >= 1/4.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 34
#define MAXC 3000000
typedef unsigned long long u64;
int n,nf,F[2*MX][3],A[MX][MX],ord[MX],pos[MX],m,ring[5],nb[MX][MX],dg[MX];
u64 *cols; int nc,*par; int col[MX]; int overflow;
static u64 s=88172645463325252ULL;
static inline unsigned rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (unsigned)(s>>11);}
void build(){memset(A,0,sizeof A);for(int i=0;i<nf;i++){int*a=F[i];A[a[0]][a[1]]=A[a[1]][a[0]]=A[a[0]][a[2]]=A[a[2]][a[0]]=A[a[1]][a[2]]=A[a[2]][a[1]]=1;}}
int getring(){ int cnt=0,deg[MX]={0},pr[MX][2];
 for(int i=0;i<nf;i++){int*a=F[i];int k=-1;for(int j=0;j<3;j++)if(a[j]==0)k=j;if(k<0)continue;int x=a[(k+1)%3],y=a[(k+2)%3];pr[x][deg[x]++]=y;pr[y][deg[y]++]=x;cnt++;}
 if(cnt!=5)return 0;int p=-1,c=1;for(int j=0;j<5;j++){ring[j]=c;int nx=(pr[c][0]!=p)?pr[c][0]:pr[c][1];p=c;c=nx;} return c==1; }
void rec(int i,int mx){ if(overflow)return; if(i==m){ if(nc>=MAXC){overflow=1;return;} u64 k=0;for(int j=0;j<m;j++)k=(k<<2)|col[j];cols[nc++]=k;return;}
 int used=0;for(int t=0;t<dg[i];t++){int y=nb[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} }
int find(int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;}
int lookup(u64 k){int lo=0,hi=nc-1;while(lo<=hi){int md=(lo+hi)>>1;if(cols[md]==k)return md;if(cols[md]<k)lo=md+1;else hi=md-1;}return -1;}
int ncls; long long G_,B_; double minfrac; long long mg,mb; int nogood; int maxdepth; long long deep[8]; int *dist,*queue;
void eval(){ minfrac=9;ncls=0;nogood=0;build(); if(!getring())return; int seen[MX]={0};m=0;seen[0]=1;for(int i=0;i<5;i++){ord[m++]=ring[i];seen[ring[i]]=1;}
 while(m<n-1){int best=-1,bs=-1;for(int x=0;x<n;x++)if(!seen[x]){int sc=0;for(int j=0;j<m;j++)sc+=A[x][ord[j]];if(sc>bs){bs=sc;best=x;}}ord[m++]=best;seen[best]=1;}
 for(int i=0;i<m;i++){pos[ord[i]]=i;} for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A[ord[i]][ord[j]])nb[i][dg[i]++]=j;}
 nc=0;overflow=0;rec(0,-1); if(overflow||nc==0){minfrac=9;return;}
 for(int i=0;i<nc;i++)par[i]=i;
 int c[MX],d[MX],q[MX],vis[MX];
 for(int ci=0;ci<nc;ci++){u64 k=cols[ci];for(int j=m-1;j>=0;j--){c[j]=k&3;k>>=2;}
  for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){ memset(vis,0,sizeof(int)*m);
   for(int st=0;st<m;st++)if(!vis[st]&&(c[st]==a||c[st]==b)){int h=0,t=0;q[t++]=st;vis[st]=1;
     while(h<t){int u=q[h++];for(int e=0;e<dg[u];e++){int w=nb[u][e];if(!vis[w]&&(c[w]==a||c[w]==b)){vis[w]=1;q[t++]=w;}}}
     memcpy(d,c,sizeof(int)*m);for(int e=0;e<t;e++)d[q[e]]=a+b-d[q[e]];
     int mp[4]={-1,-1,-1,-1},nx=0;u64 key=0;for(int j=0;j<m;j++){if(mp[d[j]]<0)mp[d[j]]=nx++;key=(key<<2)|mp[d[j]];}
     int j=lookup(key);if(j<0){fprintf(stderr,"lookup fail\n");exit(1);} int ra=find(ci),rb=find(j);if(ra!=rb)par[ra]=rb; } } }
 static long long *g=0,*bd=0; if(!g){g=malloc(sizeof(long long)*MAXC);bd=malloc(sizeof(long long)*MAXC);}
 for(int i=0;i<nc;i++){g[i]=bd[i]=0;} G_=B_=0;
 for(int ci=0;ci<nc;ci++){u64 k=cols[ci]>>(2*(m-5));int msk=0;for(int j=0;j<5;j++){msk|=1<<(k&3);k>>=2;}int r=find(ci);if(msk==15){bd[r]++;B_++;}else{g[r]++;G_++;}}
 // BFS from good colourings through Kempe moves
 { int h=0,t=0; for(int i=0;i<nc;i++){u64 k=cols[i]>>(2*(m-5));int msk=0;for(int j=0;j<5;j++){msk|=1<<(k&3);k>>=2;} if(msk!=15){dist[i]=0;queue[t++]=i;} else dist[i]=-1;}
   maxdepth=0; for(int i=0;i<8;i++)deep[i]=0;
   while(h<t){int ci=queue[h++];u64 k=cols[ci];for(int j=m-1;j>=0;j--){c[j]=k&3;k>>=2;}
    for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){ memset(vis,0,sizeof(int)*m);
     for(int st=0;st<m;st++)if(!vis[st]&&(c[st]==a||c[st]==b)){int hh=0,tt=0;q[tt++]=st;vis[st]=1;
       while(hh<tt){int u=q[hh++];for(int e=0;e<dg[u];e++){int w=nb[u][e];if(!vis[w]&&(c[w]==a||c[w]==b)){vis[w]=1;q[tt++]=w;}}}
       memcpy(d,c,sizeof(int)*m);for(int e=0;e<tt;e++)d[q[e]]=a+b-d[q[e]];
       int mp[4]={-1,-1,-1,-1},nx=0;u64 key=0;for(int j=0;j<m;j++){if(mp[d[j]]<0)mp[d[j]]=nx++;key=(key<<2)|mp[d[j]];}
       int j=lookup(key); if(dist[j]<0){dist[j]=dist[ci]+1;queue[t++]=j;} } } }
   for(int i=0;i<nc;i++){int dd=dist[i];if(dd<0)dd=7;if(dd>maxdepth)maxdepth=dd;deep[dd>7?7:dd]++;} }
 for(int i=0;i<nc;i++)if(par[i]==i){ncls++;double f=(double)g[i]/(double)(g[i]+bd[i]);if(g[i]==0)nogood++;if(f<minfrac){minfrac=f;mg=g[i];mb=bd[i];}}
}
int flip(){ int f=rnd()%nf,i=rnd()%3;int a=F[f][i],b=F[f][(i+1)%3],c=F[f][(i+2)%3];
 if(a==0||b==0||c==0)return 0; int g=-1,d=-1;
 for(int h=0;h<nf;h++)if(h!=f){int ha=0,hb=0,o=-1;for(int j=0;j<3;j++){if(F[h][j]==a)ha=1;else if(F[h][j]==b)hb=1;else o=F[h][j];}if(ha&&hb){g=h;d=o;break;}}
 if(g<0||d==0||d==c||A[c][d])return 0;
 int da=0,db=0;for(int x=0;x<n;x++){da+=A[a][x];db+=A[b][x];} if(da<4||db<4)return 0;
 F[f][0]=a;F[f][1]=c;F[f][2]=d;F[g][0]=b;F[g][1]=c;F[g][2]=d;return 1;}
int main(int argc,char**argv){ int seed=atoi(argv[1]);n=atoi(argv[2]);int steps=atoi(argv[3]);double T0=atof(argv[4]),lam=atof(argv[5]);
 cols=malloc(sizeof(u64)*MAXC);par=malloc(sizeof(int)*MAXC);dist=malloc(sizeof(int)*MAXC);queue=malloc(sizeof(int)*MAXC);
 s^=(u64)seed*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();
 nf=0;for(int i=0;i<5;i++){int a=1+i,b=1+(i+1)%5;F[nf][0]=0;F[nf][1]=a;F[nf][2]=b;nf++;F[nf][0]=6;F[nf][1]=a;F[nf][2]=b;nf++;}
 for(int v=7;v<n;v++){int f;do f=rnd()%nf;while(F[f][0]==0||F[f][1]==0||F[f][2]==0);int a=F[f][0],b=F[f][1],c=F[f][2];F[f][2]=v;F[nf][0]=a;F[nf][1]=c;F[nf][2]=v;nf++;F[nf][0]=b;F[nf][1]=c;F[nf][2]=v;nf++;}
 build();for(int i=0;i<100*n;i++){if(flip())build();}
 eval();double e=-(maxdepth+lam*(double)(deep[2]+deep[3]+deep[4]+deep[5]+deep[6]+deep[7])/(double)(nc+1));int bestdepth=maxdepth;long long hist[8]={0};double best=minfrac;long long bg=mg,bb=mb;int bcl=ncls,maxcls=ncls,totnogood=0,multi=0,evals=0;int bF[2*MX][3];memcpy(bF,F,sizeof F);
 for(int st=0;st<steps;st++){double T=T0*(1.0-(double)st/steps)+1e-6;int sF[2*MX][3];memcpy(sF,F,sizeof F);
  int k=1+rnd()%2,ok=0;for(int j=0;j<k;j++){build();ok|=flip();} if(!ok)continue; eval(); if(minfrac>8){memcpy(F,sF,sizeof F);continue;}
  evals++; if(ncls>1)multi++; if(ncls>maxcls)maxcls=ncls; totnogood+=nogood;
  if(minfrac<best){best=minfrac;bg=mg;bb=mb;bcl=ncls;}
  if(maxdepth>bestdepth){bestdepth=maxdepth;memcpy(bF,F,sizeof F);} hist[maxdepth>7?7:maxdepth]++;
  double e2=-(maxdepth+lam*(double)(deep[2]+deep[3]+deep[4]+deep[5]+deep[6]+deep[7])/(double)(nc+1));
  if(e2<=e||(rnd()%1000000)/1e6<exp((e-e2)/T)){e=e2;} else memcpy(F,sF,sizeof F);}
 printf("maxdepth=%d depth_hist=%lld,%lld,%lld,%lld,%lld,%lld,%lld,%lld ",bestdepth,hist[0],hist[1],hist[2],hist[3],hist[4],hist[5],hist[6],hist[7]);printf("n=%d seed=%d evals=%d multiclass=%d maxclasses=%d classes_without_good=%d best_min_class_fraction=%.6f (good=%lld bad=%lld, classes=%d)",n,seed,evals,multi,maxcls,totnogood,best,bg,bb,bcl);
 if(bestdepth>=3){printf(" DEEP faces:");for(int i=0;i<nf;i++)printf(" %d,%d,%d",bF[i][0],bF[i][1],bF[i][2]);}
 printf("\n");return 0;}
