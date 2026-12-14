// For each vertex case: N(S) = number of colourings of T - v in which the ring vertices in the subset S use at most 3 colours (N = all if |S| <= 3; N(ring) = good).
// Question 1: is there a start s and direction such that growing a consecutive arc loses at most a factor 2 at every step?
// Question 2: is there ANY order of adding the ring vertices (a chain of subsets) with N(S + x) >= N(S)/2 at every step?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
static int n,deg[MX],rot[MX][MX],A_[MX][MX],m,ordv[MX],nbr[MX][MX],dg[MX],col[MX],d; static long long N[1<<10];
static void rec(int i,int mx){ if(i==m){ // for each subset S: uses <=3 colours iff not all 4 colours present in S
    // sets of ring vertices by colour
    int byc[4]={0,0,0,0}; for(int k=0;k<d;k++) byc[col[k]]|=1<<k;
    int full=(1<<d)-1; for(int S=0;S<=full;S++){ if((S&byc[0])&&(S&byc[1])&&(S&byc[2])&&(S&byc[3])) continue; N[S]++; } return; }
  int used=0; for(int k=0;k<dg[i];k++){int j=nbr[i][k]; if(j<i) used|=1<<col[j];}
  int lim=mx+1; if(lim>3) lim=3; for(int c=0;c<=lim;c++) if(!((used>>c)&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ static char line[4000]; int dmax=argc>1?atoi(argv[1]):7;
  long long cases[MX]={0},noarc[MX]={0},noany[MX]={0};
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]>=5&&deg[x]<=dmax){ d=deg[x];
      int sn[MX]={0}; m=0; sn[x]=1; for(int i=0;i<d;i++){ordv[m++]=rot[x][i]; sn[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!sn[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; sn[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      memset(N,0,sizeof(long long)<<d); for(int i=0;i<m;i++) col[i]=-1; rec(0,-1);
      cases[d]++; int full=(1<<d)-1;
      // Q1: arcs
      int okarc=0;
      for(int s=0;s<d&&!okarc;s++) for(int dir=-1;dir<=1&&!okarc;dir+=2){ int S=0,ok=1; long long prev=N[0];
        for(int k=0;k<d;k++){ S|=1<<(((s+dir*k)%d+d)%d); if(2*N[S]<prev){ok=0;break;} prev=N[S]; } if(ok) okarc=1; }
      if(!okarc) noarc[d]++;
      // Q2: any chain: DP over subsets: reach[S] = 1 if S reachable from empty by steps losing <= factor 2
      static char reach[1<<10]; memset(reach,0,1<<d); reach[0]=1;
      for(int S=0;S<=full;S++) if(reach[S]) for(int k=0;k<d;k++) if(!((S>>k)&1)){ int S2=S|(1<<k); if(2*N[S2]>=N[S]) reach[S2]=1; }
      if(!reach[full]){ noany[d]++; if(noany[d]<=2) printf("no chain at all: d=%d v=%d good=%lld all=%lld %s",d,x,N[full],N[0],line); }
    } }
  for(int dd=5;dd<=dmax;dd++) if(cases[dd]) printf("degree %d: cases %lld  no good arc order: %lld  no good order of any kind: %lld\n",dd,cases[dd],noarc[dd],noany[dd]);
  return 0; }
