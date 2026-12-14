// For each vertex case (ring of T - v, length d): N(S) = # colourings of T - v in which the ring subset S misses at least one colour.
// Test A: arcs S (consecutive ring vertices), |S|=k>=4:  2^(k-3) N(S) >= N(empty) ?
// Test B: arbitrary subsets S, |S|=k>=4:                 2^(k-3) N(S) >= N(empty) ?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
static int n,deg[MX],rot[MX][MX],A_[MX][MX],m,ordv[MX],nbr[MX][MX],dg[MX],col[MX],d; static long long N[1<<10];
static void rec(int i,int mx){ if(i==m){ int byc[4]={0,0,0,0}; for(int k=0;k<d;k++) byc[col[k]]|=1<<k;
    int full=(1<<d)-1; for(int S=0;S<=full;S++){ if((S&byc[0])&&(S&byc[1])&&(S&byc[2])&&(S&byc[3])) continue; N[S]++; } return; }
  int used=0; for(int k=0;k<dg[i];k++){int j=nbr[i][k]; if(j<i) used|=1<<col[j];}
  int lim=mx+1; if(lim>3) lim=3; for(int c=0;c<=lim;c++) if(!((used>>c)&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ static char line[4000]; int dmax=argc>1?atoi(argv[1]):8;
  long long cases=0,arcT=0,arcV=0,subT=0,subV=0; double minA=1e9,minB=1e9; int shown=0;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]>=5&&deg[x]<=dmax){ d=deg[x];
      int sn[MX]={0}; m=0; sn[x]=1; for(int i=0;i<d;i++){ordv[m++]=rot[x][i]; sn[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!sn[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; sn[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      memset(N,0,sizeof(long long)<<d); for(int i=0;i<m;i++) col[i]=-1; rec(0,-1);
      cases++; int full=(1<<d)-1;
      for(int S=0;S<=full;S++){ int k=__builtin_popcount(S); if(k<4) continue;
        // arc? S is a cyclic interval
        int isarc=0; for(int s=0;s<d&&!isarc;s++){ int a=0; for(int j=0;j<k;j++) a|=1<<((s+j)%d); if(a==S) isarc=1; }
        double r=(double)N[S]*(double)(1<<(k-3))/(double)N[0];
        if(isarc){ arcT++; if(r<minA) minA=r; if(((long long)N[S]<<(k-3))<N[0]) arcV++; }
        subT++; if(r<minB) minB=r; if(((long long)N[S]<<(k-3))<N[0]){ subV++; if(shown<3&&!isarc){shown++; printf("subset violation: d=%d v=%d S=%x N(S)=%lld all=%lld %s",d,x,S,N[S],N[0],line);} } }
    } }
  printf("cases %lld | arcs tested %lld violations %lld min ratio %.4f | subsets tested %lld violations %lld min ratio %.4f\n",cases,arcT,arcV,minA,subT,subV,minB);
  return 0; }
