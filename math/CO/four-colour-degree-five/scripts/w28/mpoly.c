// For each triangulation T (plantri ascii) and each vertex v of degree 5: D = T - v, ring n_0..n_4.
// Enumerate all partitions of V(D) into independent sets ("colourings with any number of colours, up to renaming"),
// by number of blocks k and by the ring pattern: 5 distinct (e_k), one equal pair (B_k), two equal pairs (G_k).
// Output one line per case:  n v | k: e_k B_k G_k ...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
static int n,deg[MX],rot[MX][MX],A_[MX][MX],m,ordv[MX],nbr[MX][MX],dg[MX],blk[MX];
static long long ek[MX],Bk[MX],Gk[MX];
static void rec(int i,int k){ if(i==m){ int seen=0,cnt=0; for(int r=0;r<5;r++) if(!((seen>>blk[r])&1)){seen|=1<<blk[r];cnt++;}
    if(cnt==5) ek[k]++; else if(cnt==4) Bk[k]++; else Gk[k]++; return; }
  int used=0; for(int t=0;t<dg[i];t++){int j=nbr[i][t]; if(j<i) used|=1<<blk[j];}
  for(int b=0;b<=k&&b<31;b++) if(!((used>>b)&1)){ blk[i]=b; rec(i+1,b==k?k+1:k);} }
int main(int argc,char**argv){ static char line[4000];
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]==5){
      int sn[MX]={0}; m=0; sn[x]=1; for(int i=0;i<5;i++){ordv[m++]=rot[x][i]; sn[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!sn[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; sn[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      memset(ek,0,sizeof ek); memset(Bk,0,sizeof Bk); memset(Gk,0,sizeof Gk); rec(0,0);
      printf("%d %d |",n,x); for(int k=3;k<=m;k++) printf(" %lld %lld %lld",ek[k],Bk[k],Gk[k]); printf("\n"); } }
  return 0; }
