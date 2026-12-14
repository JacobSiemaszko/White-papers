// adversarial search: minimise fraction of 4-colourings of T-v that extend to degree-5 vertex v=0
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 40
int n,nf,F[2*MX][3],A[MX][MX],ord[MX],m,col[MX],ring[5];
unsigned long long X3,X4; long long tal[1024];
static unsigned long long s=88172645463325252ULL;
static inline unsigned rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (unsigned)(s>>11);}
double urand(){return (rnd()%1000000)/1e6;}
void build(){memset(A,0,sizeof A);for(int i=0;i<nf;i++){int*a=F[i];A[a[0]][a[1]]=A[a[1]][a[0]]=A[a[0]][a[2]]=A[a[2]][a[0]]=A[a[1]][a[2]]=A[a[2]][a[1]]=1;}}
void rec(int i){ if(i==m){int k=0;for(int j=0;j<5;j++)k=k*4+col[ring[j]];tal[k]++;return;}
 int x=ord[i],used=0;for(int j=0;j<i;j++){int y=ord[j];if(A[x][y])used|=1<<col[y];}
 if(i==0){col[x]=0;rec(1);return;} if(i==1){col[x]=1;rec(2);return;}
 for(int c=0;c<4;c++)if(!(used>>c&1)){col[x]=c;rec(i+1);} }
int getring(){ // ring of vertex 0 in cyclic order
 int nb[8][2],cnt=0,deg[MX]={0},pr[MX][2];
 for(int i=0;i<nf;i++){int*a=F[i];int k=-1;for(int j=0;j<3;j++)if(a[j]==0)k=j;if(k<0)continue;int x=a[(k+1)%3],y=a[(k+2)%3];if(deg[x]>1||deg[y]>1)return 0;pr[x][deg[x]++]=y;pr[y][deg[y]++]=x;cnt++;}
 if(cnt!=5)return 0;int st=-1;for(int x=0;x<n;x++)if(deg[x]){st=x;break;}
 int p=-1,c=st;for(int j=0;j<5;j++){ring[j]=c;int nx=(pr[c][0]!=p)?pr[c][0]:pr[c][1];p=c;c=nx;}
 return c==st; }
double eval(){ build(); if(!getring())return 9; int seen[MX]={0};m=0;seen[0]=1;for(int i=0;i<5;i++){ord[m++]=ring[i];seen[ring[i]]=1;}
 while(m<n-1){int best=-1,bs=-1;for(int x=0;x<n;x++)if(!seen[x]){int sc=0;for(int j=0;j<m;j++)sc+=A[x][ord[j]];if(sc>bs){bs=sc;best=x;}}ord[m++]=best;seen[best]=1;}
 memset(tal,0,sizeof tal);rec(0);X3=X4=0;
 for(int k=0;k<1024;k++)if(tal[k]){int t=k,cn[4]={0};for(int j=0;j<5;j++){cn[t&3]++;t>>=2;}int nc=0;for(int c=0;c<4;c++)nc+=cn[c]>0;if(nc==3)X3+=tal[k];else X4+=tal[k];}
 if(X3+X4==0)return 9; if(getenv("DUMP")){long long P[5]={0},B[5]={0};for(int k=0;k<1024;k++)if(tal[k]){int p[5],t=k,cn[4]={0};for(int j=4;j>=0;j--){p[j]=t&3;t>>=2;}for(int j=0;j<5;j++)cn[p[j]]++;int nc=0;for(int c=0;c<4;c++)nc+=cn[c]>0;if(nc==3){for(int j=0;j<5;j++)if(cn[p[j]]==1)P[j]+=tal[k];}else{int a=-1,b=-1;for(int j=0;j<5;j++)if(cn[p[j]]==2){if(a<0)a=j;else b=j;}int mid=((a+2)%5==b)?(a+1)%5:(b+1)%5;B[mid]+=tal[k];}}fprintf(stderr,"%lld %lld %lld %lld %lld %lld %lld %lld %lld %lld\n",P[0]/2,P[1]/2,P[2]/2,P[3]/2,P[4]/2,B[0]/2,B[1]/2,B[2]/2,B[3]/2,B[4]/2);} return (double)X3/(double)(X3+X4); }
int flip(){ int f=rnd()%nf,i=rnd()%3;int a=F[f][i],b=F[f][(i+1)%3],c=F[f][(i+2)%3];
 if(a==0||b==0||c==0)return 0; int g=-1,d=-1;
 for(int h=0;h<nf;h++)if(h!=f){int ha=0,hb=0,o=-1;for(int j=0;j<3;j++){if(F[h][j]==a)ha=1;else if(F[h][j]==b)hb=1;else o=F[h][j];}if(ha&&hb){g=h;d=o;break;}}
 if(g<0||d==0||d==c||A[c][d])return 0;
 int da=0,db=0;for(int x=0;x<n;x++){da+=A[a][x];db+=A[b][x];} if(da<4||db<4)return 0;
 F[f][0]=a;F[f][1]=c;F[f][2]=d;F[g][0]=b;F[g][1]=c;F[g][2]=d;return 1;}
int main(int argc,char**argv){ int seed=atoi(argv[1]);n=atoi(argv[2]);int steps=atoi(argv[3]);double T0=atof(argv[4]);s^=(unsigned long long)seed*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();
 // start: v=0, ring 1..5, hub 6
 nf=0;for(int i=0;i<5;i++){int a=1+i,b=1+(i+1)%5;F[nf][0]=0;F[nf][1]=a;F[nf][2]=b;nf++;F[nf][0]=6;F[nf][1]=a;F[nf][2]=b;nf++;}
 for(int v=7;v<n;v++){int f;do f=rnd()%nf;while(F[f][0]==0||F[f][1]==0||F[f][2]==0);int a=F[f][0],b=F[f][1],c=F[f][2];F[f][2]=v;F[nf][0]=a;F[nf][1]=c;F[nf][2]=v;nf++;F[nf][0]=b;F[nf][1]=c;F[nf][2]=v;nf++;}
 int sv=n;n=sv;build();for(int i=0;i<200*n;i++){if(flip())build();}
 double e=eval(),best=e;unsigned long long b3=X3,b4=X4;int bF[2*MX][3];memcpy(bF,F,sizeof F);
 for(int st=0;st<steps;st++){double T=T0*(1.0-(double)st/steps)+1e-5;int sF[2*MX][3];memcpy(sF,F,sizeof F);
  int k=1+rnd()%2,ok=0;for(int j=0;j<k;j++){build();ok|=flip();} if(!ok)continue;
  double e2=eval(); if(e2<=e||urand()<exp((e-e2)/T)){e=e2;if(e<best){best=e;b3=X3;b4=X4;memcpy(bF,F,sizeof F);}} else memcpy(F,sF,sizeof F);}
 printf("n=%d seed=%d best=%.6f X3=%llu X4=%llu  faces:",n,seed,best,b3,b4);for(int i=0;i<nf;i++)printf(" %d,%d,%d",bF[i][0],bF[i][1],bF[i][2]);printf("\n");return 0;}
