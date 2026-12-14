// For each plantri -a triangulation on stdin and each vertex of degree 5:
// good = #4-colourings of T-v with 3 ring colours, bad = with 4. Prints max bad/good and count of tight cases (bad==3*good).
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MX 40
int n,deg[MX],adj[MX][MX],ord[MX],no,col[MX],ring[5],v0; long good,bad; unsigned char A[MX][MX];
static void rec(int i){
  if(i==no){int m=0;for(int k=0;k<5;k++)m|=1<<col[ring[k]];int c=__builtin_popcount(m);if(c==3)good++;else if(c==4)bad++;return;}
  int x=ord[i],used=0;for(int k=0;k<deg[x];k++){int y=adj[x][k];if(y!=v0&&col[y]>=0)used|=1<<col[y];}
  for(int c=0;c<4;c++)if(!(used>>c&1)){col[x]=c;rec(i+1);}col[x]=-1;}
int main(){char line[4096];double best=0;long cases=0,tight=0;long bg=0,bb=0;
  while(fgets(line,sizeof line,stdin)){char *p=strchr(line,' ');if(!p)continue;n=atoi(line);p++;int v=0;deg[0]=0;memset(A,0,sizeof A);
    for(;*p&&*p!='\n';p++){if(*p==','){v++;deg[v]=0;}else{adj[v][deg[v]++]=*p-'a';A[v][*p-'a']=1;}}
    for(v0=0;v0<n;v0++)if(deg[v0]==5){
      for(int k=0;k<5;k++)ring[k]=adj[v0][k];
      // order: BFS from a triangle not containing v0
      int seen[MX]={0};no=0;seen[v0]=1;int a=-1,b=-1,c=-1;
      for(int x=0;x<n&&a<0;x++)if(x!=v0)for(int k=0;k<deg[x]&&a<0;k++){int y=adj[x][k],z=adj[x][(k+1)%deg[x]];if(y!=v0&&z!=v0){a=x;b=y;c=z;}}
      ord[no++]=a;ord[no++]=b;ord[no++]=c;seen[a]=seen[b]=seen[c]=1;
      for(int i=0;i<no;i++){int x=ord[i];for(int k=0;k<deg[x];k++){int y=adj[x][k];if(!seen[y]){seen[y]=1;ord[no++]=y;}}}
      for(int i=0;i<n;i++)col[i]=-1;col[a]=0;col[b]=1;col[c]=2;good=bad=0;
      // start recursion after the fixed triangle
      { int save=no; rec(3); no=save; }
      cases++; if(good>0){double r=(double)bad/good;if(r>best){best=r;bg=good*24;bb=bad*24;}} if(bad==3*good)tight++;
      if(good==0||bad>3*good){printf("VIOLATION %s",line);}
    }}
  printf("cases=%ld maxratio=%.4f (good=%ld bad=%ld) tight=%ld\n",cases,best,bg,bb,tight);return 0;}
