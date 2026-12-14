// For each vertex v of degree d (dmin..dmax): partitions of V(T - v) into independent sets, by k = #blocks and r = #blocks meeting the ring.
// Output: n v d | triples k r count
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
static int n,deg[MX],rot[MX][MX],A_[MX][MX],m,ordv[MX],nbr[MX][MX],dg[MX],blk[MX],d;
static long long cnt[MX][12];
static void rec(int i,int k){ if(i==m){ int seen=0,c=0; for(int r=0;r<d;r++) if(!((seen>>blk[r])&1)){seen|=1<<blk[r];c++;} cnt[k][c]++; return; }
  int used=0; for(int t=0;t<dg[i];t++){int j=nbr[i][t]; if(j<i) used|=1<<blk[j];}
  for(int b=0;b<=k&&b<31;b++) if(!((used>>b)&1)){ blk[i]=b; rec(i+1,b==k?k+1:k);} }
int main(int argc,char**argv){ static char line[4000]; int dmin=argc>1?atoi(argv[1]):5,dmax=argc>2?atoi(argv[2]):5; int every=argc>3?atoi(argv[3]):1; long long seq=0;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]>=dmin&&deg[x]<=dmax){ if((seq++)%every) continue; d=deg[x];
      int sn[MX]={0}; m=0; sn[x]=1; for(int i=0;i<d;i++){ordv[m++]=rot[x][i]; sn[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!sn[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; sn[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      memset(cnt,0,sizeof cnt); rec(0,0);
      printf("%d %d %d |",n,x,d); for(int k=2;k<=m;k++) for(int r=2;r<=d&&r<12;r++) if(cnt[k][r]) printf(" %d %d %lld",k,r,cnt[k][r]); printf("\n"); } }
  return 0; }
