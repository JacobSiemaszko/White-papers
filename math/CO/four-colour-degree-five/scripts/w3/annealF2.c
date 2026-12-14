// Annealing over min-degree-5 triangulations (edge flips) to maximise (2C-3B)/N at a fixed degree-5 vertex v0.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 40
int n,rot[MX][MX],deg[MX],A_[MX][MX],MIND=5;
int m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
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
static void stats(int x){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    cA=cB=cC=g0=g1=g2=0; for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); }
static int pos(int u,int w){for(int i=0;i<deg[u];i++)if(rot[u][i]==w)return i;return -1;}
static void rem(int u,int w){int i=pos(u,w);for(int j=i;j<deg[u]-1;j++)rot[u][j]=rot[u][j+1];deg[u]--;A_[u][w]=0;}
static void ins_after(int u,int after,int w){int i=pos(u,after);for(int j=deg[u];j>i+1;j--)rot[u][j]=rot[u][j-1];rot[u][i+1]=w;deg[u]++;A_[u][w]=1;}
// flip edge u-w; returns 1 and sets *px,*py if done
static int flip(int u,int w,int v0,int*px,int*py){
  if(u==v0||w==v0||deg[u]<=MIND||deg[w]<=MIND)return 0; int i=pos(u,w); int x=rot[u][(i+1)%deg[u]], y=rot[u][(i+deg[u]-1)%deg[u]];
  if(x==v0||y==v0||A_[x][y])return 0;
  rem(u,w);rem(w,u); ins_after(x,u,y); ins_after(y,w,x); *px=x;*py=y; return 1;}
static void printg(void){ printf("%d ",n); for(int v=0;v<n;v++){ if(v)printf(","); for(int i=0;i<deg[v];i++)printf("%c",'a'+rot[v][i]); } printf("\n"); }
int main(int argc,char**argv){ long steps=atol(argv[1]); unsigned seed=atoi(argv[2]); double T0=atof(argv[3]); if(argc>4)MIND=atoi(argv[4]); srand(seed);
 char line[4000]; if(!fgets(line,sizeof line,stdin))return 1; char*p=line; n=strtol(p,&p,10); while(*p==' ')p++;
 memset(A_,0,sizeof A_);int v=0;deg[0]=0; for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
 // choose v0: degree-5 vertex with best score
 int v0=-1; double best=-1e9,cur;
 for(int x=0;x<n;x++)if(deg[x]==5){stats(x); long long N=cA+cB+cC; double g; {double dl=2.0*cC-4.0*cA-cB; double NN=cA+cB+cC+1; g=dl>0?(3*dl-4.0*g1)/NN:-1+dl/NN;} if(g>best){best=g;v0=x;}}
 if(v0<0){printf("no degree-5 vertex\n");return 0;}
 cur=best; double gbest=best; printf("start n=%d v0=%c g=%.4f\n",n,'a'+v0,cur);
 long acc=0,tried=0,qviol=0;
 for(long s=0;s<steps;s++){ double T=T0*(1.0-(double)s/steps)+1e-4;
   int u=rand()%n; if(deg[u]<=MIND)continue; int w=rot[u][rand()%deg[u]]; int x,y; if(!flip(u,w,v0,&x,&y))continue; tried++;
   stats(v0); long long N=cA+cB+cC; long long good=g0+g1+g2; if(2*cA+cB!=2*g0+g1||deg[v0]!=5){printf("SANITY FAIL\n");return 1;} double g; {double dl=2.0*cC-4.0*cA-cB; double NN=cA+cB+cC+1; g=dl>0?(3*dl-4.0*g1)/NN:-1+dl/NN;}
   if(N>3*good){qviol++; printf("QUARTER LAW VIOLATION bad=%lld good=%lld v0=%c ",N,good,'a'+v0); printg();}
   if(g>=cur|| (double)rand()/RAND_MAX<exp((g-cur)/T)){cur=g;acc++; if(g>gbest){gbest=g; printf("step %ld g=%.4f A=%lld B=%lld C=%lld G=%lld,%lld,%lld  bad/3good=%.4f\n",s,g,cA,cB,cC,g0,g1,g2,(double)N/(3.0*good+1e-9)); if(6*cC>12*cA+3*cB+4*g1){printf("F VIOLATION v0=%c ",'a'+v0);printg();} fflush(stdout);} }
   else { int a,b; // undo: flip x-y back
     // reverse flip: edge x-y has opposite vertices u,w
     rem(x,y);rem(y,x); ins_after(u,y,w); ins_after(w,x,u); }
 }
 printf("done steps=%ld tried=%ld accepted=%ld best g=%.4f final g=%.4f quarter violations=%ld\n",steps,tried,acc,gbest,cur,qviol); printg(); return 0;}
