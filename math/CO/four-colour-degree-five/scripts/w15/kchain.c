// Rotation chains at degree-5 vertices: for each case prints A, B, C, good, the histogram of chain lengths k
// (number of locked colourings on a chain B1 -> C^k -> B2) and the number of locked colourings on cycles.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 48
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX],BASE='a';
long long cA,cB1,cB2,cC,good,hist[64],onchain; long long Hist[64],TcA,TcB,TcC,Tgood,Tcyc;
static void compo(int a,int c1,int c2,int*in){ int st[MX],sp=0; memset(in,0,sizeof(int)*m); st[sp++]=a; in[a]=1;
  while(sp){int x=st[--sp]; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(!in[y]&&(col[y]==c1||col[y]==c2)){in[y]=1;st[sp++]=y;}}}}
static int joined(int a,int b,int c1,int c2){int in[MX]; compo(a,c1,c2,in); return in[b];}
static int frame(int*x1,int*x2){ int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
  int n0=j,n2=(j+2)%5,n3=(j+3)%5; *x1=joined(n0,n2,col[n0],col[n2]); *x2=joined(n0,n3,col[n0],col[n3]); return j; }
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j];
  if(msk!=15){good++;return;}
  int x1,x2; int j=frame(&x1,&x2);
  if(!x1&&!x2){cA++;return;} if(x2&&!x1){cB2++;return;} if(x1&&x2){cC++;return;}
  cB1++; int save[MX]; memcpy(save,col,sizeof(int)*m); int k=0;
  for(;;){ int n1=(j+1)%5,n3=(j+3)%5; int K[MX]; int b=col[n1],d=col[n3]; compo(n1,b,d,K); for(int x=0;x<m;x++)if(K[x])col[x]=b+d-col[x];
    j=frame(&x1,&x2); if(!x2){printf("INVERSE FAILS\n");break;} if(!x1)break; k++; if(k>60)break; }
  hist[k>63?63:k]++; onchain+=k; memcpy(col,save,sizeof(int)*m); }
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ char line[8000]; long long cases=0; if(argc>1)BASE=atoi(argv[1]); int verbose=argc>2?atoi(argv[2]):0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-BASE;rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    cA=cB1=cB2=cC=good=onchain=0; memset(hist,0,sizeof hist); for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
    long long cyc=cC-onchain; TcA+=cA;TcB+=cB1+cB2;TcC+=cC;Tgood+=good;Tcyc+=cyc; for(int t=0;t<64;t++)Hist[t]+=hist[t];
    if(verbose){ printf("v=%d A=%lld B=%lld C=%lld good=%lld chains=%lld cyc=%lld J=%lld k:",x,cA,cB1+cB2,cC,good,cB1,cyc,3*(cB1+cB2)-2*cC);
      for(int t=0;t<64;t++)if(hist[t])printf(" %d:%lld",t,hist[t]); printf("\n"); }
  } }
 printf("cases=%lld A=%lld B=%lld C=%lld good=%lld cycles=%lld mean k=%.4f chains:",cases,TcA,TcB,TcC,Tgood,Tcyc,(double)(TcC)/(TcB/2.0));
 for(int t=0;t<64;t++)if(Hist[t])printf(" %d:%lld",t,Hist[t]); printf("\n"); return 0;}
