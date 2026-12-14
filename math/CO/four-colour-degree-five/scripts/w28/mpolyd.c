// General ring length d (argument): for each vertex v of degree d, D = T - v.
// Enumerate partitions of V(D) into independent sets by number of blocks k and by the number r of distinct blocks on the ring.
// Output: n v d | for k=2..m: cnt[k][r] for r = d, d-1 (e_k, B_k) and the lambda=4 counts (k<=4 partitions by r=4,3,2).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
static int n,deg[MX],rot[MX][MX],A_[MX][MX],m,ordv[MX],nbr[MX][MX],dg[MX],blk[MX],d;
static long long ek[MX],Bk[MX],c4[5];
static void rec(int i,int k){ if(i==m){ int seen=0,cnt=0; for(int r=0;r<d;r++) if(!((seen>>blk[r])&1)){seen|=1<<blk[r];cnt++;}
    if(cnt==d) ek[k]++; else if(cnt==d-1) Bk[k]++; if(k<=4) c4[cnt]++; return; }
  int used=0; for(int t=0;t<dg[i];t++){int j=nbr[i][t]; if(j<i) used|=1<<blk[j];}
  for(int b=0;b<=k&&b<31;b++) if(!((used>>b)&1)){ blk[i]=b; rec(i+1,b==k?k+1:k);} }
int main(int argc,char**argv){ static char line[4000]; int dd=argc>1?atoi(argv[1]):5; int every=argc>2?atoi(argv[2]):1; long long seq=0;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]==dd){ if((seq++)%every) continue; d=dd;
      int sn[MX]={0}; m=0; sn[x]=1; for(int i=0;i<d;i++){ordv[m++]=rot[x][i]; sn[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!sn[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; sn[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      memset(ek,0,sizeof ek); memset(Bk,0,sizeof Bk); memset(c4,0,sizeof c4); rec(0,0);
      printf("%d %d %d %lld %lld %lld |",n,x,d,c4[4],c4[3],c4[2]); for(int k=3;k<=m;k++) printf(" %lld %lld",ek[k],Bk[k]); printf("\n"); } }
  return 0; }
