// sample near-triangulations with outer K-cycle (vertex 0 of degree K removed); dump partition-count vectors + face lists
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
unsigned long long XE,XA;
#define MX 40
int K,n,nf,F[2*MX][3],A[MX][MX],ord[MX],m,col[MX],ring[8];
long long tal[65536];
static unsigned long long s=88172645463325252ULL;
static inline unsigned rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (unsigned)(s>>11);}
void build(){memset(A,0,sizeof A);for(int i=0;i<nf;i++){int*a=F[i];A[a[0]][a[1]]=A[a[1]][a[0]]=A[a[0]][a[2]]=A[a[2]][a[0]]=A[a[1]][a[2]]=A[a[2]][a[1]]=1;}}
void rec(int i){ if(i==m){int k=0;for(int j=0;j<K;j++)k=k*4+col[ring[j]];tal[k]++;return;}
 int x=ord[i],used=0;for(int j=0;j<i;j++){int y=ord[j];if(A[x][y])used|=1<<col[y];}
 if(i==0){col[x]=0;rec(1);return;} if(i==1){col[x]=1;rec(2);return;}
 for(int c=0;c<4;c++)if(!(used>>c&1)){col[x]=c;rec(i+1);} }
int getring(){ int cnt=0,deg[MX]={0},pr[MX][2];
 for(int i=0;i<nf;i++){int*a=F[i];int k=-1;for(int j=0;j<3;j++)if(a[j]==0)k=j;if(k<0)continue;int x=a[(k+1)%3],y=a[(k+2)%3];pr[x][deg[x]++]=y;pr[y][deg[y]++]=x;cnt++;}
 if(cnt!=K)return 0;int p=-1,c=1;for(int j=0;j<K;j++){ring[j]=c;int nx=(pr[c][0]!=p)?pr[c][0]:pr[c][1];p=c;c=nx;} return c==1; }
double cur;void eval(){ cur=9;build(); if(!getring())return; int seen[MX]={0};m=0;seen[0]=1;for(int i=0;i<K;i++){ord[m++]=ring[i];seen[ring[i]]=1;}
 while(m<n-1){int best=-1,bs=-1;for(int x=0;x<n;x++)if(!seen[x]){int sc=0;for(int j=0;j<m;j++)sc+=A[x][ord[j]];if(sc>bs){bs=sc;best=x;}}ord[m++]=best;seen[best]=1;}
 memset(tal,0,sizeof(long long)<<(2*K));rec(0);
 XE=XA=0;for(int k=0;k<(1<<(2*K));k++)if(tal[k]){int t=k,msk=0;for(int j=0;j<K;j++){msk|=1<<(t&3);t>>=2;}XA+=tal[k];if(msk!=15)XE+=tal[k];}
 cur=XA?(double)XE/(double)XA:9;}
int flip(){ int f=rnd()%nf,i=rnd()%3;int a=F[f][i],b=F[f][(i+1)%3],c=F[f][(i+2)%3];
 if(a==0||b==0||c==0)return 0; int g=-1,d=-1;
 for(int h=0;h<nf;h++)if(h!=f){int ha=0,hb=0,o=-1;for(int j=0;j<3;j++){if(F[h][j]==a)ha=1;else if(F[h][j]==b)hb=1;else o=F[h][j];}if(ha&&hb){g=h;d=o;break;}}
 if(g<0||d==0||d==c||A[c][d])return 0;
 int da=0,db=0;for(int x=0;x<n;x++){da+=A[a][x];db+=A[b][x];} if(da<4||db<4)return 0;
 F[f][0]=a;F[f][1]=c;F[f][2]=d;F[g][0]=b;F[g][1]=c;F[g][2]=d;return 1;}
int main(int argc,char**argv){ int seed=atoi(argv[1]);K=atoi(argv[2]);n=atoi(argv[3]);int samples=atoi(argv[4]);s^=(unsigned long long)seed*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd();
 nf=0;for(int i=0;i<K;i++){int a=1+i,b=1+(i+1)%K;F[nf][0]=0;F[nf][1]=a;F[nf][2]=b;nf++;F[nf][0]=K+1;F[nf][1]=a;F[nf][2]=b;nf++;}
 for(int v=K+2;v<n;v++){int f;do f=rnd()%nf;while(F[f][0]==0||F[f][1]==0||F[f][2]==0);int a=F[f][0],b=F[f][1],c=F[f][2];F[f][2]=v;F[nf][0]=a;F[nf][1]=c;F[nf][2]=v;nf++;F[nf][0]=b;F[nf][1]=c;F[nf][2]=v;nf++;}
 build();
 double T0=atof(argv[5]);eval();double e=cur,best=e;unsigned long long be=XE,ba=XA;
 for(int st=0;st<samples;st++){double T=T0*(1.0-(double)st/samples)+1e-6;int sF[2*MX][3];memcpy(sF,F,sizeof F);
  int k=1+rnd()%2,ok=0;for(int j=0;j<k;j++){build();ok|=flip();} if(!ok)continue; eval();
  if(cur<=e||(rnd()%1000000)/1e6<exp((e-cur)/T)){e=cur;if(e<best){best=e;be=XE;ba=XA;}} else memcpy(F,sF,sizeof F);}
 printf("K=%d n=%d best=%.8f %llu/%llu\n",K,n,best,be,ba);return 0;}
