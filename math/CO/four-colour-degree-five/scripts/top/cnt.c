#include <stdio.h>
#include <string.h>
int n,v,r[5],adjm[40][40],ord[40],m,col[40];long long tally[1024];
void rec(int i){ if(i==m){int k=0;for(int j=0;j<5;j++)k=k*4+col[r[j]];tally[k]++;return;}
 int x=ord[i],used=0;for(int j=0;j<i;j++){int y=ord[j];if(adjm[x][y])used|=1<<col[y];}
 if(i==0){col[x]=0;rec(1);return;} if(i==1){col[x]=1;rec(2);return;}
 for(int c=0;c<4;c++)if(!(used>>c&1)){col[x]=c;rec(i+1);} }
int main(){ while(scanf("%d %d",&n,&v)==2){ for(int i=0;i<5;i++)scanf("%d",&r[i]);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)scanf("%d",&adjm[i][j]);
 int seen[40]={0};m=0;seen[v]=1;for(int i=0;i<5;i++){ord[m++]=r[i];seen[r[i]]=1;}
 while(m<n-1){int best=-1,bs=-1;for(int x=0;x<n;x++)if(!seen[x]){int s=0;for(int j=0;j<m;j++)s+=adjm[x][ord[j]];if(s>bs){bs=s;best=x;}}ord[m++]=best;seen[best]=1;}
 memset(tally,0,sizeof tally);rec(0);
 long long P[5]={0},B[5]={0};
 for(int k=0;k<1024;k++)if(tally[k]){int p[5],t=k,cn[4]={0};for(int j=4;j>=0;j--){p[j]=t&3;t>>=2;}for(int j=0;j<5;j++)cn[p[j]]++;
  int nc=0;for(int c=0;c<4;c++)nc+=cn[c]>0;
  if(nc==3){for(int j=0;j<5;j++)if(cn[p[j]]==1)P[j]+=tally[k];}
  else{int a=-1,b=-1;for(int j=0;j<5;j++)if(cn[p[j]]==2){if(a<0)a=j;else b=j;}int mid=((a+2)%5==b)?(a+1)%5:(b+1)%5;B[mid]+=tally[k];}}
 for(int j=0;j<5;j++)printf("%lld ",P[j]/2);for(int j=0;j<5;j++)printf("%lld ",B[j]/2);printf("\n");fflush(stdout);} }
