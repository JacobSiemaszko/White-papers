// Graded quarter law by number m of interior clusters of the "two-block" split
// (bad ring a,b,c,d,b: split ab|cd ; good ring a;b,c,b,c with missing colour d: split ad|bc).
// Test for every m: 3*Good_m >= Bad_m ?   Reads plantri -a.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
#define MM 16
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
long long G[MM],B[MM];
static int ncl(int p,int q){ int seen[MX]={0},st[MX],k=0;
  for(int x=0;x<m;x++) if(!seen[x]&&(col[x]==p||col[x]==q)){ int sp=0,ring=0; st[sp++]=x; seen[x]=1;
    while(sp){int y=st[--sp]; if(y<5)ring=1; for(int e=0;e<dg[y];e++){int z=nbr[y][e]; if(!seen[z]&&(col[z]==p||col[z]==q)){seen[z]=1;st[sp++]=z;}}}
    if(!ring)k++; }
  return k; }
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j];
  if(msk==15){ int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
    int a=col[j],b=col[(j+1)%5],c=col[(j+2)%5],d=col[(j+3)%5]; int k=ncl(a,b)+ncl(c,d); if(k>=MM)k=MM-1; B[k]++; }
  else { int u; for(u=0;u<5;u++){int cnt=0;for(int t=0;t<5;t++)if(col[t]==col[u])cnt++; if(cnt==1)break;}
    int d=0; while(msk>>d&1)d++; int a=col[u],b=col[(u+1)%5],c=col[(u+2)%5]; int k=ncl(a,d)+ncl(b,c); if(k>=MM)k=MM-1; G[k]++; } }
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(void){ char line[4000]; long long cases=0,viol[MM]={0},tight[MM]={0},nz[MM]={0},shown=0; long long TG[MM]={0},TB[MM]={0};
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    memset(G,0,sizeof G); memset(B,0,sizeof B); for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
    for(int k=0;k<MM;k++){ TG[k]+=G[k]; TB[k]+=B[k]; if(G[k]||B[k])nz[k]++; if(3*G[k]<B[k]){viol[k]++; if(shown<4){shown++; printf("violation m=%d good=%lld bad=%lld v=%c %s",k,G[k],B[k],'a'+x,line);} } else if(3*G[k]==B[k]&&B[k])tight[k]++; }
  } }
 printf("cases=%lld\n",cases); for(int k=0;k<MM;k++) if(nz[k]) printf("m=%2d: cases=%lld violations=%lld tight=%lld  total good=%lld bad=%lld\n",k,nz[k],viol[k],tight[k],TG[k],TB[k]);
 return 0;}
