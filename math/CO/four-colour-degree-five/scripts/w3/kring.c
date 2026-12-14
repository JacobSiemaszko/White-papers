// max 2C/3B grouped by ring degree sequence (cyclic, canonical) for degree-5 vertices; reads plantri -a.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
long long cA,cB,cC,g0,g1,g2;
static int joined(int a,int b,int c1,int c2){int seen[MX]={0},st[MX],sp=0; st[sp++]=a; seen[a]=1;
  while(sp){int x=st[--sp]; if(x==b)return 1; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(!seen[y]&&(col[y]==c1||col[y]==c2)){seen[y]=1;st[sp++]=y;}}} return 0;}
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j];
  if(msk==15){ int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break; int n0=j,n2=(j+2)%5,n3=(j+3)%5;
    int x1=joined(n0,n2,col[n0],col[n2]), x2=joined(n0,n3,col[n0],col[n3]); if(x1&&x2)cC++; else if(x1||x2)cB++; else cA++;
  } else { int u; for(u=0;u<5;u++){int cnt=0;for(int t=0;t<5;t++)if(col[t]==col[u])cnt++; if(cnt==1)break;}
    int d=0; while(msk>>d&1)d++; int n1=(u+1)%5,n2=(u+2)%5,n3=(u+3)%5,n4=(u+4)%5;
    int p1=joined(n1,n3,col[n1],d), p2=joined(n2,n4,col[n2],d); if(p1&&p2)g2++; else if(p1||p2)g1++; else g0++; }}
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
#define NK 100000
int key[NK]; double mx[NK]; long long cnt[NK]; char ex[NK][64]; int nk=0;
int main(){ char line[4000];
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    cA=cB=cC=g0=g1=g2=0; for(int i=0;i<m;i++)col[i]=-1; rec(0,-1);
    // canonical ring degree key: min over rotations and reflections of base-10 number
    int rd[5]; for(int i=0;i<5;i++){rd[i]=deg[rot[x][i]]; if(rd[i]>9)rd[i]=9;}
    int best=1<<30; for(int s=0;s<5;s++)for(int dir=-1;dir<=1;dir+=2){int k=0;for(int t=0;t<5;t++)k=k*10+rd[((s+dir*t)%5+5)%5]; if(k<best)best=k;}
    int idx=-1; for(int i=0;i<nk;i++)if(key[i]==best){idx=i;break;} if(idx<0){idx=nk++;key[idx]=best;mx[idx]=-1;cnt[idx]=0;}
    cnt[idx]++; double r=(cB>0)?(2.0*cC)/(3.0*cB):(cC>0?99:0); if(r>mx[idx]){mx[idx]=r; snprintf(ex[idx],64,"A%lld B%lld C%lld G%lld,%lld,%lld",cA,cB,cC,g0,g1,g2);}
  } }
 for(int i=0;i<nk;i++)printf("%05d cases=%lld max2C/3B=%.4f  %s\n",key[i],cnt[i],mx[i],ex[i]);
 return 0;}
