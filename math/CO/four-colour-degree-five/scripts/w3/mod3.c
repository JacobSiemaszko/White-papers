#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
int n,A_[MX][MX],deg[MX],nbr[MX][MX],dg[MX],col[MX];long long cnt;
static void rec(int i,int mx){ if(i==n){cnt++;return;}
 int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} }
int main(){ char line[4000]; long long hist[3]={0},graphs=0,h5[3]={0},g5=0; long long mn=1LL<<60;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';deg[v]++;A_[v][w]=A_[w][v]=1;} }
  for(int i=0;i<n;i++){dg[i]=0;for(int j=0;j<n;j++)if(A_[i][j])nbr[i][dg[i]++]=j;}
  cnt=0;rec(0,-1); graphs++; hist[cnt%3]++; int md=99;for(int i=0;i<n;i++)if(deg[i]<md)md=deg[i];
  if(md>=4){g5++;h5[cnt%3]++;} if(cnt<mn)mn=cnt; }
 printf("graphs=%lld  (colourings up to permutation) mod 3: 0:%lld 1:%lld 2:%lld   min count=%lld | min degree>=4: %lld graphs: 0:%lld 1:%lld 2:%lld\n",graphs,hist[0],hist[1],hist[2],mn,g5,h5[0],h5[1],h5[2]);
 return 0;}
