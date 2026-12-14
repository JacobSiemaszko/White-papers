// Exhaustive check over triangulations from plantri -a.
// For every vertex v of degree 4..8: fraction of 4-colourings of T-v with <=3 colours on the ring  >= 2^(3-d) ?
// For every vertex v of degree 5: Kempe classes of colourings of T-v; locked classes; per-class 3:1 bound; swap depth.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 30
#define MAXC 6000000
typedef unsigned long long u64;
int n,A[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],K,col[MX];
u64 *cols;int nc,*par,*dist,*queue;long long *gg,*bb;int overflow;
void rec(int i,int mx){ if(overflow)return; if(i==m){ if(nc>=MAXC){overflow=1;return;} u64 k=0;for(int j=0;j<m;j++)k=(k<<2)|col[j];cols[nc++]=k;return;}
 int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} }
int find(int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;}
int lookup(u64 k){int lo=0,hi=nc-1;while(lo<=hi){int md=(lo+hi)>>1;if(cols[md]==k)return md;if(cols[md]<k)lo=md+1;else hi=md-1;}return -1;}
long long st_pairs[9],st_viol[9],st_tight[9],k5_pairs,k5_multi,k5_locked,k5_below,k5_maxcls,depthhist[8],skipped;int k5_maxdepth;
int isgood(u64 key){u64 k=key>>(2*(m-K));int msk=0;for(int j=0;j<K;j++){msk|=1<<(k&3);k>>=2;}return msk!=15;}
void process(int v,const char*line){ K=deg[v]; int seen[MX]={0};m=0;seen[v]=1;for(int i=0;i<K;i++){ordv[m++]=rot[v][i];seen[rot[v][i]]=1;}
 while(m<n-1){int best=-1,bs=-1;for(int x=0;x<n;x++)if(!seen[x]){int sc=0;for(int j=0;j<m;j++)sc+=A[x][ordv[j]];if(sc>bs){bs=sc;best=x;}}ordv[m++]=best;seen[best]=1;}
 for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
 nc=0;overflow=0;rec(0,-1); if(overflow||nc==0){skipped++;return;}
 // weights: canonical colouring using 3 colours total has orbit 24/..; all canonical colourings with >=3 colours have orbit 24, so plain counts suffice
 long long G=0,B=0;for(int i=0;i<nc;i++){if(isgood(cols[i]))G++;else B++;}
 st_pairs[K]++; long long lhs=G*(1LL<<(K-3)), rhs=G+B; if(lhs<rhs){st_viol[K]++; if(st_viol[K]<=2)printf("FRACTION VIOLATION d=%d good=%lld bad=%lld graph: %s",K,G,B,line);} if(lhs==rhs)st_tight[K]++;
 if(K!=5)return;
 for(int i=0;i<nc;i++)par[i]=i; int c[MX],d[MX],q[MX],vis[MX];
 for(int i=0;i<nc;i++)dist[i]=isgood(cols[i])?0:-1;
 // union-find + BFS in one framework: first union
 for(int ci=0;ci<nc;ci++){u64 k=cols[ci];for(int j=m-1;j>=0;j--){c[j]=k&3;k>>=2;}
  for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){ memset(vis,0,sizeof(int)*m);
   for(int s=0;s<m;s++)if(!vis[s]&&(c[s]==a||c[s]==b)){int h=0,t=0;q[t++]=s;vis[s]=1;
     while(h<t){int u=q[h++];for(int e=0;e<dg[u];e++){int w=nbr[u][e];if(!vis[w]&&(c[w]==a||c[w]==b)){vis[w]=1;q[t++]=w;}}}
     memcpy(d,c,sizeof(int)*m);for(int e=0;e<t;e++)d[q[e]]=a+b-d[q[e]];
     int mp[4]={-1,-1,-1,-1},nx=0;u64 key=0;for(int j=0;j<m;j++){if(mp[d[j]]<0)mp[d[j]]=nx++;key=(key<<2)|mp[d[j]];}
     int j=lookup(key);int ra=find(ci),rb=find(j);if(ra!=rb)par[ra]=rb; } } }
 for(int i=0;i<nc;i++){gg[i]=bb[i]=0;} for(int i=0;i<nc;i++){int r=find(i);if(dist[i]==0)gg[r]++;else bb[r]++;}
 int ncls=0,locked=0,below=0;for(int i=0;i<nc;i++)if(par[i]==i){ncls++;if(gg[i]==0)locked++;else if(3*gg[i]<bb[i])below++;}
 k5_pairs++; if(ncls>1)k5_multi++; if(ncls>k5_maxcls)k5_maxcls=ncls;
 if(locked){k5_locked++; if(k5_locked<=3)printf("LOCKED CLASS at degree-5 vertex %c: classes=%d good=%lld bad=%lld graph: %s",'a'+v,ncls,G,B,line);}
 if(below){k5_below++; if(k5_below<=3)printf("CLASS BELOW 3:1 at vertex %c graph: %s",'a'+v,line);}
 // BFS depth
 int h=0,t=0;for(int i=0;i<nc;i++)if(dist[i]==0)queue[t++]=i;
 while(h<t){int ci=queue[h++];u64 k=cols[ci];for(int j=m-1;j>=0;j--){c[j]=k&3;k>>=2;}
  for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){ memset(vis,0,sizeof(int)*m);
   for(int s=0;s<m;s++)if(!vis[s]&&(c[s]==a||c[s]==b)){int hh=0,tt=0;q[tt++]=s;vis[s]=1;
     while(hh<tt){int u=q[hh++];for(int e=0;e<dg[u];e++){int w=nbr[u][e];if(!vis[w]&&(c[w]==a||c[w]==b)){vis[w]=1;q[tt++]=w;}}}
     memcpy(d,c,sizeof(int)*m);for(int e=0;e<tt;e++)d[q[e]]=a+b-d[q[e]];
     int mp[4]={-1,-1,-1,-1},nx=0;u64 key=0;for(int j=0;j<m;j++){if(mp[d[j]]<0)mp[d[j]]=nx++;key=(key<<2)|mp[d[j]];}
     int j=lookup(key); if(dist[j]<0){dist[j]=dist[ci]+1;queue[t++]=j;} } } }
 int md=0;for(int i=0;i<nc;i++){int x=dist[i]<0?7:dist[i];if(x>md)md=x;} if(md>7)md=7; depthhist[md]++; if(md>k5_maxdepth&&md<7){k5_maxdepth=md; if(md>=4)printf("DEPTH %d at vertex %c graph: %s",md,'a'+v,line);}
}
int main(){ cols=malloc(sizeof(u64)*MAXC);par=malloc(sizeof(int)*MAXC);dist=malloc(sizeof(int)*MAXC);queue=malloc(sizeof(int)*MAXC);gg=malloc(8*MAXC);bb=malloc(8*MAXC);
 char line[2000];long long graphs=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A,0,sizeof A);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A[v][w]=A[w][v]=1;} }
  graphs++;
  for(int x=0;x<n;x++) if(deg[x]>=4&&deg[x]<=8) process(x,line);
 }
 printf("graphs=%lld skipped=%lld\n",graphs,skipped);
 for(int d=4;d<=8;d++)printf("degree %d: vertex-cases=%lld violations of 2^(3-d) law=%lld tight=%lld\n",d,st_pairs[d],st_viol[d],st_tight[d]);
 printf("degree 5 Kempe: cases=%lld multi-class=%lld max-classes=%lld locked-class cases=%lld class-below-3:1 cases=%lld max depth=%d depth histogram(1..6)=%lld,%lld,%lld,%lld,%lld,%lld unreachable=%lld\n",k5_pairs,k5_multi,k5_maxcls,k5_locked,k5_below,k5_maxdepth,depthhist[1],depthhist[2],depthhist[3],depthhist[4],depthhist[5],depthhist[6],depthhist[7]);
 return 0;}
