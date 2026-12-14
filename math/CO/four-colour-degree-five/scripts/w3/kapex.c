// per-special-vertex refined statistics at degree-5 vertices; reads plantri -a output.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
long long cA[5],cB1[5],cB2[5],cC[5],good;
static int joined(int a,int b,int c1,int c2){int seen[MX]={0},st[MX],sp=0; st[sp++]=a; seen[a]=1;
  while(sp){int x=st[--sp]; if(x==b)return 1; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(!seen[y]&&(col[y]==c1||col[y]==c2)){seen[y]=1;st[sp++]=y;}}} return 0;}
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j];
  if(msk==15){ int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break; int n0=j,n2=(j+2)%5,n3=(j+3)%5;
    int x1=joined(n0,n2,col[n0],col[n2]), x2=joined(n0,n3,col[n0],col[n3]);
    if(x1&&x2)cC[j]++; else if(x1)cB1[j]++; else if(x2)cB2[j]++; else cA[j]++;
  } else good++; }
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(){ char line[4000]; long long cases=0,v1=0,v2=0,v3=0,bij=0,shown=0,t1=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    memset(cA,0,sizeof cA);memset(cB1,0,sizeof cB1);memset(cB2,0,sizeof cB2);memset(cC,0,sizeof cC);good=0;
    for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
    int bad1=0,bad2=0,bad3=0;
    for(int j=0;j<5;j++){ if(cC[j]+cB1[j]!=cC[(j+2)%5]+cB2[(j+2)%5]) bij++;
      long long sb=cB1[(j+3)%5]+cB2[(j+2)%5]; if(2*cC[j]>3*sb)bad1=1; if(cC[j]>3*cB1[(j+3)%5]||cC[j]>3*cB2[(j+2)%5])bad2=1; if(2*cC[j]==3*sb&&cC[j]>0)t1++; }
    long long C=0,B=0; for(int j=0;j<5;j++){C+=cC[j];B+=cB1[j]+cB2[j];} if(2*C>3*B)bad3=1;
    v1+=bad1; v2+=bad2; v3+=bad3;
    if((bad1||bad2)&&shown<4){shown++; printf("per-j violation v=%c: ",'a'+x); for(int j=0;j<5;j++)printf("[A%lld B1 %lld B2 %lld C%lld] ",cA[j],cB1[j],cB2[j],cC[j]); printf(" %s",line);}
  } }
 printf("cases=%lld  total-J violations=%lld  PER-APEX (2C_i<=3(B1_{i-2}+B2_{i+2})) violations=%lld  per-apex-and-side violations=%lld  bijection check failures=%lld  nontrivial per-apex tight=%lld\n",cases,v3,v1,v2,bij,t1);
 return 0;}
